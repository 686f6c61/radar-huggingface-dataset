# cyttic/exp44-crnn-mishneh-ft-k9-f0-seed43

## Resumen

Modelo de reconocimiento de texto manuscrito (HTR) hebreo basado en una arquitectura CRNN con cabeza CTC, desarrollado por el usuario cyttic como parte de la serie experimental exp44. Se trata de un ajuste fino (fine-tune) del checkpoint `exp44-crnn-mishneh-pre-k9-f0-seed43` con semilla 43 sobre el fold 0, entrenado con 693 lineas transcritas de 9 paginas del manuscrito *Mishneh Torah* (Londres, British Library, Or. 10037, siglo XV, escritura sefardi).

El modelo aborda el metodo de "paginas sin etiquetar" (unlabelled-pages method) aplicado a la segunda transcripcion de manuscrito del experimento, y es relevante como evidencia reproducible de un pipeline de HTR hebreo de codigo abierto, con transcripciones publicadas bajo CC BY-SA 4.0 y pesos bajo licencia MIT. Con 5.329.926 parametros, es un modelo compacto pensado para lectura linea a linea de manuscritos hebreos historicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabeza CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (implicito: transcripcion de manuscrito hebreo; no se declaran idiomas en los metadatos) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN (red neuronal recurrente convolucional) con decodificacion CTC, orientada al reconocimiento de lineas de texto manuscrito a partir de imagenes. El checkpoint es un fine-tune del modelo previo `cyttic/exp44-crnn-mishneh-pre-k9-f0-seed43`, entrenado con semilla 43 sobre el fold 0 del esquema de validacion cruzada. No se especifica en la model card el numero de capas, el tipo de capa recurrente (LSTM, GRU) ni el esquema de aumentado de datos.

Los datos de entrenamiento son 693 lineas transcritas procedentes de 9 paginas del manuscrito *Mishneh Torah* conservado en la British Library (Or. 10037). Las transcripciones provienen del grupo hebreo de la HTR Winter School 2025 (liderado por Bianca Plattner, repositorio `HTR-School-Vienna/2025-hebrew`, licencia CC BY-SA 4.0) y las imagenes del proyecto "Ktiv" de la British Library y la National Library of Israel. No se documenta el uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Reconocimiento optico de escritura manuscrita hebrea en imagenes de linea mediante decodificacion CTC.
- Transcripcion de manuscritos historicos en escritura sefardi del siglo XV.
- Decodificacion greedy sobre paginas de desarrollo con CER de 0.0267 y WER de 0.1152.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni modo thinking.

## Casos de uso

- Digitalizacion de manuscritos hebreos historicos: el modelo transcribe lineas de texto a partir de imagenes escaneadas, reduciendo el trabajo manual de catalogacion en proyectos de bibliotecas digitales.
- Investigacion en HTR hebreo: sirve como punto de partida reproducible (semilla y fold documentados) para comparar metodos de entrenamiento con paginas sin etiquetar.
- Creacion de corpus academicos: convierte facsimiles del *Mishneh Torah* en texto buscable y citable para estudios filologicos.
- Validacion de pipelines de preprocesado: al operar sobre lineas recortadas, permite aislar errores de segmentacion frente a errores de reconocimiento.
- Evaluacion de estrategias de fine-tuning: el checkpoint documenta el efecto de ajustar un modelo base sobre 693 lineas de un mismo manuscrito, util para decidir volumen minimo de anotacion.
- Prototipado de herramientas de acceso a archivos judios digitalizados: integrable en visores que ofrecen transcripcion automatica junto a la imagen original.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.0267 | Paginas de desarrollo (2 paginas, 152 lineas, decodificacion greedy) |
| WER | 0.1152 | Paginas de desarrollo (2 paginas, 152 lineas, decodificacion greedy) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros; no son aplicables a un modelo HTR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, dado que el modelo tiene 5.329.926 parametros (del orden de decenas de MB en precision completa; no se publica el desglose de cuantizaciones).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090 o incluso CPU.
- Cabe en consumer GPU: si, con amplio margen.
- Opciones de despliegue: al ser un checkpoint safetensors de CRNN+CTC, requiere un runtime que lo cargue (por ejemplo, un script de inferencia que reconstruya la red). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a modelos CRNN.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp44-crnn-mishneh-ft-k9-f0-seed43 | 5.329.926 | no disponible | CER 0.0267 / WER 0.1152 (dev) | MIT | Hugging Face |
| exp44-crnn-mishneh-pre-k9-f0-seed43 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos HTR hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la informacion proporcionada otros modelos comparables publicados con datos de rendimiento y licencia.

## Limitaciones y advertencias

- El modelo esta ajustado a un unico manuscrito (*Mishneh Torah*, Or. 10037) y a una unica escritura (sefardi); su generalizacion a otros manuscritos o escrituras no esta documentada.
- El conjunto de evaluacion es pequeno (2 paginas, 152 lineas); las metricas CER/WER son orientativas y no garantizan el mismo rendimiento en paginas fuera de distribucion.
- No se publican las imagenes de linea ni los conjuntos sinteticos, lo que limita la reproducibilidad completa del entrenamiento.
- Riesgo de alucinacion en CTC: el decodificador puede insertar caracteres o palabras plausibles no presentes en la imagen, especialmente en peor segmentacion o ruido.
- Los datos de transcripcion estan bajo CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion y comparticion si se reutilizan; los pesos estan bajo MIT, pero la combinacion debe revisarse para uso comercial.
- No se declaran idiomas ni cuantizaciones en los metadatos del Hub; el uso en produccion requiere validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-k9-f0-seed43
- Repositorio de transcripciones (HTR Winter School 2025, grupo hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Modelo base: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k9-f0-seed43
- Proyecto "Ktiv" (imagenes): citado en la model card sin URL especifica.
