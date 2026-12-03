# AtomicChat/medgemma-2-26B-A4B-it-AD-Q4_K_M-GGUF

## Resumen

MedGemma 2 26B-A4B-it es la segunda generacion de la familia MedGemma de Google, un modelo multimodal (texto e imagen) especializado en tareas clinicas y biomedicas. Esta ficha concreta corresponde a la cuantizacion GGUF AD-Q4_K_M publicada por AtomicChat sobre los pesos oficiales de Google, pensada para inferencia local en una sola GPU. El modelo base combina una arquitectura de mezcla de expertos (MoE) con 25.233.142.046 parametros totales y un proyector de vision que se mantiene en BF16 sin modificar.

El interes de esta publicacion es practico: reduce el modelo a 14,21 GiB en disco y unos 16,33 GiB de VRAM en pico (incluyendo el proyector de vision), lo que permite ejecutar un modelo medico multimodal de gran tamano en GPUs de 24 GiB o superiores mediante llama.cpp. AtomicChat documenta mediciones de rendimiento y fidelidad frente a BF16, algo poco habitual en cuantizaciones de modelos medicos.

La relevancia actual radica en que el ecosistema HAI-DEF (Health AI Developer Foundations) de Google abre la puerta a modelos medicos abiertos con licencia especifica, y las cuantizaciones GGUF son la via mas accesible para investigadores y desarrolladores que no disponen de clusters con A100/H100. No obstante, la licencia impone restricciones de uso que deben revisarse antes de cualquier despliegue en produccion sanitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y proyector de vision multimodal |
| Parametros totales | 25.233.142.046 |
| Parametros activos | no disponible (la nomenclatura A4B sugiere ~4B activos, sin confirmar en la informacion) |
| Longitud de contexto | 4.096 tokens en las pruebas documentadas; maximo oficial no disponible |
| Tipos de cuantizacion | AD-Q4_K_M (mixta: atencion y proyecciones compartidas en Q8, embedding en Q6_K, gate/up de expertos en Q4_K, down de expertos en Q4_0) |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations (health-ai-developer-foundations, "other") |
| Formato de pesos | GGUF (modelo principal y proyector de vision BF16 separado) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con proyector de vision, disenado para entrada imagen-texto y salida de texto. La cuantizacion AD-Q4_K_M de AtomicChat emplea precision mixta: mantiene atencion y proyecciones feed-forward compartidas en Q8 y el embedding atado en Q6_K, mientras que en los expertos usa Q4_K para la proyeccion fusionada gate/up y Q4_0 para la proyeccion down. El proyector de vision es el archivo BF16 original sin modificar de la revision de ggml-org.

El proceso de calibracion uso 592 ventanas de 512 tokens procedentes de PubMedQA, un corpus de dominio mixto y prompts de vocabulario especifico. El material etiquetado de PubMedQA se excluyo del split de calibracion medica. La calibracion cubrio 3.836 de las 3.840 combinaciones capa/experto; las cuatro restantes usaron pesos de importancia uniformes. Los pesos se cuantizaron a partir del GGUF BF16 de ggml-org, derivado del modelo instruction-tuned oficial de Google. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en dominio medico y biomedico.
- Comprension de imagenes medicas y transcripcion de contenido visual (por ejemplo, informes de laboratorio) mediante el proyector de vision.
- Razonamiento clinico y respuesta a preguntas sobre literatura biomedica (evaluado en PubMedQA).
- Extraccion estructurada de informacion a partir de texto e imagenes, aunque el README advierte que las respuestas pueden envolver el objeto en un bloque de codigo Markdown, lo que rompe el parseo JSON directo.
- Soporte multimodal imagen-texto a texto (pipeline image-text-to-text).
- Compatibilidad con endpoints (tag endpoints_compatible) y uso conversacional.
- Soporte de tool calling y agentes: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.

## Casos de uso

- Asistencia a la transcripcion de informes de laboratorio: el modelo puede leer una imagen de un informe y extraer nombres de campo y valores, como demuestra la prueba sintetica de ocho campos del README. Adecuado para prototipos de digitalizacion, con validacion humana obligatoria.
- Preguntas y respuestas sobre literatura biomedica: con 4.096 tokens de contexto puede procesar resumenes y fragmentos de articulos para responder consultas, apoyandose en su entrenamiento orientado a PubMedQA.
- Formacion y simulacion clinica: generacion de casos, explicaciones y dialogos de practica para estudiantes de medicina en entornos controlados.
- Investigacion en NLP medico: banco de pruebas local para estudiar el comportamiento de modelos medicos multimodales sin depender de APIs externas.
- Preprocesado de historiales y notas clinicas: extraccion de entidades y estructura a partir de texto, integrable en pipelines de investigacion con datos anonimizados.
- Despliegue en estaciones de trabajo con una sola GPU: gracias a los 16,33 GiB de VRAM en pico, cabe en GPUs de 24 GiB (RTX 3090/4090, A5000) y permite iteracion rapida en local.
- Comparacion de tecnicas de cuantizacion: util como referencia para evaluar perdida de fidelidad frente a BF16 en tareas medicas, con metricas KL y de acuerdo documentadas.

