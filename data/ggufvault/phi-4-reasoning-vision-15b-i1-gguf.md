# ggufvault/Phi-4-reasoning-vision-15B-i1-GGUF

## Resumen

Phi-4-reasoning-vision-15B-i1-GGUF es la versión cuantizada en formato GGUF del modelo multimodal microsoft/Phi-4-reasoning-vision-15B, publicada por el usuario ggufvault. Se trata de un modelo de visión-lenguaje (pipeline image-text-to-text) de aproximadamente 15,12 B de parámetros con arquitectura Phi4ForCausalLMV (denominada phi4-siglip), que combina un codificador visual SigLIP con un decodificador de lenguaje derivado de la familia Phi-4-reasoning de Microsoft. El modelo está pensado para tareas que requieren razonamiento sobre imágenes: OCR, análisis de gráficos, matemáticas visuales, grounding de interfaz gráfica y diálogo multimodal.

La relevancia de esta publicación concreta reside en que ofrece cuantizaciones IQ4_NL e IQ4_XS generadas con llama.cpp e iMatrix (calibración ponderada con el corpus vlm_multimodal), lo que permite ejecutar un modelo multimodal de 15 B en hardware de consumo mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI. El contexto máximo es de 32.768 tokens, la licencia es MIT y el idioma declarado es únicamente inglés. El repositorio ocupa 17,7 GB e incluye los ficheros mmproj necesarios para el procesamiento de imagen.

Esta ficha describe la variante cuantizada i1-GGUF; los benchmarks y cifras de rendimiento proceden del modelo base de Microsoft, no de una evaluación independiente de las cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phi4ForCausalLMV (phi4-siglip), transformer multimodal con codificador visual SigLIP |
| Parametros totales | 15,12 B (14.659.507.200 parámetros según metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (edición i1-GGUF con iMatrix); las K-quants estáticas Q8_0, Q6_K, Q5_K_M y Q4_K_M están en un repositorio separado |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con ficheros mmproj para la torre de visión |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Phi4ForCausalLMV, una combinación de codificador visual SigLIP y decodificador de lenguaje de la familia Phi-4-reasoning. El pipeline declarado es image-text-to-text y el modelo acepta entradas de imagen y texto para generar respuestas de texto. La ventana de contexto es de 32.768 tokens y la plantilla de chat es ChatML (compatible con modo thinking y con `--jinja` en llama.cpp), con tokens de parada `<|im_end|>` y `<|im_start|>`.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base. La información disponible sobre entrenamiento se limita a la calibración de la cuantización: el corpus vlm_multimodal, compuesto por sondas de OCR, GUI y gráficos, Bartowski v5 y teknium/OpenHermes-2.5, con el perfil de protección de tensores kaggle_27b_q8. La cuantización se realizó con llama.cpp e iMatrix, un método de cuantización ponderada por importancia que protege los tensores más sensibles del modelo.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes y texto.
- Razonamiento matemático visual: resolución de problemas de matemáticas presentados en imágenes (MathVista, MathVerse, MathVision).
- OCR y comprensión de documentos: extracción y comprensión de texto en imágenes (OCRBench).
- Análisis de gráficos y diagramas: interpretación de ChartQA y figuras científicas (AI2D).
- Grounding de interfaz gráfica y computer-use: localización de elementos en pantallas (ScreenSpot-V2), orientado a agentes que operan interfaces.
- Modo thinking: la plantilla ChatML es compatible con razonamiento en cadena de pensamiento y permite forzar o desactivar el modo thinking.
- Diálogo multimodal multi-turno con contexto de hasta 32.768 tokens.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.
- Capacidades multilingües: limitadas al inglés según los metadatos.

## Casos de uso

- Digitalización y extracción de documentos: el modelo puede procesar imágenes de facturas, formularios o documentos escaneados y extraer texto estructurado gracias a sus capacidades de OCR (OCRBench 76 en el modelo base) y a su ventana de 32.768 tokens para documentos largos.
- Automatización de agentes de computer-use: con un rendimiento de 88,2 en ScreenSpot-V2, el modelo puede localizar botones, campos y elementos de interfaz en capturas de pantalla, lo que permite construir agentes que operan aplicaciones de escritorio o web.
- Análisis de gráficos financieros y científicos: la puntuación de 83,3 en ChartQA y 84,8 en AI2D lo hacen adecuado para interpretar gráficos de barras, líneas y diagramas científicos en pipelines de análisis automatizado.
- Tutoría y resolución de problemas matemáticos visuales: con 75,2 en MathVista, puede resolver ejercicios presentados como imagen, útil en plataformas educativas que reciben fotos de problemas.
- Asistente de accesibilidad: descripción de imágenes y lectura de contenido visual para usuarios con discapacidad visual, ejecutándose localmente con cuantización IQ4 en hardware de consumo.
- Despliegue local en estaciones de trabajo sin conexión: al ser GGUF con cuantización IQ4, puede integrarse en Ollama o LM Studio para prototipado y demos de aplicaciones multimodales en equipos con GPU de consumo, sin depender de APIs externas.
- Clasificación y revisión de contenido visual en pipelines internos: análisis de capturas y documentos en entornos con requisitos de privacidad, aprovechando la licencia MIT para uso comercial.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo base microsoft/Phi-4-reasoning-vision-15B antes de la cuantización, según la model card. No se han publicado evaluaciones independientes de las cuantizaciones IQ4_NL e IQ4_XS.

| Benchmark | Phi-4-reasoning-vision-15B | Force nothink | Force thinking | Kimi-VL-A3B-Instruct | gemma-3-12b-it | Qwen3-VL-8B-Instruct-32K | Qwen3-VL-32B-Instruct-32K |
|---|---|---|---|---|---|---|---|
| AI2D_TEST | 84,8 | 84,7 | 79,7 | 84,6 | 80,4 | 83 | 85 |
| ChartQA_TEST | 83,3 | 76,5 | 82,9 | 87 | 39 | 83,2 | 84 |
| HallusionBench | 64,4 | 63,1 | 63,9 | 65,2 | 65,3 | 74,1 | 74,9 |
| MathVerse_MINI | 44,9 | 43,8 | 53,1 | 41,7 | 29,8 | 57,4 | 64,2 |
| MathVision_MINI | 36,2 | 34,2 | 36,2 | 28,3 | 31,9 | 50 | 60,5 |
| MathVista_MINI | 75,2 | 68,7 | 74,1 | 67,1 | 57,4 | 76,4 | 81,8 |
| MMMU_VAL | 54,3 | 52 | 55 | 52 | 50 | 64,6 | 70,6 |
| MMStar | 64,5 | 63,3 | 63,9 | 60 | 59,4 | 69,9 | 74,3 |
| OCRBench | 76 | 75,6 | 73,7 | 86,5 | 75,3 | 90 | 88,5 |
| ScreenSpot_v2 | 88,2 | 88,3 | 88,1 | 89,8 | 3,5 | 91,5 | 93,9 |

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización IQ4_NL o IQ4_XS, el peso del modelo ocupa aproximadamente 8-9 GB; sumando la torre de visión (mmproj) y la caché KV para 32K de contexto, se recomienda un mínimo de 12 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para contexto completo a 32K; RTX 4080 o 4070 Ti (16 GB) para contexto reducido; A100 o H100 si se necesita mayor throughput o batching.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) usando IQ4_XS y contextos moderados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card. Para la torre de visión es necesario cargar el fichero mmproj correspondiente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Punto fuerte relativo |
|---|---|---|---|---|
| Phi-4-reasoning-vision-15B (este, cuantizado IQ4) | 15,12 B | 32K | MIT | Equilibrio entre tamaño y rendimiento; ScreenSpot-V2 88,2 y ChartQA 83,3 destacados en su rango |
| Qwen3-VL-8B-Instruct-32K | ~8 B | 32K | no disponible en la información | Mejor OCRBench (90) y MMMU (64,6) con menor tamaño |
| Kimi-VL-A3B-Instruct | ~3 B activos (MoE) | no disponible | no disponible en la información | OCRBench 86,5 y ChartQA 87 con menos parámetros activos |
| gemma-3-12b-it | ~12 B | no disponible | no disponible en la información | Muy bajo en ScreenSpot-V2 (3,5), sin capacidades de grounding |

