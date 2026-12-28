# aquaduck/Qwen4-35B-A3B-GGUF

## Resumen

`aquaduck/Qwen4-35B-A3B-GGUF` es un repositorio de redistribución que aloja una cuantización Q4_K_M en formato GGUF del modelo base `qwen/qwen4-35b-a3b` (Qwen4-35B-A3B-UD), desarrollado por el Qwen Team de Alibaba Cloud. El trabajo de cuantización procede de `unsloth/Qwen4-35B-A3B-GGUF`, y Aquaduck se limita al hospedaje y al empaquetado en capas (layer-package-v1) para carga escalonada o distribuida en varios nodos. No es un fine-tune ni una nueva cuantización: los pesos son idénticos a los del GGUF de origen, solo reorganizados.

El modelo base es un transformer causal de ~56,8 mil millones de parámetros con atención GQA (16 cabezas Q / 2 cabezas KV), 40 capas y dimensión oculta de 2048, con una ventana de contexto nativa de 1.048.576 tokens. La cuantización Q4_K_M reduce el peso del modelo a unos 35,18 GB, lo que lo hace viable en estaciones de trabajo con GPU de 48 GB o en configuraciones multi-GPU, y el empaquetado en dos etapas (corte en la capa 8) permite cargarlo de forma progresiva en dispositivos con memoria limitada.

Su relevancia radica en que ofrece una vía práctica de ejecución local de un modelo de contexto extremadamente largo con pesos ya cuantizados y compatibles con llama.cpp, aunque el repositorio está orientado a la aplicación de escritorio de Aquaduck y no a un uso genérico con herramientas estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen4-35B-A3B-UD, GQA (16 cabezas Q / 2 cabezas KV), 40 capas, dimensión oculta 2048 |
| Parametros totales | ~56,8B según la model card; 27.809.098.368 según metadatos del Hub (dato discrepante) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | Q4_K_M (única en este repositorio) |
| Idiomas soportados | Multilingüe (los mismos que el modelo base; lista concreta no disponible) |
| Licencia | other (heredada de `qwen/qwen4-35b-a3b`) |
| Formato de pesos | GGUF (archivo completo y shards por capas) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal con atención de consultas agrupadas (GQA) de 16 cabezas de consulta y 2 de clave/valor, 40 capas y dimensión oculta de 2048. La model card declara ~56,8B de parámetros, aunque los metadatos del Hub indican 27.809.098.368 parámetros de pesos completos; esta discrepancia no se resuelve en la información disponible y conviene verificarla contra la model card del modelo base antes de planificar despliegues.

No hubo entrenamiento en este repositorio: los pesos provienen de Qwen Team / Alibaba Cloud, la cuantización Q4_K_M de `unsloth/Qwen4-35B-A3B-GGUF` y Aquaduck solo hospeda y empaqueta. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La innovación técnica destacable del repositorio es el formato `layer-package-v1`: dos shards contiguos cortados en la capa 8 (capa 0–7, ~16,08 GB; capa 8–39, ~19,47 GB) que permiten carga escalonada en dos etapas (`maxStages: 2`), pensada para ejecución multi-nodo o con memoria limitada. Los nombres de archivo usan índices de fin exclusivos (`layers-{start}-{endExclusive}`).

## Capacidades

