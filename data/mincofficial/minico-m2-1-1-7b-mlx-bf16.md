# Mincofficial/Minico-M2.1-1.7B-MLX-bf16

## Resumen
Minico M2.1 1.7B es un modelo de razonamiento de 1.7B parametros desarrollado por Mincofficial, ajustado a partir de Minico M2 y, en ultima instancia, de LFM3-1.7B de Liquid AI. Su propuesta principal es un mecanismo de "presupuesto de razonamiento" configurable (`low`, `medium`, `high`) que hace que el modelo mida cuanto tiempo lleva pensando y cierre la respuesta dentro del limite elegido, reduciendo el consumo de tokens frente a modelos comparables.

Esta ficha corresponde al build MLX en bf16 (sin cuantizar, 3.48 GB), pensado para ejecucion en Apple silicon mediante `mlx-vlm`. El repositorio contiene solo pesos en formato safetensors; no incluye codigo Python de modelado, ya que MLX no utiliza los ficheros de modelado de Liquid AI. La variante bf16 conserva la precision completa del modelo base, a diferencia de los builds MLX-4bit y MLX-8bit publicados por el mismo autor.

El modelo es relevante porque ocupa el nicho de los modelos pequenos de razonamiento (1-2B) donde el coste por token y la latencia importan: segun el autor, con el ajuste por defecto obtiene puntuaciones cercanas a LFM3-1.7B usando un 42% menos de tokens. Su licencia LFM Open License v1.0 restringe el uso comercial a empresas con menos de 10 millones de dolares de ingresos anuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de LFM3 (family LFM3), con mecanismo de razonamiento con presupuesto de tokens; detalles internos no disponibles |
| Parametros totales | 1.728.801.536 (~1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (este repo); tambien disponibles MLX 4-bit y MLX 8-bit (group size 64) en repos del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (liquida dentro de "other", license_name: lfm1.0) |
| Formato de pesos | safetensors (MLX); tamano del repo 3.5 GB |

## Arquitectura y entrenamiento
Minico M2.1 es un modelo de la familia LFM3 de Liquid AI, afinado por Mincofficial a partir de Minico M2, que a su vez deriva de LFM3-1.7B. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; estos datos no estan disponibles.

La innovacion tecnica destacada es el control del esfuerzo de razonamiento mediante los valores `low`, `medium` y `high` (expuestos en la CLI como `--reasoning-effort`). El modelo contabiliza cuanto lleva pensando ("etiquetas think") y cierra la reflexion dentro del presupuesto elegido antes de emitir la respuesta final. Los nombres de los niveles cambiaron respecto a M2: `high` de M2.1 equivale al `max` de M2, y `max` sigue aceptandose como alias de `high`. Esta version MLX no incluye codigo de modelado propio y depende de `mlx-vlm==0.8.4`, ya que `mlx-lm` 0.32.2 aun no soporta LFM3.

## Capacidades
- Generacion de texto conversacional y de razonamiento con modo de pensamiento interno acotado en tiempo/tokens.
- Razonamiento matematico y logico (el ejemplo de la model card pregunta por el numero de primos menores que 100).
- Control explicito del esfuerzo de razonamiento (`low`/`medium`/`high`), util para ajustar latencia y coste.
- Ejecucion local en Apple silicon mediante MLX.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agente y razonamiento multi-paso: no disponible como caracteristica documentada (el modo de razonamiento es una aproximacion, pero no se documentan agentes).
- Capacidades multilingues: no disponible.
- Vision / audio: no disponibles (la libreria usada, `mlx-vlm`, soporta vision en general, pero la model card no declara capacidades multimodales para este modelo).

## Casos de uso
- Razonamiento matematico local en Apple silicon: usar el build MLX-bf16 con `mlx_vlm.generate` en un Mac con chip Apple para resolver problemas aritmeticos y logicos sin enviar datos a la nube, aprovechando el ajuste `medium` por defecto.
- Asistente conversacional en dispositivo: desplegar el modelo como chatbot local para usuarios individuales, con presupuesto de razonamiento `low` cuando se prioriza latencia frente a profundidad.
- Generacion de respuestas con coste controlado de tokens: en pipelines que facturan por token, usar `medium` (5.070 tokens de media segun el autor) en lugar de modelos de razonamiento sin presupuesto, con el objetivo de reducir gasto manteniendo una puntuacion cercana a 72.
- Prototipado e investigacion de tecnicas de presupuesto de razonamiento: comparar los niveles `low`/`medium`/`high` para estudiar el trade-off entre precision y longitud de la cadena de pensamiento.
- Tareas de vision (si se utiliza la integracion de `mlx-vlm`): no disponible para este modelo concreto; la model card no declara capacidades de imagen.
- Generacion de codigo: no disponible como capacidad documentada; no se aportan benchmarks de codigo (HumanEval) en la informacion.
- Atencion al cliente multi-turno con contexto largo: no evaluable, ya que la longitud de contexto no esta disponible.

## Benchmarks y rendimiento
Los datos provienen del autor y se midieron con el modelo en precision completa; los pesos de este repo MLX-bf16 no formaron parte de esas pruebas. Las comparativas son con LFM3-1.7B, Minico M2 y MiniCPM5-2B.

| Modelo / configuracion | Puntuacion | Tokens (media) | Nota |
|---|---|---|---|
| Minico M2.1 (default, `medium`) | 72.2 | 5.070 | Modo por defecto, respuestas sin limite |
| Minico M2.1 (`high`) | 75.2 | No disponible | Equivale a `max` en M2 |
| Minico M2.1 (`medium`, limite 16k tokens) | 70.7 | No disponible | +7 puntos frente a LFM3-1.7B en el mismo limite |
| LFM3-1.7B | 73.4 (por defecto) / 63.8 (limite 16k) | No disponible | Base del modelo |
| Minico M2 | 75.5 | 6.931 | Mas tokens que M2.1 |
| MiniCPM5-2B | 75.8 | 8.705 | Mas tokens que M2.1 |

El enunciado "72.2 vs 73.4 con 42% menos tokens" y "7 puntos mas (70.7 vs 63.8) con 24% menos tokens" procede de la model card. No se especifica el nombre exacto del benchmark principal; los resultados completos estan en el repo principal (Mincofficial/Minico-M2.1-1.7B). No hay datos de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM/unified memory para bf16: en torno a 3.48 GB de pesos, por lo que se recomienda al menos 4-5 GB libres; el repo ocupa 3.5 GB.
- GPUs no Apple: el build es MLX; para CUDA se necesitaria convertir los pesos a un formato soportado (no disponible en la informacion).
- Apple silicon: funciona en chips de la serie Apple M con memoria unificada suficiente (M1/M2/M3/M4 con 8 GB o mas, aunque no se documentan requisitos minimos oficiales).
- Despliegue: `mlx-vlm==0.8.4` (ejemplo de la model card). Tambien hay builds MLX-4bit (0.99 GB) y MLX-8bit (1.86 GB) para reducir memoria.
- Otros motores (vLLM, llama.cpp, Ollama, TGI): no disponibles para este repo; `mlx-lm` 0.32.2 no soporta LFM3 todavia.
- Latencia y throughput: no disponibles (no se publican cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (metrica del autor) | Tokens medios | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Minico M2.1 1.7B (default) | 1.7B | No disponible | 72.2 | 5.070 | LFM Open License v1.0 (uso comercial restringido <10M USD) | HF (MLX 4bit/8bit/bf16) |
| LFM3-1.7B | 1.7B | No disponible | 73.4 (por defecto) / 63.8 @16k | No disponible | Misma familia LFM v1.0 | HF (base de Liquid AI) |
| Minico M2 1.7B | 1.7B | No disponible | 75.5 | 6.931 | LFM v1.0 | HF |
| MiniCPM5-2B | 2B | No disponible | 75.8 | 8.705 | No disponible | HF |

La lectura: M2.1 sacrifica algo de precision bruta frente a M2 y MiniCPM5-2B a cambio de consumir notablemente menos tokens; con el nivel `high` se acerca a esos valores (75.2) a costa de mas reflexion.

## Limitaciones y advertencias
- Licencia LFM Open License v1.0: las empresas con 10 millones de dolares o mas de ingresos anuales no pueden usarlo comercialmente; al redistribuir hay que incluir `LICENSE` y los avisos de `MODIFICATIONS.md`.
- Es un modelo derivado de LFM3-1.7B mediante Minico M2 y M2.1; cualquier restriccion heredada de la licencia LFM aplica.
- Los benchmarks publicados se midieron sobre la version en precision completa, no sobre estos pesos MLX-bf16; el rendimiento real de este repo puede diferir.
- El repositorio MLX no incluye codigo de modelado; depende de `mlx-vlm==0.8.4` y no es compatible con `mlx-lm` 0.32.2, lo que limita las herramientas de despliegue.
- La longitud de contexto, los idiomas soportados y el soporte de tool calling no se documentan, por lo que no se pueden planificar despliegues que dependan de esas caracteristicas.
- Riesgo de alucinacion propio de modelos de 1.7B: no se publican tasas de error ni evaluaciones de robustez.
- El cambio de nombres de los niveles de esfuerzo respecto a M2 (`high` de M2.1 = `max` de M2) puede provocar comportamientos inesperados al migrar configuraciones.
- No hay sesgos documentados; al desconocerse la composicion del dataset y los idiomas, no se puede evaluar su comportamiento fuera del ingles.

## Enlaces
- Repositorio HF (esta ficha): https://huggingface.co/Mincofficial/Minico-M2.1-1.7B-MLX-bf16
- Repositorio principal: https://huggingface.co/Mincofficial/Minico-M2.1-1.7B
- Build MLX 4-bit: https://huggingface.co/Mincofficial/Minico-M2.1-1.7B-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/Mincofficial/Minico-M2.1-1.7B-MLX-8bit
- Modelo base Minico M2: https://huggingface.co/Mincofficial/Minico-M2-1.7B
- Licencia LFM v1.0: fichero `LICENSE` y `MODIFICATIONS.md` en el repositorio
