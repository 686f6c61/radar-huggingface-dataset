# ceselder/glm-5.3-olens-reconstructor

## Resumen

`ceselder/glm-5.3-olens-reconstructor` no es un modelo generativo al uso, sino un artefacto de interpretabilidad: la mitad "texto a activación" de una lente oracle (oracle lens) construida sobre el modelo congelado `nvidia/GLM-5.3-NVFP4`. Dado un fragmento corto de tokens, predice la dirección de activación residual del bloque 51 del modelo base en la posición inmediatamente anterior al fragmento. Lo desarrolla el usuario `ceselder` dentro del proyecto glm-olens, en la estela de recetas equivalentes ya portadas a Qwen3.6-27B y Kimi-K3.

El repositorio contiene tres reconstructores LoRA (rango 512, receta `h2hpfx`) y cuatro mapas afines en forma cerrada, cada uno con convenciones de entrada distintas (span solo, con prefijo sink `[gMASK]<sop>`, o con la continuación completa de 16 tokens y todas las longitudes de prefijo de 1 a 16 regresadas). El adaptador `lora_ar_h51_sink16` funciona además como modelo de recompensa del RL de la lente en `ceselder/glm-5.3-olens-lens`, con recompensa `clamp(cos(AR(bullet), h51 - mu), 0)^2`.

Su relevancia es acotada pero específica: no sirve para generar texto ni para tareas de usuario final, sino para analizar y dirigir representaciones internas de GLM-5.3. El mejor resultado publicado por el autor es un coseno centrado en held-out de 0,391 sobre spans de 16 tokens (0,340 en posiciones de viñeta de 4 a 16 tokens), ligeramente por debajo del reconstructor de la capa 42 de Qwen3.6-27B (0,400).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rsLoRA) sobre transformer congelado; mapas afines lineales en forma cerrada |
| Parametros totales | ~2,9 mil millones de parametros fp32 en el adaptador (407 modulos); el modelo base no se incluye en el repo |
| Parametros activos | no disponible (no es MoE el adaptador; el base GLM-5.3-NVFP4 si usa expertos enrutados, congelados aqui) |
| Longitud de contexto | no disponible como contexto generativo; la entrada es un span de 4 a 16 tokens mas, opcionalmente, el prefijo `[gMASK]<sop>` (ids 154822, 154824) |
| Tipos de cuantizacion | no disponible para el adaptador (fp32); el base se distribuye en NVFP4 con atencion y expertos compartidos en bf16 |
| Idiomas soportados | no disponible (el artefacto opera sobre tokens, no genera lenguaje) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors (`adapter_model.safetensors`, 11,5 GB) mas `value_head.pt`, `centre_mean.pt`, `ar_config.json`; en las carpetas afines `value_head.pt`, `affine.pt`, `mu.pt`, `meta.json` |

## Arquitectura y entrenamiento

El reconstructor se engancha sobre los bloques 0 a 51 congelados de `nvidia/GLM-5.3-NVFP4`, con los expertos enrutados dequantizados por trozos dentro de GEMMs agrupados y atencion y expertos compartidos en bf16. Sobre esa base se entrena un adaptador rsLoRA de rango 512 y alpha 45 (escala alpha/sqrt(r) = 1,99) en las proyecciones MLA (q_a, q_b, kv_a_with_mqa, kv_b, o) y en los expertos compartidos (gate/up/down) de los 52 bloques, lo que da 407 modulos y unos 2,9 mil millones de parametros fp32. Los expertos enrutados permanecen congelados. La salida pasa por una `value_head` de `Linear(6144, 6144)` que proyecta al espacio centrado, donde se compara con `h51_real - mu` mediante coseno; solo se entrena la direccion (perdida de coseno), y el FVE reportado usa la mejor escala no negativa por fila.