El modelo de ggufvault compite dentro del segmento de 12-15 B multimodales; frente a Qwen3-VL-8B pierde en MMMU y OCRBench, pero mantiene ventaja en ChartQA y en grounding de interfaz, y ofrece licencia MIT explícita.

## Limitaciones y advertencias

- Idioma: el modelo declara soporte únicamente en inglés; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación: como todo modelo de visión-lenguaje, puede generar descripciones o extracciones de texto incorrectas, especialmente en imágenes de baja calidad o documentos densos; se recomienda verificación en flujos de producción.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Cuantización: las cuantizaciones IQ4_NL e IQ4_XS introducen pérdida de precisión respecto al modelo base; los benchmarks mostrados corresponden al modelo sin cuantizar y no garantizan el mismo rendimiento tras la cuantización.
- Licencia: MIT, permisiva para uso comercial, pero conviene revisar las condiciones del modelo base de Microsoft por si impusieran requisitos adicionales no reflejados en los metadatos.
- Restricciones de contexto: la ventana de 32.768 tokens limita el número de imágenes o la longitud de documentos procesables en una sola petición; las imágenes de alta resolución consumen muchos tokens.
- Dependencia de mmproj: el despliegue en llama.cpp requiere cargar correctamente el fichero mmproj; sin él, el modelo no procesa imágenes.
- Datos de evaluación: no hay benchmarks publicados de la versión cuantizada; las cifras proceden del modelo base.

## Enlaces

- Repositorio Hugging Face (esta cuantización): https://huggingface.co/ggufvault/Phi-4-reasoning-vision-15B-i1-GGUF
- Repositorio de K-quants estáticas: https://huggingface.co/ggufvault/Phi-4-reasoning-vision-15B-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-vision-15B
- Linaje upstream: https://huggingface.co/microsoft/Phi-4-reasoning
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
