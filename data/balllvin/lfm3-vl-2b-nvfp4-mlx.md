# balllvin/LFM3-VL-2B-NVFP4-MLX

## Resumen

LFM3-VL-2B-NVFP4-MLX es una conversión a MLX y cuantización a 4 bits (formato NVFP4) del modelo multimodal LiquidAI/LFM3-VL-2B-NVFP4, publicada por el usuario balllvin en Hugging Face. Se trata de un modelo de imagen-texto-a-texto (image-text-to-text) de la familia LFM3 (Liquid Foundation Model 3) en su variante visual, pensado para ejecutarse en Apple Silicon mediante el framework MLX. El repositorio ocupa 2,2 GB y está etiquetado con la arquitectura lfm3_vl, cuantización 4-bit y soporte vision.

El modelo aborda dos problemas prácticos: por un lado, la comprensión multimodal de imágenes junto con texto en un único modelo compacto del orden de 2B parámetros; por otro, la inferencia local eficiente en hardware Apple, donde MLX y el formato NVFP4 permiten cargar pesos de 4 bits con menor huella de memoria que las versiones en punto flotante. Es relevante ahora porque la variante NVFP4 reduce el coste de despliegue en portátiles y equipos de sobremesa con chip Apple, manteniendo la base del modelo LiquidAI original.

No obstante, el repositorio tiene acceso restringido (gated), exige aceptar condiciones en Hugging Face, presenta muy pocas descargas (2) y no ofrece información sobre idiomas ni benchmarks en la información disponible. Esto conviene tenerlo en cuenta antes de adoptarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm3_vl (familia LFM3 de LiquidAI, variante multimodal); código personalizado (custom_code) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado en el repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NVFP4 (la variante base indicada en el modelo origen es NVFP4) |
| Idiomas soportados | no disponible (etiqueta de idioma en inglés, "en") |
| Licencia | lfm1.0 (licencia "other" de LiquidAI) |
| Formato de pesos | safetensors, librería MLX |
| Tamano del repo | 2,2 GB |
| Pipeline | image-text-to-text |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El repositorio corresponde a una conversión cuantizada, no a un entrenamiento original. El modelo base declarado es LiquidAI/LFM3-VL-2B-NVFP4 y la arquitectura se etiqueta como lfm3_vl, dentro de la familia LFM3 de LiquidAI. La etiqueta custom_code indica que el repositorio probablemente incluye módulos personalizados para cargar la arquitectura en MLX. La cuantización aplicada es NVFP4 (4 bits por peso, formato de punto flotante de precisión reducida), que reduce el tamaño del repositorio hasta los 2,2 GB mencionados.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el proceso de alineación (RLHF, DPO u otros) ni las innovaciones técnicas específicas de la familia LFM3 en esta ficha. La variante visual indica soporte multimodal, pero no se documentan detalles sobre el codificador de imagen, el número de tokens visuales por imagen ni el mecanismo de fusión de modalidades.

## Capacidades

- Generación de texto a partir de imagen y texto (pipeline image-text-to-text).
- Comprensión de imágenes en el contexto del prompt (capacidad vision declarada por las etiquetas).
- Conversación multimodal (etiqueta conversational).
- Inferencia local en Apple Silicon mediante MLX.
- Soporte de cuantización 4-bit NVFP4 para reducir el consumo de memoria.
- Capacidad de carga con código personalizado (custom_code) integrado en el repositorio.
- No se documentan en la información disponible capacidades de tool calling, agentes, reasoning multi-paso, matemáticas ni modo de razonamiento.

## Casos de uso

- Asistente visual local en Mac: el modelo puede describir imágenes y responder preguntas sobre ellas ejecutándose sobre MLX en un MacBook con chip Apple Silicon, sin depender de servicios en la nube.
- Aplicaciones de escritorio con privacidad: para tareas como extraer texto de capturas de pantalla o clasificar imágenes que no deben salir del equipo, la inferencia local en MLX evita el envío de datos a terceros.
- Prototipado de pipelines imagen-texto: investigadores que desarrollan pipelines de VQA o captioning pueden usar esta variante 4-bit como modelo de desarrollo rápido antes de pasar a versiones de mayor tamaño.
- Automatización de accesibilidad: generación de descripciones alternativas de imágenes en flujos editoriales, aprovechando la naturaleza multimodal del modelo y la ligereza de la cuantización de 4 bits.
- Clasificación y filtrado documental: revisión de documentos escaneados o fotografías en archivos locales sobre un solo equipo, dadas las dimensiones reducidas del repositorio (2,2 GB).
- Evaluación comparativa de cuantizaciones: caso de uso para equipos que quieran medir la degradación de calidad entre la versión NVFP4 y la versión MLX nativa, antes de decidir qué formato desplegar en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,2 GB en disco, lo que orienta a un consumo aproximado de memoria en el orden de esa cifra durante la carga, aunque no se documenta el pico de memoria en tiempo de ejecución.
- GPU recomendadas: hardware Apple Silicon compatible con MLX; no se especifican modelos concretos.
- Cabe en GPU de consumo: el formato MLX está orientado a Apple Silicon (Mac con chip M1 o posterior, presumiblemente), no a GPU NVIDIA/AMD; no disponible para tarjetas de consumo convencionales.
- Opciones de despliegue: MLX (librería declarada); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que los pesos están en formato MLX y safetensors con código personalizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Acceso |
|---|---|---|---|---|---|
| LFM3-VL-2B-NVFP4-MLX (este) | no disponible | no disponible | lfm1.0 | safetensors MLX, 4-bit NVFP4 | Restringido (gated) |
| LiquidAI/LFM3-VL-2B-NVFP4 (base) | no disponible | no disponible | lfm1.0 | safetensors NVFP4 | No disponible en esta ficha |
| Otros modelos de imagen-texto de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa con alternativas concretas; la única referencia clara es el modelo base LiquidAI/LFM3-VL-2B-NVFP4, del que este repositorio es una conversión MLX.

## Limitaciones y advertencias

- Acceso restringido: el repositorio está gated y requiere aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Licencia lfm1.0: es una licencia "other" propia de LiquidAI; conviene revisar sus términos antes de cualquier uso comercial o redistribución.
- Falta de documentación: la model card no aporta información sobre idiomas, contexto, datos de entrenamiento ni rendimiento, lo que dificulta evaluar su calidad de forma objetiva.
- Se trata de un repositorio de terceros (balllvin), no oficial de LiquidAI; la conversión a MLX y la cuantización pueden introducir diferencias de calidad respecto al modelo original.
- Popularidad mínima: 2 descargas y 0 likes en el momento de redactar esta ficha, lo que reduce la evidencia pública sobre su funcionamiento en producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables a cualquier modelo generativo multimodal de este tamaño.
- Código personalizado (custom_code): la carga del modelo puede requerir ejecutar código del repositorio, con los riesgos de seguridad asociados.
- Restricciones de hardware: al estar en formato MLX, no es directamente desplegable en GPU NVIDIA mediante las herramientas habituales (vLLM, TGI); requeriría reconversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/balllvin/LFM3-VL-2B-NVFP4-MLX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B-NVFP4
- Framework MLX: no disponible en la información suministrada
- Licencia LFM1.0: no disponible en la información suministrada
