# labhamlet/gramt-binaural-frame

## Resumen

PinnaNet-ILD (GRAM-T-Binaural) es un modelo de representacion de audio binaural desarrollado por Goksenin Yuksel (Radboud University) dentro de la familia GRAM (General Purpose Audio Representation Model). Se trata de un autoencoder enmascarado multi-canal (multi-channel masked autoencoder) entrenado de forma auto-supervisada sobre AudioSet, disenado para aprender representaciones espaciales de audio a partir de escenas sonoras simuladas realistas.

El modelo procesa dos canales (log-mel izquierdo y derecho), de modo que la diferencia de nivel interaural (ILD) queda codificada implicitamente en el par de espectrogramas. Su encoder es un ViT-Base de 12 capas con 111,4 millones de parametros, y su innovacion principal es la capacidad de razonamiento espacial nativo: localizacion binaural, robustez a ruido y reverberacion, y clasificacion de sonido en condiciones adversas.

Es relevante porque la mayoria de modelos de audio open source trabajan con audio mono y no modelan la informacion espacial. GRAM-Binaural cubre ese hueco con una licencia MIT permisiva y un pipeline de extraccion de caracteristicas compatible con `transformers`, pensado para fine-tuning con cabezales lineales en tareas de analisis de escenas sonoras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-Base (12 capas) como encoder de un autoencoder enmascarado multi-canal; patch extractor convolucional 2D de una capa |
| Parametros totales | 111.365.632 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; procesa clips en fragmentos no solapados de 2 segundos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Todos los idiomas en teoria, principalmente ingles (segun la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

GRAM es un autoencoder enmascarado multi-canal que aprende representaciones espaciales reconstruyendo parches enmascarados de espectrogramas multi-canal. Un patch extractor formado por una unica capa convolucional con filtros 2D divide cada espectrograma multi-canal en n parches no solapados; los embeddings de los parches no enmascarados alimentan un encoder ViT-Base de 12 capas, cuyas representaciones de parche se usan para fine-tuning posterior. El modelo emplea MWMAE (Multi-window multi-head attention) y aumentaciones RIR (respuesta al impulso de sala) para lograr robustez frente a ruido y reverberacion.

El entrenamiento es auto-supervisado sobre AudioSet (1,74 millones de videos de YouTube de 10 segundos). Para generar escenas naturalistas se uso la plataforma Soundspace 2.0 sobre 85.000 escenas divididas en 70.000 de entrenamiento (70 casas Matterport3D) y 15.000 de test (15 casas), anadiendo ruido de fondo con WHAMR!. La variante de este repositorio, GRAM-Binaural, trabaja con dos canales; existe tambien GRAM-Ambisonics para audio de cuatro canales en formato Ambisonics de primer orden. La familia PinnaNet incluye ademas las variantes ITD (con diferencia de tiempo interaural explicita) e IPD (con coseno y seno de la diferencia de fase interaural).

## Capacidades

- Extraccion de caracteristicas de audio para tareas downstream (pipeline `feature-extraction`).
- Clasificacion de sonido ambiental (entrenado sobre AudioSet; evaluado en FSD50K y ESC50 segun la model card).
- Localizacion binaural nativa de fuentes sonoras.
- Localizacion en formato Ambisonics (en la variante GRAM-Ambisonics de la familia).
- Reconocimiento de voz en entornos muy ruidosos y reverberantes.
- Conteo de hablantes (speaker counting) mediante cabezales lineales sobre las representaciones.
- Razonamiento espacial sobre escenas sonoras.
- Tres estrategias de agregacion de embeddings: "raw" (recomendada, embeddings por frame con mean temporal), "mean" y "cls".
- Normalizacion de sonoridad opcional a -14 dBFS RMS en el feature extractor (`loudness_normalise`).
- No dispone de generacion de texto, tool calling, agentes ni capacidades de vision.

## Casos de uso

- Localizacion de fuentes sonoras en dispositivos binaurales: el modelo codifica la ILD en los dos espectrogramas de entrada, por lo que puede alimentar un cabezal de regresion de direccion para auriculares, gafas o robots con microfonos estereo.
- Clasificacion de eventos acusticos en entornos reales: con 111 M de parametros y robustez a reverberacion, es adecuado para monitorizacion urbana o industrial donde el audio llega con ruido y eco.
- Reconocimiento de voz en condiciones adversas: las representaciones de GRAM-Binaural sirven como front-end congelado para ASR en escenarios ruidosos, reduciendo la necesidad de datos etiquetados.
- Conteo de hablantes en reuniones: las estrategias "raw" y "mean" generan un vector fijo independiente de la duracion del clip, lo que permite un cabezal ligero para estimar el numero de interlocutores.
- Analisis de escenas para audio espacial y realidad aumentada: el modelo puede extraer representaciones de escenas Ambisonics o binaurales para indexar y describir contenido sonoro en aplicaciones de AR/VR.
- Investigacion en representaciones de audio: al ser un modelo auto-supervisado con licencia MIT y codigo abierto, sirve como backbone congelado para experimentos de transferencia en tareas de audio (HEAR benchmark).
- Deteccion de anomalias acusticas en vigilancia: la extraccion de caracteristicas por frame ("raw") permite analizar clips largos sin depender de la duracion total.

## Benchmarks y rendimiento

La model card menciona resultados state-of-the-art en tareas downstream como FSD50K, ESC50 y el benchmark HEAR (obtenidos sin normalizacion de sonoridad), pero no se incluyen cifras numericas en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 111,4 M de parametros; en fp32 ocupa aproximadamente 0,45 GB de pesos y en fp16 unos 0,22 GB. El tamano del repositorio es de 0,4 GB. Con activaciones y lotes pequenos, cabe holgadamente en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); tambien funciona en CPU para inferencia por lotes pequenos. En A100 o H100 se puede procesar en lotes grandes para extraccion masiva de caracteristicas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` con `AutoModel` y `AutoFeatureExtractor` (requiere `trust_remote_code=True`); no consta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de texto.
- Latencia y throughput: no disponibles en la informacion proporcionada. El procesamiento se realiza en fragmentos de 2 segundos, lo que facilita el streaming por bloques.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PinnaNet-ILD (GRAM-Binaural) | 111,4 M | Audio binaural (2 canales), fragmentos de 2 s | Extraccion de caracteristicas de audio espacial | MIT | Hugging Face, transformers |
| PinnaNet-ITD | no disponible | Audio binaural + ITD explicita | Extraccion de caracteristicas de audio espacial | MIT | Hugging Face |
| PinnaNet-IPD | no disponible | Audio binaural + cos/sin de IPD | Extraccion de caracteristicas de audio espacial | MIT | Hugging Face |
| GRAM-Ambisonics | no disponible | Audio Ambisonics de primer orden (4 canales) | Extraccion de caracteristicas de audio espacial | MIT | Repositorio del proyecto |

No se dispone de datos de rendimiento comparativo con otros modelos de audio como AST, BEATs o WavLM en la informacion proporcionada; la model card solo indica resultados state-of-the-art en FSD50K, ESC50 y HEAR sin cifras.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se realizo sobre AudioSet (YouTube), por lo que hereda los sesgos de dominio y de distribucion de ese dataset.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las representaciones pueden ser poco fiables en dominios acusticos alejados de las escenas simuladas de entrenamiento.
- Limitaciones de contexto o idioma: la model card indica soporte de todos los idiomas pero principalmente ingles; el modelo procesa clips en fragmentos de 2 segundos, por lo que fenomenos de larga duracion requieren agregacion manual.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el codigo personalizado (`custom_code`) debe revisarse antes de desplegar en produccion.
- Caveat importante: requiere `trust_remote_code=True` en `transformers`, lo que implica ejecutar codigo del autor; auditar el codigo antes de usar en entornos sensibles.
- El modelo es un extractor de caracteristicas, no un clasificador final: necesita un cabezal o fine-tuning para tareas concretas.
- El repositorio cambio de nombre el 15 de diciembre de 2026 (antes `labhamlet/gramt-binaural-frame`); las referencias antiguas redirigen, pero conviene actualizar los scripts.
- La normalizacion de sonoridad a -14 dBFS esta activada por defecto y los resultados HEAR se obtuvieron sin ella; hay que ser consistente entre entrenamiento y evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/labhamlet/gramt-binaural-frame
- Repositorio del proyecto: https://github.com/labhamlet/GRAM-T
- Paper: https://arxiv.org/abs/2506.00934
- Variante ITD: https://huggingface.co/labhamlet/PinnaNet-ITD
- Variante IPD: https://huggingface.co/labhamlet/PinnaNet-IPD
- Dataset de entrenamiento: https://huggingface.co/datasets/agkphysics/AudioSet
