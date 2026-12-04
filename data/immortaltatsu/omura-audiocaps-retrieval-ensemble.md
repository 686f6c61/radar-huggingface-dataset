# immortaltatsu/omura-audiocaps-retrieval-ensemble

## Resumen

Omura AudioCaps Retrieval Ensemble es un sistema de recuperación multimodal texto↔audio desarrollado por Omura (OmuraHQ) para el motor de búsqueda Walrus Protocol. No se trata de un modelo único entrenado de cero, sino de un ensemble de fusión de puntuaciones (score fusion) que combina las salidas de varios codificadores CLAP congelados o parcialmente ajustados, junto con un adaptador sobre un modelo de embeddings de texto, para mejorar las métricas de recuperación sobre el conjunto de datos AudioCaps.

La relevancia del sistema reside en su enfoque de ingeniería: en lugar de reentrenar un codificador multimodal grande, aplica adaptadores residuales (DualAdapter) sobre los backbones CLAP de LAION y agrega las matrices de similitud mediante normalización CSLS y suma ponderada, con pesos seleccionados por descenso coordinado sobre el split de validación. El resultado reportado alcanza R@10 de 0,9004 en texto→audio y 0,9388 en audio→texto sobre el split de test de AudioCaps (883 clips y 4.308 captions).

El repositorio ocupa 1,7 GB e incluye checkpoints de adaptadores, torres de audio CLAP ajustadas y un script de reproducción. La licencia es Apache 2.0. No es un modelo generativo ni un embedder de propósito general: su alcance está limitado a la tarea de recuperación sobre AudioCaps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de fusión de puntuaciones sobre codificadores CLAP (HTSAT) y un modelo de embeddings de texto, con adaptadores residuales |
| Parametros totales | no disponible (depende de los backbones: larger_clap_general, larger_clap_music_and_speech, clap-htsat-unfused y embeddinggemma-2) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las captions de AudioCaps están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state dicts (.pt) para adaptadores y torres de audio; script Python de evaluación; artefacto JSON de resultados |

## Arquitectura y entrenamiento

El sistema combina cinco fuentes de puntuación. La primera es `laion/larger_clap_general` con un ensemble DualAdapter (checkpoints `ens_*.pt`, `sweep_*.pt` y `audiocaps_adapter.pt`), con peso 1,0. La segunda es `laion/larger_clap_music_and_speech` con DualAdapter, peso 0,5. La tercera es `laion/clap-htsat-unfused` congelado, peso 1,0. La cuarta es `google/embeddinggemma-2` con adaptador, peso 0,25. La quinta son dos fine-tunes de la torre de audio CLAP (`clap_audio_ft.pt` y `clap_audio_ft_all.pt`, con torre de texto congelada), cada uno con peso 0,25.

El pipeline aplica normalización CSLS (k=10) por fuente, suma ponderada de las matrices de similitud z-scoreadas y una CSLS final (k=10) sobre las puntuaciones fusionadas. Los pesos se seleccionaron mediante descenso coordinado sobre el split de validación de AudioCaps (rejilla de 0 a 4, paso 0,25, dos pasadas). Según la model card, el split de test se evaluó solo tras la selección y no se usaron clips ni captions de test en entrenamiento, early stopping ni selección de pesos. Los adaptadores son residuales sobre CLAP congelado y se distribuyen como state dicts de PyTorch con su configuración.

## Capacidades

- Recuperación texto→audio: dada una caption de texto, devuelve los clips de audio más similares del corpus indexado.
- Recuperación audio→texto: dado un clip de audio, devuelve las captions más relevantes.
- Fusión de múltiples codificadores mediante normalización CSLS y suma ponderada de similitudes.
- Uso de adaptadores residuales ligeros sobre backbones CLAP congelados, lo que permite ajuste específico de dominio sin reentrenar el backbone.
- Integración con un modelo de embeddings de texto (`google/embeddinggemma-2`) como fuente auxiliar de puntuación.
- No soporta generación de texto, tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Búsqueda de efectos de sonido por descripción textual: el sistema permite indexar un catálogo de clips y recuperar los más relevantes para una caption como "un perro ladrando en la distancia", usando la dirección texto→audio con R@10 de 0,9004 en AudioCaps.
- Anotación automática de clips de audio: dada una grabación, la dirección audio→texto (R@10 de 0,9388) sugiere captions candidatas para etiquetado asistido en bases de datos de audio.
- Construcción de motores de búsqueda de audio dentro de productos: el ensemble se integra en el backend de Omura Walrus Protocol y sirve como referencia para pipelines de retrieval con múltiples codificadores.
- Evaluación comparativa de codificadores CLAP: el script `fuse_audiocaps_ensemble.py` y el artefacto JSON permiten reproducir y comparar configuraciones de fusión sobre AudioCaps.
- Investigación en fusión de embeddings: el enfoque de CSLS por fuente más suma ponderada y selección de pesos por descenso coordinado es replicable para otras tareas de recuperación multimodal.
- Filtrado y organización de archivos de sonido en producción audiovisual: recuperación de clips por descripción para tareas de postproducción o gestión de librerías de audio.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split de test de AudioCaps (883 clips, 4.308 captions):