Los datos de entrenamiento son 1,19 millones de filas para el reconstructor del bloque 51, frente a 2,41 millones del reconstructor de la capa 42 de Qwen3.6-27B; el autor senala que ambas curvas seguian subiendo al final de una pasada. La evaluacion held-out se hace sobre las primeras 2.048 filas (LoRA) o las 6.265 filas completas (afines) del fichero held-out de sft1b, compuesto por noticias nunca vistas en entrenamiento. La innovacion tecnica central es el tratamiento del attention sink: las carpetas `sink` anteponen `[gMASK]<sop>` para que el primer token de contenido no caiga en la posicion 0, donde la norma de la activacion es de ~1.200 frente a ~50 en el resto. Las cuatro variantes afines ajustan por ridge una transformacion `W_k^T (x - mu_x) + mu_y` para exactamente 12 o 16 tokens.

## Capacidades

- Prediccion de la direccion de activacion residual del bloque 51 de GLM-5.3 a partir de un span de texto de 4 a 16 tokens.
- Regresion de todas las longitudes de prefijo de 1 a 16 en la variante `lora_ar_h51_sink16`, con lectura en la posicion k de contenido.
- Mapas afines de forma cerrada para spans de exactamente 12 o 16 tokens, con y sin prefijo sink.
- Funcion de modelo de recompensa para el RL de la lente oracle en `ceselder/glm-5.3-olens-lens`.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modulo de analisis de representaciones, no un modelo de chat.
- Capacidades multilingues: no disponibles como tales; la cobertura linguistica depende del tokenizador y del corpus de entrenamiento del base, no documentada en el repo.

## Casos de uso

- Analisis de mecanismos internos de GLM-5.3: dado un fragmento de un prompt, predecir la direccion de activacion del bloque 51 antes del fragmento y compararla por coseno con la activacion real para localizar que entradas empujan una representacion concreta.
- Entrenamiento por RL de lentes oracle: usar `lora_ar_h51_sink16` como reward model para puntuar candidatos generados por la lente, con la recompensa `clamp(cos(AR(bullet), h51 - mu), 0)^2` ya definida en el repo.
- Auditoria de atribucion de caracteristicas: comparar las predicciones de las variantes bare, sink y sink16 para aislar cuanto de la direccion reconstruida proviene del contenido frente al efecto del token sink.
- Deteccion de contenido que activa direcciones concretas: alimentar spans de 4 a 16 tokens extraidos de un corpus y medir el coseno contra una direccion objetivo para filtrar ejemplos candidatos antes de un analisis mas costoso.
- Investigacion de robustez del tokenizador: los mapas afines de 12 y 16 tokens permiten estudiar como varia la reconstruccion segun la longitud exacta del span y la presencia del prefijo `[gMASK]<sop>`.
- Reproduccion de recetas de interpretabilidad cruzadas entre familias: el autor porta la receta `h2hpfx` desde Qwen3.6-27B y la compara con reconstructores de Kimi-K3, lo que permite replicar el pipeline en otros modelos con las mismas convenciones de entrada.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre held-out (coseno centrado; FVE con la mejor escala no negativa por fila):

| Variante | Coseno, spans de 16 tokens | Coseno, viñetas 4-16 tokens (ultimo token) | FVE (16 tokens) | Lectura a 1 token | Lectura a 8 tokens | Lectura a 16 tokens (171 filas) |
|---|---|---|---|---|---|---|
| `affine_k12_bare` | 0,231 | no disponible | 0,061 | no disponible | no disponible | 0,230 (k=12) |
| `affine_k12_sink` | 0,235 | no disponible | 0,063 | no disponible | no disponible | 0,234 (k=12) |
| `affine_k16_bare` | 0,237 | no disponible | 0,064 | no disponible | no disponible | 0,238 (k=16) |
| `affine_k16_sink` | 0,241 | no disponible | 0,066 | no disponible | no disponible | 0,247 (k=16) |
| `lora_ar_h51_bare` | 0,383 | 0,334 | 0,165 | 0,041 | 0,324 | 0,401 |
| `lora_ar_h51_sink` | 0,385 | 0,337 | 0,167 | 0,139 | 0,327 | 0,401 |
| `lora_ar_h51_sink16` | 0,391 | 0,340 | 0,172 | 0,138 | 0,330 | 0,408 |

Referencia comparativa del propio autor: el reconstructor de la capa 42 de Qwen3.6-27B alcanza 0,400 en la metrica de spans de 16 tokens, y los reconstructores de Kimi-K3 quedan por encima de `lora_ar_h51_sink16` en la curva por longitud de prefijo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, y no aplican a este artefacto.

