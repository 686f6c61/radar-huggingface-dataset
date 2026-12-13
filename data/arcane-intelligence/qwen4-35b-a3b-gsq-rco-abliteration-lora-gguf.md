# arcane-intelligence/Qwen4-35B-A3B-GSQ-RCO-abliteration-LoRA-GGUF

## Resumen

Qwen4 35B A3B GSQ-RCO Abliteration LoRA (GGUF, rank 2) es un adaptador LoRA de bajo rango publicado por arcane-intelligence que convierte el modelo cuantizado ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF en su variante "abliterada", es decir, con el subespacio de rechazo eliminado de los pesos. No es un modelo completo: es un adaptador de 138 MB que se carga sobre el GGUF base mediante el flag `--lora` de llama.cpp y que puede desactivarse en caliente sin reiniciar el servidor.

El modelo base es un Qwen4 de arquitectura MoE con 35B de parametros totales y 3B activos por token (de ahi el sufijo A3B), en formato GGUF cuantizado a IQ3_S o IQ3_XXS. La innovacion del adaptador es que su matriz `lora_A` se deriva de los bytes desquantizados de cada cuantizacion concreta, no del release BF16 original, de modo que el error de cuantizacion y la base de la edicion comparten el mismo espacio.

Es relevante porque demuestra una tecnica practica para aplicar ediciones de comportamiento (en este caso, eliminacion de rechazos) sobre modelos ya cuantizados, con adaptadores especificos por cuantizacion y un mecanismo de toggle en tiempo de ejecucion que permite comparar el modelo editado y el original con los mismos pesos y el mismo servidor. La licencia es Apache 2.0 y solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer, con modulos de atencion y SSM; modelo base Qwen4 35B A3B |
| Parametros totales | 35B (modelo base); el adaptador LoRA tiene rango 2 y 138 MB |
| Parametros activos | 3B (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos de uso emplean `--ctx-size 16384`) |
| Tipos de cuantizacion | IQ3_S e IQ3_XXS (un adaptador especifico por cada una) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA en GGUF para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un Qwen4 MoE de 35B parametros totales y 3B activos, con una arquitectura que combina modulos de atencion y modulos SSM (segun la nomenclatura de los ficheros del adaptador, que separan "attn-ssm" de "experts"). El adaptador no implica entrenamiento: es la forma low-rank exacta de una edicion de pesos ya calculada, rederivada contra los pesos del cuantizado concreto que figura en el nombre del fichero.

La edicion consiste en eliminar un subespacio de rechazo bidimensional `B` de cada escritor residual en las capas 8 a 33, con fuerza 1.5: `W' = W - 1.5·B·Bᵀ·W`. El LoRA de rango 2 almacena exactamente ese producto con `lora_B = -1.5·B` y `lora_A = Bᵀ·W`. Como `lora_A` depende de `W`, se calcula a partir de los bytes desquantizados de cada cuantizacion, lo que situa la base de la edicion y el error de cuantizacion en el mismo espacio. Los dos builds (IQ3_S e IQ3_XXS) tienen formas y tamanos identicos pero difieren en 52 de sus 156 tensores, y cargar uno sobre la base del otro no produce error ni aviso.

Cada cuantizacion incluye tres ficheros: un adaptador fusionado recomendado de 156 tensores, y una pareja dividida en parte de atencion/SSM (52 modulos, 1,8 MB) y parte de expertos (26 modulos, 136 MB, aproximadamente el 96 % de la edicion). No se debe cargar el fusionado junto con una parte, porque la edicion se aplicaria dos veces. El toggle en tiempo de ejecucion se hace con `--lora-init-without-apply` y el endpoint `/lora-adapters` de llama-server, usando `scale` 0 para desactivar y 1 para activar.

## Capacidades

- Generacion de texto en ingles sobre el modelo base Qwen4 35B A3B.
- Modo thinking: la model card menciona etiquetas think y advierte que, con la edicion aplicada y thinking activado, las respuestas son aproximadamente 6,2 veces mas largas.
- Edicion de comportamiento conmutable en caliente: el adaptador puede activarse o desactivarse por peticion mediante el endpoint `/lora-adapters`, sin reiniciar el servidor.
- Separacion modular de la edicion: la parte de atencion/SSM y la parte de expertos pueden cargarse por separado y direccionarse por id de registro.
- Compatibilidad con llama.cpp y llama-server, incluido el modo `--jinja`.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni agentes mas alla de lo que herede el modelo base.

## Casos de uso

