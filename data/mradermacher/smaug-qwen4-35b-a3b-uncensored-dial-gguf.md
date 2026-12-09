# mradermacher/Smaug-Qwen4-35B-A3B-Uncensored-Dial-GGUF

## Resumen

Smaug-Qwen4-35B-A3B-Uncensored-Dial es un modelo de lenguaje conversacional con capacidad multimodal, desarrollado originalmente por Abacus.AI y distribuido en formato GGUF por el cuantizador mradermacher. El nombre indica una arquitectura de mezcla de expertos (MoE) con 35 mil millones de parametros totales y aproximadamente 3 mil millones de parametros activos por token, construida sobre la base de Qwen4. La variante "Uncensored-Dial" sugiere un ajuste orientado a conversacion sin los filtros de rechazo habituales, y la presencia de ficheros mmproj confirma soporte de entrada visual.

El repositorio contiene unicamente cuantizaciones estaticas del modelo base `abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial`, no los pesos originales en safetensors. Los datos de safetensors del modelo base registran 56.376.690.560 parametros totales, lo que difiere de los 35B que sugiere el nombre comercial; esta discrepancia debe tenerse en cuenta al planificar el despliegue. El repo ocupa 413 GB en total, repartidos entre las distintas cuantizaciones y los suplementos multimodales.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar localmente un modelo MoE de gran tamano con cuantizaciones que van desde 25,7 GB (Q2_K) hasta 60,4 GB (Q8_0), ademas de ficheros mmproj para vision. Esta pensado para desarrolladores que necesitan un modelo conversacional sin restricciones de contenido y con soporte de agentes, aunque con licencia Apache 2.0 y limitado al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun nomenclatura A3B del nombre |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base) |
| Parametros activos | aproximadamente 3B (segun sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base presumiblemente safetensors |
| Tamano del repositorio | 413,0 GB |
| Descargas | 2.669 |
| Likes | 0 |
| Fecha de creacion | 2026-12-06 |
| Ultima actualizacion | 2026-12-06 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de lo que sugiere el nombre: un transformer con mezcla de expertos de aproximadamente 35B parametros totales y unos 3B activos por token. El modelo base es `abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial`, lo que indica una construccion sobre la familia Qwen4 con ajuste posterior por parte de Abacus.AI. El sufijo "Uncensored" apunta a un proceso de alineacion reducido o eliminado, y "Dial" a un entrenamiento orientado a dialogo. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica mas relevante de esta distribucion es la inclusion de ficheros mmproj (multi-modal projection), que anaden capacidad de procesamiento visual al modelo de lenguaje. Las cuantizaciones son estaticas, generadas con la herramienta de mradermacher, y el autor remite a una version con cuantizaciones ponderadas por imatrix en un repositorio separado para quienes busquen mayor calidad por bit. No se documentan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y respuesta a instrucciones en formato dialogico.
- Procesamiento de imagenes mediante los ficheros mmproj (vision multimodal).
- Soporte declarado para flujos agenticos (etiqueta "agentic" en el repositorio).
- Conversacion sin filtros de rechazo (variante "Uncensored"), orientada a contenido que otros modelos alineados rechazarian.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan explicitamente tool calling, function calling ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistente conversacional local sin censura: el modelo puede mantener dialogos multi-turno en ingles donde otros modelos alineados rechazan ciertos temas, util para investigacion sobre comportamiento de modelos y para entornos donde se requiere libertad de contenido controlada por el operador.
- Procesamiento de documentos con imagenes: gracias a los ficheros mmproj, puede recibir capturas, diagramas o fotografias junto a texto para tareas de descripcion, extraccion o respuesta a preguntas sobre el contenido visual.
- Generacion creativa de ficcion y guiones: la variante sin censura permite explorar narrativas y dialogos que modelos con filtros estrictos bloquearian, adecuado para escritores que trabajan con tematicas sensibles.
- Despliegue en estaciones de trabajo con GPU unica: las cuantizaciones Q4_K_S (35,3 GB) y Q4_K_M (36,7 GB) caben en GPUs de 48 GB o en configuraciones multi-GPU de consumo, permitiendo inferencia local sin dependencia de la nube.
- Prototipado de agentes conversacionales: la etiqueta agentic y la compatibilidad con endpoints facilitan integrar el modelo en pipelines de agentes que requieran un LLM local con contexto de dialogo.
- Investigacion sobre alineacion y seguridad: al ser una version "Uncensored", sirve como referencia para estudiar diferencias de comportamiento frente a modelos alineados y para evaluar mecanismos de filtrado en produccion.
- Experimentacion multimodal en local: los ficheros mmproj-Q8_0 (0,7 GB) y mmproj-f16 (1,0 GB) permiten anadir vision a un despliegue GGUF existente sin recompilar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K unos 26 GB, Q3_K_S unos 28 GB, IQ4_XS unos 32 GB, Q4_K_S unos 35 GB, Q4_K_M unos 37 GB, Q5_K_M unos 42 GB, Q6_K unos 52 GB, Q8_0 unos 60 GB. Hay que sumar entre 0,7 y 1,0 GB si se usa el modulo multimodal.
- GPU recomendadas: A100 80 GB o H100 para Q6_K y Q8_0; A100 40 GB, L40S o RTX 6000 Ada para Q4_K_M y Q5_K_M; dos RTX 4090 (24 GB cada una) para Q4_K_S o Q4_K_M en configuracion tensor-parallel.
- Cabe en GPU de consumo: Q2_K y Q3_K_S caben en una RTX 4090 (24 GB) solo si se acepta desbordamiento a RAM; en la practica, las cuantizaciones Q4 requieren 48 GB o varias GPU. Una RTX 3090 o 4090 individual no aloja el modelo completo en VRAM sin offloading.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para servidores, vLLM o TGI requeririan los pesos originales en safetensors, no las cuantizaciones GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un MoE con aproximadamente 3B parametros activos, el throughput por token deberia ser superior al de un modelo denso de 56B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Uncensored-Dial (este) | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Variante sin censura, multimodal via mmproj |
| Qwen4-35B-A3B (base de referencia) | ~35B totales / ~3B activos | no disponible | segun familia Qwen | safetensors/GGUF | Modelo base sobre el que se construye, alineado |
| Smaug-Qwen4-35B-A3B-Uncensored-Dial (original de Abacus.AI) | 56,4B totales | no disponible | Apache 2.0 | safetensors | Pesos originales, sin cuantizar |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano u otros idiomas no esta garantizado.
- La variante "Uncensored" elimina o reduce los filtros de rechazo, lo que implica riesgo de generar contenido ofensivo, ilegal o danino; requiere supervision humana y politicas de uso en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos especificos de evaluacion de factualidad.
- Discrepancia entre el nombre comercial (35B) y los parametros reales de safetensors (56,4B): verificar requisitos de VRAM antes de desplegar.
- No se documentan la longitud de contexto ni el proceso de entrenamiento, lo que dificulta evaluar su idoneidad para tareas de contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero el operador asume la responsabilidad legal sobre el contenido generado por una variante sin censura.
- El repositorio contiene solo cuantizaciones GGUF; para usar vLLM o TGI hay que recurrir al modelo base original.
- Sin likes ni documentacion de benchmarks, la calidad real del ajuste no esta validada por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Smaug-Qwen4-35B-A3B-Uncensored-Dial-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Smaug-Qwen4-35B-A3B-Uncensored-Dial-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Smaug-Qwen4-35B-A3B-Uncensored-Dial-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