| Direccion | R@1 | R@5 | R@10 |
|---|---|---|---|
| texto → audio | 0,4499 | 0,7987 | 0,9004 |
| audio → texto | 0,5821 | 0,8732 | 0,9388 |

Resultados en el split de validación (selection split): texto→audio R@10 0,9390; audio→texto R@10 0,9551. La model card indica que la ganancia de la fusión es de aproximadamente 3–4 puntos de R@10 sobre la mejor fuente individual. No se proporcionan comparaciones con otros sistemas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; requiere cargar simultáneamente todos los codificadores componentes (dos variantes de larger_clap, clap-htsat-unfused, embeddinggemma-2 y dos torres de audio ajustadas), lo que implica una huella de memoria considerable.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del repositorio (1,7 GB) y la necesidad de múltiples encoders, se requiere una GPU con memoria suficiente para todos ellos en paralelo.
- ¿Cabe en GPU de consumo? No disponible; depende del número de encoders cargados simultáneamente y de la precisión empleada.
- Opciones de despliegue: el repositorio incluye un script de evaluación (`fuse_audiocaps_ensemble.py`) que espera la estructura del repositorio backend de Omura; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | R@10 texto→audio (AudioCaps) | Licencia |
|---|---|---|---|---|---|
| Omura AudioCaps Retrieval Ensemble | Ensemble de fusión | no disponible | no disponible | 0,9004 (test) | Apache 2.0 |
| laion/larger_clap_general | Codificador CLAP | no disponible | no disponible | no disponible | no disponible |
| laion/clap-htsat-unfused | Codificador CLAP | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados de benchmarks de los codificadores individuales en la información proporcionada, por lo que no es posible cuantificar la mejora relativa frente a cada alternativa. La model card indica que la fusión aporta 3–4 puntos de R@10 sobre la mejor fuente individual, pero no detalla qué fuente es ni sus cifras exactas.

## Limitaciones y advertencias

- Evaluado únicamente sobre AudioCaps; no es un embedder de audio de propósito general.
- Requiere todos los codificadores componentes en tiempo de inferencia, lo que incrementa coste computacional y memoria frente a un único modelo.
- La mayor parte del rendimiento proviene de los backbones CLAP; la ganancia de la fusión es moderada (3–4 puntos de R@10).
- Las captions de AudioCaps están en inglés, por lo que el comportamiento multilingüe no está validado.
- No se documentan sesgos específicos, pero al depender de CLAP y de un modelo de embeddings de texto, puede heredar sesgos de esos backbones.
- Riesgo de alucinación no aplica en sentido generativo, pero sí puede producir recuperaciones irrelevantes en dominios alejados de AudioCaps.
- La licencia Apache 2.0 permite uso comercial, pero los backbones subyacentes (CLAP de LAION, embeddinggemma-2 de Google) tienen sus propias licencias que deben verificarse por separado.
- El script de reproducción depende de la estructura del repositorio backend de Omura, lo que puede dificultar su uso fuera de ese entorno.

## Enlaces

- Hugging Face: https://huggingface.co/immortaltatsu/omura-audiocaps-retrieval-ensemble
- Repositorio backend de Omura (referenciado en la model card): https://github.com/OmuraHQ/omura-backend
- Organización Omura en GitHub: https://github.com/OmuraHQ
- Backbone CLAP general: https://huggingface.co/laion/larger_clap_general
- Backbone CLAP music and speech: https://huggingface.co/laion/larger_clap_music_and_speech
- Backbone CLAP HTSAT unfused: https://huggingface.co/laion/clap-htsat-unfused
- Modelo de embeddings de texto: https://huggingface.co/google/embeddinggemma-2