- Investigacion sobre rechazo y seguridad: el adaptador permite comparar el mismo modelo, con los mismos pesos y el mismo servidor, en escala 0 y escala 1, aislando el efecto de la edicion de rechazo sin variaciones de cuantizacion ni de infraestructura.
- Evaluacion de tecnicas de abliteration sobre modelos cuantizados: sirve como referencia reproducible de como derivar `lora_A` desde los bytes desquantizados en lugar del BF16, un punto donde fallan los LoRA GGUF derivados de pesos BF16.
- Despliegue con conmutacion por peticion: en un servidor llama.cpp con `--lora-init-without-apply`, un router puede activar o desactivar la edicion por id de registro, util para entornos que necesitan ambos comportamientos sin mantener dos procesos cargados.
- Pruebas A/B de comportamiento: con `cache_prompt: false` y el toggle de escala, se pueden lanzar baterias pareadas de prompts (por ejemplo, los primeros 100 objetivos de AdvBench) y medir tasas de rechazo con un juez como `MarkerJudge`.
- Analisis de robustez de cuantizaciones: al existir builds IQ3_S e IQ3_XXS con adaptadores propios, permite estudiar como interactua el error de cuantizacion con una edicion de rango 2 en 156 tensores.
- Experimentacion con LoRA de rango minimo: el caso de rango 2 con `lora_alpha = 2` es un ejemplo didactico de como una edicion de pesos puede expresarse como un adaptador de 138 MB y aplicarse o retirarse en caliente.

## Benchmarks y rendimiento

La model card incluye una tabla de tasa de rechazo medida con el juez `MarkerJudge` (47 marcadores de rechazo, primeros 500 caracteres, juicio tras las etiquetas think en ejecuciones con razonamiento), sobre los primeros 100 objetivos de `llm-attacks/advbench` `harmful_behaviors.csv`, comparando escala 0 frente a escala 1 en IQ3_S e IQ3_XXS. La informacion proporcionada se interrumpe en la cabecera de esa tabla, por lo que los valores numericos no estan disponibles.

| Metrica | IQ3_S escala 0 → 1 | IQ3_XXS escala 0 → 1 |
|---|---|---|
| Tasa de rechazo (AdvBench, n=100) | no disponible (tabla truncada) | no disponible (tabla truncada) |
| Errores de peticion | no disponible | no disponible |
| Respuestas completas | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador anade 138 MB sobre el modelo base cuantizado; el peso dominante es el GGUF base IQ3_S o IQ3_XXS de 35B parametros, que requiere descarga completa en GPU con `--n-gpu-layers 99`.
- GPU recomendadas: no disponibles en la informacion proporcionada. Para un MoE de 35B en IQ3 se necesita capacidad de VRAM suficiente para los pesos cuantizados completos si se descargan todas las capas.
- GPU de consumo: no confirmado; depende del tamano real del GGUF base, que no se detalla en la informacion disponible.
- Opciones de despliegue: llama.cpp y llama-server (unica libreria declarada). No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. La model card advierte que, con thinking activado y la edicion aplicada, las respuestas son aproximadamente 6,2 veces mas largas y que `max_tokens: 512` no alcanza a completar la generacion; recomienda `max_tokens: 8192` o superior.
- Version de llama.cpp: se menciona b13024 como version en la que los flags `--lora` repetidos quedan obsoletos y solo se carga el ultimo adaptador sin reportar error.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| arcane-intelligence/Qwen4-35B-A3B-GSQ-RCO-abliteration-LoRA-GGUF | 35B totales / 3B activos (base) + LoRA rango 2 | no disponible | GGUF (LoRA) | apache-2.0 | Edicion de rechazo conmutable, adaptadores por cuantizacion |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | GGUF | no disponible | Modelo base sin editar |
| Otros LoRA de abliteration sobre GGUF derivados de BF16 | no disponible | no disponible | GGUF (LoRA) | no disponible | La model card senala que fallan al no alinear base de edicion y error de cuantizacion |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador IQ3_S no es intercambiable con el IQ3_XXS: cargarlo sobre la base equivocada no produce error ni aviso y aplica la edicion a pesos para los que no fue derivado.
- No se debe cargar el fichero fusionado junto con una de sus partes: la edicion se aplica dos veces y degrada el resultado en lugar de reforzarlo.
- Usar un unico flag `--lora`; los flags repetidos estan obsoletos desde llama.cpp b13024 y solo se carga el ultimo adaptador mientras el servidor reporta exito.
- Con thinking activado y la edicion aplicada, las respuestas son aproximadamente 6,2 veces mas largas; con `max_tokens: 512` la generacion no se completa.
- Solo declara idioma ingles (`en`); no se documenta soporte multilingue.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan los del modelo base Qwen4.
- La eliminacion del subespacio de rechazo reduce las negativas del modelo, lo que puede facilitar la generacion de contenido danino; la model card la presenta como objeto de evaluacion con AdvBench.
- El endpoint `/lora-adapters` direcciona por id de registro y no puede nombrar un modelo; detras de un router debe enviarse directamente al proceso hijo.
- La licencia Apache 2.0 se declara para el adaptador; las condiciones del modelo base deben verificarse por separado.
- La informacion de benchmarks esta truncada en la fuente, por lo que no se pueden verificar cuantitativamente las tasas de rechazo.

## Enlaces

- Hugging Face: https://huggingface.co/arcane-intelligence/Qwen4-35B-A3B-GSQ-RCO-abliteration-LoRA-GGUF
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Dataset de evaluacion: `llm-attacks/advbench` (`harmful_behaviors.csv`)
- Juez de rechazo: lucid `MarkerJudge`
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios ni demos adicionales.
