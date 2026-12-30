# BashCache/dream-instruct-wikitext-calib-30-snr-weighted-attnchannel-mlpharmonic

## Resumen

BashCache/dream-instruct-wikitext-calib-30-snr-weighted-attnchannel-mlpharmonic es un checkpoint derivado de Dream-org/Dream-v0-Instruct-7B, un modelo de lenguaje de tipo diffusion language model (DLM) entrenado con objetivos de denoising por difusion en lugar de autoregresivos. El autor, BashCache, no ha entrenado el modelo desde cero, sino que ha aplicado un proceso de poda estructurada (pruning) a los pesos del modelo base, reduciendo su tamaño aproximadamente un 30 % en las capas de atencion y MLP para obtener un checkpoint mas ligero.

La tecnica empleada combina puntuaciones de importancia basadas en K-FAC ponderadas por SNR, calibradas con el conjunto WikiText-2. La caracteristica mas tecnica de este checkpoint es que los MLP tienen anchuras por capa variables (no uniformes), lo que requiere parches de compatibilidad (`dream_compat_patches`) para que el codigo stock de Dream pueda cargar los pesos correctamente. Se publica tambien un adaptador LoRA separado asociado a este checkpoint.

Su relevancia actual reside en que permite estudiar y desplegar una version comprimida de un diffusion language model de 7B, reduciendo requisitos de memoria y evaluando el impacto de la poda sobre modelos no autoregresivos. El repositorio no presenta datos de evaluacion publicados ni licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion language model (Dream), derivada de transformer con atencion y MLP |
| Parametros totales | 5.764.810.240 (metadatos Hub); 30 % menos en atencion y MLP respecto al base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors, con codigo personalizado (`custom_code`) |
| Modelo base | Dream-org/Dream-v0-Instruct-7B |
| Tamano del repositorio | 11,5 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Dream-v0-Instruct-7B, un diffusion language model que genera el texto mediante un proceso iterativo de denoising sobre tokens enmascarados, en lugar de la generacion autoregresiva clasica. El backbone es un transformer con capas de atencion y MLP. El proceso de poda se aplica sobre esas capas: las filas de q/k/v y las columnas de o se puntuan individualmente, y la puntuacion de canal del MLP es la media armonica de las puntuaciones de gate, up y down.

La poda se selecciona con puntuaciones SNR-weighted K-FAC, usando WikiText-2 como conjunto de calibracion, con una esparsitad objetivo del 30 %. Como el pruning aplana dimensiones dentro del MLP, las capas resultantes tienen anchuras de capa intermedia distintas (`intermediate_sizes` en `config.json`). El codigo actual de Dream no carga estas dimensiones variables de forma nativa, por lo que es obligatorio aplicar `dream_compat_patches` (ubicado en `utils/dream_utils.py` del codigo de pruning) antes de cargar el modelo. Los datos exactos de entrenamiento del modelo base (tokens, composicion, RLHF/DPO) no se recogen en la informacion disponible.

## Capacidades

- Generacion de texto mediante decodificacion iterativa por difusion, caracteristica del modelo base.
- Capacidades del modelo base Dream-v0-Instruct-7B: instrucciones, razonamiento, generacion de codigo y matematicas (no se detallan resultados en la informacion disponible).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales: el checkpoint esta podado de forma estructurada, con anchuras MLP por capa; requiere parches de compatibilidad para cargarse.

## Casos de uso

- Investigacion sobre compresion de diffusion language models: este checkpoint sirve para medir la degradacion de calidad tras podar un 30 % de atencion y MLP, comparando el modelo podado con Dream-v0-Instruct-7B en tareas de generacion.
- Evaluacion de tecnicas de pruning con K-FAC y SNR: permite reproducir y comparar la metodologia de importancia de pesos descrita en la model card sobre un conjunto de calibracion concreto (WikiText-2).
- Prototipado en entornos con memoria limitada: al tener un 30 % menos de parametros en las capas podadas (5,76 GB en metadatos, repo de 11,5 GB), puede ajustarse mejor a GPUs de gama media que el modelo base completo.
- Experimentacion con adaptadores LoRA: el adaptador asociado (`dream-instruct-wikitext-calib-30-snr-weighted-attnchannel-mlpharmonic-adapters`) permite adaptar el checkpoint podado a tareas concretas sin reentrenar.
- Estudio de compatibilidad de codigo: el uso obligatorio de `dream_compat_patches` lo convierte en un caso de prueba para pipelines que cargan modelos con dimensiones por capa no uniformes.
- Docencia y analisis de diffusion LLMs: el checkpoint permite mostrar el difuminado iterativo de Dream y el efecto de la compresion de pesos en un entorno academico o de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 11,5 GB; los metadatos de pesos indican 5.764.810.240 parametros, por lo que la inferencia en fp16 requiere aproximadamente 11-12 GB de VRAM.
- GPU recomendadas: no se especifican; por tamano, cabria en GPUs con al menos 12-16 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) si el codigo de Dream y los parches de compatibilidad son compatibles.
- Cabe en GPU de consumidor: si, condicionado a tener suficiente VRAM segun la cuantizacion.
- Opciones de despliegue: no disponible; el modelo usa `custom_code` y requiere `dream_compat_patches` antes de cargarse, por lo que el soporte en vLLM, llama.cpp, Ollama o TGI no esta verificado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| BashCache/dream-instruct-wikitext-calib-30-snr-weighted-attnchannel-mlpharmonic | 5.764.810.240 (metadatos) | No disponible | No disponible | Podado al 30 % de atencion y MLP; requiere parches |
| Dream-org/Dream-v0-Instruct-7B | No disponible en esta ficha | No disponible | No disponible | Modelo base sin podar |
| BashCache/dream-instruct-wikitext-calib-30-snr-weighted-attnchannel-mlpharmonic-adapters | No aplica (LoRA) | No disponible | No disponible | Adaptador LoRA asociado al checkpoint |

## Limitaciones y advertencias

- La carga del modelo requiere aplicar `dream_compat_patches` antes de la carga; sin eso, el codigo stock de Dream no interpreta correctamente las anchuras MLP variables.
- Modelo con esparsitad del 30 % en atencion y MLP: es esperable cierta perdida de calidad frente al base, aunque no se han publicado evaluaciones que lo cuantifiquen.
- Licencia no declarada: no se puede asumir el uso comercial sin consultar previamente las condiciones del modelo base.
- Idiomas soportados no declarados; no hay garantia de rendimiento multilingue.
- No hay evidencia publicada sobre tool calling, agentes o contextos largos.
- Al ser un diffusion language model, no es compatible con infraestructura estandar pensada solo para modelos autoregresivos; puede requerir integraciones especificas.
- Checkpoint experimental con 0 descargas y 0 likes en el Hub; no cuenta con validacion de la comunidad.
- El riesgo de alucinacion y los sesgos del modelo base no se documentan en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BashCache/dream-instruct-wikitext-calib-30-snr-weighted-attnchannel-mlpharmonic
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Instruct-7B
- Adaptador LoRA asociado: https://huggingface.co/BashCache/dream-instruct-wikitext-calib-30-snr-weighted-attnchannel-mlpharmonic-adapters
