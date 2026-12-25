# MHkhan50/voiceguard-wavlm-l6-mlp

## Resumen

VoiceGuard es un detector de voz sintetica (audio deepfake) desarrollado por Muzammal Hussain que emite un log-likelihood ratio (LLR) indicando si un fragmento corto de habla es generado por IA o real. Emplea caracteristicas congeladas de WavLM Base+ extraidas de la capa 6, aplica mean pooling sobre los primeros 4 segundos del audio y pasa el vector resultante por un MLP pequeno entrenado sobre ASVspoof 2019 LA, con una calibracion ajustada sobre el conjunto de desarrollo. Todo el pipeline (encoder WavLM hasta la capa 6, pooling, MLP y calibracion) esta empaquetado en un unico grafo ONNX de aproximadamente 0,2 GB, lo que facilita el despliegue en inferencia ligera.

El modelo es relevante porque demuestra que una representacion intermedia congelada de un encoder de habla auto-supervisado, combinada con una cabeza clasificadora minima, alcanza tasas de error competitivas en deteccion de deepfakes (EER del 1,7 % en ASVspoof 2019 LA en condiciones limpias) con un coste computacional muy bajo. El autor lo publica con fines de investigacion, acompanado de un paper en Zenodo sobre seleccion de capa, transferencia de calibracion y un pitfall de padding, y de una demo en navegador que ejecuta el modelo en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM Base+ congelado (hasta capa 6) + mean pooling + MLP + calibracion, exportado a ONNX |
| Parametros totales | no disponible (repo de 0,2 GB; el MLP es de tamano reducido) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 4 segundos de audio a 16 kHz (el modelo solo mira los primeros 4 s) |
| Tipos de cuantizacion | no disponible (solo se distribuye el grafo ONNX en float32) |
| Idiomas soportados | no disponible (entrenado sobre un corpus en ingles de estudio, ASVspoof 2019 LA) |
| Licencia | MIT |
| Formato de pesos | ONNX (`voiceguard.onnx`), con ficheros auxiliares `model_card.json` y `parity.json` |

## Arquitectura y entrenamiento

El modelo utiliza WavLM Base+ como extractor de caracteristicas congelado, truncado en la capa 6. Sobre las activaciones de esa capa se aplica un mean pooling a lo largo de los primeros 4 segundos de audio (entrada float32 mono a 16 kHz, sin padding). El vector resultante alimenta un MLP pequeno que produce un log-likelihood ratio (positivo indica audio generado por IA). La calibracion del LLR se ajusto sobre una muestra del conjunto de desarrollo. Todo el pipeline se ha fusionado en un unico grafo ONNX con input `waveform` de forma `[1, n]` y output `llr`.

El entrenamiento se realizo con los 25.380 clips de entrenamiento de ASVspoof 2019 LA (ataques A01-A06), audio de estudio limpio. No se aplico RLHF ni DPO; el ajuste se limita a la cabeza MLP sobre caracteristicas congeladas. El paper asociado analiza la eleccion de capa (por que la capa 6), la transferencia de la calibracion entre dominios y un pitfall relacionado con el padding del audio.

## Capacidades

- Clasificacion binaria de audio como generado por IA o real mediante un log-likelihood ratio continuo.
- Deteccion de speech deepfakes y ataques de spoofing en el marco de ASVspoof.
- Salida calibrada como probabilidad mediante sigmoide del LLR (bajo un prior equilibrado).
- Entrada de audio de 1 a 4 segundos a 16 kHz mono, sin padding.
- Inferencia en ONNX Runtime, ejecutable en CPU o en navegador (demo en Hugging Face Spaces).
- No soporta tool calling, agentes, vision, audio generativo ni capacidades multilingues declaradas.

## Casos de uso

- Investigacion en deteccion de deepfakes de voz: uso como linea base reproducible con caracteristicas congeladas de WavLM y calibracion documentada, util para comparar seleccion de capa y estrategias de pooling.
- Filtrado previo en pipelines de datos de audio: descartar clips sospechosos de ser sinteticos antes de entrenar modelos de reconocimiento de voz o de identificacion de hablante, gracias a su bajo coste en ONNX.
- Demo interactiva en navegador: la Space asociada ejecuta el grafo ONNX en el cliente sin enviar audio al servidor, adecuada para validacion cualitativa y divulgacion.
- Analisis de ataques en condiciones de canal: el paper reporta EER en escenarios simulados de linea telefonica, ruido a 15 dB y Opus a 16 kbps, lo que permite evaluar robustez frente a degradaciones reales de telefonia o mensajeria.
- Educacion y formacion en seguridad de audio: ilustra como un encoder auto-supervisado congelado mas una cabeza minima puede detectar voz sintetica, con codigo y notebooks publicos.
- Benchmark academico de transferencia de calibracion: util para estudiar como las probabilidades calibradas en audio limpio se degradan en dominios fuera de distribucion (In-the-Wild, telefonos, notas de voz).