## Benchmarks y rendimiento

Datos de rendimiento y fidelidad publicados por AtomicChat (una RTX A6000 de 48 GiB, todas las capas en GPU, flash attention, contexto de 4.096 tokens, prompt de 512 tokens y generacion de 128):

| Metrica | AtomicChat AD-Q4_K_M | Unsloth UD-Q4_K_XL |
|---|---:|---:|
| Modelo en disco (GiB) | 14,21 | 15,84 |
| VRAM pico con vision (GiB) | 16,33 | 17,96 |
| Prompt (tokens/s) | 4.561 | 4.310 |
| Generacion (tokens/s) | 117,9 | 111,6 |
| PubMedQA KL (menor mejor) | 0,465 | 0,381 |
| PubMedQA acuerdo con BF16 (mayor mejor) | 80,1% | 82,8% |

Con 27 capas en GPU y el proyector BF16 cargado, el consumo fue de 14,66 GiB a contexto de 4.096 tokens. El proyector ocupa 1,11 GiB en disco y es obligatorio para imagenes. No se han publicado resultados de benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16,33 GiB en pico con todas las capas en GPU y vision cargada; 14,66 GiB con 27 capas en GPU.
- GPU recomendadas: RTX A6000 (medida de referencia), A100, H100 para mayor throughput; RTX 3090/4090 y A5000 de 24 GiB como minimo practico dejando margen para el sistema.
- Cabe en GPU consumer de 24 GiB; en GPUs de 16 GiB no cabe con vision a contexto completo.
- Despliegue: llama.cpp (llama-server con `--jinja` y `-ngl`), con build probado en el commit 2d4f84836c8c1d1722496b9eb3d5d99dd1ed1ba5. Compatible con endpoints.
- Throughput medido: 4.561 tokens/s de prompt y 117,9 tokens/s de generacion en RTX A6000.
- El proyector de vision debe colocarse en el mismo directorio que el modelo para el servidor multimodal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AtomicChat AD-Q4_K_M (esta ficha) | 25,2B totales | 4.096 en pruebas | GGUF Q4_K_M | HAI-DEF | 16,33 GiB VRAM, 117,9 tok/s |
| Unsloth UD-Q4_K_XL | 25,2B totales | 4.096 en pruebas | GGUF Q4_K_XL | HAI-DEF | 17,96 GiB VRAM, 111,6 tok/s, mayor fidelidad a BF16 |
| GGUF BF16 de ggml-org | 25,2B totales | no disponible | GGUF BF16 | HAI-DEF | Referencia de fidelidad, requiere mucha mas VRAM |
| Modelo base google/medgemma-2-26B-A4B-it | 25,2B totales | no disponible | safetensors | HAI-DEF | Pesos originales, sin cuantizar |

No se dispone de comparativas con modelos medicos de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia HAI-DEF con restricciones de uso en la seccion 3.2 y una politica de usos prohibidos; es obligatorio revisar los terminos antes de cualquier uso comercial o clinico.
- El modelo no es un dispositivo medico ni sustituye el juicio clinico; la prueba de transcripcion del README es un unico ejemplo sintetico y no estima precision diagnostica.
- Las respuestas pueden envolver objetos en bloques de codigo Markdown, lo que rompe el parseo JSON directo; conviene postprocesar la salida.
- Fidelidad inferior a BF16: 80,1% de acuerdo y KL de 0,465 en PubMedQA, con degradacion esperable en tareas sensibles.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en dominio medico; requiere validacion humana.
- Idiomas soportados no documentados; no se garantiza calidad fuera del ingles.
- Contexto de 4.096 tokens limitado para historiales largos; maximo oficial no confirmado.
- Cuatro combinaciones capa/experto usaron pesos de importancia uniformes por falta de cobertura de calibracion.
- Sin datos publicados de benchmarks de calidad del modelo base en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/medgemma-2-26B-A4B-it-AD-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- GGUF BF16 y proyector de origen: https://huggingface.co/ggml-org/medgemma-2-26B-A4B-it-GGUF/tree/45b0d6b03715c0b5616e54c66ea91f3aa46830ee
- Cuantizacion de comparacion (Unsloth): https://huggingface.co/unsloth/medgemma-2-26B-A4B-it-GGUF/tree/355d36e82e0e1758b3c956f283d9352ea75d6d15
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Politica de usos prohibidos: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
- Build de llama.cpp probado: https://github.com/ggml-org/llama.cpp/commit/2d4f84836c8c1d1722496b9eb3d5d99dd1ed1ba5
