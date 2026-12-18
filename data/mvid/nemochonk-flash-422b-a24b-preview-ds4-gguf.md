# mvid/NemoChonk-Flash-422B-A24B-Preview-ds4-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview es un modelo multimodal (texto e imagen) de tipo Mixture-of-Experts desarrollado por Mistral AI. Esta ficha corresponde a la version cuantizada a GGUF publicada por el usuario mvid, pensada para ejecutarse con la implementacion de Mistral 5 de DwarfStar (ds4), con soporte para Metal en Apple silicon. El modelo base tiene 433.775.133.995 parametros totales y, segun el nombre del checkpoint, 24B parametros activos por token.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 422B parametros en hardware de consumo de gama alta (Mac Studio de 512 GiB) gracias a una cuantizacion hibrida que preserva los expertos enrutados en MXFP4 y cuantiza solo las proyecciones densas. El autor ofrece tres variantes de pesos densos (BF16, Q8_0 y Q4_K) mas un encoder de vision opcional, junto con un cabezal de borrador para decodificacion especulativa (MTP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mistral5 (transformer Mixture-of-Experts); encoder de vision mistral5-vision |
| Parametros totales | 433.775.133.995 (segun metadatos del Hub); ~422B segun el nombre del checkpoint |
| Parametros activos | 24B (segun el nombre del checkpoint A24B) |
| Longitud de contexto | 1.048.576 tokens (configuracion de ejemplo en ds4) |
| Tipos de cuantizacion | BF16-MXFP4, Q8_0-MXFP4, Q4_K-MXFP4; encoder de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `mistral5`, un transformer de tipo Mixture-of-Experts con expertos enrutados almacenados en MXFP4 y proyecciones densas en BF16 (segun las notas de servicio de Mistral para la variante Flash). Algunos tensores, como los sesgos del router, se mantienen en FP32. El encoder de vision usa la arquitectura `mistral5-vision` y se distribuye como archivo GGUF independiente de 3,16 GiB.

Las conversiones publicadas por mvid no recuantizan los codigos y escalas de los expertos: solo empaquetan de nuevo los bloques MXFP4 y cuantizan las proyecciones densas a Q8_0 o Q4_K. El autor verifico 1.110 bloques empaquetados por archivo frente a los codigos y escalas del checkpoint original, incluidos los expertos del cabezal de borrador. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo incluye un cabezal de borrador (draft head) para decodificacion especulativa multi-token (MTP).

## Capacidades

- Generacion de texto y razonamiento con niveles nativos de esfuerzo: `low`, `high` y `max`.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), mediante el encoder de vision opcional.
- Soporte de tool calling y function calling (verificado por el autor con llamadas a herramientas).
- Razonamiento multi-paso y uso en agentes.
- Decodificacion especulativa mediante MTP, con muestreo exacto (`--mtp-exact-sampling`).
- Ventana de contexto de hasta 1.048.576 tokens.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo en local: el modelo puede generar codigo (el autor lo probo con una tarea de fusion de intervalos en Python) y ejecutarse en un Mac Studio con Metal, sin depender de la nube, gracias a la variante Q8_0-MXFP4 de 223,16 GiB.
- Analisis de documentos largos: con 1.048.576 tokens de contexto, es adecuado para resumir o consultar repositorios completos, expedientes o libros tecnicos en una sola pasada.
- Agentes con tool calling: el soporte verificado de llamadas a herramientas permite integrarlo en flujos de automatizacion que consultan APIs o ejecutan acciones.
- Procesamiento de imagenes con preguntas: el encoder de vision de 3,16 GiB permite describir capturas, diagramas o documentos escaneados junto con instrucciones de texto.
- Razonamiento de alta dificultad: los niveles `high` y `max` de esfuerzo permiten ajustar el coste computacional segun la tarea (matematicas, analisis tecnico).
- Laboratorio de cuantizacion: la variante BF16-MXFP4 sirve como referencia para medir la deriva numerica de Q8_0 y Q4_K (KL media de 0,00117 y 0,01216 nats respectivamente).
- Inferencia privada en Apple silicon: despliegue con `ds4-server --metal` en un Mac Studio de 512 GiB, con pesos residentes y servidor compatible con la API `/v1/chat/completions`.

