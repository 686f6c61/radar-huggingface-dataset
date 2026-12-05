# cyttic/exp42-ctc-real-aug-pinkasadapt-seed44

## Resumen

exp42-ctc-real-aug-pinkasadapt-seed44 es un modelo de reconocimiento óptico de caracteres manuscritos (HTR) basado en una arquitectura ViT con cabecera CTC, desarrollado por el grupo cyttic. El modelo está especializado en la lectura de líneas de texto manuscrito del corpus Pinkas, un conjunto de documentos históricos hebreos anotados manualmente. Se trata de un fine-tuning desde cero (no un ajuste sobre un modelo preentrenado de propósito general) sobre 564 líneas reales de 18 páginas del dataset, con aumento de datos activado durante el entrenamiento.

El modelo resuelve el problema concreto de transcribir líneas manuscritas históricas en hebreo, un dominio con alta variabilidad caligráfica y condiciones de digitalización heterogéneas. Con 87,3 millones de parámetros y un peso de repositorio de 0,3 GB, es un modelo compacto orientado a inferencia ligera. Su relevancia radica en que aborda un nicho específico (documentación histórica judía) con métricas publicadas de CER y WER sobre un conjunto de desarrollo, lo que permite evaluar su viabilidad antes de integrarlo en pipelines de digitalización patrimonial.

La ficha se basa únicamente en la información disponible en la model card y en los metadatos de Hugging Face; los campos no documentados se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC para reconocimiento de líneas manuscritas |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa líneas de imagen, no secuencias de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (el corpus Pinkas es manuscrito hebreo histórico, pero la model card no lo declara formalmente) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder ViT más decodificador CTC: la imagen de la línea manuscrita se divide en parches que un transformer visual codifica en una secuencia de características, y una cabecera CTC traduce esa secuencia a caracteres sin necesidad de alineación explícita. El entrenamiento se realizó desde cero (finetune from scratch) sobre el corpus Pinkas, concretamente sobre 564 líneas reales correspondientes a 18 páginas del conjunto de adaptación, con la semilla 44 y el pipeline de aumento de datos `exp42_pinkas/pinkas_augment.py` activado en tiempo de entrenamiento.

No se documentan en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset más allá de las 564 líneas, ni si se aplicaron técnicas de RLHF o DPO (poco probables en un modelo CTC de reconocimiento). La innovación técnica destacable es el uso de aumento de datos específico para manuscrito histórico combinado con un ajuste desde cero sobre un subconjunto pequeño, lo que sugiere una estrategia de adaptación de dominio más que de preentrenamiento masivo.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea sobre imágenes de documentos históricos del corpus Pinkas.
- Decodificación CTC greedy, tal como se emplea en la evaluación reportada.
- Manejo de texto manuscrito hebreo histórico (implícito en el corpus de entrenamiento; no declarado formalmente como capacidad multilingüe).
- Aumento de datos integrado en el pipeline de entrenamiento, no como capacidad de inferencia.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking.
- No se documenta generación de texto libre: la salida es una transcripción de la línea de imagen.

## Casos de uso

- Digitalización de archivos históricos judíos: el modelo transcribe líneas manuscritas del corpus Pinkas y puede integrarse en pipelines de preservación patrimonial para convertir imágenes en texto indexable, aprovechando su especialización en este dominio concreto.
- Extracción de texto para motores de búsqueda documental: al producir transcripciones por línea, permite alimentar índices de búsqueda sobre colecciones de manuscritos hebreos históricos.
- Revisión asistida por humanos en proyectos de crowdsourcing: el CER de 0,1954 sobre el conjunto de desarrollo indica que la salida requiere corrección humana, pero reduce el esfuerzo de transcripción manual en flujos de anotación colaborativa.
- Investigación en HTR histórico: sirve como baseline reproducible (semilla 44, configuración documentada) para comparar técnicas de aumento de datos o arquitecturas ViT-CTC en manuscrito hebreo.
- Preprocesado para análisis lingüístico o histórico: las transcripciones generadas pueden alimentar estudios de paleografía, lexicografía histórica o análisis de corpus.
- Prototipado de bajo coste: con 87,3 millones de parámetros y 0,3 GB de pesos, puede desplegarse en entornos con recursos limitados para pruebas de concepto de digitalización antes de invertir en modelos mayores.
- Filtrado y priorización de páginas: en grandes colecciones, el modelo puede transcribir muestras para estimar la calidad de digitalización o la densidad textual y priorizar qué páginas requieren revisión manual.

## Benchmarks y rendimiento

| Metrica | Conjunto | Resultado |
|---|---|---|
| CER (greedy) | Dev: 3 páginas, 108 líneas, contraste estirado | 0,1954 |
| WER (greedy) | Dev: 3 páginas, 108 líneas, contraste estirado | 0,5817 |

No se han publicado resultados comparativos con otros modelos en la información disponible. Las métricas corresponden exclusivamente al conjunto de desarrollo descrito en la model card y no deben interpretarse como rendimiento en producción sobre dominios distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 87,3 millones de parámetros en fp32 el modelo ocupa aproximadamente 0,35 GB, y en fp16 alrededor de 0,17 GB, más el coste de activaciones de imagen.
- GPU recomendadas: no documentadas. Por tamaño, cualquier GPU consumer moderna (RTX 3060 en adelante) debería ser suficiente; una RTX 4090 o A100 no son necesarias para este modelo.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM, aunque no se confirma en la información disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo ViT-CTC, el despliegue habitual sería mediante PyTorch/Transformers o un runtime ONNX personalizado, no documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de HTR ni referencias a alternativas del mismo dominio (por ejemplo, modelos entrenados sobre el mismo corpus Pinkas u otros ViT-CTC para manuscrito histórico). No se dispone de datos de parámetros, contexto o rendimiento de modelos comparables en esta ficha.

## Limitaciones y advertencias

- El CER de 0,1954 y el WER de 0,5817 sobre el conjunto de desarrollo indican un rendimiento moderado: aproximadamente una de cada cinco unidades de carácter es errónea, y más de la mitad de las palabras presentan errores. No es apto para transcripción automática sin revisión humana.
- El conjunto de evaluación es muy reducido (3 páginas, 108 líneas) y con preprocesado específico (contraste estirado), por lo que la generalización a otras páginas, condiciones de escaneo o caligrafías no está garantizada.
- El entrenamiento se realizó sobre solo 564 líneas de 18 páginas, lo que limita la cobertura de variabilidad caligráfica y aumenta el riesgo de sobreajuste al subconjunto.
- No se documentan sesgos conocidos, pero al tratarse de un corpus histórico cabe esperar sesgos propios de la selección documental del dataset Pinkas.
- Riesgo de alucinación: en modelos CTC la salida está restringida al vocabulario de caracteres, pero pueden producirse sustituciones y omisiones sistemáticas en zonas de baja calidad de imagen.
- Licencia MIT: permite uso comercial y modificación, pero el corpus Pinkas subyacente está bajo CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que deben respetarse las condiciones de atribución de los datos originales.
- No se declaran formalmente los idiomas soportados ni el vocabulario de salida; la model card no especifica el conjunto de caracteres, lo que dificulta evaluar su aplicabilidad fuera del hebreo histórico.
- No hay información sobre latencia, throughput ni requisitos de hardware verificados, lo que impide garantizar un despliegue en producción sin pruebas previas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-real-aug-pinkasadapt-seed44
- Dataset Pinkas (referencia citada en la model card): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0). No se proporciona URL directa en la información disponible.
