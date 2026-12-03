# mradermacher/Gemma-4-E4B-Arabic-It-i1-GGUF

## Resumen

Gemma-4-E4B-Arabic-It-i1-GGUF es una familia de cuantizaciones GGUF, generadas con imatrix, del modelo noman-asif/Gemma-4-E4B-Arabic-It, un ajuste fino en arabe (incluyendo dialecto saudí) sobre la base Gemma 4 E4B. El trabajo de cuantización lo firma mradermacher, un conocido publicador de cuantizaciones GGUF en Hugging Face, mientras que el modelo original lo desarrolla noman-asif. El objetivo del modelo es dotar a una base Gemma 4 de capacidades de razonamiento en arabe, con datos de instrucción de razonamiento y preferencias DPO, manteniendo el bilingüismo arabe-inglés.

El modelo resuelve el problema de disponibilidad de modelos de razonamiento de calidad en arabe, un idioma con menor cobertura en el ecosistema open source que el inglés o el castellano. Al estar cuantizado en GGUF con distintas variantes (desde Q2_K hasta Q6_K, incluyendo IQ-quants), resulta desplegable en hardware de consumo mediante llama.cpp u Ollama, lo que amplía su accesibilidad frente al modelo original en safetensors.

La relevancia actual radica en tres factores: la base Gemma 4, el ajuste específico para razonamiento con chain-of-thought en arabe, y la disponibilidad de cuantizaciones optimizadas con imatrix que preservan mejor la calidad en tamaños reducidos. El repo acumula 7.739 descargas y 10 likes, con un tamaño total de 77,4 GB, lo que refleja el interés de la comunidad por modelos de razonamiento en idiomas distintos del inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4 E4B) |
| Parametros totales | 7.518.069.290 (7,52 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, más fichero imatrix |
| Idiomas soportados | arabe (ar), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Gemma 4, con 7,52 mil millones de parámetros. El ajuste fino se realizó mediante LoRA sobre la base Gemma 4 E4B, seguido de una fase de preferencias con DPO, según indican las etiquetas del repo (lora, dpo, dense). Los datasets empleados son noman-asif/Arabic-Reasoning-Instruct-30k, orientado a instrucciones de razonamiento, y noman-asif/Arabic-Preference-DPO-6k, orientado a alineación por preferencias. No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición detallada de los datasets.

La innovación principal de esta publicación no está en el entrenamiento sino en la cuantización: mradermacher genera cuantizaciones i1 (con fichero imatrix) que, según el autor, suelen superar en calidad a cuantizaciones estáticas de tamaño similar. El repo incluye además el fichero imatrix para que otros usuarios puedan crear sus propias cuantizaciones. La model card menciona que se trata de un modelo de visión y que los ficheros mmproj, si existen, están en el repositorio estático asociado (Gemma-4-E4B-Arabic-It-GGUF).

## Capacidades

- Generación de texto conversacional en arabe e inglés, con soporte de diálogo multi-turno.
- Razonamiento con chain-of-thought explícito, fruto del ajuste sobre datos de razonamiento en arabe.
- Comprensión del dialecto saudí, según la etiqueta saudi-dialect del repo.
- Capacidades de visión, ya que la model card declara explícitamente "This is a vision model"; los ficheros mmproj se distribuyen en el repositorio estático.
- Alineación por preferencias mediante DPO, orientada a respuestas más útiles y seguras.
- Compatibilidad con vLLM y con el ecosistema llama.cpp/Ollama a través de los ficheros GGUF.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el ajuste en razonamiento sugiere cierta capacidad.
- Capacidades multilingües limitadas a arabe e inglés; no se declara soporte de castellano.

## Casos de uso

- Atención al cliente en arabe: el modelo puede gestionar conversaciones multi-turno con usuarios arabohablantes, incluyendo variantes dialectales saudíes, gracias al ajuste específico sobre dialecto y a su naturaleza conversacional. Adecuado para mercados del Golfo Pérsico.
- Asistentes de razonamiento en arabe: para tareas que requieren explicar el razonamiento paso a paso (matemáticas, lógica, análisis), el ajuste sobre Arabic-Reasoning-Instruct-30k permite generar cadenas de pensamiento en arabe en lugar de traducir desde el inglés.
- Procesamiento de documentos con OCR y comprensión visual: al ser un modelo de visión, puede emplearse para extraer y razonar sobre texto en imágenes o PDFs escaneados en arabe, siempre que se despliegue con los ficheros mmproj del repo estático.
- Despliegue en hardware de consumo: las cuantizaciones i1-Q4_K_M (5,4 GB) e i1-Q5_K_M (5,9 GB) permiten ejecutar el modelo en GPUs consumer de 8-12 GB mediante llama.cpp u Ollama, lo que facilita prototipado local sin infraestructura cloud.
- Generación de contenido en dialecto saudí: para marketing, subtitulado o adaptación cultural de contenidos dirigidos a Arabia Saudí, el ajuste dialectal reduce la brecha frente a modelos entrenados solo en arabe estándar moderno.
- Investigación en alineación multilingüe: el par de datasets (razonamiento + DPO) y la disponibilidad de cuantizaciones facilitan experimentos reproducibles sobre cómo el DPO afecta al razonamiento en idiomas de bajos recursos.
- Evaluación comparativa de cuantizaciones: el fichero imatrix y el amplio abanico de cuantizaciones (de Q2_K a Q6_K) permiten estudiar la degradación de calidad por tamaño en un modelo de razonamiento en arabe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): i1-Q2_K ~4,5 GB; i1-IQ3_S ~4,8 GB; i1-Q4_K_M ~5,4 GB; i1-Q5_K_M ~5,9 GB; i1-Q6_K ~6,3 GB. Añadir margen para contexto y caché KV.
- GPU recomendadas: para cuantizaciones Q4-Q5, GPUs consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 24 GB; para Q6_K o despliegue con contexto largo, A100 40 GB o H100 80 GB.
- Cabe en GPU consumer: sí, en cualquier GPU con 8 GB o más para cuantizaciones Q4; con 6-8 GB para Q3; con 12 GB o más para Q5-Q6 con contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y vLLM (etiqueta endpoints_compatible en el repo; para vLLM se recomienda el modelo original en safetensors o convertir el GGUF).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-E4B-Arabic-It-i1-GGUF (este) | 7,52 B | no disponible | ar, en | Apache 2.0 | GGUF |
| noman-asif/Gemma-4-E4B-Arabic-It (base) | 7,52 B | no disponible | ar, en | Apache 2.0 | safetensors |
| Gemma-4-E4B (base original) | no disponible | no disponible | multilingüe | no disponible | safetensors |
| Otros ajustes en arabe de tamaño similar | no disponible | no disponible | ar | no disponible | no disponible |

