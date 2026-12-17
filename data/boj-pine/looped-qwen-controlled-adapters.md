# boj-pine/looped-qwen-controlled-adapters

## Resumen

`boj-pine/looped-qwen-controlled-adapters` es un repositorio de adaptadores LoRA entrenados para probar de forma controlada si un adaptador con bucle (*looped adapter*) puede reducir el numero de tokens de razonamiento que generan los modelos Qwen. El autor, `boj-pine`, publica los checkpoints junto con controles sin bucle entrenados con los mismos datos, pasos y semilla, de modo que la comparacion aísla el efecto del bucle frente al del ajuste supervisado (SFT).

El resultado principal es que, en Qwen3.5-35B y Qwen3.6-35B, el adaptador con bucle reduce los tokens de pensamiento entre un 80 % y un 90 % respecto al modelo base, aunque la mayor parte de esa reduccion proviene de los datos de SFT y el bucle aporta una mejora adicional pequena pero consistente en todas las semillas. En Qwen4-35B, tres disenos con bucle no superan al control sin bucle, y en otros cinco modelos probados (Qwen3-30B, Qwen3-Next-80B, Qwen3.8-27B, Qwen3.5-9B y gpt-oss-20b) no se observa un ahorro fiable. Ningun adaptador con bucle mejoro la precision respecto a su control.