## Benchmarks y rendimiento

Mediciones del autor en un M5 Ultra con 512 GiB de RAM y Metal, con pesos residentes. Son sondas pequenas que comparan configuraciones, no miden calidad general del modelo.

| Pesos densos | Codigo greedy (tokens/s) | Con MTP (tokens/s) | Perplejidad | KL media frente a BF16 (nats) |
|---|---:|---:|---:|---:|
| BF16 | 12,27 | 13,10 | 10,495 | 0 |
| Q8_0 | 26,39 | 36,89 | 10,504 | 0,00117 |
| Q4_K | 32,13 | 40,68 | 10,623 | 0,01216 |

En el servidor fijado, Q8_0 transmitio una mediana de 32,79 tokens/s tras el primer token con MTP, frente a 25,82 sin MTP. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: unos 256 GiB para Q8_0 y 271 GiB para BF16 con pesos residentes, incluyendo 33,10 GiB para contexto de 1.048.576 tokens y buffers de scratch (prefill chunk de 256). Anadir 3,16 GiB si se usa el encoder de vision.
- Hardware recomendado: Mac Studio de 512 GiB (M5 Ultra) con Metal. No se indican GPU NVIDIA probadas.
- No cabe en GPU de consumo (RTX 4090, etc.) ni en configuraciones de 24-48 GiB.
- Despliegue: `ds4-server` (rama `m5-flash` del fork de mvid, commit fijado 448495ec), con flags `--metal`, `--ctx`, `--prefill-chunk`, `--mtp`, `--mtp-exact-sampling` y `--vision`. Otros runtimes GGUF pueden requerir otro layout de tensores o un modelo borrador separado.
- Latencia y throughput: 26,39-40,68 tokens/s en generacion greedy segun cuantizacion; 32,79 tokens/s medianos con MTP en Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview (ds4-GGUF) | ~422B totales, 24B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | GGUF |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | ~422B totales, 24B activos | no disponible | mistral-5-ecosystem-open-weight-license | safetensors (original) |
| Otras variantes Mistral 5 (Nano) | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | no disponible |

No se dispone de datos de modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia mistral-5-ecosystem-open-weight-license exige revisar la seccion 2 para requisitos de licencia comercial en negocios de modelo como servicio y umbrales de ingresos; la seccion 3 lista excepciones.
- La cuantizacion Q4_K introduce mayor deriva numerica (KL media 0,01216 nats frente a 0,00117 de Q8_0).
- Las estimaciones de memoria son calculos de asignacion; el autor no midio el uso pico con la ventana completa de 1.048.576 tokens.
- Los benchmarks publicados son sondas pequenas, no evaluaciones estandar de calidad.
- La arquitectura `mistral5` y el encoder `mistral5-vision` requieren una build concreta de ds4; otros runtimes GGUF pueden no ser compatibles.
- Riesgo de alucinacion y sesgos: no disponible.
- Idiomas soportados: no disponible.
- El repo ocupa 729,5 GB; hay que descargar un solo modelo de lenguaje mas el archivo de vision si se necesita.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mvid/NemoChonk-Flash-422B-A24B-Preview-ds4-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Checkpoint original verificado: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/tree/bc99044e7a0f40f04f349437a65aa4d4677124fc
- Implementacion ds4 (PR Mistral 5): https://github.com/antirez/ds4/pull/1421
- Fork de ds4 usado: https://github.com/mvid/ds4
- Notas de servicio de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview/blob/16916ca8d880553d3fa46e40715654c1b6d2f2c3/README.md#L212
- Commit de la sonda de cuantizacion: https://github.com/mvid/ds4/commit/2a9efd7fd876a9e548f7c57969178bb021cd44b7
