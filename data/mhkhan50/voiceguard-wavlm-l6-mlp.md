# MHkhan50/voiceguard-wavlm-l6-mlp

## Resumen

VoiceGuard es un detector de voz sintetica (audio deepfake) distribuido como un grafo ONNX autocontenido. El modelo combina caracteristicas congeladas de WavLM Base+ extraidas de la capa 6, un pooling de media sobre los primeros 4 segundos del audio y un perceptron multicapa (MLP) entrenado sobre ASVspoof 2019 LA, con una calibracion ajustada en el conjunto de desarrollo. Lo desarrolla Muzammal Hussain (MHkhan50) y se publica bajo licencia MIT con la etiqueta explicita de uso exclusivamente investigador.

El modelo no es un generador de texto ni un LLM: es un clasificador binario de audio que devuelve un log-likelihood ratio (LLR) sobre si un fragmento de habla es generado por IA o real. Su relevancia practica esta en el empaquetado: todo el pipeline (backbone WavLM, pooling, MLP y calibracion) viaja en un unico archivo `voiceguard.onnx` de unos 0,2 GB, lo que permite inferencia local en navegador o en CPU sin dependencias de PyTorch.

La propuesta tecnica se documenta en un paper centrado en tres problemas: la eleccion de capa en backbones congelados, la transferencia de calibracion entre dominios y un fallo de padding en el preprocesado. El modelo es pequeno, rapido y desplegable, pero su alcance esta deliberadamente acotado a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM Base+ (capas 1-6 congeladas) + mean pooling sobre primeros 4 s + MLP + calibracion, en un grafo ONNX |
| Parametros totales | no disponible (backbone WavLM Base+ mas MLP; no se detalla el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 1 a 4 segundos (16 kHz mono) |
| Tipos de cuantizacion | no disponible (se distribuye un unico ONNX float32) |
| Idiomas soportados | no disponible; entrenado con un corpus en ingles (ASVspoof 2019 LA) |
| Licencia | MIT, con restriccion declarada de uso exclusivamente investigador |
| Formato de pesos | ONNX (`voiceguard.onnx`), ademas de `model_card.json` y `parity.json` |

## Arquitectura y entrenamiento

El modelo congela WavLM Base+ y extrae representaciones de la capa 6, aplica mean pooling sobre los primeros 4 segundos de audio y pasa el vector resultante por un MLP. La salida es un log-likelihood ratio calibrado, positivo cuando el audio se clasifica como generado por IA. El grafo ONNX integra backbone, pooling, clasificador y calibracion, con entrada `waveform` float32 `[1, n]` a 16 kHz mono y salida `llr`. Existe un archivo `parity.json` que verifica que el grafo ONNX reproduce el pipeline experimental.

El entrenamiento usa las 25.380 grabaciones de entrenamiento de ASVspoof 2019 LA (ataques A01-A06), con calibracion ajustada sobre una muestra del conjunto de desarrollo. Los datos son audio de estudio limpio; las condiciones de linea telefonica y Opus se simulan en tiempo de evaluacion, no durante el entrenamiento. El paper asociado analiza el efecto de la eleccion de capa, la transferencia de calibracion entre canales y un fallo de padding en el preprocesado, que son las tres contribuciones metodologicas principales.

## Capacidades

- Deteccion de audio deepfake: clasifica un clip de habla como generado por IA o real mediante un LLR calibrado.
- Salida probabilistica: el LLR se convierte en probabilidad con sigmoide; el ejemplo de la model card usa umbrales de 0,95 y 0,05 para decidir entre "probablemente IA", "probablemente real" o "incierto".
- Robustez simulada a canal telefonico: evaluado con linea telefonica simulada y con Opus a 16 kbps.
- Inferencia local: el grafo ONNX se ejecuta con onnxruntime en CPU y en navegador, sin que el audio salga del dispositivo.
- No soporta generacion de texto, codigo, vision, tool calling ni razonamiento multi-paso; es exclusivamente un clasificador de audio.

## Casos de uso

- Verificacion de notas de voz en aplicaciones de mensajeria: el modelo puede marcar un audio recibido como posiblemente sintetico antes de que el usuario actue, aunque las pruebas informales del autor detectaron falsos positivos en una nota de voz de WhatsApp, por lo que solo seria apto como aviso y no como decision.
- Investigacion en anti-spoofing: sirve como linea base reproducible para estudiar eleccion de capa, calibracion y transferencia de dominio en backbones congelados, con codigo y resultados publicados en Zenodo.
- Filtrado previo en pipelines de moderacion de contenido: puede ejecutarse en CPU sobre los primeros 4 segundos de cada clip para priorizar audios sospechosos antes de una revision humana.
- Demostraciones educativas en navegador: el Space asociado ejecuta el ONNX en el cliente, lo que permite ilustrar deteccion de deepfakes sin enviar audio a un servidor.
- Evaluacion de robustez de canales: util para medir como degradan las tasas de error al pasar por linea telefonica o codecs con perdida, con resultados publicados para esas condiciones.
- Prototipado de sistemas de autenticacion por voz: puede integrarse como senal auxiliar en un sistema ASV para senalar posibles ataques de sintesis, nunca como unico mecanismo de decision.

## Benchmarks y rendimiento

Resultados sobre la muestra de evaluacion de ASVspoof 2019 LA (9.800 clips, ataques A07-A19, la mayoria generadores no vistos en entrenamiento). Metrica EER, menor es mejor; media (desviacion tipica) sobre tres semillas de clasificador:

| Condicion | EER |
|---|---|
| Limpio | 1,7% (0,3) |
| Linea telefonica simulada | 2,2% (0,1) |
| Linea telefonica + ruido 15 dB | 8,1% (1,4) |
| Opus 16 kbps | 2,1% (0,3) |

Fuera de dominio, sobre los 31.779 clips de In-the-Wild (sin ajuste alguno): EER 18,0% (sd 1,5), AUC 0,888. Con la regla del demo, el 15,7% de los clips reales de In-the-Wild se muestran como "probablemente IA" y el 34,6% como inciertos, mientras que se detecta el 83,2% de los clips falsos.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 0,2 GB, por lo que la inferencia en float32 cabe en cualquier GPU consumer con holgura; en CPU el coste es bajo para clips de 4 segundos.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime (por ejemplo RTX 4090, A100, H100) es sobredimensionada para este modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer; tambien funciona en CPU y en navegador via WebAssembly/WebGPU segun el Space del autor.
- Opciones de despliegue: onnxruntime (Python o JavaScript), ejecucion local en navegador mediante el Space; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; el procesado se limita a los primeros 4 segundos del clip.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros detectores en la informacion disponible. Como referencia de categoria, el modelo se situa frente a detectores clasicos de ASVspoof entrenados de extremo a extremo (por ejemplo variantes de AASIST o RawNet2), pero no se aportan numeros de esos sistemas en la documentacion facilitada.

| Modelo | Parametros | Contexto | EER ASVspoof 2019 LA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoiceGuard (WavLM L6 + MLP) | no disponible | audio de 1-4 s | 1,7% (limpio) | MIT, solo investigacion | ONNX en Hugging Face |
| Alternativas de la categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente investigador: el autor indica explicitamente que no es una herramienta forense y que no debe usarse por si sola para decidir si una grabacion es genuina ni sustituir comprobaciones bancarias, de plataforma o policiales.
- Un solo corpus en ingles de grabaciones de estudio: notas de voz reales de aplicaciones de mensajeria o reproducidas por altavoz pueden marcarse como generadas por IA; el autor cita falsos positivos en una nota de voz de WhatsApp.
- La calibracion ajustada en audio limpio no transfiere a lineas telefonicas ruidosas ni a In-the-Wild: las probabilidades son demasiado confiadas en esos dominios, aunque el ranking se mantiene.
- Ventana corta: solo analiza los primeros 4 segundos; clips mas cortos o con habla tardia pueden quedar mal representados.
- Riesgo de alucinacion no aplica (no genera texto), pero si hay riesgo de falsos positivos y negativos con consecuencias sociales si se usa fuera de investigacion.
- La licencia MIT permite uso comercial segun el texto de la licencia, pero la etiqueta "research-only" de la model card expresa una restriccion de uso que conviene respetar; existe una tension entre ambas declaraciones que el integrador debe resolver.
- No hay datos publicados sobre sesgos por idioma, genero o acento mas alla del corpus de entrenamiento en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/voiceguard-wavlm-l6-mlp
- Demo en navegador: https://huggingface.co/spaces/MHkhan50/voiceguard-fake-voice-check
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24141726
- Software, notebooks y resultados (Zenodo): https://doi.org/10.5281/zenodo.24139946
- Repositorio GitHub: https://github.com/MHKhan50/voiceguard-crosslingual-audio-deepfake-detection
- ORCID del autor: https://orcid.org/0009-0001-2570-5686
