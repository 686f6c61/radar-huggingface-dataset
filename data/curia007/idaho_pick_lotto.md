# curia007/Idaho_pick_lotto

## Resumen

Idaho_pick_lotto es un adaptador LoRA experimental en formato MLX, publicado por el usuario curia007, que se aplica sobre el checkpoint cuantizado a 4 bits mlx-community/Qwen2.5-0.5B-Instruct-4bit. Su proposito declarado es explicar resultados historicos de los sorteos Pick 3 y Pick 4 de la loteria de Idaho, asi como rankings numericos experimentales derivados de esos datos. No es un modelo autonomo: requiere cargar conjuntamente el checkpoint base fijado en una revision concreta y los ficheros del adaptador.

El modelo resuelve un caso de uso muy acotado de generacion de texto conversacional en ingles sobre un corpus de sorteos oficiales hasta el 1 de diciembre de 2026. Por su tamano (0,5 mil millones de parametros en el base) y su entrenamiento extremadamente corto (32 actualizaciones de optimizador), debe considerarse una prueba de concepto mas que una herramienta de produccion. Su relevancia actual es limitada: sirve como ejemplo reproducible de ajuste fino con LoRA sobre MLX-LM en Apple Silicon y como advertencia sobre los riesgos de usar modelos de lenguaje para explicar datos estadisticos de loterias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | No disponible (el base Qwen2.5-0.5B-Instruct tiene 0,5B; el adaptador LoRA anade un numero no especificado de parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Qwen2.5-0.5B-Instruct soporta hasta 32 768 tokens, segun la documentacion publica del modelo base) |
| Tipos de cuantizacion | Base cuantizado a 4 bits; el adaptador se entrena sobre una copia dequantizada y se valida contra el checkpoint cuantizado fijado |
| Idiomas soportados | Ingles (tag `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapters.safetensors` y `adapter_config.json` (formato MLX-LM, no PEFT/Transformers) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros. El ajuste se realizo con MLX-LM 0.32.2 mediante LoRA de rango 8 sobre 4 capas adaptadas, con semilla 42 y tasa de aprendizaje 0,00015. El entrenamiento consistio en 32 actualizaciones de optimizador sobre una copia dequantizada del checkpoint base para entrenamiento en CPU; el adaptador resultante se verifica contra el checkpoint cuantizado fijado en la revision `a5339a4131f135d0fdc6a5c8b5bbed2753bbe0f3`. Solo se supervisa la completion final del asistente.

El corpus, separado por fechas, contiene 1 020 ejemplos de entrenamiento, 220 de validacion y 216 de test, derivados de sorteos oficiales hasta el 1 de diciembre de 2026. La ejecucion corta muestrea del split de entrenamiento y no completa una epoca. La perdida de completion enmascarada paso de 2,780 antes del entrenamiento a 0,057 en la comprobacion tardia de validacion sobre la misma muestra pequena de validacion; el autor advierte explicitamente que esto no es precision de test final. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles sobre resultados historicos de sorteos Pick 3 y Pick 4 de Idaho.
- Explicacion de rankings numericos experimentales derivados de esos datos (frecuencia, numeros calientes, frios y mixtos).
- Soporte de plantilla de chat con roles system/user/assistant mediante `apply_chat_template` de MLX-LM.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de vision, audio ni modo de razonamiento extendido.
- No obtiene resultados actuales de la loteria ni predice sorteos futuros de forma fiable, segun la propia model card.

## Casos de uso

- Demostracion educativa de ajuste fino con LoRA en MLX: el repositorio sirve para reproducir un flujo completo de entrenamiento y carga de adaptadores en Apple Silicon con MLX-LM 0.32.2, usando un base pequeno y un corpus acotado.
- Prototipo de chat sobre datos historicos de sorteos: permite experimentar con preguntas en ingles del tipo "que digitos han salido con mas frecuencia en Pick 3" sobre el corpus incluido, siempre con fines exploratorios y sin valor de prediccion.
- Evaluacion de riesgos de alucinacion en dominios numericos: el propio autor documenta copias incorrectas de numeros y salidas repetitivas, lo que convierte al adaptador en un caso de estudio para medir fidelidad numerica en modelos pequenos.
- Pruebas de integracion de MLX-LM en pipelines locales: util para validar la carga conjunta de checkpoint base fijado por revision y adaptador, y para comprobar la compatibilidad de la plantilla de chat.
- Comparacion de estrategias de ranking estadistico: el autor mantiene un ranker de digitos separado del modelo de lenguaje; el adaptador puede usarse para explicar en lenguaje natural las salidas de ese ranker, aunque los rankings no superaron una linea base uniforme en ningun grupo de juego/sesion.
- Referencia negativa para guias de despliegue: documenta explicitamente que no debe desplegarse como fuente de verdad, por lo que es util como ejemplo de limites de un modelo de 0,5B ajustado con 32 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de completion enmascarada en una muestra pequena de validacion (2,780 antes del entrenamiento y 0,057 en la comprobacion tardia), que el autor aclara que no constituye precision de test final. En una comprobacion de generacion sobre un conjunto reducido de 4 ejemplos retenidos, 0 de 4 respuestas incluyeron todos los campos numericos esperados. En el test retenido del ranker de digitos separado, las estrategias de frecuencia, calientes, frios y mixtas no superaron una linea base uniforme en ninguno de los cuatro grupos de juego/sesion.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen2.5-0.5B-Instruct en 4 bits ocupa del orden de 0,3-0,5 GB de pesos; el adaptador anade un numero no especificado de parametros, por lo que el total es inferior a 1 GB en memoria.
- GPU recomendadas: no aplica en el sentido habitual; el formato MLX esta disenado para Apple Silicon (serie M1, M2, M3, M4). No se documenta soporte para GPU NVIDIA.
- Cabe en cualquier Mac con Apple Silicon, incluidos modelos con 8 GB de memoria unificada.
- Opciones de despliegue: MLX-LM 0.32.2 con `mlx_lm.load(base, adapter_path=adapter)` y `mlx_lm.generate`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual, ya que no es un adaptador PEFT/Transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| curia007/Idaho_pick_lotto (este adaptador) | Base 0,5B + LoRA rango 8 en 4 capas | No disponible (base hasta 32 768 tokens) | Sin benchmarks publicados; 0/4 en comprobacion de generacion | Apache 2.0 | Hugging Face, formato MLX-LM |
| mlx-community/Qwen2.5-0.5B-Instruct-4bit (base) | 0,5B | Hasta 32 768 tokens segun documentacion publica del base | Benchmarks publicados por el equipo Qwen para Qwen2.5-0.5B-Instruct | Apache 2.0 | Hugging Face, formato MLX |
| Qwen2.5-0.5B-Instruct (original) | 0,5B | Hasta 32 768 tokens segun documentacion publica | Benchmarks publicados por el equipo Qwen | Apache 2.0 | Hugging Face, safetensors |

No se dispone de datos de benchmarks del adaptador para una comparacion cuantitativa con alternativas de la misma categoria. Cualquier otro adaptador LoRA sobre Qwen2.5-0.5B-Instruct seria un comparable estructural, pero no se ha identificado ninguno en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de copias incompletas o incorrectas de numeros y de salidas repetitivas en las comprobaciones manuales; no debe desplegarse como fuente de verdad.
- Riesgo alto de alucinacion en un dominio numerico: 0 de 4 respuestas en la comprobacion de generacion incluyeron todos los campos numericos esperados.
- El modelo no obtiene resultados actuales de la loteria ni predice sorteos futuros de forma fiable; siempre debe verificarse contra la fuente oficial.
- El entrenamiento es muy corto (32 actualizaciones de optimizador, sin completar una epoca) y la perdida de validacion reportada no equivale a precision de test.
- El corpus excluye fechas y sesiones duplicadas en conflicto, pero no se documenta cobertura completa ni criterios de limpieza detallados.
- Idioma limitado al ingles; no se declaran capacidades multilingues.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador depende del checkpoint base Qwen2.5-0.5B-Instruct-4bit, cuya licencia Apache 2.0 debe respetarse igualmente.
- Compatibilidad restringida: no es un adaptador PEFT/Transformers y requiere MLX-LM 0.32.2 con la revision exacta del base; no funciona con vLLM, llama.cpp, Ollama ni TGI.
- El adaptador no esta afiliado a la Idaho Lottery.
- Los rankings numericos deben mantenerse fuera del modelo de lenguaje; en el test retenido del ranker separado, ninguna estrategia supero la linea base uniforme.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/curia007/Idaho_pick_lotto
- Checkpoint base: https://huggingface.co/mlx-community/Qwen2.5-0.5B-Instruct-4bit
- Revision fijada del base: `a5339a4131f135d0fdc6a5c8b5bbed2753bbe0f3`
- Historico Pick 3 de Idaho: https://www.idaholottery.com/drawgame/history/pick-3
- Historico Pick 4 de Idaho: https://www.idaholottery.com/drawgame/history/pick-4
