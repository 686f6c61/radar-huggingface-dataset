# heabsy/Qwen4-35B-A3B-Uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4 es una cuantización en NVFP4 (formato de punto flotante de 4 bits de NVIDIA) del modelo heabsy/Qwen4-35B-A3B-Uncensored, una variante "uncensored" de la familia Qwen4 MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token. El modelo está publicado por el usuario heabsy en Hugging Face y se distribuye con acceso restringido (gated), lo que exige aceptar las condiciones de la licencia heabsy-model-license antes de descargarlo.

La ficha técnica disponible es limitada: la model card no detalla la composición del dataset, el número de tokens de entrenamiento ni resultados de benchmarks. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada (imagen y texto), y las etiquetas del repositorio mencionan razonamiento, tool calling, contexto largo y arquitectura MoE. El repositorio ocupa 55,5 GB, coherente con un modelo de 35B en precisión de 8 bits o mixta, aunque el sufijo NVFP4 sugiere cuantización de 4 bits en determinadas capas.

Su relevancia radica en ofrecer una variante sin filtros de contenido sobre una arquitectura MoE de gran tamaño y contexto largo, cuantizada para reducir requisitos de memoria en GPUs NVIDIA con soporte de NVFP4 (arquitecturas Blackwell y posteriores). Al tratarse de un modelo derivado y cuantizado por un tercero, no de un lanzamiento oficial de Alibaba, conviene tratarlo con cautela en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), tipo qwen4_moe, multimodal image-text-to-text |
| Parametros totales | 35B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible (la etiqueta indica long-context, sin cifra concreta) |
| Tipos de cuantizacion | NVFP4 (4 bits, formato NVIDIA), etiqueta 8-bit/modelopt en metadatos |
| Idiomas soportados | inglés y multilingüe (según etiquetas) |
| Licencia | heabsy-model-license (acceso restringido, requiere aceptación) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 55,5 GB |
| Modelo base | heabsy/Qwen4-35B-A3B-Uncensored |
| Pipeline | image-text-to-text |
| Descargas / likes | 120 / 3 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE (Mixture of Experts) identificada en los metadatos como qwen4_moe, con 35B parámetros totales y 3B activos por token según la nomenclatura del repositorio. Esta configuración permite un coste de inferencia cercano al de un modelo denso de 3B mientras se mantiene la capacidad representacional de un modelo de 35B. El pipeline image-text-to-text indica que acepta imágenes además de texto, aunque no se detalla el codificador visual ni la resolución soportada.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF, DPO u otras técnicas de alineación, ni sobre innovaciones concretas como decodificación especulativa o atención lineal. La variante "Uncensored" implica que se ha eliminado o reducido el filtrado de contenido respecto al modelo original, pero no se documenta el procedimiento seguido. La cuantización NVFP4 se realizó presumiblemente con herramientas de NVIDIA (modelopt, según las etiquetas), aunque no se especifica el esquema exacto de cuantización por capa.

## Capacidades

- Generación de texto y razonamiento, con etiquetas think mencionadas en los metadatos del repositorio.
- Procesamiento multimodal de entrada imagen-texto (pipeline image-text-to-text).
- Soporte de tool calling y function calling, según las etiquetas del modelo.
- Capacidades de agente y razonamiento multi-paso (etiqueta reasoning).
- Contexto largo (etiqueta long-context, sin cifra publicada).
- Multilingüe, con inglés como idioma principal declarado.
- Variante sin censura: menor rechazo de solicitudes que el modelo base original.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo y, al ser multimodal, interpretar capturas o documentos enviados por el usuario. La cuantización NVFP4 reduce el coste de servir la variante MoE.
- Generación de código en producción: el soporte de tool calling permite integrarlo en pipelines de CI/CD para revisión de código, generación de tests o resolución de incidencias con llamadas a herramientas externas.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite extraer información de facturas, informes o diagramas combinando texto e imagen en una sola pasada.
- Investigación en seguridad y alineación: al ser una variante "uncensored", es útil para estudiar comportamientos del modelo sin filtros, comparar respuestas frente a versiones alineadas y evaluar riesgos.
- Asistentes de razonamiento multi-paso: la etiqueta reasoning y las etiquetas think sugieren uso en tareas de planificación y descomposición de problemas, con trazas de razonamiento intermedias.
- Despliegue en GPUs NVIDIA Blackwell: la cuantización NVFP4 está pensada para aprovechar aceleración de 4 bits en hardware reciente, reduciendo memoria y aumentando throughput en inferencia de gran modelo MoE.
- Generación creativa sin restricciones temáticas: útil en entornos controlados donde se requiere contenido que modelos alineados rechazarían, siempre bajo revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 55,5 GB, por lo que la inferencia requiere al menos ~56 GB de memoria para cargar los pesos completos; con cuantización NVFP4 efectiva en todas las capas podría reducirse, pero no se documenta el desglose.
- GPU recomendadas: NVIDIA Blackwell (B100, B200, RTX 50xx) para aprovechar NVFP4 de forma nativa; en GPUs Hopper (H100) o Ampere (A100) la cuantización NVFP4 puede requerir emulación o no ser compatible.
- Consumer GPU: no cabe en GPUs de consumo de 24 GB (RTX 4090) en su configuración completa; sería necesario offloading o una cuantización adicional a 4 bits estándar (GGUF/AWQ) no publicada en este repositorio.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados para este formato NVFP4 concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| heabsy/Qwen4-35B-A3B-Uncensored-NVFP4 | 35B totales / 3B activos | no disponible | heabsy-model-license (gated) | Hugging Face, acceso restringido |
| heabsy/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | heabsy-model-license | Hugging Face |
| Qwen4-35B-A3B (oficial, si existe) | 35B totales / 3B activos | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; los modelos comparables de la misma familia no están documentados en la información proporcionada.

## Limitaciones y advertencias

- La variante "Uncensored" elimina o reduce filtros de seguridad: puede generar contenido inapropiado, peligroso o ilegal; requiere moderación y supervisión humana en producción.
- Riesgo de alucinación no evaluado: no hay benchmarks publicados que cuantifiquen la fiabilidad factual.
- Acceso restringido (gated): es necesario aceptar la licencia heabsy-model-license, cuyos términos de uso comercial no se detallan en la información disponible.
- Modelo derivado y cuantizado por un tercero (heabsy), no oficial: no hay garantías de calidad de la cuantización NVFP4 ni de que el comportamiento coincida con el modelo base.
- Compatibilidad de hardware limitada: NVFP4 requiere GPUs NVIDIA recientes; en otras arquitecturas el rendimiento o la compatibilidad pueden degradarse.
- Contexto largo declarado pero sin cifra: no se puede planificar el uso en producción sin conocer la ventana real.
- Idiomas: inglés y multilingüe sin detalle; el rendimiento en castellano no está verificado.
- Recuento de parámetros no verificado: el tamaño de 35B/3B proviene del nombre del modelo, no de un recuento oficial.

## Enlaces

- Hugging Face: https://huggingface.co/heabsy/Qwen4-35B-A3B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/heabsy/Qwen4-35B-A3B-Uncensored
- Perfil del autor: https://huggingface.co/heabsy