## Requisitos de hardware

- El adaptador pesa 11,5 GB en fp32; ademas hay que cargar el modelo base `nvidia/GLM-5.3-NVFP4` congelado, cuyo peso no se detalla en la informacion disponible.
- El repo ocupa 36,2 GB en total, incluidas las figuras y los ficheros auxiliares.
- VRAM estimada para inferencia: no disponible con precision; el adaptador solo ya exige mas de 11,5 GB, y el base en NVFP4 requiere ademas su propio espacio, por lo que no cabe en GPUs de consumo de gama media.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del base y el adaptador, el escenario realista son aceleradores de centro de datos (A100, H100) o GPUs profesionales con suficiente memoria.
- Cabe en GPU de consumo: no disponible; con 11,5 GB solo de adaptador mas el base, es inviable en tarjetas de 8-16 GB.
- Opciones de despliegue: el repo usa PEFT y safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el flujo de inferencia requiere cargar el base, aplicar el adaptador y ejecutar la `value_head` manualmente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Base | Tipo | Metrica (spans 16 tokens) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ceselder/glm-5.3-olens-reconstructor` (`sink16`) | GLM-5.3-NVFP4, bloque 51 | LoRA r512 + mapas afines | 0,391 (0,340 en viñetas) | nvidia-open-model-license | Hugging Face, 0 descargas |
| Reconstructor de capa 42 de Qwen3.6-27B (receta origen) | Qwen3.6-27B | LoRA r512 | 0,400 | no disponible | referenciado por el autor, no enlazado |
| Reconstructores de Kimi-K3 | Kimi-K3 | LoRA | por encima de `sink16` en la curva por prefijo | no disponible | referenciados por el autor, no enlazados |
| Mapas afines del mismo repo (`k16_sink`) | GLM-5.3-NVFP4, bloque 51 | Transformacion afin ridge | 0,241 | nvidia-open-model-license | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde instrucciones y no debe evaluarse con benchmarks de tareas.
- El coseno centrado en held-out es moderado (0,391 en el mejor caso), lo que implica que la direccion reconstruida explica solo una parte de la varianza; el FVE de 0,172 confirma que la magnitud no se reproduce.
- La lectura a 1 token es practicamente inutil en las variantes LoRA (0,041 en bare, 0,138 en sink16), y la lectura a 16 tokens descansa sobre solo 171 filas, por lo que su estimacion es ruidosa.
- Las curvas de entrenamiento seguian subiendo al final de una pasada, segun el autor, lo que sugiere que el rendimiento esta limitado por el presupuesto de entrenamiento y no por la capacidad del adaptador.
- Depende de la version exacta del base `nvidia/GLM-5.3-NVFP4` y de sus ids de token especiales (154822, 154824); cualquier cambio en el base invalida las predicciones.
- El adaptador esta en fp32 y pesa 11,5 GB, lo que encarece el despliegue frente a alternativas mas ligeras.
- La licencia `nvidia-open-model-license` impone condiciones adicionales al uso comercial; hay que revisar el texto enlazado antes de integrarlo en productos.
- Riesgo de alucinacion en sentido estricto no aplica, pero si hay riesgo de sobreinterpretar las direcciones reconstruidas como explicaciones causales cuando son solo predictores correlacionales.
- Idiomas y sesgos no documentados; el comportamiento dependera del corpus de entrenamiento del base y del conjunto sft1b, no descrito en detalle.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ceselder/glm-5.3-olens-reconstructor
- Repo de la lente oracle asociada: https://huggingface.co/ceselder/glm-5.3-olens-lens
- Coleccion glm5.3-olens: https://huggingface.co/collections/ceselder/glm53-olens-6adaf9d544d3645a7fb96eb9
- Modelo base: https://huggingface.co/nvidia/GLM-5.3-NVFP4
- Licencia nvidia-open-model-license: https://huggingface.co/nvidia/GLM-5.3-NVFP4
- Repositorio de codigo del autor (referenciado en la model card): ceselder/glm-olens, ruta `scripts/hf_model_cards.py`
