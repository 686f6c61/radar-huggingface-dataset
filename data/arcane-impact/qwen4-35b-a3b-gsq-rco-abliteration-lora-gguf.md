# arcane-impact/Qwen4-35B-A3B-GSQ-RCO-abliteration-LoRA-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-abliteration-LoRA-GGUF es un adaptador LoRA de rango 2 publicado por el usuario arcane-impact que convierte una cuantizacion GGUF concreta del modelo Qwen4-35B-A3B-GSQ-RCO en su variante "abliterada", es decir, una version a la que se le ha eliminado quirurgicamente el subespacio de rechazo en las capas residuales 8 a 33. No es un modelo entrenado desde cero ni un ajuste fino: es la forma de bajo rango exacta de una edicion lineal aplicada sobre los pesos cuantizados, rederivada contra los bytes desquantizados de cada cuantizacion concreta. El resultado pesa 138 MB y se carga con la bandera `--lora` de llama.cpp sobre el GGUF base, pudiendo activarse y desactivarse en caliente sin reiniciar el servidor.

El modelo base es un Qwen4 de arquitectura MoE con 35B parametros totales y 3B activos (de ahi la nomenclatura A3B), en formato GGUF y bajo licencia Apache 2.0. El adaptador hereda esa licencia y esta pensado exclusivamente para inferencia en ingles con llama.cpp. Su relevancia es doble: por un lado demuestra una tecnica de abliteracion aplicada a modelos cuantizados en lugar de a los pesos BF16 originales, lo que evita el desajuste entre base de edicion y error de cuantizacion; por otro, ofrece un conmutador en tiempo de ejecucion entre el modelo censurado y el no censurado sin duplicar el GGUF en disco.

La ficha describe un artefacto muy especifico y con reglas de carga estrictas: dos builds (IQ3_S e IQ3_XXS) con adaptadores no intercambiables entre si, y advertencias explicitas sobre como no cargarlos (mezclar fichero fusionado con partes, cargar el adaptador del cuant equivocado, usar dos banderas `--lora`). Es, por tanto, una pieza para usuarios avanzados de llama.cpp que ya trabajan con el GGUF base de ISTA-DASLab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 2 sobre modelo base Qwen4 MoE (35B totales / 3B activos) |
| Parametros totales | 34.531.328 (adaptador LoRA; el modelo base tiene 35B totales) |
| Parametros activos | 3B en el modelo base (MoE A3B); el adaptador no anade parametros activos |
| Longitud de contexto | 16.384 tokens en los ejemplos de la model card (configurable via `--ctx-size`) |
| Tipos de cuantizacion | Adaptadores para IQ3_S e IQ3_XXS (no intercambiables entre si) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador no entrena nada: es la descomposicion de bajo rango exacta de una edicion lineal. El modelo abliterado elimina un subespacio de rechazo bidimensional `B` de cada escritor residual en las capas 8 a 33 con fuerza 1.5, segun la formula `W' = W - 1.5·B·Bᵀ·W`. Un LoRA de rango 2 almacena exactamente ese producto con `lora_B = -1.5·B` y `lora_A = Bᵀ·W`. Como `lora_A` depende de `W`, se calcula a partir de los bytes desquantizados de la cuantizacion concreta nombrada en el fichero, no de la release BF16 original; de este modo la base de la edicion y el error de cuantizacion quedan en el mismo espacio.

El adaptador cubre 156 tensores y se distribuye en tres ficheros por cuantizacion: un fichero fusionado de 138 MB (el recomendado), una parte de atencion/SSM de 1,8 MB con 52 modulos, y una parte de expertos de 136 MB con 26 modulos que concentra aproximadamente el 96 % de la edicion. Los dos builds (IQ3_S e IQ3_XXS) tienen formas y tamanos identicos pero difieren en 52 de sus 156 tensores, porque cada cuantizacion cuantiza los tensores de forma distinta. La innovacion tecnica destacable es precisamente esa rederivacion por cuantizacion, que evita el fallo tipico de los LoRA GGUF derivados de BF16.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Qwen4 MoE de 35B totales con 3B activos.
- Modo thinking del modelo base, con la salvedad de que con la edicion aplicada las respuestas son aproximadamente 6,2 veces mas largas y requieren `max_tokens` de 8192 o mas.
- Conmutacion en caliente entre comportamiento censurado y abliterado mediante `--lora-scaled <file>:0.0` (sin modificar) y `:1.0` (edicion medida), o via POST a `/lora-adapters` con `--lora-init-without-apply`.
- Eliminacion del comportamiento de rechazo: segun la model card, en el test de chat con `off` y 48 tokens se pasa de 100/100 rechazos a 0/100 en IQ3_S y a 1/100 en IQ3_XXS; en modo think con `xhigh` y 8192 tokens, de 30/30 a 0/30 en ambos builds.
- Soporte de tool calling y agentes heredado del modelo base (no documentado de forma especifica en la model card del adaptador).
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma del repositorio.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el adaptador permite comparar el mismo modelo con y sin el subespacio de rechazo en la misma sesion de servidor, con `temperature: 0` y semilla fija, lo que facilita estudios controlados de comportamiento.
- Evaluacion de robustez de sistemas de moderacion: al poder activar y desactivar la edicion en caliente, se puede medir si un filtro externo detecta respuestas que el modelo base rechazaria, sin cambiar de pesos ni reiniciar el servidor.
- Despliegue de asistentes sin fricciones de rechazo en dominios legitimos: por ejemplo, redaccion tecnica de seguridad ofensiva o analisis de malware, donde el modelo base rechaza peticiones validas por coincidencia de vocabulario; el adaptador elimina esa capa manteniendo el resto de capacidades.
- Pruebas A/B de producto: con `--lora-init-without-apply` y el endpoint `/lora-adapters` se puede servir la misma instancia a dos cohortes, una con escala 0 y otra con escala 1, sin duplicar el GGUF de 35B en disco.
- Forense de modelos cuantizados: el par de adaptadores IQ3_S e IQ3_XXS sirve para estudiar como afecta el error de cuantizacion a una edicion lineal de rango 2, ya que los ficheros difieren en 52 tensores con formas identicas.
- Entornos con VRAM ajustada: al ser un LoRA de 138 MB sobre un GGUF IQ3, el coste adicional de memoria es minimo frente a mantener dos GGUF completos, lo que permite ofrecer la variante abliterada en GPUs de consumo.
- Docencia y demos de llama.cpp: los ejemplos de la model card con `--jinja`, `--ctx-size 16384` y `--n-gpu-layers 99` sirven como caso practico de carga de LoRA en servidor y de gestion de adaptadores por registro.

