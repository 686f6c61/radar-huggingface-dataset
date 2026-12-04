# FastFlowLM/MiniCPM-V-4.7-1B-Q80-NPU2

## Resumen

MiniCPM-V 4.7 es la última iteración de la familia MiniCPM-V de modelos multimodales (imagen-texto) desarrollada por OpenBMB. Esta variante concreta, publicada por FastFlowLM, es una versión cuantizada a Q80 (8 bits) del modelo de 1B parámetros, empaquetada específicamente para ejecución en NPU (unidades de procesamiento neuronal) en dispositivos de borde. El modelo resuelve el problema de llevar comprensión visual de calidad a hardware con recursos limitados: móviles, tablets y placas embebidas.

La arquitectura se basa en la técnica de compresión temprana intra-ViT de LLaVA-UHD v4, que reduce los tokens visuales dentro del propio codificador de visión antes de pasarlos al modelo de lenguaje, disminuyendo el coste computacional en las capas posteriores. Además, soporta compresión de tokens visuales mixta 4x/16x, lo que permite al desarrollador elegir entre mayor detalle visual o menor latencia según la tarea.

Es relevante ahora porque representa un punto en la frontera de Pareto entre rendimiento y eficiencia: según la model card, supera sustancialmente a Qwen3.5 0.8B tanto en puntuación global como en eficiencia de inferencia en modo Instruct. El soporte day-0 para plataformas de chips de Rockchip, Houmo, Intel, AMD y Arm, junto con iOS, Android y HarmonyOS, lo posiciona como una opción práctica para despliegue multimodal on-device.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador visual ViT con compresión temprana intra-ViT + modelo de lenguaje) |
| Parámetros totales | 1B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q80 (8 bits, esta variante); GGUF, BNB, AWQ, GPTQ y FP8 en otras variantes de la familia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2.5 GB, librería transformers); variantes GGUF disponibles en la familia |
| Pipeline | image-text-to-text |
| Tamaño del repo | 2.5 GB |
| Plataformas de despliegue | iOS, Android, HarmonyOS, NPU (Rockchip, Houmo, Intel, AMD, Arm) |

## Arquitectura y entrenamiento

MiniCPM-V 4.7 emplea una arquitectura multimodal compuesta por un codificador visual y un modelo de lenguaje. La innovación clave es la compresión temprana intra-ViT heredada de LLaVA-UHD v4: los tokens visuales se comprimen dentro del propio codificador de visión, de modo que las capas posteriores del encoder procesan menos tokens, reduciendo el coste computacional. Adicionalmente, soporta compresión de tokens visuales mixta 4x/16x, un mecanismo que permite ajustar el equilibrio entre detalle visual y coste de inferencia según la tarea.

El modelo está diseñado para comprensión de imagen única, múltiples imágenes y vídeo. La model card menciona el uso de Self-Replay Fine-Tuning (SRFT), un enfoque de ajuste fino que permite extender capacidades a bajo coste reduciendo el olvido de capacidades previas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Esta variante concreta (Q80-NPU2) es una cuantización a 8 bits empaquetada por FastFlowLM para ejecución en NPU.

## Capacidades

- Comprensión de imagen única: descripción, respuesta a preguntas visuales y extracción de información de imágenes.
- Comprensión de múltiples imágenes: razonamiento conjunto sobre varias imágenes en una misma conversación.
- Comprensión de vídeo: análisis de contenido audiovisual (la decodificación de vídeo en Transformers requiere torchcodec).
- Conversación multimodal multi-turno.
- Parsing y verificación OCR: la familia incluye MiniCPM-OCR 1.0 (basado en MiniCPM-V 4.6), con resultados SOTA en Real5-OmniDocBench y OCRBench v2.
- Compresión visual ajustable: modo 4x/16x para equilibrar detalle y coste.
- Despliegue on-device: ejecución en móviles, tablets y NPU de borde.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia visual en móvil: el modelo se ejecuta directamente en iOS, Android o HarmonyOS, permitiendo descripción de escenas, lectura de documentos y respuesta a preguntas sobre fotos sin enviar datos a la nube, gracias a su tamaño de 1B y cuantización Q80.
- Digitalización de documentos en el dispositivo: con capacidades OCR (la familia MiniCPM-OCR alcanza SOTA en OCRBench v2), puede extraer texto de facturas, tickets o formularios capturados con la cámara del teléfono.
- Accesibilidad para personas con discapacidad visual: descripción de imágenes en tiempo real en hardware de borde, con la ventaja de privacidad y baja latencia del procesamiento local.
- Inspección visual en industria embebida: despliegue en placas con NPU (Rockchip, Houmo, Intel, AMD, Arm) para verificar productos o detectar anomalías en líneas de producción, usando la compresión 16x para reducir latencia cuando el detalle fino no es crítico.
- Análisis de vídeo en vigilancia local: procesamiento de flujos de vídeo en dispositivos de borde sin depender de conectividad, aprovechando la comprensión de vídeo del modelo.
- Asistente de estudio multimodal: el usuario fotografía un problema o diagrama y el modelo lo explica, ejecutándose en tablet o portátil con NPU integrada.
- Verificación de resultados OCR: combinado con MiniCPM-OCR Jev, el modelo puede comprobar la corrección de transcripciones en pipelines de digitalización documental.