## Benchmarks y rendimiento

Resultados en la muestra de evaluacion de ASVspoof 2019 LA (9.800 clips, ataques A07-A19, la mayoria generadores no vistos en entrenamiento). Metrica: equal error rate (EER, menor es mejor), media (desviacion tipica) sobre tres semillas del clasificador.

| Condicion | EER |
|---|---|
| Limpio | 1,7 % (0,3) |
| Linea telefonica simulada | 2,2 % (0,1) |
| Linea telefonica + ruido 15 dB | 8,1 % (1,4) |
| Opus 16 kbps | 2,1 % (0,3) |

Fuera de dominio, sobre los 31.779 clips completos de In-the-Wild (sin ajuste alguno): EER 18,0 % (sd 1,5), AUC 0,888. Con la regla de decision de la demo, el 15,7 % de los clips reales de In-the-Wild se clasifican como "probablemente generados por IA" y el 34,6 % como inciertos, mientras que se detecta el 83,2 % de los clips falsos. El habla real es la principal fuente de error.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,2 GB y el grafo ONNX se distribuye en float32; la huella en memoria es del orden de cientos de MB, apta para CPU.
- GPU recomendadas: no se requieren GPU dedicadas; funciona en CPU con ONNX Runtime. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) aceleraria la inferencia, pero no se publican datos especificos.
- Cabe en GPU consumer y en portatiles sin GPU discreta.
- Opciones de despliegue: ONNX Runtime (Python, navegador via WebAssembly/WebGPU), integracion en pipelines personalizados; no se proporcionan artefactos para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de audio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoiceGuard (WavLM L6 + MLP) | Clasificador de audio en ONNX | WavLM congelado capa 6 + MLP calibrado | 1,7 % ASVspoof 2019 LA limpio; 18,0 % In-the-Wild | MIT | Hugging Face, repo 0,2 GB |
| WavLM Base+ (Chen et al., 2022) | Encoder de habla auto-supervisado | Preentrenamiento auto-supervisado | No aplica como detector sin cabeza | MIT (segun publicacion original) | Hugging Face, Microsoft |
| AASIST (Jung et al., 2022) | Detector anti-spoofing end-to-end | Grafos atencionales sobre espectrogramas | Linea base habitual en ASVspoof 2019 LA; valor exacto no disponible en esta ficha | No disponible | GitHub, Hugging Face |
| Modelos anti-spoofing de la competicion ASVspoof 2019 | Sistemas participantes | Diversas arquitecturas | Variable; EER frecuentemente por debajo del 3 % en LA | Segun participante | No disponible |

Los datos de los modelos comparables no estan presentes en la informacion proporcionada mas alla de referencias generales; cualquier cifra adicional deberia consultarse en las fuentes originales.

## Limitaciones y advertencias

- Uso solo para investigacion segun el autor; no es una herramienta forense y no debe emplearse por si sola para decidir si una grabacion es autentica.
- Entrenado con un unico corpus en ingles de grabaciones de estudio (ASVspoof 2019 LA); el comportamiento fuera de ese dominio es incierto.
- Las notas de voz reales de aplicaciones de mensajeria o reproducidas por un altavoz pueden clasificarse erroneamente como generadas por IA (el autor reporta falsos positivos en notas de voz de WhatsApp).
- La calibracion ajustada en audio limpio no transfiere bien a lineas telefonicas ruidosas ni a In-the-Wild: las probabilidades son demasiado confiadas en esos dominios, aunque el ranking relativo se mantiene.
- Solo procesa los primeros 4 segundos del audio; clips mas largos requieren troceado y agregacion externos.
- En In-the-Wild el 15,7 % de clips reales se etiquetan como "probablemente generados por IA" y el 34,6 % como inciertos con la regla de la demo, lo que implica una tasa elevada de falsos positivos.
- No sustituye comprobaciones bancarias, de plataforma o policiales; no debe decidir acciones sobre personas.
- Aunque la licencia es MIT, las etiquetas y la model card indican explicitamente "research-only", lo que introduce una ambiguedad en cuanto a uso comercial que conviene aclarar con el autor antes de desplegar en produccion.
- No se especifican sesgos demograficos, de acento ni de genero en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/voiceguard-wavlm-l6-mlp
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24141726
- Software y resultados (Zenodo): https://doi.org/10.5281/zenodo.24139946
- Repositorio GitHub: https://github.com/MHKhan50/voiceguard-crosslingual-audio-deepfake-detection
- Demo en navegador (Hugging Face Spaces): https://huggingface.co/spaces/MHkhan50/voiceguard-fake-voice-check
- Perfil del autor: https://masmatixinnovations.co.uk/muzammal-hussain.html
- WavLM (Chen et al., 2022): https://arxiv.org/abs/2110.13900
- ASVspoof 2019 (Wang et al., 2020): https://arxiv.org/abs/1911.01601
