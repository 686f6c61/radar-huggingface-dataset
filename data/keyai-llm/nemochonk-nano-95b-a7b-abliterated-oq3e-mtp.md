# KeyAI-LLM/NemoChonk-Nano-95B-A7B-Abliterated-oQ3e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Abliterated-oQ3e-mtp es una cuantización agresiva en formato `oQ3e` del modelo kitaniai/NemoChonk-Nano-95B-A7B-Abliterated, que a su vez deriva de mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de mezcla de expertos (MoE) multimodal entrenado conjuntamente por Mistral AI y NVIDIA. El modelo original cuenta con 95,2B parámetros totales y 6,7B activos por token, con una ventana de contexto de hasta 1.000.000 de tokens y soporte de entrada de texto e imagen.

Esta versión concreta, publicada por KeyAI-LLM, aplica cuantización de ~3,0 bits por peso equivalente con calibración consciente de valores atípicos y conserva la cabeza nativa de predicción multitoken (MTP) de 3 tokens, lo que reduce el peso a ~45-46 GB y permite ejecutar el modelo en Macs con 64 GB de memoria unificada. El modelo ha sido "abliterado" (eliminación de direcciones de rechazo mediante ortogonalización de rango 6), lo que reduce la tasa de rechazo de 100% a 1,6% en conjuntos de evaluación dañinos, manteniendo el razonamiento matemático (GSM8K 97,1% frente a 98,7% del abliterado sin cuantizar).

Es relevante ahora porque demuestra que un MoE de 95B con contexto de 1M y capacidades multimodales puede ejecutarse en hardware de consumo Apple Silicon con memoria unificada de 64 GB, gracias a la combinación de cuantización agresiva y decodificación especulativa nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (72 subcapas, 512 expertos enrutados top-10 + 1 experto compartido, MoE con atajos, híbrido de atención lineal GDP) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B por token |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | oQ3e (~3,0 bits por peso equivalente, calibración consciente de valores atípicos); existe también oQ3.5e-mtp y FP8/MXFP4 en el modelo base |
| Idiomas soportados | ~50 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | MLX (optimizado para Apple Silicon; librería mlx) |
| Tokenizador | n4-v6 (~262k de vocabulario) |
| Modalidades | Multimodal: texto + imagen de entrada, texto de salida |
| Esfuerzo de razonamiento | Bajo / Alto / Máximo (por defecto: Alto) |
| Modelo base | kitaniai/NemoChonk-Nano-95B-A7B-Abliterated (cuantizado) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 72 subcapas, 512 expertos enrutados con selección top-10 más un experto compartido, y un diseño híbrido que combina atención lineal GDP (GDP linear-attention) con mecanismos de atajos MoE. El modelo base fue preentrenado conjuntamente por Mistral AI y NVIDIA a través de la Nemotron Coalition. La variante "Abliterated" aplica una ortogonalización de rango 6 sobre las proyecciones del flujo residual para eliminar las direcciones de rechazo tanto en tokens de prompt como de razonamiento, reduciendo la tasa de rechazo del 100% al 1,6% en conjuntos de evaluación reservados sin pérdida medible en capacidad de razonamiento (GSM8K 98,7% frente a 97,3% del base).

La cuantización `oQ3e` reduce el peso a ~45-46 GB mediante una cuantización agresiva de baja precisión (~3,0 bits por peso equivalente) con calibración consciente de valores atípicos, preservando el razonamiento complejo. Se conserva íntegra la cabeza nativa de Predicción Multitoken (MTP) de 3 tokens, que predice múltiples tokens por pasada hacia adelante y ofrece una aceleración de 2,0x-2,5x en generación real mediante decodificación especulativa nativa. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (bajo, alto, máximo; por defecto alto).
- Razonamiento matemático sólido (GSM8K 97,1% en esta cuantización).
- Comprensión multimodal: entrada de imagen y texto, salida de texto (pipeline image-text-to-text).
- Soporte multilingüe nativo en ~50 idiomas, incluyendo español, inglés, francés, alemán, chino, japonés, árabe, hindi y muchos más.
- Decodificación especulativa nativa mediante MTP de 3 tokens, con aceleración de 2,0x-2,5x.
- Contexto extenso de hasta 1.000.000 de tokens, adecuado para tareas de largo alcance.
- Modelo "uncensored" / abliterated: tasa de rechazo de 1,6% en evaluaciones dañinas, lo que permite respuestas sin filtros de seguridad convencionales.
- No se menciona explícitamente soporte de tool calling o function calling en la información disponible.
- No se menciona explícitamente soporte de agentes o razonamiento multi-paso en la información disponible.

## Casos de uso

