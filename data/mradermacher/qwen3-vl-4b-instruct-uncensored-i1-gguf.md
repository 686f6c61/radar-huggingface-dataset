# mradermacher/Qwen3-VL-4B-Instruct-Uncensored-i1-GGUF

## Resumen

Qwen3-VL-4B-Instruct-Uncensored-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo multimodal Felldude/Qwen3-VL-4B-Instruct-Uncensored, una variante "uncensored" (sin los filtros de rechazo habituales) del modelo Qwen3-VL de 4B parametros de la familia Qwen de Alibaba. El modelo base es un modelo vision-lenguaje (VLM) capaz de procesar imagenes y texto para tareas de image-to-text y conversacion multimodal.

El modelo cuenta con 4.022.468.096 parametros en pesos completos y esta orientado a la generacion de texto e interpretacion de imagenes en ingles. La relevancia de esta publicacion radica en que ofrece variantes cuantizadas con tecnicas de imatrix (importancia matricial) que permiten ejecutar un VLM de 4B en hardware consumer, desde GPUs de gama media hasta CPU, con tamanos que van desde 1,2 GB (IQ1_S) hasta aproximadamente 3,0 GB (Q5_K_M).

La licencia declarada es Apache 2.0, lo que facilita su uso comercial, aunque el modelo es una modificacion derivada de Qwen3-VL y su comportamiento "uncensored" implica que no ha pasado por los mismos procesos de alineacion de seguridad que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), familia Qwen3-VL |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M (mas variantes static en repositorio separado) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (imatrix/i1), con fichero imatrix separado para crear cuantizaciones propias; mmproj en repositorio static |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3-VL, una arquitectura transformer multimodal disenada para procesar entradas de imagen y texto y generar respuestas textuales (image-to-text). El modelo tiene aproximadamente 4.022 millones de parametros en pesos completos. La variante "Instruct-Uncensored" implica que el modelo ha sido ajustado por instrucciones y posteriormente modificado para eliminar o reducir los mecanismos de rechazo de contenido, algo que debe tenerse en cuenta en despliegues en produccion.

Las cuantizaciones i1-GGUF de mradermacher emplean ficheros imatrix (matrices de importancia) para mejorar la calidad de las cuantizaciones de baja precision, especialmente en rangos IQ (IQ1 a IQ4). El autor proporciona tambien un fichero imatrix independiente (0,1 GB) para que los usuarios puedan generar sus propias cuantizaciones. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multimodal (entrada de imagen y texto, salida de texto).
- Interpretacion de imagenes (image-to-text): descripcion, respuesta a preguntas sobre imagenes y extraccion de informacion visual.
- Razonamiento y generacion de codigo: capacidades heredadas de la familia Qwen3-VL.
- Capacidades multilingues limitadas: el modelo declara unicamente ingles ("en") en sus metadatos.
- Comportamiento "uncensored": el modelo ha sido modificado para reducir los rechazos de contenido, lo que amplia el rango de respuestas pero elimina las salvaguardas de alineacion del modelo original.
- Soporte de tool calling y agentes: no confirmado en la informacion proporcionada para esta variante concreta.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar capturas de pantalla, fotos de productos o documentos escaneados enviados por el usuario y responder en texto, aprovechando su capacidad image-to-text y su tamano reducido para despliegue en servidores modestos.
- Analisis de imagenes en local: gracias a las cuantizaciones GGUF de 1,2 a 3,0 GB, puede ejecutarse en portatiles o equipos sin GPU dedicada para tareas de descripcion de imagenes y extraccion de texto de capturas.
- Prototipado rapido de aplicaciones VLM: investigadores pueden probar pipelines de vision-lenguaje con llama.cpp u Ollama sin necesidad de infraestructura de GPU de gran memoria.
- Generacion de codigo asistida por imagenes: el modelo puede recibir capturas de interfaces o diagramas y generar codigo o explicaciones, util en entornos de desarrollo con recursos limitados.
- Procesamiento de documentos y formularios: extraccion de campos y descripcion de contenido a partir de imagenes de documentos, con la ventaja de que las cuantizaciones bajas permiten ejecucion en CPU.
- Investigacion sobre alineacion y seguridad: la variante "uncensored" es util como objeto de estudio para analizar diferencias de comportamiento frente al modelo Qwen3-VL original en tareas de rechazo de contenido.
- Despliegue en edge computing: las variantes IQ2/IQ3 (1,3 a 2,3 GB) permiten ejecutar un VLM en dispositivos con poca memoria, como Raspberry Pi o mini-PCs, para tareas basicas de image-to-text.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): aproximadamente 1,2 GB para i1-IQ1_S, 2,5 GB para i1-Q4_K_S, 2,6 GB para i1-Q4_K_M y 3,0 GB para i1-Q5_K_M, mas el margen para el contexto y el proyector multimodal (mmproj).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) puede ejecutar las cuantizaciones Q4 y superiores; GPUs de datacenter (A100, H100) no son necesarias para un modelo de 4B.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM usando cuantizaciones Q4; las variantes IQ2/IQ3 caben incluso en GPUs de 2-3 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el repositorio incluye ficheros mmproj en el repositorio static para el soporte de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-Uncensored-i1-GGUF (este) | 4,02B | no disponible | apache-2.0 | GGUF (i1) | Variante uncensored, solo ingles, cuantizaciones imatrix |
| Qwen3-VL-4B-Instruct (original) | 4B | no disponible | apache-2.0 | safetensors/GGUF | Version alineada con filtros de seguridad |
| Otros VLM de ~4B (p. ej. familia LLaVA o PaliGemma) | ~3-4B | no disponible | variable | safetensors/GGUF | Alternativas multimodales de tamano similar; datos concretos no disponibles en la informacion proporcionada |

La comparativa detallada con benchmarks no esta disponible en la informacion proporcionada. La principal diferencia frente al Qwen3-VL-4B-Instruct original es la eliminacion de filtros de rechazo y la disponibilidad de cuantizaciones imatrix de mradermacher.

## Limitaciones y advertencias

- Sesgos conocidos: al ser una variante "uncensored", el modelo puede generar contenido que el Qwen3-VL original rechazaria; no se han documentado sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de 4B y acentuado en cuantizaciones de muy baja precision (IQ1, IQ2), donde la calidad se degrada notablemente.
- Limitaciones de contexto o idioma: el modelo declara unicamente ingles; el contexto maximo no esta disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3-VL y de una modificacion "uncensored" cuyos terminos de redistribucion conviene verificar en el repositorio base (Felldude/Qwen3-VL-4B-Instruct-Uncensored).
- Caveats para produccion: la ausencia de salvaguardas de contenido implica que no es adecuado para aplicaciones orientadas al publico sin una capa adicional de moderacion; las cuantizaciones IQ1/IQ2 no se recomiendan para tareas que requieran precision; el soporte multimodal requiere descargar los ficheros mmproj del repositorio static.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3-VL-4B-Instruct-Uncensored-i1-GGUF
- Repositorio static (cuantizaciones estaticas y mmproj): https://huggingface.co/mradermacher/Qwen3-VL-4B-Instruct-Uncensored-GGUF
- Modelo base: https://huggingface.co/Felldude/Qwen3-VL-4B-Instruct-Uncensored
- Pagina de resumen del modelo: https://hf.tst.eu/model#Qwen3-VL-4B-Instruct-Uncensored-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