- Generación de texto conversacional en modo instruct y modo thinking (etiquetas think), según la documentación del modelo base.
- Razonamiento multi-turno con ventana de contexto de 1.048.576 tokens, adecuado para conversaciones muy largas y documentos extensos.
- Capacidad multilingüe heredada del modelo base; la lista exacta de idiomas no está disponible en este repositorio.
- Compatibilidad con plantillas de chat del modelo base; el autor advierte que otras plantillas no funcionarán correctamente.
- Soporte de tool calling, function calling y razonamiento agéntico multi-paso: no disponible en la información de este repositorio (debe consultarse la model card del modelo base).
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Análisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede procesar libros técnicos, contratos o bases de código completas en una sola pasada sin troceado, lo que simplifica pipelines de extracción y resumen.
- Atención al cliente automatizada: conversaciones multi-turno con historial muy largo gracias a la ventana de contexto, manteniendo coherencia en sesiones prolongadas sin resúmenes intermedios.
- Ejecución local en estación de trabajo: el GGUF Q4_K_M de ~35,18 GB cabe en GPUs de 48 GB (A6000, L40S, A40) o en configuraciones multi-GPU, permitiendo inferencia privada sin salida a la nube.
- Carga escalonada en dispositivos con memoria limitada: los shards de capas 0–7 y 8–39 permiten cargar el modelo por etapas en el cliente de Aquaduck o en despliegues multi-nodo, reduciendo el pico de memoria por nodo.
- Servicio de generación de texto en llama.cpp: el archivo completo `Qwen4-35B-A3B-UD-Q4_K_M-00001-of-00002.gguf` es un GGUF estándar y puede servirse con llama.cpp para aplicaciones de chat o completado.
- Integración en la aplicación de escritorio de Aquaduck: el repositorio está diseñado para que la app seleccione automáticamente el archivo adecuado según el dispositivo, simplificando la distribución a usuarios finales.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de calidad de Q4_K_M frente a versiones de mayor precisión del mismo modelo base en tareas de razonamiento y generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay evaluaciones separadas para el GGUF hospedado ni para los shards, y remite a la model card de `qwen/qwen4-35b-a3b`.

## Requisitos de hardware

- VRAM estimada para inferencia: ~35,18 GB para el archivo Q4_K_M completo, más overhead de contexto KV; con 1.048.576 tokens de contexto el consumo de KV puede ser muy elevado y requerirá cuantización de caché o reducir la ventana efectiva.
- GPU recomendadas: A6000 (48 GB), L40S (48 GB), A40 (48 GB), A100 80 GB, H100 80 GB para ejecución de una sola pieza; en consumer, RTX 4090 (24 GB) no cabe el modelo completo y requeriría offload a RAM o los shards de Aquaduck.
- Cabe en consumer GPU: no en una sola unidad de 24 GB; sí en configuraciones multi-GPU o con offload parcial a memoria del sistema.
- Opciones de despliegue: llama.cpp para el GGUF completo; aplicación de escritorio de Aquaduck para la carga de shards `layer-package-v1`; vLLM, TGI y Ollama no están documentados para este repositorio (los shards no son modelos completos para llama.cpp estándar).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aquaduck/Qwen4-35B-A3B-GGUF | ~56,8B (card) / 27,8B (Hub) | 1.048.576 | Q4_K_M | other | GGUF + shards Aquaduck |
| unsloth/Qwen4-35B-A3B-GGUF | Mismo modelo base | 1.048.576 | Q4_K_M y otras | other | GGUF estándar |
| qwen/qwen4-35b-a3b | Mismo modelo base | 1.048.576 | Pesos originales | other | Pesos base |

La comparativa se limita a las tres variantes del mismo modelo base presentes en la información disponible; no se han proporcionado datos de modelos alternativos de otros desarrolladores, por lo que no es posible contrastar rendimiento ni parámetros con competidores de la misma categoría.

## Limitaciones y advertencias

- Sesgos y riesgos: los mismos que el modelo base `qwen/qwen4-35b-a3b`; no se detallan en este repositorio.
- Riesgo de alucinación: inherente al modelo base; la cuantización Q4_K_M puede degradar la calidad frente a versiones de mayor precisión.
- Los shards `*-layers-*.gguf` no son modelos completos y no funcionan como tales en llama.cpp estándar; solo son válidos para carga escalonada con el cliente de Aquaduck.
- La plantilla de chat debe ser la del modelo base; otras plantillas producirán resultados incorrectos.
- Licencia `other`: las restricciones de uso comercial dependen de la licencia del modelo base y no están detalladas aquí; conviene revisar la model card de `qwen/qwen4-35b-a3b` antes de uso en producción.
- Discrepancia en el recuento de parámetros (56,8B en la card frente a 27,8B en metadatos del Hub): verificar antes de dimensionar hardware.
- Contexto de 1.048.576 tokens: el coste de memoria de la caché KV a esa longitud es muy alto y puede exigir cuantización de KV o ventanas efectivas menores.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema y soporte comunitario muy limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aquaduck/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/qwen/qwen4-35b-a3b
- Cuantización de origen: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil de Aquaduck: https://huggingface.co/aquaduck
