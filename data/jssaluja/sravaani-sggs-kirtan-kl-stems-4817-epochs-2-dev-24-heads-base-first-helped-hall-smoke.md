# jssaluja/sravaani-sggs-kirtan-kl-stems-4817-epochs-2-dev-24-heads-base-first-helped-hall-smoke

## Resumen

SraVaani Kirtan KL Stems es un modelo de reconocimiento automatico del habla (ASR) en punyabi (codigo `pa`) especializado en transcripcion de kirtan y paath, desarrollado por el usuario `jssaluja` dentro del proyecto `gurbani-asr-tools`. Se trata de un ajuste fino (fine-tuning) del modelo base `jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first`, entrenado mediante destilacion de conocimiento con una copia congelada del propio modelo base como profesor, con el objetivo de mejorar la robustez frente a condiciones acusticas adversas tipicas de una sala de gurdwara: reverberacion, desplazamiento de tono, filtrado telefonico y mayor presencia de instrumentos.

El modelo emplea una arquitectura FastConformer con cabecera CTC (segun las etiquetas de la model card) y cuenta con `433,489,503` parametros entrenables. Su relevancia radica en que aborda un dominio muy especifico y poco cubierto por los ASR generalistas: la transcripcion de canto devocional sij (kirtan) y recitacion (paath) en entornos reverberantes, con evaluacion cuantitativa en conjuntos oficiales y versiones simuladas de sala.

El repositorio ocupa 29.8 GB e incluye los pesos en `final/model.pt`, compatible con `final/gurbani_512.model` y con los scripts de exportacion a ONNX (`export_sravaani_onnx.py`) y Core ML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cabecera CTC (segun tags de la model card) |
| Parametros totales | 433,489,503 parametros entrenables (segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | punyabi (`pa`) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`final/model.pt`); exportable a ONNX y Core ML |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo base SraVaani, que segun los tags emplea FastConformer (un encoder Conformer con subsampling tipo FastConformer) y decodificacion CTC. El entrenamiento se realizo mediante destilacion de conocimiento en linea: una copia congelada del modelo base actua como profesor y el modelo en entrenamiento como estudiante. El profesor escucha voces separadas con BS-RoFormer mas 0.25 veces los instrumentos en seco, mientras que el estudiante escucha instrumentos mas fuertes con reverberacion de sala, cambio de tono y sonido telefonico. La perdida del profesor solo se aplica a clips en los que el profesor transcribio su version limpia mejor que el estudiante la suya (al menos 2 caracteres de NCER de diferencia).

Los datos de entrenamiento consisten en 2,637 stems de kirtan "core" y 2,180 stems de Sukhpal no-raag, mezclados 50/50 por lote. La ganancia de instrumentos para el estudiante se muestrea al 60% entre 1.1 y 1.4 y al 40% entre 1.4 y 1.6, manteniendo las voces como maximo 5 dB por debajo de los instrumentos. Se aplican aumentos de velocidad (0.9, 1.0, 1.1), cambio de tono de +2 semitonos (p=0.25), reverberacion de sala (p=1), filtrado telefonico (p=1) y variacion de volumen de +-6 dB. Las colecciones Fremont y Sidak no se aumentan porque ya son grabaciones de sala. Se descartan clips cuando el NCER del profesor supera el 10% en su version limpia o el 15% en la version del estudiante. El entrenamiento incluye replay de un 25% de paath hablado limpio (120 clips) y un 2.5% de musica (32 clips), con una guarda de paath que impide seleccionar una epoca como mejor si su NCER de validacion de paath empeora mas de 0.1 puntos respecto a la version v5. Las ponderaciones de perdida son `kl=0.5`, `ctc=1`, `enc=0.05` y auxiliares `base_head=0.3`, `first_head=0.3`, con optimizador AdamW a `lr=1e-05` (warmup + cosine), 2 epocas, 16 pasos por epoca y tamano de lote 8.

## Capacidades

- Reconocimiento automatico del habla en punyabi (`pa`), orientado a transcripcion de kirtan y paath.
- Robustez frente a condiciones acusticas simuladas de sala de gurdwara: reverberacion, filtrado telefonico, cambio de tono y mayor nivel de instrumentos.
- Salida CTC con cabeceras base y auxiliares (`base_head`, `first_head`).
- Compatibilidad con exportacion a ONNX y Core ML para despliegue en distintos entornos.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion de kirtan en directo desde grabaciones de gurdwara: el modelo esta entrenado especificamente con reverberacion de sala y presencia de instrumentos, por lo que es adecuado para transcribir canto devocional grabado en entornos reales donde los ASR generalistas degradan su tasa de error.
- Archivado y busqueda de recitaciones de paath: con WER del 0.45% en el conjunto de validacion de paath en estudio y 7.67% en la version oficial, permite generar transcripciones indexables de recitaciones para busqueda textual posterior.
- Separacion y transcripcion de stems: al estar entrenado sobre stems de kirtan (voces + instrumentos con ganancias controladas), encaja en pipelines que separan voces con BS-RoFormer y transcriben la mezcla resultante.
- Despliegue en dispositivos con exportacion ONNX/Core ML: la compatibilidad documentada con `export_sravaani_onnx.py` y Core ML permite integrar el modelo en aplicaciones moviles o de escritorio para transcripcion local sin conexion.
- Evaluacion de calidad de grabaciones: el modelo puede usarse como referencia para medir la degradacion de transcripcion entre una version limpia y una version con reverberacion o filtrado telefonico, comparando WER/CER/nCER.
- Investigacion en ASR de bajo recurso: el esquema de destilacion con profesor congelado y aumentos especificos de dominio sirve como plantilla reproducible para otros dominios religiosos o musicales con datos limitados.
- Filtrado de contenido musical frente a habla: el modelo distingue clips de musica (0/16 salidas no vacias en el conjunto held-out) frente a paath hablado, util para enrutar audios en un pipeline de procesamiento.

