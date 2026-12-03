# mradermacher/Liquid-Fusion-VL-2B-i1-GGUF

## Resumen

Liquid-Fusion-VL-2B-i1-GGUF es la versión cuantizada en formato GGUF del modelo vision-language Liquid-Fusion-VL-2B, publicada por el usuario mradermacher. Se trata de una familia de cuantizaciones con imatrix (importancia matricial) generadas a partir del modelo base de adriandj3/Liquid-Fusion-VL-2B, que a su vez deriva de la arquitectura Liquid LFM3. El modelo combina capacidades de razonamiento, conversación, tool calling y comprensión de imágenes en un tamaño compacto de aproximadamente 1.730 millones de parámetros.

La relevancia de esta publicación reside en que permite ejecutar un VLM multimodal de 2B en hardware de consumo y en dispositivos edge mediante llama.cpp y Ollama, con cuantizaciones que van desde 0,6 GB (IQ1_S) hasta 1,5 GB (Q6_K). El modelo está orientado a casos de uso de agentes GUI, computer-use y grounding visual, además de soportar 17 idiomas.

Este repositorio concreto contiene únicamente los pesos cuantizados en GGUF; los ficheros mmproj necesarios para el procesamiento de imágenes se encuentran en el repositorio estático del mismo autor (mradermacher/Liquid-Fusion-VL-2B-GGUF).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en Liquid LFM3 (transformer multimodal con codificador visual) |
| Parametros totales | 1.728.801.600 (1,73 B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (17 idiomas) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Liquid-Fusion-VL-2B es un modelo de fusión (model-merge) construido sobre la familia Liquid LFM3, con arquitectura de transformer multimodal que integra un codificador visual para tareas image-text-to-text. Según las etiquetas de la model card, incorpora técnicas de destilación de conocimiento y destilación on-policy, así como entrenamiento orientado a tool calling, function calling y uso como agente GUI (computer-use, gui-grounding, screenspot).

Las cuantizaciones de este repositorio son de tipo i1 (imatrix), generadas por mradermacher a partir del modelo base en formato Hugging Face. El proceso aplica una matriz de importancia para preservar los pesos más relevantes en cuantizaciones agresivas. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes y texto (image-text-to-text) mediante codificador visual.
- Tool calling y function calling para integración con herramientas externas.
- Comportamiento como agente: razonamiento multi-paso, GUI agent y computer-use.
- GUI grounding y localización de elementos en pantalla (screenspot).
- Soporte multilingüe en 17 idiomas, incluido el español.
- Orientado a despliegue en dispositivo (on-device) y edge por su tamaño reducido.
- Capacidades de razonamiento (etiquetas think según los tags de la model card).

## Casos de uso

- Agentes de automatización de interfaz gráfica: el modelo puede localizar elementos en capturas de pantalla (gui-grounding, screenspot) y ejecutar acciones de computer-use, adecuado para automatizar tareas repetitivas en entornos de escritorio.
- Asistente multimodal en el borde: con cuantizaciones de 0,6 a 1,5 GB, puede desplegarse en dispositivos con poca VRAM para responder preguntas sobre imágenes capturadas por cámara o pantalla.
- Atención al cliente con soporte de imágenes: permite gestionar conversaciones multi-turno donde el usuario adjunta capturas o fotos, con soporte de tool calling para consultar sistemas internos.
- Integración en pipelines de CI/CD como agente de código: el soporte de function calling permite conectarlo a herramientas de build, test y despliegue para tareas de razonamiento automatizado.
- Procesamiento de documentos escaneados: al ser un VLM compacto, puede extraer información de facturas, formularios o tickets en entornos con recursos limitados.
- Prototipado rápido de aplicaciones multimodales: las múltiples cuantizaciones GGUF permiten probar el modelo en portátiles y estaciones de trabajo sin GPU dedicada mediante llama.cpp u Ollama.
- Asistentes multilingües locales: con 17 idiomas soportados, útil para aplicaciones de traducción o asistencia en dispositivos sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-0,9 GB para cuantizaciones IQ1/IQ2, 1,0-1,2 GB para IQ3/Q4, 1,3-1,5 GB para Q5/Q6. Hay que sumar el fichero mmproj del repositorio estático para el procesamiento de imágenes.
- GPU recomendadas: cualquier GPU consumer con 2 GB o más de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060, etc.); en el extremo superior, A100/H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU modernas, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base en safetensors es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Liquid-Fusion-VL-2B-i1-GGUF | 1,73 B | no disponible | lfm1.0 | GGUF | VLM con agent/GUI, 17 idiomas |
| Liquid-Fusion-VL-2B (base) | 1,73 B | no disponible | lfm1.0 | safetensors | Modelo original sin cuantizar |
| Alternativas de 2B VLM | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar con modelos alternativos concretos de la misma categoría.

## Limitaciones y advertencias

- Las cuantizaciones más agresivas (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; el propio autor las describe como "for the desperate" o "mostly desperate".
- Riesgo de alucinación inherente a modelos de 2B, especialmente en tareas de razonamiento complejo o grounding visual fino.
- La licencia lfm1.0 (other) puede imponer restricciones al uso comercial; es necesario revisar el fichero LICENSE del modelo base.
- Este repositorio no incluye los ficheros mmproj necesarios para el procesamiento de imágenes; hay que descargarlos del repositorio estático.
- No se dispone de información sobre la longitud de contexto máxima, lo que limita la planificación de aplicaciones con documentos largos.
- El rendimiento multilingüe puede ser desigual entre los 17 idiomas declarados, sin datos publicados que lo confirmen.
- Al ser un modelo de fusión (merge), puede heredar sesgos y limitaciones de los modelos constituyentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Liquid-Fusion-VL-2B-i1-GGUF
- Repositorio estático (incluye mmproj): https://huggingface.co/mradermacher/Liquid-Fusion-VL-2B-GGUF
- Modelo base: https://huggingface.co/adriandj3/Liquid-Fusion-VL-2B
- Página de descargas del autor: https://hf.tst.eu/model#Liquid-Fusion-VL-2B-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