No se dispone de datos de benchmarks ni de comparativas de rendimiento con modelos alternativos en la información proporcionada. La comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Gemma 4 y entrenarse con datos en arabe, puede heredar sesgos de la base y del dataset de instrucción.
- Riesgo de alucinación: presente como en cualquier LLM de 7,5 B; el ajuste en razonamiento no elimina este riesgo, especialmente en tareas factuales.
- Limitaciones de contexto o idioma: solo se declaran arabe e inglés; no hay soporte de castellano. La longitud de contexto no está especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de la base Gemma 4 y de los datasets de ajuste, que pueden imponer términos adicionales.
- Caveat de producción: las cuantizaciones Q2-Q3 pueden degradar notablemente el razonamiento; para uso en producción se recomienda Q4_K_M o superior. El modelo de visión requiere los ficheros mmproj del repo estático, no incluidos en este repo i1.
- El repo tiene 77,4 GB por acumulación de cuantizaciones; descargar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Gemma-4-E4B-Arabic-It-i1-GGUF
- Modelo base: https://huggingface.co/noman-asif/Gemma-4-E4B-Arabic-It
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Gemma-4-E4B-Arabic-It-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Gemma-4-E4B-Arabic-It-i1-GGUF
- Dataset de razonamiento: https://huggingface.co/datasets/noman-asif/Arabic-Reasoning-Instruct-30k
- Dataset de preferencias DPO: https://huggingface.co/datasets/noman-asif/Arabic-Preference-DPO-6k
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
