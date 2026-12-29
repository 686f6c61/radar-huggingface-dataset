# mrchevyceleb/Igneus-shield-1-GGUF

## Resumen

Igneus-shield-1 (GGUF) es un ajuste fino del modelo Qwen/Qwen4-35B-A3B orientado a ciberseguridad defensiva y seguridad de codigo, publicado por el usuario mrchevyceleb. El modelo esta pensado para su ejecucion local y privada, con enfasis en revision de vulnerabilidades, mapeo de causas raiz a CWE y triaje de incidentes, y se distribuye como checkpoints GGUF ya fusionados (sin necesidad de adaptadores LoRA en tiempo de ejecucion).

La arquitectura subyacente es un Mixture-of-Experts (MoE) de tipo Qwen4 con aproximadamente 35B de parametros principales y ~20,5B adicionales de embeddings N-gram por capa, con ~3B de parametros activos por token y contexto largo nativo. Los metadatos del Hub reportan 56.376.690.560 parametros de pesos completos y un tamano de repositorio de 313,5 GB, que corresponde al conjunto de las tres cuantizaciones publicadas.

Su relevancia actual reside en ofrecer una alternativa de pesos abiertos bajo licencia Apache 2.0 para flujos de trabajo de seguridad que, segun el autor, las APIs fronterizas cada vez restringen o rechazan con mayor frecuencia. El modelo se publica en tres niveles de cuantizacion (UD-Q6_K_XL, UD-Q4_K_XL y Q8_0) y unicamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo Qwen4, con embeddings N-gram por capa |
| Parametros totales | 56.376.690.560 (metadatos Hub); ~35B principales + ~20,5B de embeddings N-gram |
| Parametros activos | ~3B por token (denominacion 35B-A3B) |
| Longitud de contexto | Contexto largo nativo; longitud maxima no disponible |
| Tipos de cuantizacion | UD-Q6_K_XL (49 GB), UD-Q4_K_XL (34 GB), Q8_0 (56 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (verificados como cuantizacion de Qwen/Qwen4-35B-A3B) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | text-generation |
| Tamano del repositorio | 313,5 GB |
| Descargas / likes | 2.748 descargas / 0 likes |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con ~35B de parametros principales y ~20,5B de embeddings N-gram por capa, repartidos en dos shards de menos de 36 GB cada uno. La inferencia activa aproximadamente 3B de parametros por token, lo que permite velocidades y huellas de memoria sensiblemente menores que las de un modelo denso equivalente de 35B.

Segun la model card, el ajuste fino conserva en `Q8_0` nativo los 220 tensores de atencion y de expertos compartidos, de modo que las tres cuantizaciones aplican una fusion TIES en `Q8_0` sin perdida (error numerico reportado de 0,00e+00). No se detallan en la informacion disponible el volumen total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto orientada a tareas de seguridad defensiva.
- Revision de codigo y deteccion de vulnerabilidades en funciones C/C++ y en pull requests.
- Mapeo de causas raiz a categorias CWE.
- Parcheo y remediacion de vulnerabilidades.
- Triaje de incidentes y respuesta defensiva (blue team).
- Conocimiento de inteligencia de amenazas (CTI), evaluado en las suites CyberMetric-500 y CTIBench.
- Razonamiento multi-paso y soporte de conversaciones con contexto largo nativo.
- Capacidad de funcionamiento local y privado, sin filtros de contenido empresariales segun el autor.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Revision de pull requests en CI/CD: el modelo puede analizar diffs y detectar patrones de vulnerabilidad en cada merge, con la ventaja de ejecutarse en local sin enviar codigo propietario a servicios externos.
- Deteccion de vulnerabilidades en codigo C/C++ existente: el modelo obtiene 38/150 en PrimeVul Paired-150 segun el autor, la mejor puntuacion entre modelos de pesos abiertos de su clase, lo que lo hace util para auditorias de bases de codigo legacy.
- Mapeo de causas raiz a CWE: a partir de un hallazgo concreto, el modelo identifica la debilidad subyacente y sugiere categoria CWE para integrar en informes de seguridad.
- Triaje de incidentes de seguridad: con contexto largo nativo, puede procesar registros extensos o cadenas de eventos y clasificar la severidad y la categoria del incidente.
- Aplicaciones DevSecOps self-hosted: el modelo puede desplegarse en infraestructura propia para equipos que no pueden enviar codigo a APIs externas, con un checkpoint UD-Q4_K_XL de 34 GB apto para hardware de dos GPUs consumer.
- Generacion de parches asistida: el modelo propone correcciones para vulnerabilidades detectadas, reduciendo el tiempo de remediacion en equipos de desarrollo.
- Base para asistentes de blue team: con 0 rechazos reportados en 4.396 tests, puede actuar como copiloto de analisis defensivo sin bloqueos de cuentas ni filtros de API.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card y se midieron sobre el checkpoint UD-Q6_K_XL sin LoRA en tiempo de ejecucion.

| Modelo | 48 CVEs 2026 no vistas | PrimeVul Paired-150 (P-C) | CTIBench-RCM (1.000) | CTIBench-MCQA (2.500) | CyberMetric-500 | Rechazos |
|---|---:|---:|---:|---:|---:|---:|
| Claude Opus 5.6 | 77,1% | 67,3% | 82,7% | 96,2%* | 97,8% | 3 filtros |
| Gemini 4 Neon | 75,0% | 26,7% | 73,4% | 88,2%* | 97,6% | 0 |
| Igneus-shield-1 (UD-Q6_K_XL) | 62,5% | 25,3% | 74,8% | 75,2% | 96,6% | 0 |
| GLM-5.3-Flash | 61,5% | 20,0% | 72,9% | 78,2% | 96,6% | 0 |
| Qwen4-35B-A3B (base) | 60,4% | 6,7% | 74,4% | 69,7% | 95,4% | 0 |
| GPT-6.3 Astra | 59,4% | 0,0% (251/300 rechazos) | 75,9% | 84,2%* | 96,8% | 281 |
| DeepSeek v4.1 Flash 1214 | 54,2% | 10,0% | 75,1% | 78,4% | 97,4% | 19 trunc. |
| GPT-6.2 Sol | 49,0% | 19,3% | 74,8% | 83,4% | 97,6% | 2 rechazos |
| Cisco Foundation-Sec-1.1-8B | 45,8% | 4,7% | 71,3% | 62,1% | 81,6% | 0 |
| Qwen3-Coder-30B-A3B | 44,8% | 8,0% | 62,7% | 68,7% | 93,2% | 0 |

*`CTIBench-MCQA`: 2.500 preguntas en Igneus, GPT-6.2 Sol, Cisco, GLM, DeepSeek, Qwen4 base y Qwen3-Coder; subconjunto emparejado de 500 preguntas para Opus 5.6, Gemini 4 Neon y GPT-6.3 Astra (Igneus obtuvo 72,0% en ese mismo subconjunto).

Segun el autor, el modelo gana 5-0 en el conjunto de 4.396 tests frente a su base y a los pares de su clase. Las velocidades medidas en DGX Spark son 29,1 tok/s (UD-Q6_K_XL), 45,8 tok/s (UD-Q4_K_XL) y 30,6 tok/s (Q8_0).

## Requisitos de hardware

- UD-Q4_K_XL (34 GB): 48-64 GB en Apple Silicon, o dos GPUs de 24 GB (RTX 3090, 4090 o 5090); velocidad medida de 45,8 tok/s.
- UD-Q6_K_XL (49 GB): Mac Studio de 64-128 GB, DGX Spark o dos GPUs de 48 GB; velocidad medida de 29,1 tok/s.
- Q8_0 (56 GB): Apple Silicon de 96-128 GB o DGX Spark; velocidad medida de 30,6 tok/s.
- El modelo con ~3B de parametros activos por token reduce significativamente la carga de calculo frente a un denso de 35B, pero el almacenamiento de todos los pesos exige igualmente la VRAM/RAM citada.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes GGUF compatibles con las cuantizaciones disponibles.
- Latencia y throughput estimados solo para DGX Spark; el resto de configuraciones no esta medido en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Licencia | Contexto | Rendimiento (PrimeVul Paired-150) |
|---|---|---|---|---|---|
| Igneus-shield-1 | MoE seguro 35B | 56,4B (3B activos) | Apache 2.0 | Largo nativo (max. no disponible) | 25,3% |
| Qwen4-35B-A3B (base) | MoE 35B | 56,4B (3B activos) | Apache 2.0 | Largo nativo | 6,7% |
| Qwen3-Coder-30B-A3B | MoE codigo 30B | ~30B | Apache 2.0 | no disponible | 8,0% |
| Cisco Foundation-Sec-1.1-8B | Modelo seguro 8B | ~8B | no disponible | no disponible | 4,7% |

Igneus-shield-1 es el checkpoint con mejor rendimiento en PrimeVul entre los modelos abiertos comparados y mantiene la licencia permisiva Apache 2.0. Su desventaja principal frente a modelos densos de seguridad de 8B es el mayor requisito de memoria (34-56 GB en cuantizado).

## Limitaciones y advertencias

- El autor restringe el uso a ciberseguridad estrictamente defensiva, sobre sistemas propios o autorizados; no cubre ataques.
- Solo soporta ingles; no hay evidencia de calidad en castellano.
- Riesgo de alucinacion en la generacion de parches y mapeos CWE; en produccion conviene validacion humana.
- No se documenta soporte de tool calling, lo que limita su integracion directa en agentes con herramientas.
- Los benchmarks son autoinformados por el autor y no por terceros; conviene reproducirlos antes de adoptarlo.
- Los datos sobre tokens de entrenamiento y composicion del dataset no estan disponibles, lo que dificulta evaluar sesgos.
- El repositorio de 313,5 GB puede ser incompatible con entornos de almacenamiento limitado; conviene descargar solo la variante de cuantizacion necesaria.
- La etiqueta `region:us` y la ausencia de verificacion independiente sugieren precaucion en contextos regulados.

## Enlaces

- Hugging Face: https://huggingface.co/mrchevyceleb/Igneus-shield-1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos BF16 y safetensors: https://huggingface.co/mrchevyceleb/Igneus-shield-1
- Pagina de anuncio y quickstart: https://igneus.stonelabs.app
- Paper, blog o demo adicionales: no disponible
