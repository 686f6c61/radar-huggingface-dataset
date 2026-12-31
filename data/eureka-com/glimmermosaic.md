# Eureka-COM/GlimmerMosaic

## Resumen
GlimmerMosaic es un derivado de investigación de Muse Glimmer 1.5-30B (Meta Models) publicado por Eureka-COM. No añade entrenamiento nuevo: redistribuye los pesos originales en BF16 y ofrece cuantizaciones GGUF junto con lectores opcionales que guardan el estado de un documento y releen fragmentos concretos para responder preguntas. Resuelve un problema específico de los modelos base: la atención estándar no permite reutilizar el estado de un documento largo entre preguntas si cambia el contenido inicial del texto. La innovación propuesta es un modo de lectura "focused" (con parche para llama.cpp b13731 en GGUF y runtime Python/NumPy en BF16) que permite procesar documentos largos y re-consultarlos. Los pesos son los originales de Muse Glimmer 1.5-30B (repositorio de 59,6 GB en 12 shards safetensors BF16), con licencia Apache 2.0. El interés actual radica en la experimentación con ventanas largas y atención selectiva sin reentrenar el modelo.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Muse Glimmer 1.5-30B) |
| Parámetros totales | no disponible (el ID sugiere 30B; no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de documento usa 4.096 tokens finales) |
| Tipos de cuantización | BF16, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | no disponible (la model card referencia README en japonés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento
No se detalla la arquitectura interna en la información disponible. El modelo base es Muse Glimmer 1.5-30B de Meta Models, y Eureka-COM únicamente ha republicado los pesos en BF16 (los 21 archivos coinciden con la release upstream, commit `4bc2b405…`) sin entrenamiento adicional. No hay datos sobre tokens de entrenamiento, composición del dataset ni técnicas de alineamiento (RLHF/DPO).

La innovación técnica relevante es a nivel de inferencia: dos lectores opcionales ("GGUF reader" vía parche en llama.cpp b13731 y "BF16 reader" en Python 3.12 con NumPy) que implementan un modo "focused" para conservar estado de documento y releer extractos. La comparación publicada sobre 16 textos alterados (con los últimos 4.096 tokens y la pregunta idénticos) evalúa si el modelo identifica las tres palabras más frecuentes, midiendo la sensibilidad al contenido inicial del prompt frente a la atención estándar. Los pesos y formatos de guardado son distintos entre ambos lectores.

## Capacidades
- Generación de texto conversacional en llama.cpp estándar (chat normal con cuantizaciones GGUF).
- Modo documento ("focused") para preguntas sobre documentos largos con relectura de extractos.
- Modo de comparación "standard" para contrastar con la atención original.
- Capacidad multimodal (visión) presente en los pesos BF16 originales según la model card; no disponible en el modo documento del parche GGUF, que es solo texto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible.
- Thinking mode / etiquetas think: no disponible.

## Casos de uso
- Análisis de documentos largos con múltiples preguntas: el lector focused guarda el estado del documento y reconsulta extractos relevantes para cada pregunta sin reprocesar el texto completo.
- Investigación reproducible sobre atención de largo contexto: el modo "standard" permite comparar la atención original frente al modo focused con los mismos pesos BF16.
- Despliegue local en equipos con GPU de consumo usando cuantizaciones GGUF Q4_K_M (16,94 GB) o Q3_K_M (13,68 GB) mediante llama-server.
- Evaluación experimental de sesgo posicional: reutilizando el protocolo de los 16 textos alterados para medir cómo responde el modelo a cambios en el prefijo del documento.
- Lectura asistida de artículos técnicos: pasar un fichero UTF-8 y consultar metadatos concretos ("¿Quién lo escribió?") con `--document` y `--question`.
- Pipeline de I+D con GPU de 80 GB: ejecutar el runtime BF16 en una única GPU con soporte nativo BF16 para reproducir los casos de validación publicados (por ejemplo, `--case 13000`).
- Exploración multimodal en investigación: usar los pesos BF16 completos (con visión) fuera del parche de texto.

## Benchmarks y rendimiento
Resultados publicados por el autor sobre la identificación de las tres palabras más frecuentes, comparando atención estándar frente a configuraciones de investigación con los mismos pesos BF16 (50 tokens generados, respuesta exacta = las tres palabras objetivo una vez cada una, sin palabras extra):

| Configuración | 24 textos nuevos | 16 versiones alteradas |
|---|---:|---:|
| Modelo original con atención estándar | 24/24 | no disponible |

El resultado de las 16 versiones alteradas y el desglose por ajuste de investigación no están completos en la información disponible. Existe además una prueba separada con Q4_K_M sobre siete entradas seleccionadas (VALIDATION.md del repo GGUF), cuyos números no se han publicado aquí. Los seis GGUF fueron probados en carga y prompts cortos; su precisión relativa no está medida.

## Requisitos de hardware
- VRAM estimada (según tamaño de fichero): Q3_K_M ~13,7 GB; Q4_K_M ~16,9 GB; Q5_K_M ~19,8 GB; Q6_K ~22,9 GB; Q8_0 ~29,6 GB; BF16 ~55,7 GB en GGUF y 59,6 GB en safetensors (más overhead de contexto).
- GPU recomendadas: una GPU de 80 GB para el runtime BF16 de referencia (setup oficial). Para GGUF, GPUs consumer de 24 GB (RTX 4090) pueden cargar Q4_K_M o Q5_K_M con `-c 4096` y `-np 1`; Q3_K_M es viable en GPUs de 16-24 GB.
- Compatibilidad con GPU consumer: sí, con cuantizaciones Q3_K_M a Q6_K en GPUs de 16-24 GB; Q8_0 y BF16 requieren GPUs profesionales (A100/H100 80 GB).
- Opciones de despliegue: llama.cpp b13731 (chat estándar y parche opcional para modo documento), llama-server, runtime Python 3.12 + NumPy incluido en el repo (BF16, Linux, GPU con BF16 nativo). vLLM, Ollama y TGI no están documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlimmerMosaic (Eureka-COM) | no disponible (ID sugiere 30B) | no disponible | 24/24 en el test de palabras frecuentes (atención estándar) | Apache-2.0 | Hugging Face (repos BF16 y GGUF) |
| Muse Glimmer 1.5-30B (Meta Models) | 30B (según nombre del repo base) | no disponible | modelo base sin modificar | no disponible en la información | Hugging Face (upstream) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

GlimmerMosaic es funcionalmente equivalente a Muse Glimmer 1.5-30B en pesos (los 21 archivos coinciden con el commit upstream) y añade capa de tooling de inferencia. No se han localizado otros modelos directamente comparables en la información disponible.

## Limitaciones y advertencias
- No es un modelo entrenado: hereda íntegramente el comportamiento y los sesgos de Muse Glimmer 1.5-30B.
- Riesgo de alucinación: no se han publicado mediciones de fidelidad factual; las respuestas dependen del extracto que el lector focused decida releer.
- El modo documento GGUF es solo texto; la visión solo está en los pesos BF16 completos.
- Los formatos de guardado del lector GGUF y del lector BF16 son distintos e incompatibles entre sí.
- El parche GGUF debe compilarse para llama.cpp b13731 en concreto; versiones posteriores pueden romper la integración.
- La precisión relativa entre las seis cuantizaciones GGUF no está medida.
- El runtime BF16 requiere Linux, Python 3.12 y GPU con BF16 nativo; el autor recomienda revisar el código antes de ejecutarlo.
- El repositorio no declara idiomas soportados ni tamaño de contexto máximo; hay que verificarlo frente al modelo base.
- Licencia Apache-2.0 en el repo derivado: uso comercial permitido según licencia, pero conviene comprobar las condiciones del modelo base upstream.

## Enlaces
- Repositorio principal: https://huggingface.co/Eureka-COM/GlimmerMosaic
- Pesos BF16: https://huggingface.co/Eureka-COM/GlimmerMosaic-BF16
- Lista de archivos BF16: https://huggingface.co/Eureka-COM/GlimmerMosaic-BF16/blob/main/FILES.md
- Repositorio GGUF: https://huggingface.co/Eureka-COM/GlimmerMosaic-GGUF
- Parche llama.cpp (ZIP): https://huggingface.co/Eureka-COM/GlimmerMosaic-GGUF/resolve/main/GlimmerMosaic-llama-b13731.zip?download=true
- Instrucciones del parche: https://huggingface.co/Eureka-COM/GlimmerMosaic-GGUF/blob/main/patch/README.md
- Validación GGUF: https://huggingface.co/Eureka-COM/GlimmerMosaic-GGUF/blob/main/patch/VALIDATION.md
- Lista y comandos GGUF: https://huggingface.co/Eureka-COM/GlimmerMosaic-GGUF/blob/main/FILES.md
- GitHub del proyecto: https://github.com/Eureka-COM/GlimmerMosaic-llama.cpp
- Runtime BF16 (ZIP): https://huggingface.co/Eureka-COM/GlimmerMosaic/resolve/main/GlimmerMosaic-runtime-v1.zip?download=true
- Documentación del runtime: https://huggingface.co/Eureka-COM/GlimmerMosaic/blob/main/runtime/README.md
- Código del runtime: https://huggingface.co/Eureka-COM/GlimmerMosaic/tree/main/runtime
- Validación BF16: https://huggingface.co/Eureka-COM/GlimmerMosaic/blob/main/runtime/VALIDATION.md
- Directorio BF16 espejo: https://huggingface.co/Eureka-COM/GlimmerMosaic/tree/main/bf16
- Modelo base upstream: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Commit de referencia upstream: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
