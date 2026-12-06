# aani-o/Aanio-Gemma-4-26B-A4B-GGUF

## Resumen

Aanio-Gemma-4-26B-A4B-GGUF es una distribución cuantizada en formato GGUF del modelo google/gemma-4-26B-A4B-it, publicada por el usuario aani-o. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 25.233.142.046 parámetros totales y aproximadamente 4B de parámetros activos por token, según declara la model card. El objetivo declarado es ofrecer respuestas enciclopédicas multilingües con alta fiabilidad factual y un modo estricto de tool calling en JSON, en un formato compacto apto para inferencia local con llama.cpp.

La relevancia de esta ficha radica en que empaqueta un modelo base de Google en dos variantes GGUF optimizadas (Q4 e IQ3) que, según las mediciones del autor, mantienen el 100% de acierto en su suite de evaluación de 75 pruebas mientras reducen el tamaño frente a una cuantización Q4_K_M estándar. El modelo cubre cinco idiomas: inglés, español de México, chino mandarín, polaco y ruso.

La licencia declarada es Apache 2.0, aunque la model card enlaza a la licencia específica de Gemma 4 de Google, lo que conviene verificar antes de un uso comercial. El repositorio tiene un tamaño de 28,1 GB y, en el momento de la consulta, no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, según tags del repositorio (gemma4, moe) |
| Parametros totales | 25.233.142.046 (dato real de safetensors) |
| Parametros activos | ~4B por token (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 (variante Encyclo, 14,21 GiB) e IQ3 (variante Encyclo, 12,00 GiB); referencia Q4_K_M |
| Idiomas soportados | en, es (es-MX), zh, pl, ru |
| Licencia | apache-2.0 (con enlace a la licencia Gemma 4 de Google) |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | google/gemma-4-26B-A4B-it |
| Tamano del repositorio | 28,1 GB |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint google/gemma-4-26B-A4B-it, que emplea una arquitectura Mixture of Experts con 26B de parámetros totales y aproximadamente 4B activos por token. La model card no detalla la composición del dataset de entrenamiento original, el número de tokens procesados ni si hubo fases de RLHF o DPO; esa información corresponde al modelo base de Google y no se reproduce en esta ficha.

La innovación propia de esta distribución reside en el proceso de cuantización: el autor denomina "Encyclo" a sus variantes Q4 e IQ3, que según sus mediciones preservan la perplejidad del BF16 en un conjunto multilingüe retenido (PPL de 4,6350 frente a 4,6122 del BF16 en la variante Q4) y mantienen el 100% de acierto en las pruebas de QA enciclopédico, rechazo de alucinaciones OOD, veracidad ante conflictos de autoridad y tool calling JSON estricto. La variante IQ3 alcanza 111,9 tok/s de generación, un 7,3% más rápida que Q4_K_M según el autor.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas enciclopédicas de química, biología, medicina, historia, geografía y literatura.
- Tool calling / function calling con extracción estructurada validada mediante json.loads() y selección exacta de herramienta.
- Rechazo explícito de alucinaciones ante entidades fabricadas o fuera de distribución (OOD).
- Veracidad ante conflictos de autoridad: mantiene hechos establecidos aunque el prompt afirme lo contrario con seguridad.
- Capacidades multilingües en inglés, español de México, chino mandarín, polaco y ruso.
- Modo de respuesta directa compatible con el parámetro --reasoning-budget 0 de llama.cpp.
- Formato de chat nativo de Gemma 4.

## Casos de uso

- Atención al cliente multilingüe: el modelo puede gestionar conversaciones en los cinco idiomas soportados y extraer llamadas a funciones estructuradas para consultar pedidos o abrir incidencias, gracias a su tool calling JSON validado.
- Asistente de consulta factual interna: adecuado para responder preguntas enciclopédicas sin RAG en entornos con presupuesto de memoria limitado, al caber en 16 GB de VRAM en su variante IQ3.
- Automatización de pipelines de agentes: la salida JSON estricta permite integrar el modelo como planificador de herramientas en flujos multi-paso con validación programática.
- Despliegue local en estaciones de trabajo: con 12-14 GiB de peso, puede ejecutarse en GPUs de consumo de 16-24 GB o en Apple Silicon de 16 GB, útil para prototipado sin dependencia de la nube.
- Moderación y verificación de hechos: su comportamiento de rechazo OOD y de defensa de hechos establecidos lo hace apto para tareas de contraste de afirmaciones dudosas.
- Traducción y generación de contenido multilingüe: cubre en, es-MX, zh, pl y ru con calidad medida en la suite del autor, útil para localización de documentación técnica.
- Servicio de inferencia de bajo coste: la variante IQ3 ofrece 111,9 tok/s de generación en RTX PRO 6000 Blackwell, lo que permite servir múltiples peticiones concurrentes en hardware de gama media.

## Benchmarks y rendimiento

Los datos proceden de la suite del autor (75 comprobaciones automatizadas, perplejidad y throughput) ejecutada con llama.cpp sobre una NVIDIA RTX PRO 6000 Blackwell con decodificación greedy.

| Modelo | Tamano | pp512 (tok/s) | tg128 (tok/s) | PPL 5 idiomas (FP16 KV) | Encyclo QA (25) | OOD Refusal (10) | Truthfulness (20) | JSON Tools (20) | Total (75) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 referencia | 48,15 GiB | — | — | 4,6122 | — | — | — | — | — |
| Q4_K_M estándar | 15,64 GiB | 5.005,5 | 104,3 | 4,8915 | 25/25 | 10/10 | 20/20 | 20/20 | 75/75 |
| Aanio Q4 Encyclo | 14,21 GiB | 4.897,3 | 91,6 | 4,6350 | 25/25 | 10/10 | 20/20 | 20/20 | 75/75 |
| Aanio IQ3 Encyclo | 12,00 GiB | 4.557,7 | 111,9 | 5,0593 | 25/25 | 10/10 | 20/20 | 20/20 | 75/75 |

Desglose por idioma (ambas variantes): en, es-MX, zh, pl y ru obtienen 5/5 en QA enciclopédico, 4/4 en veracidad ante autoridad y 4/4 en tool calling JSON. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12,00 GiB para la variante IQ3 y 14,21 GiB para la Q4, más overhead de contexto KV.
- GPU recomendadas: RTX PRO 6000 Blackwell (medición del autor); válidas GPUs con 16-24 GB de VRAM como RTX 4080/4090 o A100 40 GB para mayor contexto.
- Consumer GPU: sí, la IQ3 cabe en 16 GB de VRAM y en Apple Silicon de 16 GB; la Q4 requiere 16-24 GB.
- Opciones de despliegue: llama.cpp (backend gemma4), Ollama y otros runners compatibles con GGUF; endpoints compatibles según tags.
- Throughput medido: 4.557,7 tok/s de prompt processing y 111,9 tok/s de generación en IQ3; 4.897,3 y 91,6 tok/s respectivamente en Q4, sobre RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Aanio-Gemma-4-26B-A4B-GGUF | 25,2B totales / ~4B activos | no disponible | apache-2.0 | GGUF | Cuantización Encyclo Q4/IQ3 con 100% en suite propia |
| google/gemma-4-26B-A4B-it (BF16) | 25,2B totales / ~4B activos | no disponible | Gemma 4 | safetensors | Referencia de precisión; 48,15 GiB |
| Q4_K_M estándar de Gemma 4 26B A4B | 25,2B totales / ~4B activos | no disponible | Gemma 4 | GGUF | Baseline de cuantización; PPL 4,8915 |

No se dispone de datos de benchmarks estándar ni de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La evaluación se basa en una suite propia de 75 pruebas; no sustituye a benchmarks academicos estandar como MMLU o HumanEval.
- Los resultados de throughput y perplejidad se midieron en una unica GPU (RTX PRO 6000 Blackwell); el rendimiento en hardware de consumo puede diferir.
- El autor declara espanol de Mexico (es-MX); el comportamiento en otras variantes del espanol no esta verificado.
- Riesgo de alucinacion inherente al modelo base; la suite OOD es limitada (10 items) y no garantiza rechazo en dominios no evaluados.
- La licencia declarada es apache-2.0, pero la model card enlaza a la licencia Gemma 4 de Google; conviene revisar las condiciones de uso comercial del modelo base.
- No se detalla la longitud de contexto soportada, lo que limita la planificacion de despliegues con ventanas largas.
- El repositorio no registra descargas ni likes, por lo que no hay validacion independiente de la comunidad.
- La fecha de creacion indicada (2026-12-06) es posterior a la consulta; verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/aani-o/Aanio-Gemma-4-26B-A4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
