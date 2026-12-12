# jayzhu486/VideoMAE-SSv2

## Resumen

VideoMAE-SSv2 es un repositorio de experimentos de ajuste fino (fine-tuning) del modelo VideoMAE sobre el conjunto de datos Something-Something v2 (SSv2), una colección de vídeos centrada en el reconocimiento de acciones humanas con interacciones cotidianas de objetos. El autor, identificado como jayzhu486, publica aquí una batería de variantes experimentales organizadas por tasa de dropout (30%, 50%, 70%) y por configuración arquitectónica (modificaciones de anchor, proyecciones MLP de distinto tamaño, estrategias de per-step, etc.). No se trata de un modelo único, sino de una colección de checkpoints derivados de una misma línea de investigación.

El modelo subyacente, VideoMAE, es un transformer de visión con arquitectura de autoencoder enmascarado (masked autoencoder) adaptado a vídeo, que aprende representaciones prediciendo parches espacio-temporales ocultos. Este repositorio concreto no documenta el tamaño del modelo base ni el número de parámetros, y la model card se limita a una tabla de experimentos con enlaces a los directorios de checkpoints y a los repositorios fuente de los que se copiaron.

La relevancia de este repositorio es limitada fuera del contexto de investigación: no incluye pipeline declarado, licencia, idiomas ni métricas de rendimiento publicadas. Su interés reside en servir como referencia reproducible de una exploración de hiperparámetros sobre SSv2, útil para quienes investigan el efecto del dropout y de las modificaciones de cabeza de clasificación en el fine-tuning de VideoMAE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VideoMAE (transformer de visión con masked autoencoder espacio-temporal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene directorios de checkpoints; no se especifica el formato) |

## Arquitectura y entrenamiento

La arquitectura base es VideoMAE, un transformer de visión que aplica el paradigma de masked autoencoder al vídeo: se enmascaran una alta proporción de parches espacio-temporales y el modelo se entrena para reconstruirlos, lo que fuerza el aprendizaje de representaciones temporales y espaciales. Sobre esta base, el autor realiza fine-tuning supervisado sobre SSv2, un dataset de clasificación de acciones.

