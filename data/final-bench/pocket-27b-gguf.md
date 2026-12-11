# FINAL-Bench/POCKET-27B-GGUF

## Resumen

POCKET-27B-GGUF es un paquete de distribución en formato GGUF del modelo Qwen3.8-27B, un modelo denso de tipo vision-language (image-text-to-text) de 27.320.697.856 parámetros. Lo publica el usuario FINAL-Bench dentro de su familia POCKET, y no introduce ningún cambio en los pesos: redistribuye sin modificar la cuantización Q6_K publicada por Archsloth (revisión `87b01a847b03c2c4e979453371a8fc6c2d65fe7b`) junto con el proyector de visión F32 del publicador original. El modelo base declarado es Qwen/Qwen3.8-27B.

El repositorio ofrece un único archivo de modelo de 22.430.999.840 bytes (aproximadamente 22,43 GB) para uso de solo texto, y un proyector de visión opcional de 1.842.940.064 bytes (aproximadamente 1,84 GB) para entrada de imágenes. Ambos suman unos 24,27 GB antes de contar con la memoria de ejecución, el contexto y la caché KV. Está pensado para inferencia local con llama.cpp, incluyendo ejecución en CPU, y declara licencia Apache-2.0.

Su relevancia es la de un artefacto de despliegue: no aporta mejoras de entrenamiento ni de cuantización, sino una distribución organizada y con atribución del modelo original en un solo archivo Q6_K, con un proyector de visión separado. La model card advierte explícitamente de que no se han realizado mediciones nuevas de rendimiento en CPU ni de encaje en dispositivos para esta versión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso vision-language (image-text-to-text); familia Qwen3.8 |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (única cuantización ofrecida); proyector de visión en F32 |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo `Qwen3.8-27B-AS-Q6_K.gguf` y proyector `mmproj-F32.gguf` |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un transformer denso de 27,32 mil millones de parámetros con capacidad multimodal de entrada de imagen y texto. La model card no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO). Tampoco documenta innovaciones técnicas específicas más allá de su naturaleza vision-language.

Esta distribución concreta no aplica entrenamiento, poda, cuantización, búsqueda de redondeo, ARMORING ni RSI. Los pesos Q6_K y el proyector F32 se redistribuyen sin cambios desde la fuente fijada de Archsloth, conservando los nombres de archivo originales. La model card atribuye las mediciones existentes al publicador ARCHsloth y aclara que no se han realizado nuevas evaluaciones para este empaquetado.

## Capacidades

- Generación de texto conversacional multi-turno en coreano e inglés.
- Entrada de imágenes (image-text-to-text) mediante el proyector de visión opcional `mmproj-F32.gguf`.
- Ejecución local con llama.cpp, incluyendo modo solo CPU (`--device none -ngl 0`).
- Despliegue como servidor local de inferencia (llama.cpp server) para texto y, opcionalmente, visión.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en coreano e inglés: el modelo puede mantener diálogos multi-turno ejecutándose íntegramente en local con llama.cpp, sin depender de APIs externas, usando el archivo Q6_K de 22,43 GB.
- Análisis de imágenes en local: cargando el modelo Q6_K junto con el proyector F32, se pueden enviar imágenes y texto para tareas de descripción, extracción de información o respuesta a preguntas sobre la imagen.
- Despliegue en estaciones de trabajo sin GPU: la model card incluye un comando de ejemplo solo CPU (`-ngl 0 -t 8 -c 2048 -n 256`), adecuado para entornos donde no hay acelerador disponible.
- Servidor de inferencia privado: mediante llama.cpp server se puede exponer el modelo como endpoint local para aplicaciones internas que requieran confidencialidad de datos.
- Prototipado de aplicaciones multimodales: el par modelo + proyector permite validar flujos image-text-to-text antes de invertir en infraestructura mayor.
- Evaluación y comparación de cuantizaciones: al ser un Q6_K sin modificar, sirve como referencia de calidad frente a cuantizaciones más agresivas del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las mediciones existentes pertenecen al publicador ARCHsloth y que no se han realizado nuevas pruebas de CPU ni de encaje en dispositivos para esta versión. Los resultados de la familia (por ejemplo, el de Darwin-180B en SuperCLUE) no corresponden a POCKET-27B.

## Requisitos de hardware

- VRAM/RAM: el archivo de modelo ocupa 22,43 GB (20,89 GiB) y el proyector 1,84 GB (1,72 GiB); en total unos 24,27 GB antes de memoria de ejecución. Hay que añadir memoria para el sistema operativo, el runtime, el contexto y la caché KV.
- La model card no establece un umbral fiable de encaje en dispositivos; los tamaños de archivo no equivalen a picos de RAM o VRAM.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no disponible; un archivo de 22,43 GB no garantiza por sí solo el encaje en una GPU concreta.
- Opciones de despliegue: llama.cpp (CLI y servidor), con soporte para esta familia Qwen3.8 GGUF y, para imágenes, su proyector correspondiente. Otras opciones como vLLM, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| POCKET-27B-GGUF | 27,32 B | no disponible | Q6_K | Apache-2.0 | GGUF en Hugging Face |
| POCKET-35B | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| POCKET-26B | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| POCKET-Darwin-180B | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face |

Los datos de rendimiento comparativo entre estos modelos de la familia no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo se distribuye la cuantización Q6_K; no hay builds Q4 ni Q2 en este repositorio. La model card menciona que el candidato Q4 del publicador original falló en calidad en inglés y no se ofrece como descarga.
- Idiomas declarados limitados a coreano e inglés; el rendimiento en castellano no está documentado.
- No se han realizado mediciones nuevas de rendimiento ni de encaje en hardware para esta versión; las cifras existentes son del publicador ARCHsloth.
- Los tamaños de archivo no garantizan el funcionamiento en un dispositivo concreto; hay que prever memoria adicional para contexto y caché KV.
- La visión requiere un runtime multimodal compatible con el proyector; sin él, solo funciona el modo texto.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- Licencia Apache-2.0 según la fuente y el checkpoint original; se debe conservar la atribución.
- Los resultados de benchmark de otros modelos de la familia POCKET no son aplicables a POCKET-27B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FINAL-Bench/POCKET-27B-GGUF
- Archivos: https://huggingface.co/FINAL-Bench/POCKET-27B-GGUF/tree/main
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fuente de distribución (Archsloth): https://huggingface.co/Archsloth/Qwen3.8-27B-GGUF/tree/87b01a847b03c2c4e979453371a8fc6c2d65fe7b
- POCKET-35B: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF
- POCKET-26B: https://huggingface.co/FINAL-Bench/POCKET-26B-GGUF
- POCKET-Darwin-180B: https://huggingface.co/FINAL-Bench/POCKET-Darwin-180B-GGUF
- POCKET-Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight
- Guía de CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Guía de compilación de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md
