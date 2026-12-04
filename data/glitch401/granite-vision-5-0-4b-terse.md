# glitch401/granite-vision-5.0-4b-terse

## Resumen

`glitch401/granite-vision-5.0-4b-terse` es un adaptador LoRA de la comunidad que modifica el modelo multimodal `ibm-granite/granite-vision-5.0-4b` de IBM para acortar aproximadamente un 19% las respuestas del modelo en tareas de resumen de graficos (etiqueta interna `chart2summary`). No es un modelo entrenado: es una edicion de pesos en espacio de pesos (weight-space programming) realizada sin gradientes ni datos de entrenamiento, aplicando un desplazamiento de rango 1 sobre la matriz `mlp.down_proj` de 16 capas del transformer de lenguaje (capas 12 a 27).

El adaptador modifica unicamente el modelo de lenguaje; la torre de vision queda intacta. La direccion de edicion se obtiene midiendo la diferencia de activaciones entre el prompt estandar y el mismo prompt con el sufijo " Be concise.", lo que permite inducir un comportamiento mas conciso de forma determinista y reproducible. El resultado se valido contra 20 controles aleatorios de norma equivalente y se evaluo una sola vez sobre un conjunto reservado de 236 graficos.

Es relevante porque demuestra una tecnica de control de estilo de salida sin reentrenamiento, muy barata (el adaptador pesa 693 KB) y auditable (incluye un manifiesto con hashes SHA-256). El coste es una ligera degradacion en tareas adyacentes de extraccion de datos de graficos y de documentos. El adaptador no esta afiliado ni respaldado por IBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Granite Vision 5.0 4B (torre de vision + modelo de lenguaje) |
| Parametros totales | No disponible (el adaptador LoRA ocupa 693 KB; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No especificados en la informacion disponible; evaluado en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (adaptador y modelo base) |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json`), libreria PEFT |
| Rango LoRA | r = lora_alpha = 1 (rango 1 por capa) |
| Capas editadas | `model.language_model.layers.{12..27}.mlp.down_proj` (16 tensores) |
| Fuerza de edicion | `strength_rel` 0.04 (relativa al flujo residual de cada capa) |

## Arquitectura y entrenamiento

El adaptador no implica entrenamiento alguno: no se usaron gradientes ni datos de entrenamiento. Se trata de una edicion de pesos en espacio de pesos construida con la herramienta `astro-weights`. Para cada una de las 16 capas del modelo de lenguaje (12 a 27) se calcula la diferencia de activaciones entre el prompt plano de resumen de grafico y el mismo prompt seguido de " Be concise.", leida en el ultimo token del prompt. Esa direccion se aplica como un desplazamiento de rango 1 sobre `mlp.down_proj`, con una dosis fijada por capa en funcion del tamano del flujo residual (`strength_rel` 0.04).

La seleccion de hiperparametros (ventana de capas de 4, 8 o 16; fuerza de 0.02, 0.04 u 0.08) se hizo sobre una particion de desarrollo de 200 graficos, partiendo de 9 configuraciones con 2 controles aleatorios cada una. Una sola configuracion paso al conjunto de test reservado. El adaptador incluye un `astro_manifest.json` con los hashes SHA-256 de cada factor LoRA y del modelo base (revision `3f336654`), lo que permite verificar la reproducibilidad de la edicion. La torre de vision no se modifica en ningun momento.

## Capacidades

- Generacion de resumenes de graficos mas concisos: reduce el numero de tokens de salida un 19,3% de media (de 402,9 a 324,9 tokens por item) manteniendo la cobertura de datos del grafico.
- Respuesta a imagenes de graficos en modo image-text-to-text, heredada del modelo base Granite Vision 5.0 4B.
- Conserva la fidelidad de los hechos reportados: la metrica `csv_recall` mejora ligeramente (+0,0212) en lugar de degradarse.
- Comportamiento estable bajo muestreo: con temperatura 1.0 y 6 muestras por grafico el efecto se mantiene (tokens −19,1%, `csv_recall` +0,0204).
- No anade capacidades nuevas de tool calling, agentes ni multilingues mas alla de las del modelo base.
- No se documentan capacidades de audio ni modos de razonamiento extendido especificos del adaptador.

## Casos de uso

- Resumen automatizado de graficos en informes: el adaptador reduce un 19% los tokens generados, lo que abarata el coste por informe en pipelines que procesan muchos graficos y necesitan salidas breves.
- Extraccion de insights de dashboards: para generar descripciones cortas de graficos en herramientas de business intelligence donde el espacio de presentacion es limitado.
- Procesamiento por lotes de graficos cientificos: al recortar la longitud de salida, aumenta el throughput efectivo en servidores con vLLM y reduce el consumo de tokens de salida.
- Generacion de pies de figura y leyendas: util para producir descripciones concisas de graficos en publicaciones o articulos, manteniendo los datos clave.
- Moderacion de longitud en asistentes visuales: si se necesita que un asistente responda de forma breve ante graficos sin cambiar de modelo base.
- Evaluacion de tecnicas de edicion de pesos: sirve como caso de referencia reproducible (manifiesto con hashes, controles aleatorios) para investigar control de estilo sin reentrenamiento.
- No recomendado para extraccion de graficos a CSV ni para extraccion de campos en documentos, donde el modelo base rinde mejor.

## Benchmarks y rendimiento

Evaluacion sobre 236 graficos reservados del subconjunto `core_permissive` de ChartNet, decodificacion greedy (temperatura 0), limite de 4.096 tokens, vLLM 0.33.0 en bf16. Metrica `csv_recall`: proporcion de entradas de la tabla de datos del grafico reportadas correctamente.

| Configuracion | Tokens por item | Diferencia de `csv_recall` vs base (IC 95%) |
|---|---|---|
| Base | 402,9 | — |
| Este adaptador | 324,9 (−19,3%) | +0,0212 [+0,0028, +0,0404] |
| 20 controles aleatorios del mismo tamano | −3,8% a +4,1% | −0,0169 a +0,0151 |
| Base repetido | +0,2% | +0,0011 [−0,0062, +0,0082] |

Otros benchmarks (base vs adaptador, greedy):

| Benchmark | n | Diferencia de puntuacion (IC 95%) | Tokens |
|---|---|---|---|
| chartnet_csv (grafico a CSV) | 500 | −0,0216 [−0,0359, −0,0078] | −2,1% |
| varex (extraccion de campos en documentos) | 1.777 | −0,0044 [−0,0085, −0,0007] | +0,7% |

Comprobacion con imagenes en blanco (100 graficos sustituidos por imagenes blancas): el base genera 52,1 tokens y el adaptador 5,9; sobre los graficos reales de esos mismos 100 items, 401,1 y 330,4 respectivamente. El autor no extrae conclusiones de esta prueba.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; al ser un adaptador sobre un modelo de 4B, los requisitos son los del modelo base Granite Vision 5.0 4B mas el pequeno incremento del LoRA (693 KB).
- El adaptador en si no anade carga de memoria apreciable; el coste dominante es el modelo base y la torre de vision.
- GPU recomendadas: no especificadas en la informacion disponible; el autor evaluo en bf16 con vLLM 0.33.0.
- Despliegue compatible con `transformers` (usando `AutoModelForImageTextToText`, no `AutoModelForCausalLM`) y con vLLM mediante `--enable-lora --max-lora-rank 8 --lora-modules terse=<ruta>`.
- Latencia y throughput: no disponibles; el autor solo reporta la reduccion de tokens de salida (−19,3%), que reduce el coste de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-vision-5.0-4b-terse (este) | 4B (base) + LoRA rango 1 | No disponible | Edicion de pesos para concision en resumenes de graficos | Apache 2.0 | Hugging Face |
| ibm-granite/granite-vision-5.0-4b (base) | 4B | No disponible | Modelo multimodal original | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otros adaptadores comparables en la informacion proporcionada. La comparacion directa relevante es contra el propio modelo base, cuyos resultados se detallan en la seccion de benchmarks.

## Limitaciones y advertencias

- Degrada el rendimiento en tareas adyacentes: −0,0216 en chartnet_csv (grafico a CSV) y −0,0044 en varex (extraccion de campos en documentos), con intervalos de confianza que excluyen cero.
- El autor recomienda usar el adaptador solo para resumenes de graficos y recurrir al modelo base para extraccion grafico-a-tabla y tareas no evaluadas.
- Evaluacion limitada a un unico conjunto reservado de 236 graficos; la robustez fuera de ese dominio no esta verificada.
- Los graficos de ChartNet pueden formar parte de los datos de entrenamiento del modelo base, por lo que las puntuaciones absolutas son probablemente optimistas; la comparacion relativa base vs adaptador sigue siendo valida.
- No se comparo contra la alternativa obvia de anadir el sufijo " Be concise." al prompt, por lo que no se demuestra que la edicion de pesos supere a esa solucion trivial.
- La prueba con imagenes en blanco no permite extraer conclusiones concluyentes.
- No esta afiliado ni respaldado por IBM; es un derivado no oficial de la comunidad.
- Riesgo de alucinacion y sesgos: no evaluados especificamente en la informacion disponible; heredados del modelo base.
- Idiomas soportados no documentados.
- Para cargar correctamente debe usarse `AutoModelForImageTextToText`; con `AutoModelForCausalLM` el adaptador se carga como no-op con solo un aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glitch401/granite-vision-5.0-4b-terse
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Herramienta de edicion de pesos astro-weights: https://github.com/astro-weights/astro-weights