## Benchmarks y rendimiento

La model card incluye gráficas comparativas (frontera de Pareto rendimiento-eficiencia y comparación global en modo Instruct) pero no publica valores numéricos de benchmarks como MMLU, HumanEval o GSM8K en el texto disponible. Según la información textual, la variante 1B en modo Instruct "supera sustancialmente a Qwen3.5 0.8B tanto en puntuación global como en eficiencia de inferencia".

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repo pesa 2.5 GB; la cuantización Q80 (8 bits) de un modelo de 1B requiere aproximadamente 1-1.5 GB para los pesos, más overhead del codificador visual y del runtime.
- GPU recomendadas: no disponible. El modelo está orientado a NPU y dispositivos de borde más que a GPU de datacenter.
- Cabe en GPU de consumo: sí, con holgura, dado el tamaño de 1B parámetros; cualquier GPU con 2-4 GB de VRAM libre debería poder ejecutarlo en precisión reducida.
- Opciones de despliegue: Transformers (>=5.18.0 con torchvision y torchcodec), SGLang, vLLM, llama.cpp, Ollama; esta variante Q80-NPU2 está empaquetada para NPU.
- Plataformas de chip soportadas: Rockchip, Houmo, Intel, AMD, Arm; sistemas iOS, Android y HarmonyOS.
- Latencia y throughput: no disponible en cifras concretas; la model card afirma ventaja en eficiencia de inferencia frente a Qwen3.5 0.8B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue on-device | Notas |
|---|---|---|---|---|---|
| MiniCPM-V 4.7 1B (esta ficha) | 1B | no disponible | Apache 2.0 | Sí (iOS, Android, HarmonyOS, NPU) | Supera a Qwen3.5 0.8B en puntuación global y eficiencia según el autor |
| Qwen3.5 0.8B | 0.8B | no disponible | no disponible | no disponible | Referencia de comparación citada en la model card |
| MiniCPM-V 4.6 | no disponible | no disponible | no disponible | no disponible | Generación anterior; base de MiniCPM-OCR 1.0 |

No se dispone de datos numéricos de benchmarks para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La cuantización Q80 a 8 bits puede introducir una ligera degradación de precisión frente a los pesos originales en FP16/BF16; conviene validar en la tarea concreta.
- Esta variante está empaquetada específicamente para NPU (NPU2), por lo que su ejecución óptima depende del hardware y runtime de FastFlowLM; en GPU estándar puede requerir la variante original de OpenBMB.
- Riesgo de alucinación inherente a los modelos de lenguaje de pequeño tamaño; en tareas de OCR o extracción de datos conviene verificar con un segundo modelo (como MiniCPM-OCR Jev).
- No se especifican los idiomas soportados ni el rendimiento por idioma; el soporte multilingüe no está garantizado.
- No se detalla la longitud de contexto, lo que limita la planificación de cargas con documentos largos o vídeos extensos.
- Sesgos conocidos: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los componentes derivados (codificador visual, datasets) si se redistribuye.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validación comunitaria amplia.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/FastFlowLM/MiniCPM-V-4.7-1B-Q80-NPU2
- Repositorio GitHub MiniCPM-V: https://github.com/openbmb/MiniCPM-V
- Documentación MiniCPM-V 4.7: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/minicpm_v4dot7_en.md
- Documentación de despliegue: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/deployment_en.md
- API: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/api.md
- Demo en vivo: https://huggingface.co/spaces/openbmb/MiniCPM-V-4.7-Demo
- Cookbook: https://github.com/OpenSQZ/MiniCPM-V-CookBook
- MiniCPM-OCR: https://github.com/OpenBMB/MiniCPM-OCR
- LLaVA-UHD v4: https://github.com/THUMAI-Lab/LLaVA-UHD-v4
- Blog Self-Replay Fine-Tuning: https://openbmb.cn/en/blog/self-replay-fine-tuning
- Variante DSpark: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-DSpark
