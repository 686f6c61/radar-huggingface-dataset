# hellokaton/SiftKit-Local

## Resumen

SiftKit-Local 0.2.0 es un extractor de caracteristicas congelado (frozen feature extractor) publicado por el desarrollador hellokaton dentro del proyecto SiftKit, una herramienta de codigo abierto para procesamiento local de texto. El repositorio en Hugging Face contiene unicamente el fichero `model.gguf`, una cuantizacion Q4_K_M de Qwen3.5-0.8B (752.393.024 parametros) preparada para ejecutarse con llama.cpp sin GPU.

Su proposito no es generar texto ni conversar: es servir como codificador base sobre el que el usuario entrena una pequeña cabeza lineal (por ejemplo, una regresion logistica o un clasificador) con sus propias etiquetas y un split de calibracion independiente. El modelo no incluye ningun clasificador especifico de tarea, y el autor recomienda revisar las sugerencias antes de actuar sobre ellas.

Es relevante porque demuestra un patron habitual en IA open source: reutilizar una cuantizacion existente (en este caso Unsloth Q8_0, re-cuantizada con llama.cpp b13710) para construir un pipeline de inferencia en CPU con requisitos minimos. El paquete SiftKit 0.2.0 incluye este fichero y un ejemplo ficticio, lo que permite reproducir el flujo completo sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-0.8B; detalles de capas y atencion no disponibles) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M con embeddings de token Q4_K (fichero GGUF de 463.747.232 bytes) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp; imatrix) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de Qwen3.5-0.8B obtenida a partir de la version Q8_0 publicada por Unsloth y re-cuantizada con llama.cpp b13710 en Q4_K_M, con embeddings de token tambien en Q4_K. El autor indica explicitamente que no ha realizado ningun ajuste fino posterior: se trata de los pesos base de Qwen3.5-0.8B en un formato de 464 MB pensado para ejecucion en CPU.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO en el modelo base; esos datos corresponderian a la model card de Qwen3.5-0.8B y no se reproducen aqui. La innovacion practica de este paquete es de despliegue: una cuantizacion de 4 bits con metadatos de calibracion (etiqueta `imatrix`) y una licencia permisiva, de modo que puede actuar como backbone congelado en un pipeline de clasificacion local.

## Capacidades

- Extraccion de caracteristicas (embeddings) del texto de entrada, que es la funcion declarada del modelo; no incluye cabecera de clasificacion ni tarea especifica.
- Generacion de texto y capacidad conversacional en el modelo base (`conversational`, `endpoints_compatible`), aunque no es el uso documentado del paquete.
- Soporte para atencion multi-turno en el modelo subyacente, con idiomas zh y en.
- Compatibilidad con llama.cpp y servidores compatibles con la API de endpoints.
- No hay ia documentacion de soporte de tool calling, function calling ni modo de razonamiento avanzado (etiquetas think) para este paquete en concreto; queda fuera del alcance de la model card.

## Casos de uso

- Clasificacion de textos en local: extraer embeddings y entrenar una cabeza lineal con etiquetas propias para, por ejemplo, filtrar tickets de soporte o spam, sin enviar datos a la nube.
- Enrutado de consultas en un asistente: usar el vector del texto para decidir a que modulo o plantilla derivar una peticion antes de invocar otro modelo mas grande.
- Etiquetado asistido de datasets: producir sugerencias de clasificacion sobre un lote de documentos y que un revisor humano las valide en el split de calibracion, segun recomienda el autor.
- Procesamiento offline en portatiles o servidores sin GPU: al pesar el GGUF unos 464 MB y ejecutarse en llama.cpp, cabe en cualquier equipo y permite pipelines de analisis de texto continuos.
- Moderacion de contenido en aplicaciones con privacidad: embeddings para detectar duplicados, toxicidad o temas sensibles en un entorno controlado y auditable.
- Benchmark interno de pipelines: al ser un paquete con hash SHA-256 publicado, sirve de referencia reproducible para comparar calidades de cuantizacion o flujos de extraccion entre versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a un documento de limites de evaluacion en el repositorio de GitHub, pero no se han extraido metricas numericas de el.

## Requisitos de hardware

- VRAM estimada: no necesaria; el fichero GGUF pesa 463.747.232 bytes (aproximadamente 0,46 GB) y esta pensado para CPU.
- GPU recomendadas: cualquiera con soporte de llama.cpp (RTX 4090, A100, H100) aceleraria la inferencia, pero no es requisito.
- Cabida en GPU de consumo: si, en practicamente todas las GPU modernas, incluso con 4 GB de VRAM.
- Opciones de despliegue: llama.cpp, servidores compatibles con la API de endpoints, integracion con SiftKit Local (`sift-compile/local`) y el ZIP del release v0.2.0.
- Latencia y throughput: no disponibles; el autor apunta a un documento de benchmarks del paquete sin cifras publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| SiftKit-Local 0.2.0 | 752 M | GGUF Q4_K_M | no disponible | Apache 2.0 | Extractor congelado; sin cabeza de clasificacion |
| Qwen3.5-0.8B | 0,8 B | safetensors / GGUF | no disponible | Apache 2.0 | Modelo base completo, sin cuantizar; sirve para generar y para fine-tuning |
| Unsloth Qwen3.5-0.8B-GGUF | 0,8 B | GGUF Q8_0 | no disponible | Apache 2.0 | Fuente de la cuantizacion; mayor precision y mayor tamano (no declarado) |
| MiniLM-L6 u otros encoders pequenos | ~22-118 M | safetensors / ONNX | hasta 512 | Apache 2.0 / MIT | Alternativas habituales para embeddings; arquitectura y tareas distintas |

## Limitaciones y advertencias

- El modelo no contiene clasificador; si se usa directamente para tareas de decision, los resultados seran pobres hasta entrenar una cabeza y calibrarla.
- El autor advierte de que las sugerencias deben revisarse antes de actuar sobre ellas.
- Riesgo de alucinacion y sesgo: no hay analisis publicado en la informacion disponible; al derivar de Qwen3.5-0.8B, hereda sus sesgos y su probabilidad de error.
- Contexto e idiomas: solo zh y en estan declarados; la longitud de contexto no se documenta, lo que dificulta disenar entradas largas.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero exige mantener la atribucion (el autor incluye un NOTICE con hashes de origen).
- Cuantizacion Q4_K_M: introduce perdida de precision respecto a Q8_0 y FP16; conviene validar con un split de calibracion propio.
- Popularidad nula en el momento del analisis (0 descargas, 0 likes), sin comunidad ni soporte contrastado mas alla del repositorio del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/hellokaton/SiftKit-Local
- Repositorio SiftKit (v0.2.0): https://github.com/hellokaton/siftkit/tree/v0.2.0/packages/sift-compile/local
- Release del paquete: https://github.com/hellokaton/siftkit/releases/download/v0.2.0/siftkit-0.2.0.zip
- README de setup en CPU: https://github.com/hellokaton/siftkit/blob/v0.2.0/packages/sift-compile/local/README.md
- Limites de evaluacion: https://github.com/hellokaton/siftkit/blob/v0.2.0/packages/sift-compile/local/BENCHMARKS.md
- Modelo base cuantizado: https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
