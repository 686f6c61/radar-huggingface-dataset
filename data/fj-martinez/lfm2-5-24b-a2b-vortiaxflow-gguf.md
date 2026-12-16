# FJ-Martinez/LFM2.5-24B-A2B-VortiaxFlow-GGUF

## Resumen

LFM2.5-24B-A2B-VortiaxFlow-GGUF es un empaquetado especializado del modelo LiquidAI/LFM2.5-24B-A2B en cuantizacion UD-IQ2_XXS de Unsloth, redistribuido por FJ-Martinez para su uso con Vortiax Flow, un fork de llama.cpp que permite la ejecucion en dispositivos iOS mediante streaming de expertos desde el SSD. El modelo base es un transformer MoE de aproximadamente 24.000 millones de parametros totales con unos 2.000 millones activos por token, disenado por Liquid AI para despliegue en dispositivo.

Su relevancia radica en que demuestra inferencia completamente offline de un modelo de 24B en un iPhone, alcanzando unos 58 tokens por segundo en generacion, pese a que los pesos no caben en la memoria que iOS concede a una aplicacion. Para ello, el repositorio reordena los tensores residentes al principio y los expertos enrutados al final, y anade tres predictores de expertos entrenados que anticipan que expertos se necesitaran en las capas siguientes.

El repositorio ocupa 15,0 GB e incluye el archivo GGUF principal de 7,50 GB junto con los predictores en formatos VPR1 y safetensors, orientados a estudio, reutilizacion o reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 40 capas (30 de convolucion corta y 10 de atencion); capas 0-1 densas, resto MoE con 64 expertos y 4 activos (sin experto compartido) |
| Parametros totales | ~24B (23.999.899.792) |
| Parametros activos | ~2B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Unsloth Dynamic UD-IQ2_XXS (sin recuantizar); predictores en f16 convertidos a q8_0 al cargar |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (archivo principal de 7,50 GB); predictores en VPR1 f16 y safetensors F16 |

## Arquitectura y entrenamiento

El modelo base LFM2.5-24B-A2B es un transformer MoE de 40 capas que combina 30 capas de convolucion corta con 10 capas de atencion. Las dos primeras capas son densas y las restantes emplean MoE con 64 expertos por capa y 4 activos por token, sin experto compartido. Los pesos del router, que en el original estan en F32, se almacenan en bf16 con valores identicos porque son exactamente representables en ese formato.

La modificacion introducida por este repositorio no altera los valores de los pesos: reordena los tensores (residentes primero, expertos enrutados al final) y anade tres predictores aprendidos almacenados como tensores `I8` con bytes crudos (`vx.pred.n1`, `vx.pred.n2`, `vx.pred.n3`), de 9,3, 9,0 y 8,7 MiB respectivamente. Predicen los expertos de la capa siguiente, dos capas adelante y tres capas adelante, permitiendo leerlos del SSD por adelantado. Se entrenaron sobre 100 conversaciones trazadas con la plantilla de chat y el muestreo del modelo; el predictor de capa siguiente acierta el 86,7 % del top 4 de media, frente al 82,2 % de reutilizar el router. Los detalles de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (idiomas concretos no disponibles).
- Razonamiento y codigo como capacidades generales del modelo base (sin datos especificos en la informacion proporcionada).
- Soporte de ejecucion en dispositivo (on-device) en iOS mediante streaming de expertos desde SSD.
- Inferencia completamente offline en iPhone con Vortiax Flow.
- Predictores de expertos integrados para precarga desde SSD.
- Modo de prefill por lotes y prefill de capa completa para prompts de 1.024 tokens o mas (desde Vortiax Flow v0.2).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan tool calling, function calling, vision, audio ni modos de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente conversacional offline en iPhone: el modelo genera a unos 58 tok/s con decodificacion greedy y prefill de 135 a 1.120 tok/s segun longitud, permitiendo conversaciones multi-turno sin conexion ni servidores externos.
- Aplicaciones de privacidad en dispositivo: al ejecutarse completamente en el telefono con pesos en SSD y cache en memoria compartida con GPU, los datos del usuario no salen del dispositivo.
- Investigacion sobre streaming de expertos MoE: el repositorio y los predictores en `predictors/` permiten estudiar, reutilizar o reentrenar los predictores sin parsear el GGUF.
- Prototipado de modelos de 24B en hardware movil: util para evaluar el rendimiento real de un MoE de 24B bajo restricciones de memoria de iOS (unos 0,5 GB residentes en GPU y 5,1 GB de cache de expertos).
- Generacion de texto en entornos sin red: escenarios de campo, aviacion o zonas sin cobertura donde se requiere un modelo de gran tamano sin conectividad.
- Experimentacion con cuantizacion agresiva: permite medir el impacto de UD-IQ2_XXS en calidad frente al modelo de precision completa en tareas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se documentan mediciones de velocidad en iPhone 18 Pro Max (12 GB, A20 Pro), decodificacion greedy, medidas sobre los tokens 10-149 de la respuesta:

| Prompt | Prefill | Time to first token | Generacion |
|---|---|---|---|
| 46 tokens | 135 tok/s | 0,34 s | 58,1 tok/s |
| 658 tokens | 446 tok/s | 1,47 s | 58,4 tok/s |
| 2.462 tokens (v0.2) | 1.120 tok/s | ~2,2 s | 57,2 tok/s |

Con Vortiax Flow v0.1, el prompt largo de 2.058 tokens alcanzaba 623 tok/s. Las optimizaciones del motor estan verificadas para producir el mismo texto, token a token, que la ruta de streaming simple.

## Requisitos de hardware

- VRAM/almacenamiento: archivo GGUF de 7,50 GB; en iPhone 18 Pro Max se mantienen ~0,5 GB de pesos residentes en memoria GPU y una cache de ~5,1 GB de expertos (50 de 64 por capa), con el resto en SSD.
- GPU recomendadas: no disponibles para escritorio o servidor; el empaquetado esta orientado a iPhone 18 Pro Max (A20 Pro, 12 GB).
- Cabe en GPU de consumo: no se documenta; para escritorio o servidor se recomienda el GGUF original de Unsloth.
- Opciones de despliegue: Vortiax Flow (obligatorio, fork de llama.cpp con streaming de expertos desde SSD); llama.cpp estandar no es compatible porque los tensores extra no forman parte de la arquitectura `lfm2moe`.
- Latencia y throughput: 58,1-58,4 tok/s de generacion en iPhone 18 Pro Max; time to first token de 0,34 s (46 tokens) a ~2,2 s (2.462 tokens); prefill de 135 a 1.120 tok/s.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion UD-IQ2_XXS es agresiva y de bajo bit, por lo que cabe esperar perdida de calidad frente al modelo de precision completa.
- La velocidad varia segun longitud del prompt, ajustes de muestreo y temperatura del telefono; conversaciones largas consecutivas son mas lentas que un telefono frio.
- Requiere Vortiax Flow; no funciona en llama.cpp estandar.
- Licencia LFM Open License v1.0: deben revisarse las restricciones de uso comercial antes de produccion.
- Riesgo de alucinacion y sesgos del modelo base no documentados en la informacion proporcionada.
- Longitud de contexto e idiomas soportados no disponibles en la informacion proporcionada.
- Los predictores solo son leidos por Vortiax Flow; otros motores los ignoran.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FJ-Martinez/LFM2.5-24B-A2B-VortiaxFlow-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Cuantizacion original de Unsloth: https://huggingface.co/unsloth/LFM2.5-24B-A2B-GGUF
- Motor Vortiax Flow: https://github.com/FJ-Martinez/vortiax-flow
- Web del proyecto: https://vortiax.es
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/fj-martinez
- Perfil del autor en X: https://x.com/vortiax
