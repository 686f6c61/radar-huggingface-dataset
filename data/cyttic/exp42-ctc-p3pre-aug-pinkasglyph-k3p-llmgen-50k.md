# cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k

## Resumen

`exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k` es un modelo de reconocimiento óptico de escritura manuscrita (OCR/HWR) desarrollado por cyttic, entrenado para leer páginas de *pinkasim* (registros manuscritos hebreos históricos, fundamentalmente de comunidades sefardíes y askenazíes de la Edad Moderna). A pesar de la etiqueta "llmgen" en su nombre y de estar alojado en Hugging Face con formato safetensors, no es un modelo de lenguaje: es un lector CTC basado en Vision Transformer que toma una imagen de página y emite una secuencia de caracteres hebreos.

El modelo forma parte de una serie de experimentos (exp42) orientada a la transcripción automática de manuscritos hebreos. Se ha entrenado desde cero sobre un conjunto sintético (`cyttic/heb-pinkasglyph-k3p-llmgen-50k`) con aumentación de datos activada, y se evalúa sobre tres páginas de desarrollo del *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019). Los resultados reportados son un CER de 0,4080 y un WER de 0,9152 en decodificación greedy, lo que sitúa al modelo en una fase piloto de investigación más que en un estado listo para producción.

Con 87,3 millones de parámetros y un repositorio de 0,3 GB, el modelo es ligero y desplegable en hardware modesto, pero su licencia MIT y su naturaleza experimental deben tenerse en cuenta: la calidad de transcripción es todavía baja y el conjunto de evaluación es muy reducido (108 líneas).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer con cabeza CTC (reconocimiento de secuencias de imagen a texto) |
| Parámetros totales | 87.279.756 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la resolución de imagen y de la longitud de secuencia CTC) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente fp32/fp16) |
| Idiomas soportados | hebreo (manuscrito histórico); no se documentan otros idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema clásico de reconocimiento de texto en imagen: un codificador tipo Vision Transformer que procesa la página o línea como una rejilla de parches visuales y una cabeza de clasificación CTC (Connectionist Temporal Classification) que alinea la secuencia visual con la secuencia de caracteres sin necesidad de segmentación explícita a nivel de carácter. El nombre del run, `vit_p3pre_aug_k3`, indica un ViT preentrenado desde cero (sin inicialización externa), con aumentación de datos activada mediante `exp42_pinkas/pinkas_augment.py`.

El entrenamiento se realizó sobre el conjunto sintético `cyttic/heb-pinkasglyph-k3p-llmgen-50k`, de 50.000 muestras generadas, con semilla 42. No se documentan en la información disponible el número de tokens de texto, la composición detallada del dataset, ni si hubo fases de ajuste fino supervisado o RLHF (no aplicable en un modelo CTC). La evaluación se hizo sobre tres páginas de desarrollo del *Pinkas Dataset* (108 líneas) con contraste estirado y decodificación greedy.

## Capacidades

- Reconocimiento de texto manuscrito hebreo en imágenes de páginas de *pinkasim* históricos.
- Transcripción de secuencias de longitud variable mediante decodificación CTC greedy.
- Procesamiento de páginas completas o líneas (según la configuración de entrada del ViT).
- Robustez parcial a variaciones de contraste, gracias al preprocesamiento de estiramiento de contraste usado en evaluación.
- Entrenamiento con aumentación de datos, lo que aporta cierta tolerancia a distorsiones geométricas y de ruido.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingüe: está especializado en hebreo manuscrito histórico.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni otras capacidades multimodales más allá de la lectura de imagen a texto.

## Casos de uso

- Digitalización de archivos históricos sefardíes y askenazíes: el modelo puede procesar imágenes de páginas de *pinkasim* y generar una transcripción preliminar que un investigador revise manualmente, reduciendo el tiempo de tecleado inicial.
- Indexación y búsqueda en colecciones manuscritas: una vez transcritas las páginas, el texto resultante puede alimentar motores de búsqueda o bases de datos documentales, aunque con la advertencia de que el CER actual (~0,41) exige corrección humana.
- Investigación en HTR (Handwritten Text Recognition): sirve como línea base reproducible para comparar arquitecturas ViT+CTC y estrategias de aumentación en escritura hebrea histórica.
- Generación de datos de entrenamiento: las predicciones del modelo pueden usarse como pseudoetiquetas para preanotar grandes corpus y luego corregirlas, en un bucle de aprendizaje semi-supervisado.
- Análisis paleográfico asistido: la salida alineada a nivel de carácter (CTC) permite estudiar variantes gráficas y errores sistemáticos del modelo sobre tipos de letra concretos.
- Prototipado en entornos con recursos limitados: con 87 M de parámetros y 0,3 GB de pesos, el modelo puede ejecutarse en una GPU de consumo o incluso en CPU para pruebas de concepto, sin necesidad de infraestructura de centro de datos.
- Evaluación de pipelines de preprocesamiento: al ser sensible al contraste y a la aumentación, permite medir el impacto de distintas técnicas de mejora de imagen en la calidad final de transcripción.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de desarrollo del propio autor:

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas) | CER | 0,4080 |
| Dev (3 páginas, 108 líneas) | WER | 0,9152 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros benchmarks estándar) en la información disponible, ni tiene sentido aplicarlos a un modelo CTC de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5–1 GB en fp16/fp32 para los 87 M de parámetros, más el espacio de activaciones del ViT (dependiente de la resolución de imagen).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: el modelo se distribuye en safetensors, por lo que requiere cargarlo con PyTorch/Transformers o un script propio; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a LLM, no a CTC).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k | 87,3 M | no disponible | CER 0,4080 / WER 0,9152 (dev) | MIT | Hugging Face |
| Alternativas HTR para hebreo histórico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (HTR hebreo) en la documentación proporcionada.

## Limitaciones y advertencias

- Calidad de transcripción baja: CER de 0,4080 y WER de 0,9152 sobre solo 108 líneas de desarrollo; no es apto para producción sin revisión humana.
- Conjunto de evaluación muy reducido (3 páginas), por lo que las métricas tienen alta varianza y no son representativas de un corpus amplio.
- Entrenado principalmente sobre datos sintéticos (`heb-pinkasglyph-k3p-llmgen-50k`), lo que puede provocar un sesgo de dominio y un rendimiento inferior en manuscritos reales con estilos no representados.
- Riesgo de alucinación a nivel de carácter: el CTC puede insertar, omitir o sustituir caracteres hebreos, especialmente en zonas de bajo contraste o con grafías ambiguas.
- Especializado únicamente en hebreo manuscrito histórico; no soporta otros idiomas ni texto impreso moderno.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se distribuye "tal cual".
- Dependencia del preprocesamiento: los resultados reportados usan contraste estirado y decodificación greedy; cambios en el pipeline pueden alterar significativamente el rendimiento.
- No es un modelo de lenguaje: no genera texto libre, no responde a instrucciones y no debe evaluarse con benchmarks de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Dataset sintético: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-k3p-llmgen-50k
- Pinkas Dataset (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): https://zenodo.org/record/3236049 (referencia citada en la model card; no se proporciona URL exacta en la información disponible)
