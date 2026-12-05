# cyttic/exp42-crnn-p0augft-aug-k1p-seed44

## Resumen

exp42-crnn-p0augft-aug-k1p-seed44 es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario cyttic en el contexto del proyecto de investigación exp42 sobre manuscritos históricos hebreos. El modelo se ha afinado a partir del checkpoint cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k y está especializado en la lectura de líneas de texto del corpus Pinkas (registros comunitarios manuscritos), con un total de 5.329.926 parámetros.

La relevancia del modelo es acotada: se trata de un experimento piloto (run `crnn_k1p_p0augft_aug_s44`, semilla 44) entrenado con 12 líneas reales del Pinkas y una página adaptada, con aumentación de datos activada en tiempo de entrenamiento. Su interés reside en la reproducción de experimentos de OCR histórico y en la evaluación de técnicas de fine-tuning con pocos datos sobre dominios manuscritos muy específicos, no en aplicaciones de propósito general.

El rendimiento reportado en las páginas de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación greedy) es de CER 0,3905 y WER 0,9171, lo que indica un modelo en fase exploratoria y con margen de mejora sustancial antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (corpus Pinkas, presumiblemente hebreo manuscrito) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, un esquema clasico para reconocimiento de texto en imagen que combina capas convolucionales para extraccion de rasgos visuales con capas recurrentes para modelar la secuencia de caracteres, y una cabeza CTC que evita la necesidad de alineacion caracter a caracter. El modelo parte del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se afina con 12 líneas reales del corpus Pinkas y una página adaptada, con aumentación de datos activada mediante el script `exp42_pinkas/pinkas_augment.py`.

No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset mas alla del corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0) ni sobre el uso de RLHF o DPO, que no aplican a este tipo de modelo. El entrenamiento es de tipo supervisado con etiquetas de transcripcion a nivel de linea.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea sobre imagenes del corpus Pinkas.
- Decodificacion CTC greedy para transcripcion secuencial.
- Afinamiento con pocos datos (12 líneas) sobre un modelo base preentrenado.
- Robustez parcial frente a variaciones mediante aumentacion de datos en entrenamiento.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidades multilingues: no disponible; el modelo esta especializado en un unico corpus manuscrito.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera del OCR de lineas.

## Casos de uso

- Investigacion en OCR de manuscritos historicos: el modelo sirve como punto de partida reproducible para experimentos de transcripcion sobre el corpus Pinkas, permitiendo comparar variantes de aumentacion y fine-tuning con la misma semilla (44).
- Reproduccion de experimentos academicos: al incluir `results.json`, `dev_predictions.tsv` y el log de entrenamiento, facilita la verificacion de resultados CER/WER en entornos de investigacion.
- Transcripcion asistida de registros comunitarios: puede emplearse como primer paso de un pipeline de transcripcion de lineas Pinkas, con revision humana posterior dada la tasa de error actual.
- Generacion de datos sinteticos o aumentados: el modelo puede integrarse en bucles de aumentacion y validacion cruzada para estudiar el efecto de la aumentacion en dominios con pocos datos.
- Benchmark de referencia para modelos CRNN-CTC: util como linea base de bajo numero de parametros (5,3 M) frente a modelos mayores en tareas de OCR historico.
- Docencia y formacion: ejemplo compacto y ligero para ilustrar el flujo completo de entrenamiento, evaluacion (CER/WER) y despliegue de un OCR CTC.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,3905 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0,9171 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamano del modelo (5,3 M de parametros, ~21 MB en fp32).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien es viable en CPU.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) e incluso en entornos embebidos.
- Opciones de despliegue: al ser un modelo CRNN con pesos safetensors, requiere un runtime compatible con la arquitectura del proyecto (no es un modelo de la familia transformers estandar); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p0augft-aug-k1p-seed44 | 5,3 M | no disponible | 0,3905 | MIT | Hugging Face |
| Modelo base exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros OCR CRNN-CTC para manuscritos historicos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,3905 y WER de 0,9171 en el conjunto de desarrollo indican una calidad insuficiente para uso autonomo en produccion.
- Entrenamiento con muy pocos datos (12 líneas reales y una pagina adaptada), lo que provoca un alto riesgo de sobreajuste y baja generalizacion a otras paginas o estilos.
- Sesgos conocidos: no documentados, pero el modelo esta restringido a un unico corpus y estilo de escritura, por lo que probablemente fallara en otros dominios.
- Riesgo de alucinacion en la transcripcion: la decodificacion CTC puede generar secuencias plausibles pero incorrectas, especialmente en lineas con ruido o contraste irregular.
- Limitaciones de contexto e idioma: no se documenta la ventana de contexto ni los idiomas soportados; el uso previsto es el corpus Pinkas.
- Restricciones de licencia: el modelo se distribuye bajo MIT, pero el corpus Pinkas subyacente esta bajo CC-BY-4.0, por lo que debe respetarse la atribucion correspondiente.
- Caveat para produccion: requiere revision humana obligatoria y no se recomienda su uso directo sin validacion adicional en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-k1p-seed44
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/record/3235626 (referencia del corpus citado en la model card)