- Análisis de documentos extensos con contexto de 1M de tokens: el modelo puede procesar libros completos, expedientes legales o repositorios de código en una sola pasada gracias a su ventana de contexto de hasta 1.000.000 de tokens, sin necesidad de fragmentación.
- Asistente multimodal en Apple Silicon: con entrada de imagen y texto, puede describir imágenes, extraer información de capturas o diagramas y responder preguntas sobre ellas, ejecutándose localmente en Macs de 64 GB o más.
- Razonamiento matemático y resolución de problemas: con GSM8K de 97,1%, es adecuado para tutoría matemática, verificación de cálculos y generación de explicaciones paso a paso con esfuerzo de razonamiento alto o máximo.
- Generación de contenido multilingüe: con ~50 idiomas soportados, puede redactar, traducir y adaptar contenido para mercados internacionales sin modelos adicionales.
- Investigación sobre alineación y seguridad: al ser un modelo abliterated con tasa de rechazo de 1,6%, es útil para estudiar comportamientos sin filtros, evaluar sesgos y analizar direcciones de rechazo en modelos MoE.
- Despliegue local en entornos con requisitos de privacidad: al ejecutarse íntegramente en Apple Silicon con oMLX, permite procesar datos sensibles sin enviarlos a la nube, cumpliendo requisitos de soberanía de datos.
- Prototipado de aplicaciones de razonamiento con decodificación especulativa: la cabeza MTP de 3 tokens permite obtener respuestas más rápidas en aplicaciones interactivas donde la latencia es crítica.

## Benchmarks y rendimiento

| Metrica / Benchmark | NemoChonk Nano Base | NemoChonk Abliterated | oQ3.5e-mtp | oQ3e-mtp (esta versión) | Delta (vs. Abliterated) |
|---|---|---|---|---|---|
| Tasa de rechazo (evaluación dañina) | 100% | 1,6% | 1,6% | 1,6% | Intacta |
| GSM8K (razonamiento, esfuerzo bajo) | 97,3% | 98,7% | 97,9% | 97,1% | -1,6% |
| Perplejidad (WikiText-2, contexto 4k) | 5,12 | 5,14 | 5,31 | 5,48 | +0,34 PPL |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: ~48-52 GB con contexto corto para oQ3e-mtp (pesos de ~45-46 GB). Para oQ3.5e-mtp: ~56-60 GB. Para FP8/MXFP4: ~75-80 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o más (M1, M2, M3, M4 Max y Ultra, hasta 512 GB); 1x H100 (80 GB) para el formato FP8/MXFP4.
- Cabe en GPU de consumo: sí, en Macs Apple Silicon con 64 GB de memoria unificada (ajuste cómodo con margen para KV-cache). No se indica compatibilidad con GPUs NVIDIA de consumo en la información disponible.
- Opciones de despliegue: oMLX (optimizado para Apple Silicon, comando `omlx serve --model-dir /path/to/models`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: aceleración de 2,0x-2,5x en generación real gracias a la decodificación especulativa MTP de 3 tokens. No se proporcionan cifras absolutas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Abliterated-oQ3e-mtp (este) | 95,2B / 6,7B | 1.000.000 | 97,1% | mistral-5-ecosystem-open-weight-license | Hugging Face (MLX) |
| NemoChonk-Nano-95B-A7B-Abliterated (oQ3.5e-mtp) | 95,2B / 6,7B | 1.000.000 | 97,9% | mistral-5-ecosystem-open-weight-license | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview (base, FP8/MXFP4) | 95,2B / 6,7B | 1.000.000 | 97,3% | mistral-5-ecosystem-open-weight-license | Hugging Face |
| NemoChonk-Nano-95B-A7B-Abliterated (sin cuantizar) | 95,2B / 6,7B | 1.000.000 | 98,7% | mistral-5-ecosystem-open-weight-license | Hugging Face |

No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo es "abliterated" / uncensored: la tasa de rechazo es de 1,6%, lo que significa que puede generar contenido dañino o inapropiado sin filtros de seguridad convencionales. No es adecuado para aplicaciones orientadas al público sin capas de moderación adicionales.
- La cuantización oQ3e introduce una degradación medible: GSM8K baja 1,6 puntos porcentuales (de 98,7% a 97,1%) y la perplejidad en WikiText-2 aumenta 0,34 (de 5,14 a 5,48) respecto al modelo abliterated sin cuantizar.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación en la información disponible; como todo modelo de lenguaje, existe riesgo inherente.
- Limitaciones de contexto: aunque la ventana es de 1.000.000 de tokens, el rendimiento en contextos muy largos no está cuantificado en la información disponible, y el uso de contexto extenso incrementa el consumo de memoria KV-cache.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license ("other") puede imponer condiciones específicas para uso comercial; es necesario revisar el archivo LICENSE.md del repositorio antes de desplegar en producción.
- El formato de pesos es MLX, específico para Apple Silicon; no es directamente compatible con ecosistemas CUDA sin conversión.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica que es un lanzamiento muy reciente y sin validación comunitaria extensa.
- No se menciona soporte explícito de tool calling ni de agentes en la información disponible, lo que limita su uso directo en pipelines de automatización que requieran estas capacidades sin capas adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/KeyAI-LLM/NemoChonk-Nano-95B-A7B-Abliterated-oQ3e-mtp
- Modelo base (abliterated): https://huggingface.co/kitaniai/NemoChonk-Nano-95B-A7B-Abliterated
- Modelo original (preview): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