Los experimentos documentados varían tres ejes principales: la tasa de dropout (30%, 50% y 70%), la configuración de la cabeza de clasificación (proyecciones MLP de 128, 256 y 512 dimensiones, proyecciones de 384, modificaciones de anchor) y estrategias de entrenamiento por pasos (per-step, no_glance, anchor_modify). No se especifica el número de tokens de entrenamiento, la composición del dataset más allá de SSv2, ni si se emplearon técnicas de RLHF o DPO (no aplicables en un modelo de clasificación de vídeo). Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de acciones en vídeo sobre el dataset SSv2 (reconocimiento de interacciones entre personas y objetos).
- Extracción de representaciones espacio-temporales mediante el encoder VideoMAE.
- No dispone de generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no aplica (modelo de visión, sin procesamiento de lenguaje).
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Investigación sobre fine-tuning de VideoMAE: el repositorio permite reproducir y comparar configuraciones de dropout y cabeza de clasificación sobre SSv2, útil para estudiar el efecto de estos hiperparámetros en el rendimiento de clasificación de acciones.
- Reconocimiento de acciones en vídeo (prototipado): los checkpoints pueden emplearse como punto de partida para tareas de clasificación de acciones en dominios con interacciones objeto-persona, aunque sin métricas publicadas no se puede garantizar su rendimiento.
- Análisis de ablación de arquitectura: las variantes con proyecciones MLP de 128, 256 y 512 dimensiones permiten aislar el impacto del tamaño de la cabeza de clasificación en la precisión.
- Estudio del efecto del dropout en modelos de vídeo: las tasas del 30%, 50% y 70% ofrecen un conjunto controlado para analizar regularización en transformers de visión aplicados a vídeo.
- Base para transferencia a otros datasets de vídeo: el encoder preentrenado puede servir como inicialización para tareas downstream de reconocimiento de acciones, previa validación empírica.
- Reproducibilidad de experimentos: los enlaces a los repositorios fuente y a los directorios de checkpoints facilitan la verificación de resultados en un contexto de investigación académica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se documenta el tamaño del modelo ni el número de parámetros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se especifica vLLM, llama.cpp, Ollama, TGI ni ningún otro framework).
- Latencia y throughput estimados: no disponible.
- Nota: el repositorio ocupa 49,5 GB, lo que sugiere checkpoints de gran tamaño, pero no se detalla la huella de memoria en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VideoMAE-SSv2 (este repo) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| VideoMAE (original) | no disponible en esta ficha | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de clasificación de vídeo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No se documenta licencia, lo que impide determinar si el uso comercial está permitido; se debe contactar con el autor antes de cualquier uso en producción.
- Ausencia total de métricas de rendimiento publicadas: no es posible evaluar la calidad de los checkpoints sin ejecutar validaciones propias.
- El repositorio es una colección de experimentos, no un modelo empaquetado ni un pipeline listo para uso; no hay pipeline declarado en Hugging Face.
- No se especifican los idiomas ni el formato de pesos, lo que dificulta la integración con frameworks estándar.
- Riesgo de sobreajuste a SSv2: al ser fine-tuning sobre un dataset concreto, la generalización a otros dominios de vídeo no está garantizada.
- Sesgos conocidos: no disponibles (no se documenta la composición del dataset ni posibles sesgos demográficos o de dominio).
- Riesgo de alucinación: no aplica en sentido estricto (modelo de clasificación, no generativo), pero sí existe riesgo de clasificaciones erróneas sin calibración documentada.
- El tamaño del repositorio (49,5 GB) implica requisitos de almacenamiento y transferencia considerables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jayzhu486/VideoMAE-SSv2
- Snapshot fuente drop30 perstep_no_glance_0321: https://huggingface.co/jayzhu486/ssv2_videomae_causal_finetune_0.3_perstep_no_glance_0321/tree/e75031904c0d193a3c9f2f9fd4735b2861d93765
- Snapshot fuente drop50 0323_no_glance_MLP_256: https://huggingface.co/jayzhu486/ssv2_videomae_causal_finetune_0.5_0323_no_glance_MLP_256/tree/45bdd4e132341ec8bafd08b439581de65556404f
- Snapshot fuente drop50 0324_no_glance_MLP_512: https://huggingface.co/jayzhu486/ssv2_videomae_causal_finetune_0.5_0324_no_glance_MLP_512/tree/ae6dc93102549e902cc18f062c45c3461c36a12c
- Snapshot fuente drop50 0324_no_glance_proj_384_0326: https://huggingface.co/jayzhu486/ssv2_videomae_causal_finetune_0.5_0324_no_glance_proj_384_0326/tree/6b9141d50cfa731f8f728a538c68cfc37b657d98
- Snapshot fuente drop50 0403_no_glance_anchor_modify: https://huggingface.co/jayzhu486/ssv2_videomae_causal_finetune_0.5_0403_no_glance_anchor_modify/tree/87525559b9325ef8836ebe9ec8310f4d660f0c7e
- Snapshot fuente drop50 0409_no_glance_anchor_modify_no_step: https://huggingface.co/jayzhu486/ssv2_videomae_causal_finetune_0.5_0409_no_glance_anchor_modify_no_step/tree/edaeacde42231de4e447458f4c2af2588f9bd1ca
- Snapshot fuente drop50 anchor_25_0323: https://huggingface.co/jayzhu486/ssv2_videomae_causal_finetune_0.5_anchor_25_0323/tree/31429b126f96871c6a0b4012b6cf005add907793
- Snapshot fuente drop50 d_5_0326: https://huggingface.co/jayzhu486/ssv2_videomae_causal_finetune_0.5_d_5_0326/tree/195495cfdb5ab7465ff9cc606e1853f76d48bcfb
- Snapshot fuente drop50 no_anchor: https://huggingface.co/jayzhu486/ssv2_videomae_causal_finetune_0.5_no_anchor/tree/e0d969fbb93d6d40ee4b58d60f30acd7ba24f430
- Snapshot fuente drop50 perstep_no_glance_d3_0322: https://huggingface.co/jayzhu486/ssv2_videomae_causal_finetune_0.5_perstep_no_glance_d3_0322/tree/71e8a1af5cb708cef2b54a0d336c0b017a60254b
- Snapshot fuente drop50 perstep_no_glance_d4_0324: https://huggingface.co/jayzhu486/ssv2_videomae_causal_finetune_0.5_perstep_no_glance_d4_0324/tree/de4159b9e1d36d5f34f583f7e05b87c0241290fa
- Snapshot fuente drop50 perstep_no_glance_proj_128_0325: https://huggingface.co/jayzhu486/ssv2_videomae_causal_finetune_0.5_perstep_no_glance_proj_128_0325/tree/167b4f848de60e67eb0c6ae0416bddb7a33b7217
- Snapshot fuente drop50 proj_384_0325: https://huggingface.co/jayzhu486/ssv2_videomae_causal_finetune_0.5_proj_384_0325/tree/55b75131ec42e5d4c8475c8b582ffad5647fcb2f
- Snapshot fuente drop70 0321_no_glance: https://huggingface.co/jayzhu486/ssv2_videomae_causal_finetune_0.7_0321_no_glance/tree/868f22b8ea70f2b45a13e8b935a60c1580839b2a
