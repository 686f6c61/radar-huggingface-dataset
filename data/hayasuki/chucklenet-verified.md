# Hayasuki/chucklenet-verified

## Resumen

ChuckleNet-Ten (también comercializado como ChuckleNet-verified) es un modelo de clasificación de audio que detecta eventos de risa en grabaciones de comedia stand-up. Lo desarrolla el usuario Hayasuki como artefacto de investigación del programa previo a CN0 y se apoya en el backbone congelado `microsoft/wavlm-base`, al que añade características de prosodia (energía, F0, ZCR) y una cabeza MLP de fusión. Resuelve un problema acotado —detectar risas en audio— para el que el backbone preentrenado ya contiene información predictiva sin necesidad de ajuste fino.

El modelo tiene 120.556 parámetros totales (los del extractor y la cabeza de clasificación; el backbone WavLM se mantiene congelado) y procesa entradas de audio de 5 segundos a 16 kHz, con salida binaria `laugh`/`no_laugh`. El punto de referencia que declara el autor para generalización es IoU-F1@0.2 = 0.330 sobre un conjunto held-out de 118 vídeos de un cómico no visto (Dave Chappelle), frente a un F1 de entrenamiento de 0.975 sobre 87 vídeos.

Es relevante ahora, sobre todo, como caso de estudio metodológico: la model card está explícitamente etiquetada como "legacy research model, not for production use", con un gate de derechos/procedencia bloqueado (CN0 BLOCKED), y con el dataset `StandUp4AI` excluido del proyecto por decisión del autor el 16 de noviembre de 2026. Debe tratarse como artefacto histórico, no como modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM congelado (`microsoft/wavlm-base`, embeddings de 768 dimensiones) + cabeza de prosodia + MLP de fusión 789→256→128→64→1 |
| Parametros totales | 120.556 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de audio de 5 s a 16 kHz) |
| Tipos de cuantizacion | no disponible (pesos en `safetensors`; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (clasificación acústica; el idioma de la entrada no se documenta) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`, pipeline `audio-classification`) |

## Arquitectura y entrenamiento

La arquitectura es un extractor de características de audio más una cabeza de clasificación. El backbone `microsoft/wavlm-base` se mantiene congelado y produce representaciones de 768 dimensiones; en paralelo se calculan 10 características de prosodia que se expanden a 21 dimensiones (`energy`, `F0`, `ZCR` y derivadas), y ambas ramas se fusionan en un MLP con `BatchNorm` y `Dropout` de dimensiones 789 → 256 → 128 → 64 → 1. La salida final es binaria (`laugh`/`no_laugh`). El propio autor resume el hallazgo central: "Frozen WavLM already contains laughter-predictive information", es decir, un probe MLP simple sobre el backbone congelado más 10 dimensiones de prosodia basta para extraer la señal.

El entrenamiento se realizó con 87 vídeos del dataset Gillick-87, con etiquetas verificadas por un auditor humano, lo que explica un F1 de entrenamiento de 0.975. La evaluación held-out empleó 118 vídeos de un cómico ausente en entrenamiento (Dave Chappelle), y este cambio de distribución domina la caída de rendimiento. La model card no documenta número de tokens, composición adicional del dataset, ni uso de RLHF/DPO. No hay innovación técnica declarada más allá de la fusión prosodia + embedding congelado.

## Capacidades

- Detección binaria de eventos de risa en audio de comedia stand-up (`laugh`/`no_laugh`).
- Extracción de instrucciones con ventanas de audio de 5 segundos a 16 kHz.
- Cabeza de fusion de embeddings WavLM (768 d) y prosodia (21 d vía 10 características).
- Salida compatible con el pipeline `audio-classification` de `transformers`.
- No documenta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No documenta modo de pensamiento, visión, audio generativo ni transcripción.

## Casos de uso

- Investigación metodológica sobre aprendizaje con conjuntos pequeños: sirve para estudiar la brecha de generalización entre F1 de entrenamiento (0.975) e IoU-F1 held-out (0.330) con un cómico no visto, y para validar hipótesis sobre features de prosodia frente a embeddings congelados.
- Ingeniería experimental de eavesdropping acústico con WavLM: permite analizar qué información lleva ya el backbone congelado y cómo un probe MLP de bajo coste extrae la señal, reduciendo el coste frente a un fine-tuning completo.
- Análisis de datos de humor: puede usarse como anotador de eventos de risa en grabaciones de stand-up para estudiar correlación entre chistes y respuesta del público, siempre fuera de producción.
- Reproducibilidad y procedencia: dado que el autor documenta gates de derechos y exclusiones de datasets, el modelo funciona como referencia auditable en auditorías de datasets de humor y lenguaje.
- Validación de pipelines de clasificación de audio: es un ejemplo funcional de la librería `transformers` con `pipeline("audio-classification")` para probar integraciones y formatos `safetensors`.
- Pipeline de etiquetado docente: sirve como ejemplo para construir clasificadores de eventos acústicos con un backbone congelado y un MLP ligero, ajustado a entradas cortas de 5 segundos.

## Benchmarks y rendimiento

| Metrica | Valor | Nota |
|---|---|---|
| IoU-F1@0.2 (held-out) | 0.3302 | Métrica principal; 118 vídeos de cómicos no vistos (Dave Chappelle held-out) |
| Average Precision (held-out) | 0.2290 | Área precisión-recall en held-out |
| Training F1 | 0.975 | 87 vídeos de entrenamiento; no es medida de generalización |
| IoU-F1@0.2 (etiquetas débiles) | 0.229 | Comparativa del propio autor frente a human-verified |
| Mejora human-verified vs weak | +0.101 (aprox.) | La card queda truncada en el delta exacto |

La brecha entre F1 de entrenamiento (0.975) e IoU-F1 held-out (0.330) es de aproximadamente un 66% y el autor la atribuye a la diferencia de tamaño (87 vídeos) y al cambio de distribución (cómico no visto), no a un fallo del modelo. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks: este es un modelo de clasificación acústica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; los 120.556 parámetros de la cabeza son despreciables y el coste real está dominado por el backbone WavLM-base congelado (decenas de millones de parámetros), por lo que cabría incluso en CPU.
- GPU recomendadas: no disponible; por tamaño del backbone, cualquier GPU comercial reciente (RTX 3060 o superior) sería suficiente en teoría, aunque el autor no especifica requisitos.
- Encaje en GPU de consumo: no documentado explícitamente; el tamaño del repo es de 0,0 GB según metadatos del Hub, lo que sugiere que los pesos ocupan muy poco.
- Opciones de despliegue: `transformers` con pipeline `audio-classification`; compatible con endpoints (`endpoints_compatible`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Estado |
|---|---|---|---|---|---|
| ChuckleNet-Ten (`Hayasuki/chucklenet-verified`) | Probe sobre WavLM + prosodia, clasificación de risa | 120.556 (cabeza) + backbone | Audio 5 s, 16 kHz | MIT | Legacy research, no producción |
| `microsoft/wavlm-base` | Backbone SSL de voz | no disponible en la información | no disponible | MIT (según modelos base de Microsoft; no confirmado aquí) | Producción como backbone |
| ChuckleNet (programa actual en `github.com/Das-rebel/ChuckleNet`, PR #11) | Sistema actual del autor | no disponible | no disponible | no disponible | Gate de derechos bloqueado (CN0 BLOCKED) |
| Detección de risa con modelos de audio genéricos (p. ej. AST, HuBERT) | Clasificación acústica general | no disponible en la información | no disponible | variable | no disponible |

No se han proporcionado datos comparativos numéricos con modelos de detección de risa alternativos; la única comparación disponible es interna (etiquetas débiles 0.229 frente a human-verified 0.330).

## Limitaciones y advertencias

- **Artefacto de investigación legacy**: la model card avisa explícitamente de que no debe usarse en producción, uso comercial ni para decisiones de producto.
- **Gate de procedencia bloqueado**: el programa actual (ChuckleNet, PR #11) tiene el gate de derechos/procedencia sin pasar (CN0 BLOCKED); no hay modelo promovido.
- **Dataset excluido**: `StandUp4AI` fue excluido por el proyecto el 16 de noviembre de 2026 de todas las rutas de entrenamiento, evaluación y benchmark, pese a estar etiquetado en el modelo. No redistribuir el modelo.
- **Generalización limitada**: IoU-F1@0.2 held-out de 0.330 y AP de 0.229 sobre 118 vídeos de un cómico no visto; la brecha del ~66% frente al F1 de entrenamiento refleja sobreajuste y cambio de distribución con n pequeña (87 vídeos).
- **Idioma no documentado**: no se especifican idiomas soportados ni se evalúa robustez fuera del inglés/stand-up estadounidense.
- **Riesgo de alucinación/falsos positivos**: con AP de 0.229, la precisión en held-out es baja; los falsos positivos sobre audio no cómico no están caracterizados.
- **Sesgos**: el entrenamiento se limita a un conjunto pequeño de cómicos, por lo que el rendimiento depende fuertemente del estilo, acento, calidad de grabación y tipo de público; puede sesgar la detección hacia estilos concretos.
- **Licencia MIT**: permite uso comercial a nivel de licencia, pero la propia model card prohíbe el uso en producción y la redistribución; prevalecen las restricciones documentadas del autor.
- **Contexto corto**: la entrada está definida a 5 segundos; eventos de risa más largos o con solapamientos pueden no modelarse correctamente.

## Enlaces

- [Hugging Face — Hayasuki/chucklenet-verified](https://huggingface.co/Hayasuki/chucklenet-verified)
- [Hugging Face — Hayasuki/ChuckleNet-Ten](https://huggingface.co/Hayasuki/ChuckleNet-Ten)
- [Repositorio del programa — github.com/Das-rebel/ChuckleNet (PR #11)](https://github.com/Das-rebel/ChuckleNet)
- [Modelo base — microsoft/wavlm-base](https://huggingface.co/microsoft/wavlm-base)
- [Dataset — Gillick-87](https://huggingface.co/datasets/Gillick-87)
- [Dataset — StandUp4AI](https://huggingface.co/datasets/StandUp4AI) (excluido por el proyecto)
