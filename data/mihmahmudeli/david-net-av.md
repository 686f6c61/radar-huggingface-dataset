# MIHMahmudEli/david-net-av

## Resumen

DAVID-Net es un modelo de deteccion de deepfakes audiovisuales desarrollado por MIHMahmudEli. Su tarea principal es la atribucion en cuatro cuadrantes de autenticidad: clasifica un clip audiovisual en una de cuatro categorias (video real o falso combinado con audio real o falso) y emite ademas un veredicto independiente para cada flujo (video y audio). Resuelve el problema de la deteccion binaria de deepfakes, que no distingue que modalidad ha sido manipulada, algo relevante en peritaje forense digital.

El modelo procesa clips de 4 segundos mediante dos backbones congelados: VideoMAE ViT-B para el flujo visual y WavLM Base+ para el flujo de audio. Los indicios de falsificacion de cada flujo se mantienen separados de la sincronizacion labio-audio en subespacios ortogonales, y cuando falta un flujo se sustituye por tokens nulos aprendibles. El repositorio contiene el checkpoint de la fase A (backbones congelados, semilla 42) en formato safetensors, con un tamano de repositorio de 0,3 GB.

Es relevante ahora porque aborda una tarea mas granular que la deteccion binaria habitual, con resultados competitivos en el conjunto FakeAVCeleb (AUC de clip de 0,976 en media de cinco semillas) y licencia MIT, lo que facilita su uso en investigacion y prototipos forenses. El manuscrito que describe el modelo esta en revision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal audiovisual con backbones congelados: VideoMAE ViT-B (video) y WavLM Base+ (audio), con subespacios ortogonales para indicios de falsificacion y sincronizacion labio-audio, y tokens nulos aprendibles para flujos ausentes |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa clips de 4 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (archivo `david_net_best.safetensors`) |

## Arquitectura y entrenamiento

DAVID-Net combina dos codificadores congelados: VideoMAE ViT-B para el flujo visual y WavLM Base+ para el flujo de audio. Sobre esas representaciones, el modelo separa los indicios de falsificacion de cada flujo respecto de la sincronizacion labio-audio proyectandolos en subespacios ortogonales, de modo que la decision de autenticidad de cada modalidad no se confunda con la coherencia entre labios y voz. Cuando un flujo no esta disponible (por ejemplo, un clip sin audio), el modelo lo sustituye por tokens nulos aprendibles, lo que permite inferencia con video solo o audio solo.

El entrenamiento se realizo exclusivamente sobre FakeAVCeleb, con una particion de test disjunta por identidad (863 clips por semilla). El checkpoint publicado corresponde a la fase A (backbones congelados), semilla 42, y es el mejor checkpoint de la ejecucion EXP_011. El repositorio de experimentos documenta 175 ejecuciones con sus registros y auditorias. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificacion de clips audiovisuales en cuatro cuadrantes de autenticidad (video real/falso x audio real/falso).
- Veredicto independiente por flujo: deteccion de video falso y de audio falso por separado.
- Deteccion binaria de deepfake a nivel de clip.
- Inferencia con modalidad ausente gracias a los tokens nulos aprendibles (video con audio, solo video o solo audio).
- Procesamiento de clips de 4 segundos con sincronizacion labio-audio como senal auxiliar.
- No dispone de generacion de texto, razonamiento, codigo ni tool calling: es un clasificador, no un modelo generativo.
- Capacidades multilingues: no disponibles (no es una capacidad aplicable a este tipo de modelo).

## Casos de uso

- Triaje forense de material audiovisual: el modelo puede priorizar clips sospechosos en un flujo de revision pericial, devolviendo un cuadrante de autenticidad y puntuaciones de riesgo por flujo que el analista pondera antes de una inspeccion manual.
- Verificacion de contenido en plataformas: integrado como filtro previo en pipelines de moderacion, permite marcar clips con audio o video potencialmente sinteticos antes de la revision humana, aprovechando que procesa clips de 4 segundos de forma rapida.
- Analisis de audio solo: mediante los tokens nulos para el flujo de video, el modelo puede evaluar grabaciones de voz aisladas en tareas de deteccion de speech sintetizado, con AUC de 1,000 en FakeAVCeleb y 0,839 en transferencia zero-shot a ASVspoof 2019 LA.
- Investigacion en deteccion multimodal: el checkpoint y el codigo asociado sirven como linea base reproducible (semilla 42, splits verificables por SHA-256) para comparar metodos de atribucion de deepfakes en cuatro cuadrantes.
- Auditoria de sincronizacion labio-audio: al separar la senal de sincronizacion de los indicios de falsificacion por flujo, el modelo ayuda a distinguir un video con lip-sync manipulado de un video con audio sintetizado independiente.
- Prototipos de peritaje digital con licencia permisiva: la licencia MIT permite integrar el checkpoint en herramientas internas de analisis sin restricciones de uso comercial, siempre que se respeten las licencias de los datos de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en la particion de test de FakeAVCeleb disjunta por identidad (863 clips por semilla):

