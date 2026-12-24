# arthurhdr/lite-embed-edge-v1

## Resumen

lite-embed-edge-v1 es un modelo de embeddings semánticos bilingüe (portugués de Brasil e inglés) desarrollado por el usuario arthurhdr, diseñado específicamente para entornos de borde con recursos muy limitados. Se obtiene mediante destilación de conocimiento de google/embeddinggemma-300m como profesor y una columna vertebral de 12 capas Transformer inicializada desde intfloat/multilingual-e5-small como estudiante, con un vocabulario Unigram podado de 250.000 a 10.240 tokens y una cabeza de proyección reducida de 384 a 128 dimensiones.

El paquete completo ocupa 17,2 MiB en disco (cuantización INT4) y se ejecuta en un contenedor Docker con límite estricto de 64 MB de RAM y sin swap, con un pico medido de 34,7 MiB. Ofrece dimensiones Matryoshka de 128 y 64, formatos ONNX y un paridad bit a bit entre implementaciones Python y Rust. Su relevancia radica en demostrar que es posible mantener una retención compuesta del 93,82% y un Mean Recall@5 del 98,07% respecto al profesor, con un consumo de memoria 47 veces menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (12 capas intactas, backbone de embeddinggemma destilado con backbone de multilingual-e5-small) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (truncado a 256 tokens en el ejemplo de uso) |
| Tipos de cuantizacion | INT4 e INT8 |
| Idiomas soportados | Portugues (PT-BR) e ingles (EN) |
| Licencia | Gemma Terms of Use (con atribucion a intfloat/multilingual-e5-small, MIT) |
| Formato de pesos | ONNX (INT4 e INT8) |

## Arquitectura y entrenamiento

El modelo emplea una columna vertebral Transformer de 12 capas inicializada desde intfloat/multilingual-e5-small (licencia MIT). El vocabulario Unigram original de 250.000 tokens se podó a 10.240 tokens específicos para PT-BR, EN y CLI, lo que reduce el arranque en frío del tokenizador a 11,0 ms en Rust frente a 1.576 ms de un BPE de 262.000 tokens. La cabeza de proyección se redujo de 384 a 128 dimensiones mediante alineación Ridge Procrustes en forma cerrada.

La destilación se realizó con google/embeddinggemma-300m congelado como profesor (prefijo de 256 dimensiones). El corpus de entrenamiento comprende 1.000.000 de pares bilingües PT-BR/EN de dominio técnico, CLI, NLI y RAG (2.000.000 de textos), con verificación de fuga cero frente a las 1.025 cadenas de evaluación. La función de pérdida combina KL-Ranking (τ=0,05), similitud coseno, MSE relacional y supervisión de prefijos MRL de 64 dimensiones.

## Capacidades

- Generación de embeddings semánticos de frase para similitud textual, recuperación y clasificación.
- Soporte bilingüe PT-BR e inglés, incluyendo consultas cruzadas entre ambos idiomas.
- Dimensiones Matryoshka: vectores de 128 y 64 dimensiones con recorte progresivo.
- Prefijos de instrucción "query: " y "passage: " para tareas asimétricas de recuperación.
- Ejecución completamente offline y sin dependencias de Python mediante CLI en Rust (lite-embed).
- Inferencia ONNX Runtime puro sin PyTorch.
- Cuantización INT4 e INT8 con paridad bit a bit entre Python y Rust (coseno medio 1,00000000, mínimo 0,99999995, 0 diferencias en 12.800 bits).
- No dispone de tool calling, razonamiento multi-paso ni capacidades generativas: está orientado exclusivamente a embeddings.

## Casos de uso

- Búsqueda semántica en dispositivos de borde: el modelo se integra en contenedores de 64 MB con 34,7 MiB de pico, adecuado para routers, gateways IoT o dispositivos embebidos con memoria limitada.
- Recuperación aumentada offline (RAG): mantiene un NDCG@10 de 94,0% y Recall@5 de 98,9% respecto al profesor en el conjunto de evaluación, permitiendo búsqueda semántica local sin conexión a la nube.
- Atención al cliente multilingüe PT-BR/EN: los embeddings permiten enrutar consultas y emparejar respuestas entre idiomas con prefijos query/passage.
- Clasificación de documentos y etiquetado automático: los vectores de 64 dimensiones reducen el almacenamiento a 64 B por documento con un 95,66% de Mean Recall@5.
- Indexación de documentación técnica y CLI: el vocabulario incluye tokens específicos de línea de comandos, adecuado para buscar en manuales y referencias de CLI.
- Deduplicación y agrupación de contenidos: la similitud coseno de embeddings compactos permite agrupar textos similares en pipelines de ingesta con baja latencia (p50 de 8,1 ms en INT8).
- Sistemas de recomendación basados en contenido: el tamaño reducido permite servir recomendaciones directamente en el dispositivo sin infraestructura GPU.

