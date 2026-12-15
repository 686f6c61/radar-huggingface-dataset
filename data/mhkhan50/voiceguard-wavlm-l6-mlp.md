# MHkhan50/voiceguard-wavlm-l6-mlp

## Resumen

VoiceGuard es un clasificador de audio que calcula la verosimilitud de que un fragmento corto de voz haya sido generado por IA en lugar de ser una grabacion real. Lo desarrolla Muzammal Hussain (Glasgow, Reino Unido) y se publica como un unico grafo ONNX que integra el extractor de caracteristicas WavLM Base+ congelado hasta la capa 6, un pooling de media sobre los primeros 4 segundos, un MLP clasificador y una calibracion ajustada sobre el conjunto de desarrollo de ASVspoof 2019 LA. La salida es un log-likelihood ratio (LLR) positivo para audio generado por IA, que puede convertirse en probabilidad mediante una sigmoide.

El modelo resuelve una tarea concreta de anti-spoofing en el contexto de sistemas de verificacion de hablante (ASV): distinguir locuciones sinteticas o convertidas de locuciones genuinas. Su relevancia actual radica en que ofrece un detector ligero y desplegable en navegador (el autor publica una demo en Hugging Face Spaces) con calibracion explicita, y en que el articulo asociado analiza de forma sistematica la eleccion de capa en WavLM congelado, la transferencia de calibracion entre dominios y un problema de padding en el entrenamiento. El repositorio ocupa 0,2 GB y esta etiquetado como `research-only`, pese a la licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM Base+ congelado hasta la capa 6 + mean pooling sobre los primeros 4 s + MLP + calibracion, exportado como grafo ONNX |
| Parametros totales | No disponible (el repositorio pesa 0,2 GB; no se detalla el numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de audio fija de 4 segundos (entrada de 1 a 4 s, sin padding) |
| Tipos de cuantizacion | No disponible (se distribuye un unico grafo ONNX en float32) |
| Idiomas soportados | No disponible; el corpus de entrenamiento es un unico corpus en ingles de estudio (ASVspoof 2019 LA) |
| Licencia | MIT (con etiqueta `research-only` en la model card) |
| Formato de pesos | ONNX (`voiceguard.onnx`); ficheros auxiliares `model_card.json` y `parity.json` |

## Arquitectura y entrenamiento

El modelo emplea WavLM Base+ congelado como extractor de caracteristicas y toma las representaciones de la capa 6, aplicando un mean pooling sobre los primeros 4 segundos del clip. Sobre ese vector se entrena un MLP pequeno que produce un log-likelihood ratio. Toda la cadena (extractor, pooling, MLP y calibracion) se exporta a un unico grafo ONNX con entrada `waveform` de tipo float32 y forma `[1, n]`, mono a 16 kHz, y salida `llr`. El fichero `parity.json` documenta la comprobacion de que el grafo ONNX reproduce la pipeline experimental.

El entrenamiento usa las 25.380 clips de entrenamiento de ASVspoof 2019 LA (ataques A01–A06), con calibracion ajustada sobre una muestra del conjunto de desarrollo. El audio de entrenamiento es exclusivamente de estudio y limpio; las condiciones de linea telefonica y Opus que aparecen en los resultados se simulan en tiempo de test. El articulo asociado estudia la eleccion de capa en WavLM congelado, la transferencia de calibracion entre dominios y un problema de padding, lo que sugiere que estos tres factores se identificaron como criticos para el rendimiento.

## Capacidades

- Deteccion de voz generada por IA frente a voz real mediante un unico score (LLR) por clip.
- Salida calibrada: el LLR puede convertirse en probabilidad con una sigmoide bajo un prior uniforme.
- Funcionamiento con clips cortos: entrada de 1 a 4 segundos, sin necesidad de padding.
- Inferencia en un unico grafo ONNX, ejecutable con `onnxruntime` en CPU y en navegador (demo publicada en Spaces).
- Clasificacion binaria con umbrales configurables: el ejemplo de la model card propone `p_ai >= 0.95` como "likely AI-generated", `p_ai <= 0.05` como "likely real" y el resto como "uncertain".
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues declaradas.

## Casos de uso

- Investigacion en anti-spoofing y verificacion de hablante: el modelo sirve como linea base reproducible para comparar estrategias de eleccion de capa, calibracion y pooling en detectores basados en WavLM congelado.
- Filtrado previo en pipelines de datos de voz: para descartar clips sinteticos antes de entrenar modelos de reconocimiento de habla o de hablante, usando el LLR como criterio de cribado y revisando manualmente la banda de incertidumbre.
- Demostracion interactiva en navegador: el grafo ONNX se ejecuta en cliente, de modo que el audio no sale del dispositivo; es adecuado para talleres, formacion y validacion cualitativa del detector.
- Evaluacion de robustez frente a canales: el modelo permite medir como cambia el EER al simular linea telefonica, ruido a 15 dB u Opus a 16 kbps, util para estudiar la transferencia de calibracion.
- Analisis de sesgos y falsos positivos en audio real: dado que el 15,7 % de los clips reales de In-the-Wild se marcan como "likely AI-generated" con la regla de la demo, el modelo es util precisamente para cuantificar ese tipo de error antes de considerar cualquier despliegue.
- Componente auxiliar en sistemas de moderacion o verificacion: puede aportar una senal adicional al revisor humano, siempre que no se use de forma autonoma para tomar decisiones sobre la autenticidad de una grabacion.

## Benchmarks y rendimiento

Resultados en la muestra de evaluacion de ASVspoof 2019 LA (9.800 clips; ataques A07–A19, en su mayoria generadores no vistos en entrenamiento). Se reporta el equal error rate (EER, menor es mejor), media (desviacion tipica) sobre tres semillas del clasificador:

| Condicion | EER |
|---|---|
| Limpio | 1,7 % (0,3) |
| Linea telefonica simulada | 2,2 % (0,1) |
| Linea telefonica + ruido 15 dB | 8,1 % (1,4) |
| Opus 16 kbps | 2,1 % (0,3) |

Fuera de dominio, sobre los 31.779 clips de In-the-Wild (sin ajuste alguno sobre ese conjunto): EER 18,0 % (sd 1,5) y AUC 0,888. El habla real es la principal fuente de error: con la regla de la demo, el 15,7 % de los clips reales de In-the-Wild se muestran como "Likely AI-generated" y el 34,6 % como inciertos, mientras que se detecta el 83,2 % de los clips falsos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,2 GB, por lo que el grafo ONNX cabe holgadamente en memoria de CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; al ser un grafo ONNX pequeno, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente, y la ejecucion en CPU es viable.
- Cabe en GPU consumer: si, sin restricciones practicas conocidas.
- Opciones de despliegue: `onnxruntime` (Python), ejecucion en navegador via ONNX Runtime Web (la demo oficial funciona en cliente), y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros detectores en la informacion disponible. Como referencia interna, el propio modelo reporta EER de 1,7 % en ASVspoof 2019 LA limpio y 18,0 % en In-the-Wild, pero no se ofrecen cifras de sistemas alternativos (por ejemplo, AASIST o RawNet2) en la documentacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card indica explicitamente que no es una herramienta forense, que no debe usarse por si sola para decidir si una grabacion es genuina y que no sustituye a comprobaciones bancarias, de plataforma o policiales.
- Entrenado con un unico corpus en ingles de grabaciones de estudio; las notas de voz reales de aplicaciones de mensajeria o reproducidas por un altavoz pueden marcarse como generadas por IA (se detectaron falsos positivos en una nota de voz de WhatsApp).
- La calibracion ajustada sobre audio limpio no transfiere a lineas telefonicas ruidosas ni a In-the-Wild: las probabilidades son demasiado confiadas en esos dominios, aunque el ordenamiento (ranking) se mantiene.
- Solo analiza los primeros 4 segundos del clip; los clips mas cortos o con la parte relevante fuera de esa ventana pueden degradar el resultado.
- En In-the-Wild, el 15,7 % de los clips reales se clasifican como "Likely AI-generated" y el 34,6 % como inciertos con la regla de la demo, lo que implica una tasa de falsos positivos alta en audio real.
- La licencia es MIT pero la model card anade la etiqueta `research-only`; conviene aclarar el alcance de uso comercial antes de integrarlo en produccion.
- No se declaran idiomas soportados ni datos de sesgo mas alla del corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/voiceguard-wavlm-l6-mlp
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/MHkhan50/voiceguard-fake-voice-check
- Articulo (Zenodo): https://doi.org/10.5281/zenodo.24141726
- Software, notebooks y resultados (Zenodo): https://doi.org/10.5281/zenodo.24139946
- Repositorio GitHub: https://github.com/MHKhan50/voiceguard-crosslingual-audio-deepfake-detection
- ORCID del autor: https://orcid.org/0009-0001-2570-5686
- Pagina del autor: https://masmatixinnovations.co.uk/muzammal-hussain.html