## Benchmarks y rendimiento

Resultados de test publicados en la model card (evaluados una vez tras el entrenamiento; profesor = modelo base, estudiante = epoca 2):

| Conjunto | Clips | Profesor WER / CER / nCER | Estudiante WER / CER / nCER |
|---|---:|---|---|
| Kirtan (oficial) | 32 | 2.98% / 1.18% / 0.65% | 2.98% / 1.18% / 0.65% |
| Kirtan (oficial), version sala fija | 32 | 17.87% / 8.24% / 7.70% | 16.60% / 7.06% / 6.40% |
| Paath (oficial) | 32 | 7.80% / 2.22% / 1.30% | 7.67% / 2.25% / 1.41% |
| Paath (oficial), version sala fija | 32 | 46.16% / 21.78% / 19.43% | 45.90% / 22.37% / 20.08% |
| Musica held-out (salidas no vacias) | 16 | 0 | 0 |

Mejor epoca (menor NCER medio de dev, real + sala, paath mantenido): epoca 2.

- Kirtan dev (24 clips, videos core-kirtan nunca vistos en entrenamiento): WER 2.99%, nCER 0.56%.
- Mismos clips, version sala fija (ganancia 1.3, reverb, telefono): WER 31.74%, nCER 14.84%.
- Paath val (32 clips): WER 0.45%, nCER 0.00% (v5 0.00%); version sala fija nCER 6.62% (v5 6.62%).

Historial de epocas:

| Epoca | Train loss | Clips ayudados | Clips descartados | Dev kirtan nCER | Dev hall nCER | Paath val WER | Paath val nCER | Paath hall nCER | Paath kept | Musica |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| 1 | 0.8093 | 9.4% | 47.9% | 0.56% | 15.40% | 0.90% | 0.00% | 5.93% | yes | 0/16 |
| 2 | 0.6393 | 5.2% | 50.0% | 0.56% | 14.84% | 0.45% | 0.00% | 6.62% | yes | 0/16 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 433M de parametros entrenables, la inferencia en fp32 rondaria los 1.7 GB de pesos, pero no se ha publicado una medicion concreta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; por tamano de parametros seria viable en GPUs de consumo, pero no hay datos confirmados en la model card.
- Opciones de despliegue: exportacion a ONNX (`export_sravaani_onnx.py`) y Core ML; compatibilidad con `final/gurbani_512.model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR CTC de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SraVaani Kirtan KL Stems (este modelo) | 433,489,503 entrenables | no disponible | WER 2.98% en kirtan oficial; 16.60% en version sala | no disponible | Hugging Face (`jssaluja/...`) |
| `jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first` (modelo base/profesor) | no disponible | no disponible | WER 2.98% en kirtan oficial; 17.87% en version sala | no disponible | Hugging Face |
| Otros modelos ASR en punyabi | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor antes de desplegarlo en produccion.
- El modelo esta especializado exclusivamente en punyabi (`pa`) y en el dominio kirtan/paath; su rendimiento fuera de ese dominio no esta documentado.
- En condiciones de sala simulada el error aumenta notablemente: el WER de kirtan pasa del 2.98% al 16.60% y el de paath del 7.67% al 45.90%, lo que indica alta sensibilidad a reverberacion y filtrado telefonico en paath.
- El modelo no produce salidas en clips de musica (0/16 salidas no vacias en el conjunto held-out), por lo que no es adecuado para transcribir contenido musical no devocional.
- El entrenamiento descarto aproximadamente el 50% de los clips por ruido o etiquetas dudosas, lo que puede limitar la cobertura de condiciones muy ruidosas.
- Riesgo de alucinacion en ASR: no se documentan analisis especificos de inserciones o sustituciones en silencios o segmentos no verbales.
- Sesgos conocidos: no disponibles.
- El repositorio ocupa 29.8 GB, lo que puede dificultar su descarga y despliegue en entornos con almacenamiento limitado.
- La model card no documenta el proceso de evaluacion de sesgos ni la composicion completa del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/jssaluja/sravaani-sggs-kirtan-kl-stems-4817-epochs-2-dev-24-heads-base-first-helped-hall-smoke
- Modelo base: https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first
- Plan de entrenamiento (referenciado en la model card): `KIRTAN_ROBUST_SRAVAANI_PLAN.md` en el repositorio `jsaluja/gurbani-asr-tools` (no se proporciona URL directa)
- Script de exportacion ONNX (referenciado): `export_sravaani_onnx.py` (no se proporciona URL directa)
- Script de aumento de datos (referenciado): `kirtan_augment.py` (no se proporciona URL directa)
