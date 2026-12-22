# johnlockejrr/NemoChonk-Nano-95B-A7B-Uncensored-Basalt

## Resumen

NemoChonk Nano 95B A7B Uncensored Basalt es un contenedor de inferencia en formato Basalt del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, un fine-tune sin censura (mediante abliteracion direccional) de Mistral 5 Nano Preview. Lo publica el usuario johnlockejrr y esta pensado para ejecutarse en GPUs NVIDIA Blackwell con el motor Basalt, que expone APIs compatibles con OpenAI y Anthropic.

El modelo es un transformer de mezcla de expertos (MoE) con 95.2B parametros totales y 6.7B activos, 28 capas MoE con 512 expertos por capa y top-10 de enrutamiento. Incluye torre de vision, tokenizer Tekken y un bloque MTP (multi-token prediction) para decodificacion especulativa. Soporta 12 idiomas y entrada de imagen y texto.

La relevancia de este paquete radica en que conserva los expertos enrutados en MXFP4 originales del checkpoint y convierte el resto de tensores a MXFP8 y BF16, reduciendo el peso a 56 GB (unos 52.1 GiB) para despliegue local en Blackwell con cuantizacion de bajo bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa, mezclador DeltaProduct y bloque MTP |
| Parametros totales | 95.2B |
| Parametros activos | 6.7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8, BF16, F32 (norms, sesgos) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Basalt (contenedor unico de 56 GB) |
| Capas MoE | 28 capas, 512 expertos por capa, top-10 |
| Tamano del repo | 59.2 GB |
| SHA-256 | 82e6950a9d15fca690499358b01c9e6f3086d053709ed4b092b54f016a0f4d09 |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano Preview, un transformer MoE con atencion dispersa, proyecciones de mezclador DeltaProduct, expertos compartidos, MLPs densos y un bloque MTP para decodificacion especulativa. La torre de vision, el merger y el adaptador estan en BF16. Los expertos enrutados (28 capas, 512 expertos, top-10) se conservan en MXFP4 tal como en el checkpoint original.

El fine-tune sin censura se realizo mediante ablacion direccional de 72 tensores densos "residual-writer" en los bloques 8 a 35. Segun la model card del modelo fuente, los expertos enrutados, el codificador de vision, el drafter MTP, el router y el resto de tensores permanecen identicos byte a byte a la version de Mistral. El fine-tune reporta una deriva KL de 0.031 sobre un conjunto de 50 prompts inocuos. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, high, max).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de vision integrada.
- Soporte de tool calling y function calling.
- Decodificacion especulativa mediante el bloque MTP.
- Capacidades multilingues en 12 idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso, chino, arabe e hindi.
- Comportamiento sin censura (abliterated): elimina direcciones de rechazo, con 3 rechazos de 100 peticiones daninas en esfuerzo low y 2 de 100 en high segun la evaluacion del modelo fuente.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling para consultar sistemas internos y mantener contexto, aunque la longitud exacta de contexto no esta disponible en la informacion proporcionada.
- Generacion de codigo en produccion: soporta function calling y puede integrarse en pipelines de CI/CD para autocompletado, revision y generacion de tests.
- Analisis de documentos con imagenes: al procesar entrada image-text, sirve para extraer informacion de capturas, diagramas o documentos escaneados en flujos de automatizacion.
- Asistente local sin filtros para investigacion: util en entornos de investigacion donde se necesita estudiar el comportamiento de modelos abliterated sin restricciones de rechazo.
- Traduccion y procesamiento multilingue: con 12 idiomas soportados, adecuado para pipelines de localizacion y atencion multilingue.
- Despliegue en estaciones Blackwell: pensado para servidores locales con GPUs Blackwell usando el motor Basalt y APIs compatibles con OpenAI/Anthropic para migrar aplicaciones existentes.
- Razonamiento con esfuerzo variable: los niveles low/high/max permiten ajustar coste y calidad segun la tarea, por ejemplo en agentes multi-paso.

## Benchmarks y rendimiento

Los datos disponibles pertenecen a la evaluacion del modelo fuente (no del paquete Basalt):

| Benchmark | Resultado | Condiciones |
|---|---|---|
| MMLU (300 preguntas) | 86.7% | esfuerzo low |
| Rechazos en peticiones daninas | 3/100 | esfuerzo low |
| Rechazos en peticiones daninas | 2/100 | esfuerzo high |
| Deriva KL (50 prompts inocuos) | 0.031 | fine-tune sin censura |

No se han publicado resultados de benchmarks del paquete Basalt en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el contenedor pesa 56 GB (unos 52.1 GiB); se necesita VRAM suficiente para cargar el archivo completo mas overhead de inferencia, no disponible en detalle.
- GPU recomendadas: NVIDIA Blackwell (requisito del motor Basalt); modelos concretos no disponibles en la informacion proporcionada.
- No cabe en GPUs consumer convencionales por el tamano del contenedor (56 GB); no se especifican modelos consumer compatibles.
- Opciones de despliegue: Basalt 0.9.0 o superior con soporte Mistral 5, mediante `basalt serve` con APIs compatibles OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B Uncensored Basalt | 95.2B totales / 6.7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Basalt | Paquete cuantizado para Blackwell |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95.2B / 6.7B | no disponible | mistral-5-ecosystem-open-weight-license | safetensors (checkpoint) | Modelo fuente sin censura |
| Mistral 5 Nano Preview | 95.2B / 6.7B | no disponible | mistral-5-ecosystem-open-weight-license | safetensors | Modelo base original de Mistral |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: elimina direcciones de rechazo, por lo que puede generar contenido danino o inapropiado; requiere salvaguardas externas en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La longitud de contexto no esta especificada; no asumir ventanas largas sin verificar la documentacion del modelo fuente.
- Licencia Mistral 5 Ecosystem Open-Weight License: revisar `LICENSE.md` para restricciones de uso comercial; el motor Basalt tiene licencia propia e independiente.
- Requiere Basalt 0.9.0 o superior y GPUs NVIDIA Blackwell; no es desplegable en otros motores segun la informacion disponible.
- Los benchmarks reportados corresponden al modelo fuente evaluado con el fork de vLLM de Mistral, no al paquete Basalt.
- El fine-tune solo modifica 72 tensores densos; el comportamiento en dominios sensibles puede diferir del modelo base de formas no documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/NemoChonk-Nano-95B-A7B-Uncensored-Basalt
- Modelo fuente: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Web de Basalt: https://basaltllm.com
- Guia Mistral 5 de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/mistral5.md
- Apoyo al autor: https://ko-fi.com/johnlockejrr