## Benchmarks y rendimiento

Evaluación sobre arthurhdr/lite-embed-bench-pt-en (720 muestras, sin solapamiento con el entrenamiento):

| Variante | Disco | RAM pico (límite 64M) | Arranque en frío (1T) | p50 caliente (1T) | IOT R@1/R@5 | CLI NDCG@10/R@5 | RAG NDCG@10/R@5 | STS (ρ) | Retención compuesta |
|---|---|---|---|---|---|---|---|---|---|
| BASE-00 (embeddinggemma-300m) | 1.210,8 MiB | 1.639,5 MiB | 7.911,4 ms | 128,3 ms | 91,5% / 99,5% | 96,3% / 97,5% | 98,7% / 100,0% | 88,79 | 100,0% |
| T2-RS-I4-128-V3 (INT4, 128d) | 17,2 MiB | 34,7 MiB | 83,2 ms | 15,7 ms | 82,5% / 98,0% | 89,7% / 94,4% | 94,0% / 98,9% | 85,83 | 93,82% |
| T2-RS-I4-64-V3 (INT4, 64d) | 17,2 MiB | 34,7 MiB | 83,2 ms | 15,7 ms | 75,0% / 95,5% | 84,6% / 92,5% | 90,1% / 96,1% | 82,65 | 88,56% |
| T2-RS-I8-128-V3 (INT8, 128d) | 26,2 MiB | 45,6 MiB | 84,6 ms | 8,1 ms | 82,5% / 97,5% | 88,1% / 94,4% | 92,9% / 98,3% | 85,43 | 92,99% |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 34,7 MiB en INT4 con límite de contenedor de 64 MB, 45,6 MiB en INT8.
- GPU recomendadas: no requiere GPU; el modelo está pensado para CPU (el benchmark usa 0,5 vCPU y 1 hilo).
- Cabe en cualquier GPU de consumo y en prácticamente cualquier CPU moderna; también cabe en microcontroladores con Linux y en dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), CLI lite-embed en Rust, contenedor Docker con límite de cgroups.
- Latencia: p50 de 15,7 ms en INT4 y 8,1 ms en INT8 (1 hilo, batch size 1); arranque en frío de 83,2 ms (1 hilo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones | Licencia | Rendimiento relativo |
|---|---|---|---|---|---|
| lite-embed-edge-v1 (INT4) | no disponible | no disponible | 128 / 64 (MRL) | Gemma Terms | 93,82% retención vs. embeddinggemma-300m; 34,7 MiB RAM |
| google/embeddinggemma-300m | 300M | no disponible | 256 (prefijo usado) | Gemma Terms | 100% referencia; 1.639,5 MiB RAM, 1.210,8 MiB disco |
| intfloat/multilingual-e5-small | no disponible | no disponible | 384 | MIT | Modelo base del estudiante; sin compresión de 70× |
| BPE 262k estándar (tokenizador) | — | — | — | — | Arranque en frío 143× más lento (1.576 ms vs. 11 ms) |

## Limitaciones y advertencias

- Solo soporta portugués de Brasil e inglés; no hay cobertura de otros idiomas.
- El contexto se trunca a 256 tokens en los ejemplos; textos más largos requieren segmentación.
- La retención respecto al profesor no es completa: 93,82% compuesto y 82,5% R@1 en IOT (frente a 91,5% del profesor), lo que puede degradar la precisión en tareas de recuperación de primer resultado.
- Riesgo de degradación semántica en dominios fuera del corpus de destilación (técnico/CLI/NLI/RAG PT-BR/EN).
- Restricciones de licencia: sujeto a Gemma Terms of Use y Gemma Prohibited Use Policy; se debe revisar NOTICE y MODEL_LICENSE_NOTICE.md antes de uso comercial.
- Un único hilo y batch size 1 en las métricas; el throughput en lotes no está documentado.
- El modelo no genera texto ni razona; cualquier uso que requiera generación debe combinarse con otro modelo.
- Repositorio recién creado (0 descargas, 0 likes); sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/arthurhdr/lite-embed-edge-v1
- Repositorio GitHub: https://github.com/arthurhdr/lite-embedding-agent
- Dataset de evaluación: https://huggingface.co/datasets/arthurhdr/lite-embed-bench-pt-en
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
- Política de uso prohibido Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Modelo profesor: https://huggingface.co/google/embeddinggemma-300m
- Modelo backbone: https://huggingface.co/intfloat/multilingual-e5-small
