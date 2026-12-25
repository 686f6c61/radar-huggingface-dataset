# alexLam03/LFM3-1.7B-DSpark-MLX-8bit

## Resumen

LFM3-1.7B-DSpark-MLX-8bit es una cuantizacion en 8 bits, en formato MLX y safetensors, del modelo borrador (draft model) DSpark de Liquid AI para LFM3-1.7B. No es un modelo autonomo: se usa como drafter en decodificacion especulativa junto al modelo objetivo LFM3-1.7B, tambien en MLX 8 bits. Lo publica el usuario alexLam03 en Hugging Face a partir del modelo base LiquidAI/LFM3-1.7B-DSpark.

El problema que resuelve es la latencia de generacion en Apple Silicon: el borrador propone hasta 9 tokens en una sola pasada y el modelo objetivo los verifica en bloque, descartando los fallos, de modo que mejora el rendimiento sin cambiar la respuesta final. Segun la model card, en un Apple M4 Pro con 24 GB alcanza hasta 2,7x de velocidad en tareas de matematicas (320 tok/s frente a 120 tok/s sin borrador) y 1,3x en instrucciones cotidianas, con un peso de 348 MB.

Es relevante ahora porque LFM3 es un modelo reciente que todavia no tiene soporte nativo de este drafter en los runtimes MLX habituales, y esta publicacion incluye un script autonomo (`generate.py`) y ficheros compatibles con el layout `DSparkDraftModel` de mlx-vlm. El modelo base pertenece a la familia LFM3 de Liquid AI (arquitectura Liquid y, segun las etiquetas del repo, relacionada con qwen3), con 1,7B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificacion especulativa (DSpark) sobre LFM3; etiquetas del repo: qwen3, lfm3, liquid |
| Parametros totales | no disponible (tamano del borrador: 348 MB en 8 bits) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (existen variantes de 6 y 4 bits del mismo borrador) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (campo `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El repositorio contiene un modelo borrador de decodificacion especulativa disenado para acompanar a LFM3-1.7B. El borrador genera hasta 9 tokens candidatos por pasada y el modelo objetivo los verifica de forma paralela; los candidatos rechazados se descartan, por lo que el borrador afecta a la velocidad y no al contenido de la respuesta. La cuantizacion a 8 bits reduce el peso de 655 MB (BF16 original) a 348 MB y, segun la model card, es la variante mas grande y practicamente identica a BF16 en calidad de aceptacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el borrador se ha probado con decodificacion voraz y real con verificacion y rollback de cache, con 6 tokens borrador por pasada como configuracion mas rapida en M4 Pro, y que la longitud de borrador se acorta automaticamente cuando el modelo objetivo rechaza tokens de forma sostenida. Tambien existe una variante DFlash2 para chips mas nuevos (Apple M4 y posteriores) publicada por el mismo autor.

## Capacidades

- Decodificacion especulativa como modelo borrador para LFM3-1.7B en MLX: acelera la generacion hasta 2,7x en tareas de matematicas y hasta 1,3x en instrucciones cotidianas en un Apple M4 Pro.
- Generacion de texto asistida por el modelo objetivo: al no ser autonomo, hereda las capacidades de LFM3-1.7B (razonamiento, matematicas, seguimiento de instrucciones).
- Modo de razonamiento (thinking) del modelo objetivo: la model card reporta ganancias mayores con el modo thinking activado (320 tok/s frente a 243 tok/s con thinking desactivado).
- Compatibilidad con el layout `DSparkDraftModel` de mlx-vlm 0.8.6 mediante `load_drafter`.
- Script autonomo `generate.py` con opciones `--compare`, `--target`, `--draft-tokens`, `--no-thinking` y `--max-tokens`.
- No dispone de tool calling, vision, audio ni capacidades multilingues documentadas de forma especifica; dependen del modelo objetivo.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: usar este borrador junto a LFM3-1.7B-MLX-8bit para reducir la latencia en aplicaciones de escritorio nativas en Swift (mlx-swift-lm), con hasta 2,4x-2,7x de aceleracion segun la tarea y 2,43 GB de memoria pico.
- Razonamiento matematico interactivo: en preguntas tipo GSM8K el borrador eleva la aceptacion a 6,04 tokens por pasada del objetivo, por lo que es adecuado para asistentes de resolucion de problemas paso a paso donde el texto es predecible.
- Evaluacion de pipelines de decodificacion especulativa: el script `generate.py --compare` permite medir la ganancia de velocidad con y sin borrador sobre el mismo prompt, util para benchmarking en investigacion.
- Seguimiento de instrucciones (IFEval): con la configuracion de muestreo recomendada por Liquid AI (temperatura 0.1, top-k 50, penalizacion de repeticion 1.1) alcanza 152 tok/s en instrucciones cotidianas frente a 117 sin borrador.
- Prototipado de asistentes de bajo consumo en portatiles: el peso de 348 MB y el uso de memoria pico de 2,43 GB permiten ejecutar el par drafter + objetivo en equipos consumer con 24 GB de memoria unificada.
- Integracion en aplicaciones MLX personalizadas: los ficheros pueden cargarse con mlx-vlm (`load_drafter`) o con el script incluido, lo que facilita anadir decodificacion especulativa a proyectos existentes sin esperar soporte nativo en mlx-lm.

## Benchmarks y rendimiento

Velocidad en Apple M4 Pro, 24 GB, con LFM3-1.7B-MLX-8bit como objetivo (tokens por segundo; entre parentesis, ganancia sobre el objetivo solo):

| Build | Tamano | Matematicas, thinking on | Matematicas, thinking off | Instrucciones cotidianas |
| --- | ---: | ---: | ---: | ---: |
| Sin borrador | - | 120 | 120 | 121 |
| BF16 original | 655 MB | 292 (x2,4) | 221 (x1,8) | 149 (x1,2) |
| 8-bit (esta variante) | 348 MB | 320 (x2,7) | 243 (x2,0) | 163 (x1,3) |
| 6-bit | 266 MB | 326 (x2,7) | 250 (x2,1) | 170 (x1,4) |
| 4-bit | 184 MB | 318 (x2,6) | 239 (x2,0) | 163 (x1,3) |

Tokens aceptados por pasada del objetivo (aceptados + 1; entre parentesis, cambio frente a BF16):

| Build | Tamano | GSM8K, thinking on | GSM8K, thinking off | IFEval, thinking off |
| --- | ---: | ---: | ---: | ---: |
| BF16 original | 655 MB | 6,06 | 4,89 | 2,84 |
| 8-bit (esta variante) | 348 MB | 6,04 (-0,3%) | 4,86 (-0,5%) | 2,84 (+0,1%) |
| 6-bit | 266 MB | 5,97 (-1,5%) | 4,90 (+0,3%) | 2,83 (-0,1%) |
| 4-bit | 184 MB | 5,76 (-5,0%) | 4,68 (-4,4%) | 2,76 (-2,7%) |

En app nativa Swift (mlx-swift-lm, temperatura 0,1, top-k 50, penalizacion 1,1, mismo Mac y objetivo 8 bits):

| Build | Matematicas, thinking on | Matematicas, thinking off | Instrucciones cotidianas | Memoria pico |
| --- | ---: | ---: | ---: | ---: |
| Sin borrador | 117 | 117 | 117 | 2,09 GB |
| 8-bit (esta variante) | 275 (x2,4) | 245 (x2,1) | 152 (x1,3) | 2,43 GB |
| 6-bit | 279 (x2,4) | 245 (x2,1) | 153 (x1,3) | 2,35 GB |
| 4-bit | 276 (x2,4) | 236 (x2,0) | 146 (x1,2) | 2,27 GB |

El primer token llega en aproximadamente 66 ms en lugar de 84 ms en los prompts de matematicas. Con los 9 tokens borrador completos, la variante de 6 bits baja a 299, 223 y 140 tok/s. No se han publicado resultados de benchmarks de calidad de LFM3-1.7B en la informacion disponible.

## Requisitos de hardware

- Inferencia pensada para Apple Silicon con MLX; todas las mediciones de la model card son en Apple M4 Pro con 24 GB de memoria unificada.
- Peso del borrador: 348 MB en 8 bits (655 MB en BF16, 266 MB en 6 bits, 184 MB en 4 bits).
- Memoria pico del par borrador + objetivo en Swift: 2,43 GB con la variante 8 bits y 2,27 GB con la 4 bits, frente a 2,09 GB sin borrador.
- Cable en GPU consumer: si, en Macs con Apple Silicon; no se documentan requisitos para GPU NVIDIA, CUDA o ROCm.
- Opciones de despliegue: script `generate.py` incluido en el repositorio, mlx-vlm 0.8.6 (`load_drafter`) y mlx-swift-lm para apps nativas Swift. No hay soporte nativo documentado en mlx-lm (version probada 0.32.2), vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: hasta 320 tok/s en matematicas con thinking activado (voraz) y 275 tok/s con muestreo en Swift; latencia del primer token de unos 66 ms.
- La model card indica que DSpark esta pensado para dispositivos con menor computo (Apple M4) y que para chips mas nuevos existe DFlash2 en 8, 6, 5 y 4 bits.

## Comparativa con modelos similares

| Modelo | Tamano | Tokens por pasada (GSM8K thinking on) | Rendimiento M4 Pro (math thinking on) | Licencia | Disponibilidad |
| --- | ---: | ---: | ---: | --- | --- |
| LFM3-1.7B-DSpark-MLX-8bit (este) | 348 MB | 6,04 | 320 tok/s | lfm1.0 | Hugging Face (alexLam03) |
| LFM3-1.7B-DSpark MLX 6-bit | 266 MB | 5,97 | 326 tok/s | lfm1.0 | Hugging Face (alexLam03) |
| LFM3-1.7B-DSpark MLX 4-bit | 184 MB | 5,76 | 318 tok/s | lfm1.0 | Hugging Face (alexLam03) |
| LFM3-1.7B-DSpark BF16 original | 655 MB | 6,06 | 292 tok/s | lfm1.0 | Hugging Face (alexLam03 / LiquidAI) |

No se dispone de comparativas con borradores de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo LFM3-1.7B en MLX no genera respuestas; el repositorio solo aporta los pesos del borrador.
- No hay soporte nativo en los runtimes MLX conocidos para LFM3 con este drafter; es necesario usar el script `generate.py` o mlx-vlm 0.8.6, y esta ultima version todavia no puede usar LFM3 como objetivo.
- Requiere instalar mlx-lm desde Git (`pip install git+https://github.com/ml-explore/mlx-lm`), porque LFM3 no esta en una release (comprobado con 0.32.2).
- Los resultados de velocidad son especificos de Apple M4 Pro con 24 GB y del objetivo en MLX 8 bits; diferencias de pocos puntos porcentuales entre cuantizaciones estan dentro del ruido.
- La salida puede diferir de la decodificacion voraz simple en empates o casi empates de logits (hasta 0,25 logits de diferencia), efecto atribuible a la aritmetica BF16.
- La longitud de borrador optima depende de la tarea: 6 tokens por pasada fue el mejor ajuste en M4 Pro; con 9 tokens el rendimiento baja en la variante de 6 bits.
- La licencia lfm1.0 no aparece detallada en la informacion disponible; cualquier uso comercial debe revisarse en el fichero LICENSE del repositorio.
- No se documentan sesgos, idiomas soportados, riesgo de alucinacion ni longitud de contexto en la model card; estas propiedades dependen del modelo objetivo LFM3-1.7B.
- El rendimiento bajo la configuracion de muestreo en Swift depende de un port del borrador propio del autor que no forma parte del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-8bit
- Modelo base (borrador DSpark): https://huggingface.co/LiquidAI/LFM3-1.7B-DSpark
- Modelo objetivo LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Objetivo LFM3-1.7B-MLX-8bit: https://huggingface.co/LiquidAI/LFM3-1.7B-MLX-8bit
- Variantes DSpark MLX 6-bit y 4-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-6bit y https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-4bit
- Variante DFlash2 MLX 8-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-8bit
- mlx-lm: https://github.com/ml-explore/mlx-lm
- mlx-swift-lm: https://github.com/ml-explore/mlx-swift-lm
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
