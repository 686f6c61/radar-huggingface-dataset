# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-o43-s43

## Resumen

El modelo `optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-o43-s43`, publicado por el usuario cyttic, es un reconocedor de líneas de texto manuscrito (line reader) basado en una red convolucional recurrente (CRNN) con decodificación CTC. Combina 5 bloques convolucionales con una BiLSTM de 3 capas, siguiendo el estilo de PyLaia, y está entrenado sobre el conjunto de datos HHD en su partición Option-B (`cyttic/hhd-optionb-split`).

El modelo tiene 5.329.926 parámetros y forma parte de un estudio de curva de aprendizaje: se entrenó con 500 líneas de entrenamiento provenientes de 31 escritores, partiendo del modelo preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. La mejor época fue la 77 sobre un conjunto de desarrollo fijo del 20 % de escritores, sin fase 2.

Su relevancia es metodológica: documenta el rendimiento de un CRNN CTC en un escenario de datos muy limitados (500 líneas) con aumento de datos activado, obteniendo un CER de 0,0970 y un WER de 0,4010 sobre 955 líneas de test con decodificación greedy y entrada con contraste extendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC: 5 bloques convolucionales + BiLSTM de 3 capas (estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, entrada de imagen de línea completa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (reconocimiento de texto manuscrito; alfabeto no especificado) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un CRNN con decodificación CTC compuesto por 5 bloques convolucionales seguidos de una BiLSTM de 3 capas. Esta configuración, habitual en PyLaia, procesa imágenes de líneas de texto y produce una secuencia de caracteres mediante CTC, sin necesidad de segmentación previa a nivel de carácter.

El entrenamiento se realizó sobre la partición HHD Option-B (`cyttic/hhd-optionb-split`) con una curva de aprendizaje de 500 líneas de entrenamiento procedentes de 31 escritores (subconjuntos anidados de escritores, `SUBSET_SEED` 43). Se partió del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`) y semilla 43. La mejor época fue la 77 según el conjunto de desarrollo fijo del 20 % de escritores, sin fase 2. En el test (955 líneas, decodificación greedy, entrada con contraste extendido) se obtuvo CER 0,0970 y WER 0,4010.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (line-level handwriting recognition) mediante decodificación CTC.
- Extracción de secuencia de caracteres a partir de imágenes de líneas, sin segmentación previa explícita.
- Funcionamiento en régimen de pocos datos: entrenado con solo 500 líneas de 31 escritores.
- Compatibilidad con el ecosistema de pesos safetensors.
- No dispone de generación de texto libre, razonamiento, tool calling, capacidades de agente, visión general ni modo de pensamiento.

## Casos de uso

- Digitalización de archivos manuscritos históricos: el modelo puede transcribir líneas de texto de documentos escaneados tras un preprocesado de contraste extendido, que es el ajuste empleado en la evaluación (CER 0,0970 en el conjunto de test).
- Reconocimiento de formularios y notas manuscritas en entornos con pocos datos de anotación: su entrenamiento con 500 líneas lo hace adecuado como línea base cuando no se dispone de corpus etiquetados extensos.
- Investigación en curvas de aprendizaje de OCR: el checkpoint documenta el rendimiento a 500 líneas con semilla 43, útil como punto de referencia reproducible para comparar estrategias de aumento de datos.
- Integración en pipelines de transcripción por líneas: combinado con un detector de líneas previo, puede procesar documentos página a página segmentando en líneas y aplicando el CRNN a cada una.
- Evaluación de aumento de datos (pinkas augment): el modelo sirve para medir el impacto del pipeline de aumento `exp42_pinkas/pinkas_augment.py` frente a variantes sin aumento.
- Prototipado rápido de sistemas de lectura de escritura con recursos limitados: al tener 5,3 millones de parámetros y licencia MIT, puede desplegarse en entornos de investigación y pruebas sin restricciones comerciales.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER (test) | 0,0970 | 955 líneas, decodificación greedy, entrada con contraste extendido |
| WER (test) | 0,4010 | 955 líneas, decodificación greedy, entrada con contraste extendido |
| Mejor época | 77 | Conjunto de desarrollo del 20 % de escritores |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,3 millones de parámetros el modelo es muy pequeño y previsiblemente cabe en cualquier GPU consumer, aunque no se especifica una cifra.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente sí por el tamaño de parámetros (5.329.926), aunque no hay confirmación en la documentación.
- Opciones de despliegue: no disponible (pesos en safetensors; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (CRNN CTC para lectura de líneas manuscritas) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: propio de un modelo CTC de reconocimiento; no se documenta evaluación de errores específicos más allá de CER y WER.
- Limitaciones de contexto o idioma: no se especifican idiomas ni alfabeto soportado; el entrenamiento con solo 31 escritores y 500 líneas limita la generalización a estilos de escritura no vistos.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveats para producción: el WER de 0,4010 es alto; el modelo se evaluó con decodificación greedy y entrada con contraste extendido, por lo que el rendimiento fuera de esas condiciones no está garantizado. No se documenta pipeline de inferencia ni dependencias de software.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-o43-s43
- Conjunto de datos de la partición: `cyttic/hhd-optionb-split` (referenciado en la model card)
- Modelo preentrenado base: `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` (referenciado en la model card)
- Script de aumento de datos: `exp42_pinkas/pinkas_augment.py` (referenciado en la model card)