| Modelo | Clip AUC | Video AUC | Audio AUC | Quadrant macro-F1 |
|---|---|---|---|---|
| Este checkpoint (EXP_011, semilla 42) | 0,973 | 0,973 | 1,000 | 0,924 |
| DAVID-Net Phase A, cinco semillas (media ± SD) | 0,976 ± 0,006 | 0,979 ± 0,003 | 0,999 ± 0,002 | 0,918 ± 0,017 |
| AVFF re-implementacion, cinco semillas | 0,981 ± 0,003 | 0,978 ± 0,003 | 1,000 ± 0,000 | no disponible |

Transferencia zero-shot del modelo de cinco semillas: 0,839 ± 0,019 AUC en ASVspoof 2019 LA y 0,691 ± 0,021 en In-the-Wild (a traves del token nulo de video); la cabeza de video alcanza 0,656 ± 0,026 en Celeb-DF v2 y se queda cerca del azar en los ediciones cortas de lip-sync de LAV-DF. En deteccion binaria, DAVID-Net esta a la par de AVFF (p de Holm = 0,163) mientras devuelve ademas el cuadrante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 0,3 GB, lo que sugiere que el checkpoint cabe holgadamente en GPUs de consumo, aunque los backbones congelados (VideoMAE ViT-B y WavLM Base+) anaden memoria durante la extraccion de caracteristicas.
- GPU recomendadas: no disponible; por el tamano del modelo, una GPU de consumo con al menos 8 GB de VRAM deberia ser suficiente para inferencia en clips de 4 segundos, y una A100 o H100 permitiria procesar lotes mayores.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del repositorio (0,3 GB), aunque no se publican requisitos minimos verificados.
- Opciones de despliegue: script `predict.py` del repositorio de GitHub (descarga el checkpoint automaticamente), descarga manual via `huggingface_hub` (`hf_hub_download`), y la demo web en Vercel. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (FakeAVCeleb) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DAVID-Net (este modelo) | no disponible | clips de 4 s | Clip AUC 0,976; macro-F1 0,918 (5 semillas) | MIT | Hugging Face + GitHub + demo |
| AVFF (re-implementacion del autor) | no disponible | clips audiovisuales | Clip AUC 0,981; Video AUC 0,978; Audio AUC 1,000 | no disponible | no disponible |
| Otros detectores audiovisuales de deepfake | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa publicada por el autor es frente a una re-implementacion de AVFF, con rendimiento binario equivalente y la ventaja de que DAVID-Net devuelve ademas el cuadrante de atribucion.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre FakeAVCeleb: los umbrales ajustados en ese corpus no transfieren a otras fuentes, y la transferencia zero-shot cae de forma notable (0,691 AUC en In-the-Wild, 0,656 en Celeb-DF v2, cerca del azar en LAV-DF).
- La rama visual no detecta manipulaciones de lip-sync guiadas por voz que no haya visto durante el entrenamiento.
- Las tasas de error varian entre corpus y grupos demograficos; no se han publicado analisis detallados de sesgo en la informacion disponible.
- Riesgo de falsos positivos y negativos: las puntuaciones son senales de riesgo probabilisticas para que un analista las pondere, no veredictos.
- No debe usarse como unica base para tomar decisiones sobre personas.
- Es una herramienta de investigacion para triaje forense, no un sistema de produccion validado.
- La licencia del modelo es MIT, pero los datos de entrenamiento conservan sus propias licencias; es necesario revisar la tarjeta del dataset antes de uso comercial.
- El manuscrito que describe el modelo esta en revision, por lo que los resultados no han sido revisados por pares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIHMahmudEli/david-net-av
- Codigo: https://github.com/MIHMahmudEli/david-net-av
- Repositorio de experimentos (175 ejecuciones, registros y auditorias): https://huggingface.co/MIHMahmudEli/davidnet-experiments
- Dataset (caracteristicas, caches de clips, manifiestos): https://huggingface.co/datasets/MIHMahmudEli/david-net-av
- Demo: https://david-net-av.vercel.app/