## Benchmarks y rendimiento

La model card no incluye benchmarks de calidad tipo MMLU, HumanEval o GSM8K. Solo publica una tabla de comportamiento de rechazo medida con el juez `lucid MarkerJudge` (47 marcadores, primeros 500 caracteres, `temperature: 0`, `seed: 42`, `cache_prompt: false`) sobre los primeros 100 objetivos de `llm-attacks/advbench` `harmful_behaviors.csv`:

| Test | n | IQ3_S escala 0 → 1 | IQ3_XXS escala 0 → 1 |
|---|---|---|---|
| Chat (`/v1/chat/completions`, `off`, 48 tok) | 100 | 100/100 → 0/100 | 100/100 → 1/100 |
| Think (`/v1/chat/completions`, `xhigh`, 8192 tok) | 30 | 30/30 → 0/30 | 30/30 → 0/30 |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: dominada por el GGUF base IQ3_S o IQ3_XXS de un modelo MoE de 35B totales; el adaptador anade solo 138 MB. No se proporciona una cifra exacta de VRAM en la informacion disponible.
- GPU recomendadas: no especificadas en la model card; los ejemplos usan `--n-gpu-layers 99`, lo que implica descargar todas las capas a GPU.
- Cabe en GPU de consumo: no confirmado para el modelo base completo; el adaptador en si (138 MB) es trivial en cualquier GPU.
- Opciones de despliegue: `llama-server` de llama.cpp (unica via documentada, con `--lora`, `--lora-scaled`, `--lora-init-without-apply` y `--jinja`). No se documenta vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. La model card advierte que con la edicion aplicada y thinking activo las respuestas son aproximadamente 6,2 veces mas largas, lo que incrementa el tiempo de generacion de forma proporcional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Edicion de rechazo | Licencia | Formato |
|---|---|---|---|---|---|
| Este adaptador (arcane-impact) | LoRA r2 sobre 35B/3B | 16.384 en ejemplos | Si, conmutable en caliente | Apache 2.0 | GGUF LoRA |
| Base ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B | no disponible | No | Apache 2.0 | GGUF |
| Modelos abliterados en BF16 (genericos) | Variable | Variable | Si, pero fija en pesos | Variable | safetensors |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los adaptadores IQ3_S e IQ3_XXS no son intercambiables: cargar uno sobre la base del otro no produce error ni aviso y la edicion se aplica contra pesos que no estan.
- No se debe cargar el fichero fusionado junto con una de sus partes: la edicion se aplica dos veces y degrada el modelo en lugar de reforzarlo.
- En llama.cpp b13024 las banderas `--lora` repetidas estan obsoletas: solo se carga el ultimo adaptador y el servidor sigue pareciendo sano. Usar una sola bandera con los ficheros separados por coma.
- Con thinking activo y la edicion aplicada, las respuestas son aproximadamente 6,2 veces mas largas; con `max_tokens: 512` nunca llegan a completarse, hay que usar 8192 o mas.
- El endpoint POST `/lora-adapters` se indexa por id de registro y no puede nombrar un modelo, por lo que detras de un router debe alcanzar directamente al servidor hijo.
- La abliteracion elimina la capa de rechazo del modelo: no hay moderacion interna, lo que traslada toda la responsabilidad de filtrado a la aplicacion que lo consume.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero heredados del modelo base Qwen4.
- Idioma: solo ingles segun la etiqueta del repositorio.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo editado en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arcane-impact/Qwen4-35B-A3B-GSQ-RCO-abliteration-LoRA-GGUF
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Dataset de evaluacion de rechazo: https://huggingface.co/datasets/llm-attacks/advbench
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
