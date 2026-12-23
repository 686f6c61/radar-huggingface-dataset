# Fogrex/fogrexon-rp-26b-ja

## Resumen

Fogrexon-RP-26B-JA (v0.1) es un adaptador LoRA de rol en japones construido sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer MoE de 26.000 millones de parametros con 4.000 millones activos. Lo desarrolla el usuario Fogrex y se distribuye como adaptador PEFT y como LoRA en formato GGUF, sin incluir los pesos del modelo base.

El adaptador se ha ajustado con una epoca de GRPO (Group Relative Policy Optimization) sobre datos de autojuego local, con el objetivo de especializar el modelo en conversaciones de role-play en japones, un nicho donde los modelos generalistas suelen perder coherencia de personaje a lo largo de turnos largos. Su relevancia actual es acotada: es un experimento de ajuste por refuerzo de bajo coste (entrenado en una RTX 5060 Ti de 16 GB) que demuestra que se puede especializar un MoE de 26B con un adaptador de apenas 46 MB.

La ficha se publica con fecha de creacion en diciembre de 2026, con 122 descargas y sin likes, y la evaluacion oficial bajo el protocolo MiniMax role-play-bench sigue en curso, por lo que no hay resultados publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE (Gemma 4) |
| Parametros totales | 26B en el modelo base; adaptador LoRA con r=16, alpha=32 sobre proyecciones q/k/v/o (tamano del adaptador: 45,99 MB en PEFT, 22,99 MB en GGUF) |
| Parametros activos | 4B (en el modelo base MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso configura `-c 8192`) |
| Tipos de cuantizacion | El adaptador se ofrece en PEFT (safetensors) y GGUF; el modelo base se referencia en una variante QAT q4_0 en el ejemplo de llama-server |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT (safetensors) y GGUF (LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26B-A4B-it`, un modelo MoE de 26B parametros totales y 4B activos. El LoRA tiene rango 16 y alpha 32, y afecta a las proyecciones de atencion q, k, v y o. No se modifica el resto de la arquitectura del modelo base.

El entrenamiento se realizo con una epoca de GRPO en 28 pasos, con tasa de aprendizaje 1.5e-5 y `kl_beta` de 0.06, en una proporcion 50:50. Los datos proceden de tres rondas de autojuego local de 100 turnos (identificadas como 011..030), 53 reescrituras mediante un proceso denominado Script Doctor, un modelo de recompensa local de 12B y un filtro de preferencias en tres etapas. Todo el proceso se ejecuto en una RTX 5060 Ti de 16 GB con cuantizacion NF4 en las capas densas e INT4-g64 en las MoE, ocupando 10,30 GiB y sin usar API de pago. La configuracion de entrenamiento y el procedimiento de reproduccion estan publicados en el repositorio.

## Capacidades

- Generacion de texto en japones orientada a role-play y conversacion de personaje.
- Mantenimiento de personaje y coherencia narrativa en conversaciones multi-turno (objetivo declarado del ajuste).
- Compatible con el modo de razonamiento del modelo base, aunque el ejemplo de uso lo desactiva explicitamente con `--reasoning off`.
- Uso con plantillas de chat Jinja y con el formato de chat de Gemma 4.
- Integracion con SillyTavern mediante presets y tres tarjetas de personaje V2 incluidas en el repositorio.
- Capacidades heredadas del modelo base (codigo, matematicas, tool calling, vision, multilingue) no estan documentadas para este adaptador; el autor lo restringe a japones y a role-play.

## Casos de uso

- Role-play conversacional en japones con SillyTavern: el repositorio incluye presets y tres tarjetas de personaje V2 listas para cargar, de modo que el usuario solo necesita el modelo base y el adaptador para iniciar una sesion de personaje.
- Personajes NPC en videojuegos o simulaciones narrativas: el ajuste con GRPO sobre autojuego de 100 turnos busca sostener la personalidad durante interacciones largas, un escenario tipico de NPC con memoria de conversacion.
- Generacion de dialogos para novelas visuales o ficcion interactiva: el modelo puede producir respuestas en personaje en japones con temperatura 0.7 y `top_p` 0.95, parametros recomendados por el autor para este uso.
- Evaluacion de tecnicas de RL aplicada a modelos MoE: el repositorio publica configuracion de entrenamiento, receta de reproduccion y registros internos, lo que lo convierte en una referencia practica para investigar GRPO con LoRA sobre modelos de 26B en una GPU de 16 GB.
- Despliegue ligero en local con llama.cpp: el adaptador GGUF de 22,99 MB se carga sobre el base cuantizado con `llama-server`, lo que permite servir el modelo en equipos con 16 GB de VRAM.
- Experimentos de ajuste de bajo coste sin API: la receta completa se ejecuto sin tokens de API de pago, por lo que sirve como plantilla para equipos con presupuesto limitado que quieran especializar un modelo base en un dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tabla del protocolo MiniMax role-play-bench (autojuego de 100 turnos, evaluacion en bloques de 20 turnos, puntuacion en seis ejes del lado NPC, N=1 con pesos sin cuantizar) figura como "en curso" tanto para el modelo base como para el adaptador. Los registros de comprobacion internos de desarrollo se archivan aparte y el autor indica explicitamente que no son benchmarks publicos.

## Requisitos de hardware

- El adaptador en si ocupa 45,99 MB (PEFT) o 22,99 MB (GGUF); el requisito real lo marca el modelo base `google/gemma-4-26B-A4B-it`, que debe descargarse por separado.
- El autor indica 16 GB de VRAM para el ejemplo de uso con el base cuantizado en QAT q4_0 y el adaptador LoRA en GGUF.
- El entrenamiento se realizo en una RTX 5060 Ti de 16 GB con NF4 en capas densas e INT4-g64 en capas MoE, ocupando 10,30 GiB; esto sugiere que la inferencia cuantizada cabe en GPU de consumo de 16 GB, aunque no se detallan otras GPU recomendadas.
- Despliegue con `llama-server` (llama.cpp) usando `--lora`, plantilla Jinja, `-ngl 99`, contexto de 8192 y cache KV cuantizada en q8_0; tambien es posible cargarlo con `peft` y `transformers` en Python.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni resultados de benchmarks que permitan una comparacion cuantitativa. Como referencia estructural, el unico punto de comparacion documentado es el propio modelo base `google/gemma-4-26B-A4B-it` (26B/4B MoE, Apache-2.0), frente al cual el adaptador anade especializacion en role-play en japones sin cambiar el tamano ni la licencia.

## Limitaciones y advertencias

- Requiere descargar por separado los pesos del modelo base `google/gemma-4-26B-A4B-it`; el repositorio solo contiene el adaptador.
- Especializado exclusivamente en japones y en role-play; su rendimiento fuera de ese dominio no esta documentado y probablemente herede el comportamiento del base sin mejora.
- La evaluacion oficial bajo el protocolo MiniMax role-play-bench esta en curso y no hay resultados publicados; las afirmaciones de mejora sobre el base no estan verificadas.
- No se documentan sesgos conocidos, tasas de alucinacion ni comportamiento en contextos largos mas alla del ejemplo de 8192 tokens.
- El adaptador se distribuye bajo Apache-2.0, pero el uso comercial queda sujeto tambien a la licencia y condiciones del modelo base, que el autor declara como Apache-2.0 en el archivo NOTICE.
- El repositorio tiene un tamano de 0,1 GB, coherente con un adaptador, y un historial minimo (122 descargas, 0 likes, creado y actualizado el mismo dia), por lo que se trata de una version v0.1 temprana sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fogrex/fogrexon-rp-26b-ja
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Notas de release v0.1: https://fogrexon.github.io/models/releases/v0.1/
- Configuracion del modelo: https://fogrexon.github.io/models/models/fogrexon-rp-26b-ja/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