No se trata de un modelo completo, sino de un conjunto de adaptadores (pesos `safetensors` y ficheros `.json` de configuracion) que deben cargarse sobre el modelo base indicado usando el codigo del repositorio de GitHub asociado. El repositorio ocupa 16,6 GB y esta publicado bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA con bucle sobre modelos Qwen (transformer denso o MoE segun el base); no es un modelo autonomo |
| Parametros totales | No disponible (depende del modelo base; los adaptadores son LoRA) |
| Parametros activos | No disponible (los modelos base Qwen3.x-35B-A3B, Qwen3-30B-A3B, Qwen3-Next-80B-A3B y Qwen4-35B-A3B son MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible; los runs usan base en 8 bits (MLX) para Qwen3.6-35B-A3B y FP8 (PyTorch/vLLM) para Qwen4-35B-A3B |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | `safetensors` (checkpoints de adaptador) mas fichero `.json` de configuracion por checkpoint |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores LoRA disenados para ejecutar dos pasadas sobre el modelo base con una compuerta (*gate*) que controla el flujo de informacion entre ambas; el autor anade ademas una variante con compuerta por token (*per-token gate*), inspirada en la descripcion publicada por Z.ai de GLM-5.4, y soporte de presupuesto de pensamiento (*thinking budget*). El diseno original del adaptador con bucle, el codigo del modelo y de entrenamiento, y los adaptadores publicados que se probaron son de Jason Titus (`jasontitus/loopedqwen` y `jasontitus/loopedqwen-next`, MIT); el autor de este repositorio aporta el control sin bucle, la compuerta por token, las ablaciones de la compuerta y el soporte de presupuesto de pensamiento.

Cada adaptador con bucle tiene un control sin bucle entrenado con los mismos datos, pasos y semilla. Se probaron ocho modelos base: Qwen3.6-35B-A3B (semillas 0-4), Qwen3.5-35B-A3B (semillas 0-1), Qwen3-30B-A3B, Qwen3.8-27B, Qwen3.5-9B, Qwen3-Next-80B-A3B, gpt-oss-20b y Qwen4-35B-A3B (con cuatro recetas: control, receta original, *open channel* y compuerta por token, semillas 0-1). En los runs de Qwen3.x el checkpoint final es `s1b/ckpt_600.safetensors`; en Qwen4 se conserva `ckpt_best.safetensors`, el de menor perdida en validacion. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Reduccion de tokens de razonamiento (*thinking tokens*) en Qwen3.5-35B y Qwen3.6-35B: entre un 80 % y un 90 % frente al modelo base, con una mejora adicional del bucle sobre el control sin bucle en todas las semillas.
- Ablacion de la compuerta: poner a cero la compuerta entre las dos pasadas elimina el ahorro, lo que confirma que el efecto se debe al bucle.
- Presupuesto de pensamiento configurable (soporte anadido por el autor).
- Variante con compuerta por token (*per-token gate*) y receta *open channel*.
- No se documentan capacidades de generacion de codigo, matematicas, vision, tool calling, agentes ni multilingues propias de estos adaptadores; dependen del modelo base.
- No se documenta ningun caso en el que el adaptador mejore la precision respecto al control.

## Casos de uso

- Investigacion sobre eficiencia de razonamiento: usar los pares adaptador/control para medir de forma aislada el efecto del bucle frente al SFT, replicando el protocolo con las mismas semillas y datos.
- Reduccion de coste de inferencia en despliegues de Qwen3.5-35B o Qwen3.6-35B con modo de razonamiento: aplicar el adaptador para recortar entre un 80 % y un 90 % los tokens de pensamiento y, con ello, el tiempo y el coste por consulta.
- Ajuste de presupuesto de latencia en produccion: combinar el adaptador con el soporte de presupuesto de pensamiento para fijar un limite de tokens de razonamiento por peticion.
- Reproduccion de resultados: cargar los checkpoints `s1b/ckpt_600.safetensors` y los controles con el codigo del repositorio de GitHub para verificar las tablas de resultados publicadas.
- Estudio de ablaciones de compuerta: comparar las variantes con compuerta por token, *open channel* y receta original sobre Qwen4-35B-A3B para analizar por que el bucle no aporta ahorro en ese modelo.
- Evaluacion de transferibilidad: probar los adaptadores sobre los modelos base restantes (Qwen3-30B, Qwen3-Next-80B, Qwen3.8-27B, Qwen3.5-9B, gpt-oss-20b) para confirmar la ausencia de ahorro fiable documentada por el autor.
- Base para experimentos propios: reutilizar el diseno de adaptador con bucle y el control sin bucle como plantilla para nuevas pruebas con otros modelos o datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta resultados agregados de ahorro de tokens de pensamiento y de precision relativa al control:

| Modelo base | Resultado del adaptador con bucle |
|---|---|
| Qwen3.5-35B-A3B | Ahorro de tokens de pensamiento del 80-90 % frente al modelo base; mejora adicional sobre el control en todas las semillas |
| Qwen3.6-35B-A3B | Ahorro del 80-90 % frente al modelo base; mejora adicional sobre el control en todas las semillas (semillas 0-4) |
| Qwen4-35B-A3B | Tres disenos con bucle no superan al control sin bucle; los gains publicados para un Qwen4 con bucle no aparecieron en tres repeticiones |
| Qwen3-30B-A3B, Qwen3-Next-80B-A3B, Qwen3.8-27B, Qwen3.5-9B, gpt-oss-20b | Sin ahorro fiable |
| Todos los modelos | Ningun adaptador con bucle mejoro la precision respecto a su control |

## Requisitos de hardware

- VRAM estimada: no disponible para los adaptadores en si; depende del modelo base. Los runs de Qwen3.6-35B-A3B usan base en 8 bits con MLX y los de Qwen4-35B-A3B usan base en FP8 con PyTorch/vLLM.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano de los modelos base (9B a 80B, varios MoE), se requiere hardware de datacenter o GPUs de gama alta con suficiente memoria para el modelo base cuantizado.
- Encaje en GPU de consumo: no disponible; los modelos base de 27B a 80B no caben en GPUs de consumo sin cuantizacion agresiva, y no se documentan pruebas en ese escenario.
- Opciones de despliegue: MLX (runs de Qwen3.6-35B-A3B en 8 bits) y PyTorch/vLLM (runs de Qwen4-35B-A3B en FP8); los adaptadores se cargan con el codigo del repositorio de GitHub sobre el modelo base nombrado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Los adaptadores no son modelos autonomos y no se han publicado comparativas con otros adaptadores en la informacion proporcionada. Como referencia de los modelos base sobre los que se aplican:

| Modelo base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-35B-A3B | 35B (MoE) | No disponible | No disponible | Modelo abierto de Qwen |
| Qwen3.6-35B-A3B | 35B (MoE) | No disponible | No disponible | Modelo abierto de Qwen |
| Qwen4-35B-A3B | 35B (MoE) | No disponible | No disponible | Modelo abierto de Qwen |
| gpt-oss-20b | 20B | No disponible | No disponible | Modelo abierto de OpenAI |

## Limitaciones y advertencias

- Los adaptadores no son modelos completos: requieren el modelo base nombrado y el codigo del repositorio de GitHub para cargarse.
- El ahorro de tokens de pensamiento del 80-90 % en Qwen3.5-35B y Qwen3.6-35B proviene en su mayor parte de los datos de SFT; el bucle solo aporta una mejora adicional pequena sobre el control.
- En Qwen4-35B-A3B el bucle no supera al control en tres disenos distintos y tres repeticiones; los gains publicados para un Qwen4 con bucle no se reprodujeron.
- En Qwen3-30B, Qwen3-Next-80B, Qwen3.8-27B, Qwen3.5-9B y gpt-oss-20b no hay ahorro fiable.
- Ningun adaptador con bucle mejoro la precision respecto a su control, por lo que el uso en produccion implica un posible compromiso de calidad que debe evaluarse por caso.
- No se documentan sesgos, riesgos de alucinacion, idiomas soportados ni limitaciones de contexto; estas dependen del modelo base.
- La licencia MIT del repositorio cubre los adaptadores; el uso comercial de los modelos base esta sujeto a sus propias licencias, no disponibles en la informacion proporcionada.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/boj-pine/looped-qwen-controlled-adapters
- Articulo (ingles): https://01.me/en/2026/12/looped-adapter-qwen-think-less/
- Articulo (chino): https://01.me/2026/12/looped-adapter-qwen-think-less/
- Codigo, datos de entrenamiento, salidas por problema y tablas de resultados: https://github.com/bojieli/looped-qwen-controlled
- Diseno original del adaptador con bucle (Jason Titus): https://github.com/jasontitus/loopedqwen
- Variante siguiente del diseno original: https://github.com/jasontitus/loopedqwen-next
- Perfil de Jason Titus: https://x.com/jasontitus
- Descripcion de GLM-5.4 (origen de la compuerta por token): https://z.ai/blog/glm-5.4
