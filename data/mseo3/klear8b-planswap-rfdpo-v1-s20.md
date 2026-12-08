# mseo3/klear8b-planswap-rfdpo-v1-s20

## Resumen

klear8b-planswap-rfdpo-v1-s20 es un checkpoint intermedio de un proceso de ajuste fino sobre una base de la familia Qwen3, publicado por el usuario mseo3 bajo el identificador klear8b. Se trata de una copia en bf16 (cast exacto) del guardado FSDP fusionado correspondiente al paso 20 de un total de 134, por lo que no es un modelo final sino una instantánea de entrenamiento.

El ajuste aplicado es una variante de DPO denominada Repeat-fix DPO v1, orientada a corregir patrones de repetición y a estabilizar decisiones de frontera en la generación (paradas, continuaciones, verificaciones únicas y reaperturas de razonamiento). Los pares de preferencia se generan a partir de los propios rollouts de entrenamiento DAPO-Math del modelo de referencia, sin usar datos de evaluación ni ground truth, y la pérdida se calcula únicamente sobre el token de frontera y la línea de plan.

Con 8.190.735.360 parámetros y un repositorio de 16,4 GB, el modelo se enmarca en la categoría de modelos densos de ~8B. Es relevante para quienes investigan técnicas de preferencia aplicadas a razonamiento matemático y control de repeticiones, aunque su naturaleza de checkpoint intermedio y la ausencia de model card completa limitan su uso directo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3, segun tag del repositorio) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de una base Qwen3, tal como indica el tag del repositorio, y se publica como un cast exacto en bf16 del guardado FSDP fusionado en el paso 20 de 134. El proceso de ajuste es un DPO de corrección de repeticiones (Repeat-fix DPO v1, fechado el 2026-12-07). La inicialización, el modelo de referencia y el punto de partida coinciden con el checkpoint RL v7 s60 (mseo3/klear8b-planswap-rl-v7-s60, commit 59081efa).

Los pares de preferencia se construyen a partir de los rollouts de entrenamiento DAPO-Math del propio modelo v7 s60, sin datos de evaluación ni ground truth. Se generan cuatro tipos de pares (stop, continue, verify-once y re-open) bajo reglas de 12-03, y la pérdida se aplica exclusivamente sobre el token de frontera y la línea de plan. Los hiperparámetros son beta 2.0, learning rate 1e-6, 32 pares por paso y un fichero de entrenamiento con md5 5937c84d. No se detalla la composición del dataset base ni el número total de tokens de entrenamiento.

## Capacidades

- Generación de texto y razonamiento sobre una base Qwen3, presumiblemente orientada a tareas de matemáticas y razonamiento multi-paso.
- Control de repeticiones y de decisiones de frontera (parar, continuar, verificar una vez, reabrir), que es el objetivo explícito del ajuste.
- Razonamiento matemático derivado del entrenamiento DAPO-Math del checkpoint de referencia.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación en alineación con DPO: el checkpoint sirve como material de estudio para analizar cómo evoluciona un modelo a lo largo de un entrenamiento DPO de 134 pasos, comparando el paso 20 con el modelo de referencia.
- Evaluación de control de repeticiones: útil para medir si las reglas de frontera (stop/continue/verify-once/re-open) reducen bucles de generación en tareas de razonamiento matemático.
- Reproducción de experimentos: al documentarse el md5 del fichero de entrenamiento y los hiperparámetros, permite reproducir o auditar el pipeline de preferencias.
- Análisis de checkpoints intermedios: adecuado para estudiar trayectorias de entrenamiento y detectar cuándo aparecen o desaparecen comportamientos indeseados.
- Base para ajustes posteriores: puede servir como punto de partida para nuevos entrenamientos RL o DPO, dado que es una instantánea intermedia y no un modelo final.
- Docencia y divulgación: ejemplo concreto de cómo se construyen pares de preferencia sin ground truth a partir de rollouts propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 16,4 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB; en 4 bits, alrededor de 4-5 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto limitado, y en GPUs de 12-16 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; los safetensors bf16 son compatibles con transformers y vLLM.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| klear8b-planswap-rfdpo-v1-s20 | 8,19B | no disponible | no disponible | Hugging Face (checkpoint intermedio) |
| Qwen3 8B (base de referencia) | ~8B | no disponible | no disponible | Hugging Face |
| mseo3/klear8b-planswap-rl-v7-s60 | no disponible | no disponible | no disponible | Hugging Face (modelo de referencia del DPO) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 20 de 134), no un modelo final; su calidad puede ser inferior a la de un modelo completamente entrenado.
- No se especifica licencia, lo que impide confirmar si se permite uso comercial.
- No se documentan idiomas soportados ni longitud de contexto.
- El ajuste DPO se basa en rollouts propios sin ground truth, lo que puede reforzar sesgos o errores presentes en el modelo de referencia.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados.
- El uso de pares de preferencia generados automáticamente puede introducir ruido en la señal de entrenamiento.
- No hay información sobre sesgos conocidos ni sobre evaluación de seguridad.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-rfdpo-v1-s20
- Modelo de referencia RL v7 s60: https://huggingface.co/mseo3/klear8b-planswap-rl-v7-s60
- Commit de referencia: 59081efa (citado en la model card)
- Paper de DPO: no disponible en la información proporcionada
- Paper de DAPO-Math: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
