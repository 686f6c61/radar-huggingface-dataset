# dbuddha/marin-seed-noise-part7-ckpts

## Resumen

Marin Seed-Noise Part 7 es una colección de 167 checkpoints de investigación en formato BF16 PyTorch con arquitectura Llama densa, publicados por Deepak Buddha en el contexto de un estudio sobre ruido de semilla (seed noise) en preentrenamiento, asociado a Stanford CS221 y al ecosistema de entrenamiento Marin. El repositorio no contiene un modelo final destinado a inferencia, sino un conjunto de pesos intermedios y finales de múltiples ejecuciones controladas que aíslan las variables `init_seed` y `data_seed` para medir cuánta variación en las métricas proviene de la aleatoriedad del entrenamiento frente a cambios reales de configuración.

Los checkpoints cubren tres fases: 7A (preset `d512`, 400M tokens, `lr=1e-3`), 7B50 (preset `d512`, comparando mezclas de datos 50/50 frente a 45/55 de FWE y DCLM) y 7C (preset `160m`, 1,2B tokens, `lr=6e-4`). En total se entrenaron 202 ejecuciones, de las cuales se publican 167. El valor del repositorio es metodológico: permite reproducir y auditar la variabilidad entre semillas, no desplegar un asistente.

El modelo subyacente es un transformer Llama denso entrenado con AdamW en PyTorch. El autor advierte explícitamente de que los niveles de ruido medidos no se transfieren directamente a las ejecuciones JAX de Marin, lo que limita la extrapolación de conclusiones. La licencia es Apache 2.0 y el tamaño total del repositorio es de 36,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Llama denso (PyTorch) |
| Parametros totales | No disponible (presets `d512` y `160m`; el numero exacto de parametros no se especifica) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` + `config.json` (BF16 PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un transformer Llama denso implementado en PyTorch y optimizado con AdamW. Se distinguen dos presets: `d512`, entrenado con 400M tokens y tasa de aprendizaje `1e-3`, y `160m`, entrenado con 1,2B tokens y tasa de aprendizaje `6e-4`. El estudio se organiza en brazos experimentales que comparan variantes arquitectónicas y de datos: `base`, `slot4555` y `naive4555` (distintas proporciones de mezcla FWE/DCLM, 50/50 frente a 45/55), `beta2` (variación del coeficiente beta2 de AdamW), `qknorm` (normalización de query/key) y `slot9010`.

La innovación metodológica no está en la arquitectura sino en el diseño experimental. El brazo `p7a_null_*` implementa un A/B nulo determinista entre atención fusionada y QKV separado con `n=12` pares, mientras que `p7a_hw_*` mide ruido de hardware no determinista en BF16 con 12 repeticiones. El brazo `p7a_grid_*` explora una rejilla 6x6 de semillas de inicialización por semillas de datos, aunque solo se publican las últimas 9 celdas de 36 porque la subida de checkpoints se añadió a mitad de la fase 7A. Se archivan hashes criptográficos de pesos en el paso 0, pesos finales y batches de tokens, lo que permite verificar reproducibilidad bit a bit. No se documenta uso de RLHF ni DPO: es preentrenamiento puro.

## Capacidades

- Generación de texto base: al ser checkpoints de preentrenamiento, el modelo produce continuación de texto, no instrucciones seguidas.
- Razonamiento y conocimiento: capacidad limitada por el tamaño reducido de los presets (`d512` y `160m`) y por el bajo número de tokens vistos (400M y 1,2B respectivamente).
- Código y matemáticas: no se documentan evaluaciones específicas; las métricas archivadas son 51 tareas OBE Easy BPB.
- Tool calling / function calling: no soportado de forma nativa; no hay ajuste de instrucciones.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales: ninguna (sin visión, audio ni modo thinking). Su función es servir como material de auditoría de ruido de semillas.

## Casos de uso

- Reproducibilidad de experimentos de preentrenamiento: usar los pares `p7a_null_*` para verificar que dos configuraciones equivalentes producen resultados idénticos y cuantificar la desviación atribuible al ruido numérico.
- Estimación de intervalos de confianza en métricas de validación: los 12 pares del A/B nulo permiten calcular la varianza entre semillas y establecer umbrales de significación para futuras mejoras.
- Estudio de sensibilidad a la mezcla de datos: los brazos `slot4555`, `naive4555` y `slot9010` permiten comparar el efecto de proporciones FWE/DCLM manteniendo fijas las semillas.
- Auditoría de ruido de hardware: las repeticiones `p7a_hw_*` en BF16 sirven para medir cuánto varía el resultado final por no determinismo de la GPU, útil para dimensionar réplicas en estudios propios.
- Validación de pipelines de entrenamiento: los hashes `step0_weight_hash`, `final_weight_hash` y `batch_token_hash` permiten comprobar que un pipeline propio reproduce exactamente los mismos datos y pesos.
- Docencia e investigación metodológica: como material para cursos sobre diseño experimental en machine learning, ilustrando la diferencia entre efecto de configuración y ruido de semilla.
- Baseline para comparaciones controladas: al estar entrenados con recetas fijas y semillas aisladas, sirven como referencia para medir el efecto de cambios arquitectónicos en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica la existencia de 162 evaluaciones exactas de 51 tareas OBE Easy BPB archivadas en el dataset `dbuddha/marin-seed-noise-evals` (commit `d8ace4b68c7f`), sin desglosar cifras.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 36,8 GB, pero cada checkpoint individual es mucho menor. Para los presets `d512` y `160m` en BF16, la inferencia cabe holgadamente en GPUs de consumo, aunque el número exacto de parámetros no se especifica.
- GPU recomendadas: cualquier GPU con al menos 8-16 GB de VRAM debería poder cargar un checkpoint individual en BF16; para entrenamiento o evaluación por lotes de varios checkpoints, se recomienda A100 o H100 por ancho de banda.
- GPU de consumo: sí, previsiblemente en RTX 3060, 4060, 4090 y similares, dado el tamaño reducido de los presets.
- Opciones de despliegue: los pesos están en safetensors y son compatibles con `transformers`, vLLM y TGI si se respeta la configuración Llama. No se publican conversiones a GGUF ni a Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marin Seed-Noise Part 7 (este) | No disponible (`d512` / `160m`) | No disponible | Checkpoints de estudio de ruido de semillas | Apache 2.0 | Hugging Face |
| Pythia (EleutherAI) | 70M-12B | 2048 | Suite de checkpoints para interpretabilidad | Apache 2.0 | Hugging Face |
| OLMo (AI2) | 1B-7B | 2048-4096 | Modelos abiertos con checkpoints intermedios | Apache 2.0 | Hugging Face |
| TinyLlama | 1,1B | 2048 | Modelo pequeño para experimentacion | Apache 2.0 | Hugging Face |

La comparación es aproximada: Pythia y OLMo son las referencias más cercanas en cuanto a publicación de checkpoints intermedios para investigación, pero ninguno está diseñado específicamente para aislar ruido de semillas.

## Limitaciones y advertencias

- No es un modelo de instrucciones: no seguirá indicaciones ni responderá preguntas de forma fiable; solo continúa texto.
- Capacidad muy limitada: los presets `d512` y `160m` con 400M y 1,2B tokens están muy por debajo de los modelos de uso general.
- Transferencia limitada: el propio autor advierte de que los niveles de ruido medidos en PyTorch no se transfieren directamente a las ejecuciones JAX de Marin.
- Cobertura incompleta: solo se publican 167 de 202 ejecuciones; faltan 27 celdas de la rejilla 6x6 de 7A y 8 ejecuciones de 7C (`s200..201`).
- Idiomas y sesgos: no documentados; al ser preentrenamiento de dominio mixto (FWE y DCLM), los sesgos dependerán de esas fuentes.
- Riesgo de alucinación: alto en cualquier uso generativo, por falta de ajuste y por tamaño reducido.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el valor práctico del repositorio es de investigación, no de producto.
- Sin garantías de mantenimiento: el repositorio es un artefacto de estudio con fechas de creación y actualización en diciembre de 2026 y sin pipeline declarado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dbuddha/marin-seed-noise-part7-ckpts
- Dataset de métricas y trayectorias: https://huggingface.co/datasets/dbuddha/marin-seed-noise-evals
- Commit fijado del dataset: `d8ace4b68c7f`
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
