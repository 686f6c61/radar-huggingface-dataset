# amongglue/topaz-gregg-shorthand-61m

## Resumen

Topaz-61M es un modelo de reconocimiento óptico de caracteres (OCR) especializado en taquigrafía Gregg, en su variante Anniversary. Lo desarrolla el usuario de Hugging Face amongglue y se publica bajo licencia MIT. El modelo resuelve un problema muy concreto: transcribir trazos manuscritos de taquigrafía Gregg a una representación textual intermedia, en lugar de intentar producir directamente inglés. Con 61,2 millones de parámetros, es la variante pequeña de una familia que incluye también Topaz-117M.

La innovación clave es que el modelo no predice texto en inglés, sino Grascii, una representación ASCII de los trazos de Gregg. Esto reduce la tarea a leer trazos, evitando el modelado del lenguaje necesario para convertir representaciones fonéticas en palabras inglesas. La conversión final de Grascii a inglés se delega a un LLM instruido, al que se le pasa una representación intermedia con candidatos del diccionario Grascii-inglés y un prompt específico.

Arquitectura CTC (Connectionist Temporal Classification) para image-to-text, entrenada sobre imágenes de líneas de taquigrafía. El modelo está pensado para digitalizar documentos históricos o personales escritos en taquigrafía Gregg, un nicho con muy pocas herramientas disponibles. Su relevancia actual radica en que combina un modelo pequeño y desplegable en CPU con un pipeline híbrido que aprovecha LLMs de frontera para la desambiguación final.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CTC (Connectionist Temporal Classification) para image-to-text |
| Parámetros totales | 61.236.617 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa una línea de imagen por vez) |
| Tipos de cuantización | no disponible (pesos en fp32; no se documentan cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors, fp32 |

## Arquitectura y entrenamiento

El modelo es un reconocedor CTC que procesa imágenes de líneas de taquigrafía y emite secuencias de 73 tokens CTC (el índice 0 es el token blank). El vocabulario de 73 tokens corresponde a los trazos de Gregg en representación Grascii. El repositorio incluye además un segmentador independiente (`segmenter.safetensors`) que actúa como localizador de líneas y reescala la imagen de entrada, de modo que el reconocedor lee una línea cada vez y la lectura de una línea no depende del resto de la página.

El entrenamiento se realizó sobre las láminas de "Gregg Shorthand Functional Method Part Two" de Louis A. Leslie, que según la model card nunca se usaron en entrenamiento: los párrafos pares forman la mitad de validación y los impares la de test. El checkpoint publicado corresponde al paso de entrenamiento 92.000. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es la separación en dos etapas: el modelo CTC lee trazos y un LLM de frontera resuelve la ambigüedad léxica a partir de un diccionario de unas 31.000 siluetas con candidatos y puntuaciones.

## Capacidades

- Reconocimiento de taquigrafía Gregg Anniversary a partir de fotos o escaneos de páginas completas o de líneas sueltas.
- Salida en Grascii, representación ASCII de los trazos, con 73 tokens CTC.
- Generación de una representación intermedia que combina cada palabra en Grascii con candidatos del diccionario Grascii-inglés y sus puntuaciones.
- Generación de un prompt listo para pegar en un LLM instruido que reconstruye el texto plano original.
- Localización automática de líneas en la página mediante un segmentador separado.
- Ejecución en CPU (aproximadamente medio segundo por línea) y uso de GPU cuando está disponible.
- No soporta tool calling, agentes ni razonamiento multi-paso por sí mismo; esas funciones recaen en el LLM externo del pipeline.
- Capacidad monolingüe: solo inglés.

## Casos de uso

- Digitalización de archivos personales en taquigrafía Gregg: escanear cuadernos o diarios y obtener Grascii más una representación intermedia que un LLM convierte en inglés legible, sin necesidad de un taquígrafo humano.
- Procesamiento de fondos documentales históricos: instituciones con colecciones escritas en Gregg pueden aplicar el pipeline por lotes, con el segmentador localizando líneas en cada página escaneada.
- Transcripción asistida en investigación periodística: periodistas que aún toman notas en Gregg pueden fotografiar la página y pasar la salida intermedia a un LLM para obtener un borrador de texto.
- Herramienta de accesibilidad para personas mayores que escriben en taquigrafía: una aplicación móvil o de escritorio podría ejecutar el modelo en CPU (medio segundo por línea) y mostrar el texto en inglés.
- Pipeline educativo para estudiantes de taquigrafía: comparar la transcripción del modelo con la del estudiante para detectar errores de trazo, usando la tasa de error por trazo como métrica objetiva.
- Integración en flujos de digitalización con LLM: dado que el modelo genera directamente el prompt para el LLM, se puede encadenar con una API de un modelo de frontera para automatizar la conversión final sin intervención manual.
- Archivística y preservación digital: convertir documentos en Gregg a texto indexable para motores de búsqueda, aprovechando que la lectura línea a línea evita dependencias entre líneas de la misma página.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre "Gregg Shorthand Functional Method Part Two" (conjunto corregido):

| Datos (conjunto corregido) | Error de trazo | Error de silueta | Paso 52.000 trazo | Paso 52.000 silueta | Paso 48.100 trazo | Paso 48.100 silueta |
|---|---|---|---|---|---|---|
| Functional Method Part Two, mitad de validación | 9,4% | 23,7% | 10,8% | 27,2% | 12,0% | 29,0% |
| Functional Method Part Two, mitad de test | 15,8% | 31,3% | 18,1% | 36,2% | 19,4% | 38,6% |

El checkpoint publicado es el paso 92.000. La precisión de trazo reportada en la evaluación principal es del 84,2%. El error de trazo es mucho más estricto que un word error rate: una vocal circular omitida cuenta como error aunque la palabra siga siendo obvia.

## Requisitos de hardware

- Pesos en fp32 de 61,2 millones de parámetros: el archivo `model.safetensors` ocupa aproximadamente 0,25 GB; el repositorio completo (con segmentador, vocabulario y diccionario) son 0,7 GB.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño en fp32, cabría en cualquier GPU consumer con al menos 1-2 GB libres, aunque no se documenta el pico real.
- GPU recomendadas: no disponible; el modelo funciona en CPU y usa GPU cuando está disponible.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: paquete Python propio (`python -m topaz` o `Topaz.from_pretrained`), con PyTorch como librería. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente medio segundo por línea en CPU; no se publica throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| topaz-gregg-shorthand-61m | 61,2 M | no disponible (línea a línea) | OCR de taquigrafía Gregg a Grascii | MIT | Hugging Face |
| topaz-gregg-shorthand-117m | no disponible | no disponible (línea a línea) | OCR de taquigrafía Gregg a Grascii | no disponible | Hugging Face |
| OCR genéricos (p. ej. TrOCR, Tesseract) | variable | variable | OCR de texto impreso o manuscrito convencional | variable | amplia |

No se dispone de datos de benchmarks comparativos con modelos de OCR genéricos en la información proporcionada, ya que estos no están entrenados para taquigrafía Gregg y no son directamente comparables.

## Limitaciones y advertencias

- Solo reconoce taquigrafía Gregg Anniversary; no sirve para otras variantes de Gregg ni para taquigrafía Pitman u otros sistemas.
- El modelo no produce inglés directamente: requiere un LLM instruido externo para la conversión final, lo que añade una dependencia y un coste adicional en producción.
- La tasa de error de silueta en test es del 31,3%, considerablemente alta; la calidad final depende en buena medida de la capacidad del LLM para desambiguar a partir de contexto.
- El error de trazo es estricto y puede penalizar omisiones de vocales circulares que no impiden la lectura.
- Modelo monolingüe (inglés); no hay soporte multilingüe documentado.
- Riesgo de alucinación en la etapa LLM: el modelo de lenguaje puede inventar palabras plausibles cuando la transcripción Grascii es ambigua o errónea.
- El conjunto de evaluación original se perdió y fue reconstruido; las puntuaciones de versiones anteriores no son directamente comparables con las actuales.
- No se documentan sesgos específicos, pero al entrenarse sobre un único manual de taquigrafía, la generalización a otras manos, estilos o calidades de escaneo es incierta.
- Licencia MIT: permite uso comercial, pero conviene verificar las licencias del LLM externo que se use en el pipeline.
- El modelo lee línea a línea sin contexto entre líneas, lo que puede afectar a la desambiguación en pasajes con dependencias entre líneas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amongglue/topaz-gregg-shorthand-61m
- Modelo mayor Topaz-117M: https://huggingface.co/amongglue/topaz-gregg-shorthand-117m
