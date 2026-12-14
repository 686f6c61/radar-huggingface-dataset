# Min275/mRNAgent-GFP-UTR-RL

## Resumen

mRNAgent-GFP-UTR-RL es una política de aprendizaje por refuerzo (PPO) publicada por el usuario Min275 como parte del proyecto mRNAgent del laboratorio HanLab-HIM. El modelo diseña regiones no traducidas (UTR) 5′ y 3′ de ARN mensajero condicionadas a una proteína y a un ARN mensajero codificante (CDS) de entrada, con el objetivo de optimizar la expresividad de la proteína verde fluorescente (GFP). No es un modelo de lenguaje general: es un componente especializado dentro de un pipeline de diseño génico computacional.

El checkpoint publicado corresponde al paso de entrenamiento 5.000 de la política PPO y es idéntico byte a byte al archivo `checkpoint-5000/model.safetensors`. Deriva del modelo base Min275/mRNAgent (mRNAgent PT) y se complementa con una política separada para el CDS, publicada como Min275/mRNAgent-GFP-CDS-RL. El repositorio ocupa 0,3 GB y contiene 75.802.751 parámetros en formato safetensors con código de arquitectura personalizado.

Su relevancia es acotada pero específica: ofrece un punto de partida reproducible para investigadores que trabajen en diseño de UTRs asistido por modelos y quieran evaluar políticas entrenadas con refuerzo en tareas de biología sintética. La model card advierte explícitamente de que las puntuaciones generadas por el modelo no constituyen evidencia experimental de expresión ni de estabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura personalizada (código incluido en el repositorio, requiere `trust_remote_code=True`) |
| Parametros totales | 75.802.751 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | No aplica (modelo de dominio biológico, no lingüístico) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 75,8 millones de parámetros con implementación personalizada incluida en el repositorio. El modelo se carga mediante `AutoModelForCausalLM` de Transformers (versión recomendada 4.56.1) y funciona como política de generación de secuencias de UTR. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni los detalles del proceso de ajuste supervisado previo.

El entrenamiento utiliza PPO (Proximal Policy Optimization) sobre el modelo base mRNAgent PT, con una recompensa proporcionada por un modelo de recompensa de UTR separado que no se incluye en este repositorio. El checkpoint publicado es únicamente la política en el paso 5.000; no contiene estado del optimizador ni del entrenador, por lo que no sirve para reanudar el entrenamiento. La generación requiere el script específico del proyecto (`mRNA_utr_gen.py`) para aplicar restricciones de longitud, condicionamiento por tarea y ensamblaje de la molécula completa; una llamada directa a `generate()` no impone esas reglas de diseño.

## Capacidades

- Diseño de UTRs 5′ y 3′ condicionado a una proteína y a un CDS de entrada.
- Generación de secuencias de ARN con restricciones de longitud gestionadas por el script de generación del proyecto.
- Puntuación de UTRs mediante el modelo de recompensa asociado (no incluido en el repositorio).
- Ensamblaje de ARN mensajero de longitud completa a través de las utilidades del proyecto.
- Integración con el ecosistema Transformers mediante carga con código remoto.
- No soporta tool calling, function calling, agentes, visión, audio ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Diseño de UTRs para GFP en laboratorio: el modelo genera candidatos de UTR 5′ y 3′ condicionados a la secuencia del CDS de GFP, que después se validan experimentalmente mediante ensayos de fluorescencia. Es adecuado porque la política se entrenó específicamente con recompensa orientada a expresión de GFP.
- Investigación en optimización de ARN mensajero: sirve como línea base reproducible (paso 5.000 de PPO) para comparar nuevas estrategias de refuerzo o de modelo de recompensa en tareas de diseño de UTR.
- Generación de bibliotecas de variantes de UTR: permite producir conjuntos amplios de candidatos con restricciones de longitud para cribados experimentales, reduciendo el coste de diseño manual.
- Estudio de políticas PPO en biología sintética: el checkpoint permite analizar el comportamiento de la política entrenada con refuerzo frente al modelo base mRNAgent PT, aislando el efecto del ajuste por recompensa.
- Integración en pipelines de diseño génico: mediante el script del proyecto se puede encadenar la generación de UTR con el ensamblaje del ARN mensajero completo y con la política de CDS publicada por separado.
- Docencia y reproducción de resultados: el repositorio incluye la arquitectura y los pesos exactos del paso 5.000, lo que facilita reproducir el pipeline de inferencia descrito en el proyecto mRNAgent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,3 GB para los pesos, más overhead de activaciones y del código personalizado; en la práctica, menos de 2 GB en la mayoría de configuraciones.
- VRAM estimada en fp16/bf16: alrededor de 0,15 GB para los pesos, con overhead adicional.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; A100, H100, RTX 4090, RTX 3090 o incluso GPUs de gama media como RTX 3060.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia puntual.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (vía recomendada por el autor); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada probablemente requiera adaptaciones para esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mRNAgent-GFP-UTR-RL | 75,8 M | No disponible | Diseño de UTRs con RL | No disponible | Hugging Face |
| mRNAgent (base PT) | No disponible | No disponible | Modelo base de ARN mensajero | No disponible | Hugging Face (Min275/mRNAgent) |
| mRNAgent-GFP-CDS-RL | No disponible | No disponible | Diseño de CDS con RL | No disponible | Hugging Face (Min275/mRNAgent-GFP-CDS-RL) |

No se dispone de información sobre otros modelos comparables de diseño de UTRs en la información proporcionada.

## Limitaciones y advertencias

- Las puntuaciones generadas por el modelo no son evidencia experimental de expresión ni de estabilidad; es obligatorio validar los límites de las UTRs, la traducción del CDS y el constructo completo antes de cualquier uso experimental.
- El checkpoint no incluye el modelo de recompensa de UTR ni el estado del optimizador o del entrenador, por lo que no permite reanudar el entrenamiento.
- Una llamada directa a `generate()` no aplica las reglas de diseño (restricciones de longitud, condicionamiento por tarea, ensamblaje); es necesario usar el script del proyecto.
- Requiere `trust_remote_code=True` y ejecutar código Python personalizado incluido en el repositorio; conviene revisarlo antes de habilitarlo.
- La licencia no está especificada, lo que impide confirmar si el uso comercial está permitido.
- El modelo está especializado en GFP y en el pipeline mRNAgent; su generalización a otras proteínas o contextos biológicos no está documentada.
- No se dispone de información sobre sesgos, riesgos de alucinación en el sentido lingüístico ni limitaciones idiomáticas, al tratarse de un modelo de dominio biológico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Min275/mRNAgent-GFP-UTR-RL
- Modelo base mRNAgent: https://huggingface.co/Min275/mRNAgent
- Política de CDS de GFP: https://huggingface.co/Min275/mRNAgent-GFP-CDS-RL
- Repositorio del proyecto mRNAgent: https://github.com/HanLab-HIM/mRNAgent
- Script de generación de UTRs: https://github.com/HanLab-HIM/mRNAgent/blob/master/mRNA_RL/UTR_RL/UTR_PPO/mRNA_utr_gen.py
