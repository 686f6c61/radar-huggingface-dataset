# danew87/whisper-tiny-minds14-en-US

## Resumen

whisper-tiny-minds14-en-US es un ajuste fino (fine-tuning) de openai/whisper-tiny sobre el subconjunto en-US del dataset PolyAI/minds14, orientado a reconocimiento automático de habla (ASR) en ingles estadounidense. Lo desarrolla el usuario danew87 como parte de un ejercicio practico de un curso de audio (unidad 5) y esta publicado en Hugging Face con licencia no disponible.

El modelo parte de la arquitectura Whisper tiny de OpenAI (transformer encoder-decoder con unos 37,7 millones de parametros) y congela el encoder durante el entrenamiento, actualizando unicamente el decoder durante una epoca sobre los primeros 450 ejemplos del split de entrenamiento de MINDS-14 en configuracion en-US. El resultado es un modelo especializado en transcripcion de consultas bancarias en ingles de EE. UU., con un WER declarado de 0,3188 sobre los 113 ejemplos de evaluacion restantes.

Su relevancia es limitada y de caracter educativo: no es un modelo de proposito general ni compite con Whisper tiny original en dominios amplios, pero sirve como ejemplo reproducible de ajuste fino de ASR con pocos datos y de evaluacion con jiwer empleando normalizador de ingles de Whisper y cadenas sin normalizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny) |
| Parametros totales | 37.760.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper tiny, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper tiny de openai/whisper-tiny: un encoder y un decoder de tipo transformer disenados para transcripcion de audio, con 37.760.640 parametros en total. En este ajuste fino el encoder se mantuvo congelado y solo se entreno el decoder durante una epoca sobre los primeros 450 ejemplos en-US de PolyAI/minds14, en lotes de tamano 6, con el optimizador AdamW y una tasa de aprendizaje de 0,00001. Los ejemplos se procesaron de forma serial.

La evaluacion se realizo sobre los 113 ejemplos restantes del split de entrenamiento (es decir, train[450:]) usando la libreria jiwer, tanto con el normalizador de ingles de Whisper como sobre cadenas sin normalizar. Los valores se expresan como fracciones. El autor indica que la evaluacion cubre exclusivamente consultas bancarias en ingles estadounidense. No se documenta el uso de RLHF, DPO ni tecnicas adicionales de alineamiento, ni el numero total de tokens de audio procesados.

## Capacidades

- Reconocimiento automatico de habla (ASR) en ingles estadounidense, en particular sobre consultas bancarias del dominio MINDS-14.
- Transcripcion de audio a texto mediante el pipeline automatic-speech-recognition de transformers.
- Compatible con endpoints de inferencia del Hub (tag endpoints_compatible).
- Capacidad multilingue: no, el modelo esta entrenado y etiquetado solo para ingles (en).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento (thinking), vision o audio de entrada adicional: no disponible; solo entrada de audio para transcripcion.

## Casos de uso

- Transcripcion de consultas bancarias en ingles de EE. UU.: el modelo se ajusto sobre el dominio MINDS-14 en-US, por lo que es adecuado para prototipos de atencion al cliente bancaria donde el audio de entrada sea de ese dominio y acento.
- Evaluacion comparativa de tecnicas de ajuste fino: sirve como referencia reproducible para medir el efecto de congelar el encoder y entrenar solo el decoder con pocos datos (450 ejemplos) frente al modelo base whisper-tiny.
- Docencia y laboratorios de ASR: el repositorio documenta hiperparametros, tamano de lote, tasa de aprendizaje y metodologia de evaluacion con jiwer, lo que facilita su uso como ejercicio guiado en cursos de audio.
- Prototipado rapido de pipelines de transcripcion: al ser un modelo de 37,7 millones de parametros y 0,2 GB de repo, puede cargarse en entornos con recursos muy limitados para validar integraciones con transformers antes de escalar a modelos mayores.
- Generacion de datos etiquetados para entrenamiento posterior: las transcripciones producidas sobre audio bancario en-US pueden emplearse como pseudoetiquetas para revisar o ampliar datasets del dominio.
- Pruebas de regresion en sistemas de ASR: puede integrarse en baterias de test para detectar degradaciones en la transcripcion de un dominio concreto cuando se cambian versiones de librerias o normalizadores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| WER | MINDS-14 (PolyAI/minds14), config en-US, split train[450:] | 0,3187721369539551 |
| Orthographic WER (wer_ortho) | MINDS-14 (PolyAI/minds14), config en-US, split train[450:] | 0,3960518198642813 |

Los valores son fracciones. La evaluacion se realizo con jiwer, con normalizador de ingles de Whisper (WER) y sobre cadenas sin normalizar (wer_ortho). No se han publicado en la informacion disponible resultados de otros benchmarks ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 37,7 millones de parametros y un repo de 0,2 GB, el modelo es muy ligero y cabe holgadamente en GPUs de consumo, aunque no se proporcionan cifras concretas.
- GPU recomendadas: no disponibles en la informacion; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) seria suficiente, pero esto no esta documentado por el autor.
- Cabe en consumer GPU: si, por el reducido tamano del modelo (37,7 millones de parametros), aunque no se detalla una lista de GPUs validadas.
- Opciones de despliegue: transformers (libreria declarada), endpoints de inferencia del Hub (tag endpoints_compatible). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny-minds14-en-US | 37.760.640 | no disponible | WER 0,3188 en MINDS-14 en-US train[450:] | no disponible | Hugging Face (danew87) |
| openai/whisper-tiny (modelo base) | ~37,7 millones (segun metadatos del base) | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face (openai) |
| Otros ajustes de whisper-tiny sobre MINDS-14 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base declarado (openai/whisper-tiny); no se dispone de datos de benchmarks del base ni de otros ajustes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el autor indica explicitamente que la evaluacion cubre solo consultas bancarias en ingles estadounidense; el rendimiento fuera de ese dominio no esta medido.
- Entrenamiento minimo: una sola epoca sobre 450 ejemplos con encoder congelado y tasa de aprendizaje 0,00001; es probable que el ajuste sea superficial y no generalice bien.
- Evaluacion no verificada: los valores de WER y wer_ortho figuran con "verified": false en el model-index.
- Idioma: solo ingles (en); no se garantiza comportamiento en otros idiomas.
- Sesgos conocidos: no disponibles en la informacion.
- Riesgo de alucinacion en transcripcion: no cuantificado; como todo modelo Whisper, puede generar texto plausible en segmentos de audio ambiguos o con ruido, pero no hay datos especificos para este ajuste.
- Licencia: no disponible, por lo que no se puede confirmar si el uso comercial esta permitido; conviene consultar la licencia del modelo base openai/whisper-tiny antes de desplegarlo.
- Uso en produccion: el modelo no esta pensado para produccion; su contexto es educativo (curso de audio, unidad 5) y su tamano y datos de entrenamiento son muy limitados.
- Sin datos de cuantizacion, latencia ni despliegue en servidores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danew87/whisper-tiny-minds14-en-US
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset MINDS-14: https://huggingface.co/datasets/PolyAI/minds14
