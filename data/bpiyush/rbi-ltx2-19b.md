# bpiyush/RBI-LTX2-19B

## Resumen

RBI-LTX2-19B es un adaptador IC-LoRA de 654 MB entrenado sobre el modelo de generación de vídeo LTX-2 19B de Lightricks, publicado por Piyush Bagad, Makarand Tapaswi y Andrew Zisserman (Universidad de Oxford y IIIT Hyderabad) en el marco del trabajo "Recognition-by-Imagination: A Generative Approach to Form-from-Motion". El adaptador convierte vídeos de keypoints corporales tipo Johansson (puntos blancos sobre fondo negro que codifican el movimiento de una persona) en vídeo RGB generado, es decir, "imagina" una realización visual plausible del movimiento descrito por los puntos.

La relevancia del modelo es metodológica: propone abordar el reconocimiento de acciones desde la generación (form-from-motion generativo) en lugar de la clasificación discriminativa clásica, y sirve como herramienta para estudiar si los modelos generativos de vídeo capturan la estructura temporal del movimiento humano. El adaptador tiene rango 64, se entrenó durante 3.000 pasos sobre el split NTU14K (14.082 pares RGB-keypoint de NTU) y se distribuye bajo la licencia LTX-2 Community. No es un modelo autónomo: requiere el base LTX-2 destilado y el codificador de texto Gemma 3 12B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (IC-LoRA) sobre el transformer de difusión de vídeo LTX-2 19B |
| Parametros totales | No disponible para el adaptador (654.443.424 bytes en bfloat16, aproximadamente 327 M parametros); el base LTX-2 tiene 19B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitud temporal en buckets de 33, 49, 65, 81, 97 y 121 frames) |
| Tipos de cuantizacion | bfloat16 (adaptador); el base LTX-2 destilado se usa segun su receta oficial |
| Idiomas soportados | Ingles (prompt fijo en ingles) |
| Licencia | LTX-2 Community License (derivada de LTX-2) |
| Formato de pesos | safetensors (`rbi-ntu14k-step3000.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un IC-LoRA de rango 64 y alpha 64 con `reference_downscale_factor=1`, aplicado sobre el transformer de LTX-2 19B. Se entrenó sobre el base de desarrollo (`ltx-2-19b-dev.safetensors`) con learning rate 0,0002, batch size 1, acumulación de gradientes 4, muestreo de timesteps shifted-logit-normal y 3.000 pasos de optimizador. Los latentes se generan con el VAE del base destilado y se organizan en buckets temporales de 33, 49, 65, 81, 97 y 121 frames.

Los datos de entrenamiento provienen del split NTU14K (14.082 pares RGB-keypoint seleccionados de NTU RGB antes de los filtros de preprocesado). El RGB se recorta con la unión fija de todas las personas detectadas a lo largo del vídeo y se letterboxea a 480 × 832 antes de la extracción de keypoints con DWPose. Los keypoints corporales se renderizan como puntos blancos de radio 6, sin caras, manos, huesos, colores ni tracking temporal. La inferencia se realiza intencionadamente con los pesos destilados (`ltx-2-19b-distilled.safetensors`) y un schedule destilado de ocho pasos, seed 42, solo etapa uno, sin audio y fuerza de referencia 1.

## Capacidades

- Generación de vídeo RGB a partir de vídeos de keypoints corporales (form-from-motion generativo).
- Conversión de entradas tipo Johansson (puntos blancos sobre negro) en una realización visual plausible del movimiento.
- Reconocimiento de acciones por imaginación: el vídeo generado puede usarse como representación intermedia para clasificación o análisis.
- Condicionamiento por prompt de texto fijo en inglés ("Observe the provided body keypoints and imagine a person(s) naturally performing the depicted movement. Full body visible, bright lightning, static camera.").
- Soporte de resolución 480 × 832 (ancho × alto) por defecto, con recorte y centrado automático de la entrada.
- Manejo de vídeos de longitud variable mediante padding temporal al siguiente `8k+1` y recorte del padding en la salida.
- No soporta audio en la receta de publicación.
- No incluye tool calling, function calling ni modo de razonamiento explícito (es un modelo generativo de vídeo, no un LLM).

## Casos de uso

- Investigación en percepción biológica del movimiento: generar vídeos RGB realistas a partir de estímulos de point-light permite comparar la respuesta de modelos generativos y discriminativos frente a la percepción humana del movimiento.
- Protocolo NTU525 de acciones vistas: usar el adaptador para generar realizaciones visuales de las clases de acción vistas durante el entrenamiento y evaluar la fidelidad del movimiento generado.
- Aumento de datos para reconocimiento de acciones: sintetizar vídeos RGB plausibles a partir de keypoints anotados para ampliar datasets de entrenamiento de clasificadores de acción.
- Estudio de sesgos y alucinación en modelos generativos de vídeo: analizar qué apariencia, entorno y contexto inventa el modelo cuando solo recibe la traza de movimiento.
- Evaluación cualitativa con estímulos SpookyBench: emplear el adaptador para generar respuestas visuales a estímulos de movimiento puro y estudiar la sensibilidad temporal de modelos de vídeo-lenguaje.
- Docencia y divulgación: producir visualizaciones didácticas de movimientos humanos a partir de capturas de pose (por ejemplo, con DWPose) para explicar técnicas de form-from-motion.
- Línea base para comparativas de adaptadores: servir como referencia reproducible (seed 42, prompt fijo, ocho pasos) en experimentos que comparen adaptadores LoRA sobre LTX-2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las pruebas de humo de la publicación no añaden afirmaciones cuantitativas de benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; el adaptador ocupa 654 MB en disco y el base LTX-2 19B destilado más el codificador Gemma 3 12B dominan el consumo. Las mediciones de memoria citadas en la model card corresponden a pruebas antiguas a 256 × 416 y no describen el nuevo tamaño por defecto de 480 × 832.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del base (19B) y el codificador de texto (12B), se requiere una GPU de gama alta con suficiente VRAM para cargar ambos modelos.
- Cabe en GPU de consumo: no disponible; no se especifica en la model card.
- Opciones de despliegue: código oficial `python -m rbi.download` y `python -m rbi.infer` del repositorio `bpiyush/rbi`; la receta usa el pipeline de LTX-2 con VAE en configuración tiled por defecto. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la receta usa un schedule destilado de ocho pasos, seed 42 y solo etapa uno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / longitud | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RBI-LTX2-19B (este) | Adaptador de ~327 M sobre base de 19B | Buckets de 33 a 121 frames | Keypoints a vídeo RGB (form-from-motion) | LTX-2 Community | Hugging Face, repo `bpiyush/rbi` |
| LTX-2 19B (Lightricks) | 19B | No disponible | Generación de vídeo texto-a-vídeo y vídeo-a-vídeo | LTX-2 Community | Hugging Face (`Lightricks/LTX-2`) |
| Otros adaptadores LoRA sobre LTX-2 | No disponible | No disponible | Distintas tareas de vídeo | Segun el base | No disponible en la información proporcionada |

No se han identificado en la información proporcionada otros adaptadores comparables de keypoints a vídeo RGB; la comparativa se limita al modelo base y a la categoría genérica de LoRA sobre LTX-2.

## Limitaciones y advertencias

- El adaptador no es un modelo completo: requiere el base LTX-2 destilado y el codificador Gemma 3 12B (cuyo acceso puede exigir aceptar sus términos).
- La salida RGB es una realización imaginada del movimiento, no una reconstrucción de la apariencia real de la persona ni del entorno original.
- El adaptador se entrenó sobre el split NTU14K y es válido para el protocolo NTU525 de acciones vistas; no es el checkpoint para el protocolo de acciones no vistas NTU250 (que requiere el split NTU7K).
- Solo admite prompts en inglés y la receta fija un prompt concreto; no se documenta flexibilidad de prompt.
- No soporta audio en la receta de publicación.
- La etapa opcional de sobremuestreo (segunda etapa) no forma parte de la receta publicada.
- La licencia LTX-2 Community impone restricciones de uso que deben revisarse en el archivo `LICENSE` antes de cualquier uso comercial.
- Riesgo de alucinación visual: al generar apariencia y escena a partir de puntos, el modelo puede inventar detalles no presentes en la entrada.
- Los datos de benchmark y de requisitos de hardware a resolución completa no están publicados; las mediciones de memoria existentes corresponden a resoluciones menores (256 × 416).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bpiyush/RBI-LTX2-19B
- Modelo base: https://huggingface.co/Lightricks/LTX-2
- Codificador de texto: https://huggingface.co/google/gemma-3-12b-it-qat-q4_0-unquantized
- Página del proyecto: https://bpiyush.github.io/johansson/
- Dataset JohanssonBench: https://huggingface.co/datasets/bpiyush/johanssonbench
- Repositorio de código: https://github.com/bpiyush/rbi
- Paper relacionado (Kadambi et al., 2025): https://arxiv.org/abs/2509.23517
- Paper relacionado (Upadhyay et al., CVPR 2026): https://arxiv.org/abs/2505.24867
- Página del proyecto Time Blindness: https://timeblindness.github.io/
