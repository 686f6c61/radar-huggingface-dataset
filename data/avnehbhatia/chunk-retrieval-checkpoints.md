# AvnehBhatia/chunk-retrieval-checkpoints

## Resumen
Repositorio de checkpoints de un estudio sobre recuperacion de fragmentos en series temporales con transformers pequeños entrenados desde cero. El autor, AvnehBhatia, publica el checkpoint final de cada ejecucion de una investigacion centrada en una pregunta concreta: cuando aprenden los transformers de series temporales con parcheado (chunked) a recuperar exactamente una repeticion anterior presente en su contexto.

Cada modelo tiene aproximadamente 5 millones de parametros y se entrena sobre series sinteticas de 1.024 valores (componente estacional mas ruido AR), discretizadas en 64 bins. La tarea planta un fragmento de 128 valores de ruido que se copia mas adelante en la ventana, junto con dos fragmentos distractores del mismo tipo. La metrica principal es la ganancia de recuperacion en nats por valor.

El interes del repositorio es de interpretabilidad y mecanistica: documenta cuando emerge la copia por contenido frente a la copia por posicion, y demuestra que reinicializar solo los pesos de query y key de un modelo que copia por posicion permite aprender recuperacion por contenido con distractores desde el paso 0. No es un modelo de produccion, sino material reproducible de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de series temporales con chunking (parcheado); detalles de capas y dimensiones no disponibles |
| Parametros totales | Aproximadamente 5M por checkpoint |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 1.024 valores, discretizada en 64 bins |
| Tipos de cuantizacion | No disponible (pesos en PyTorch state dict, sin cuantizacion publicada) |
| Idiomas soportados | No aplica (modelo de series temporales); no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state dict (`.pt`) |

## Arquitectura y entrenamiento
Se trata de transformers de series temporales con tokenizacion por chunks: el token *i* contiene los valores `[iS, iS + P)` y predice los siguientes `S` valores. El repositorio incluye scripts para chunks fijos (`chunk_scratch.py`), chunks definidos por contenido (`chunk_cdc.py`, ejecuciones `r20_*`) y datos reales (`chunk_real.py`), ademas de `raw_losses.py` para reevaluar checkpoints.

El entrenamiento es desde cero sobre series sinteticas con fondo estacional mas AR. La tarea planta una copia exacta de 128 valores de ruido y dos distractores. Los hallazgos principales documentados son: con distractores desde el inicio, `S <= 2` siempre aprende, `S = 4` aprende tarde y `S >= 8` nunca aprende (ni con 60k pasos ni con 3 semillas). Entrenar primero sin distractores (copia por localizacion) y añadirlos despues produce recuperacion exacta por contenido con `S = 8` (`r31_P8S8_sw_s*`). Ademas, reinicializar solo los pesos de query y key de ese modelo de copia por localizacion permite aprender recuperacion por contenido con distractores desde el paso 0 (`r37_noqk`), mientras que conservar solo la cabeza de salida no lo consigue (`r37_head`). No se especifican detalles de RLHF, DPO ni composicion exacta del dataset.

## Capacidades
- Prediccion y recuperacion de patrones repetidos en series temporales sinteticas de 1.024 valores.
- Copia por localizacion (sin distractores) y, en configuraciones concretas, copia por contenido con distractores.
- Analisis de mecanismos internos: el repositorio permite estudiar que pesos (query/key frente a cabeza de salida) habilitan la recuperacion por contenido.
- Evaluacion reproducible mediante la metrica de ganancia de recuperacion (nats por valor, media sobre lags 448 a 479; ~3,77 indica copia exacta y 0 indica ausencia de recuperacion).
- No soporta tool calling, agentes, razonamiento multilingue ni capacidades multimodales; no es un modelo de lenguaje general.

## Casos de uso
- Investigacion en interpretabilidad mecanica: usar los checkpoints `r28`, `r31` y `r37` para estudiar como emergen circuitos de copia por contenido en transformers de series temporales.
- Reproduccion de experimentos: ejecutar `raw_losses.py` sobre cada checkpoint para verificar la ganancia de recuperacion reportada en `results/<run>.json`.
- Estudio de curricula de entrenamiento: comparar el aprendizaje con y sin distractores para disenar esquemas de entrenamiento progresivo en tareas de recuperacion en contexto.
- Analisis de tokenizacion: contrastar chunks fijos (`chunk_scratch.py`) frente a chunks definidos por contenido (`chunk_cdc.py`, ejecuciones `r20_*`) en la misma tarea.
- Docencia y formacion: ejemplo autocontenido y de bajo coste (5M de parametros) para explicar atencion, copia en contexto y ablaciones de pesos query/key.
- Base para experimentos de transferencia: partir del modelo de copia por localizacion `r28_P8S8_nd0_step5000.pt` y reinicializar subconjuntos de pesos para probar hipotesis sobre que componentes codifican contenido frente a posicion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la ganancia de recuperacion en nats por valor:

| Configuracion | Resultado documentado |
|---|---|
| Copia exacta (referencia) | ~3,77 nats por valor |
| Sin recuperacion | 0 nats por valor |
| `S <= 2` con distractores desde el inicio | Aprende siempre |
| `S = 4` con distractores desde el inicio | Aprende tarde |
| `S >= 8` con distractores desde el inicio | No aprende (60k pasos, 3 semillas) |
| `S = 8` con curriculum sin distractores (`r31_P8S8_sw_s*`) | Recuperacion exacta por contenido |
| `S = 8` reinicializando query/key (`r37_noqk`) | Aprende desde el paso 0 |
| `S = 8` conservando solo la cabeza de salida (`r37_head`) | No aprende |

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja, del orden de decenas de MB para un modelo de ~5M de parametros en precision completa; el repositorio completo ocupa 1,7 GB.
- GPU recomendadas: cualquier GPU consumer es suficiente; tambien se puede cargar en CPU (`map_location="cpu"` en el ejemplo de carga).
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: no hay integracion con vLLM, llama.cpp, Ollama ni TGI; el uso previsto es mediante los scripts de PyTorch incluidos en `code/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (transformers de series temporales de ~5M de parametros entrenados desde cero para recuperacion en contexto).

## Limitaciones y advertencias
- Los modelos estan entrenados exclusivamente sobre series sinteticas; no hay evidencia de generalizacion a series temporales reales (las ejecuciones con datos reales, rondas 21 y 31 a 36, no guardaron pesos).
- La recuperacion por contenido con distractores solo se logra en configuraciones concretas (`S = 8` con curriculum o con reinicializacion de query/key); con `S >= 8` y distractores desde el inicio no aprende.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, codigo, tool calling ni multilingues.
- Riesgo de alucinacion no aplicable en el sentido habitual, pero la metrica de ganancia es especifica de la tarea y no debe extrapolarse a otros dominios.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el valor practico del repositorio es de investigacion.
- El repositorio no incluye los pesos de las ejecuciones con datos reales, lo que limita la reproduccion completa del estudio.
- No hay documentacion de sesgos, ya que los datos son sinteticos.

## Enlaces
- Hugging Face: https://huggingface.co/AvnehBhatia/chunk-retrieval-checkpoints
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
