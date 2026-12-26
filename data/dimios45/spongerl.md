# Dimios45/spongerl

## Resumen

SpongeRL es un conjunto de seis adaptadores LoRA para el modelo base Amazon-FAR/Ora-BF16, entrenados mediante un unico ciclo de GRPO on-policy para una tarea robotica de manipulacion bimanual. El objetivo es recoger cuatro bolas de esponja amarillas de 69 mm de diametro y depositarlas de una en una en una caja de carton utilizando un robot YAM de dos brazos, con la restriccion de usar solo una mano cada vez y no tocar la caja. La politica es de tipo vision-language-action (VLA), con observaciones de camara cenital y dos camaras en las munecas.

El proyecto es un experimento de investigacion de autor individual (Dimios45) publicado en diciembre de 2026, con cero descargas y cero likes en el momento de la consulta. La relevancia es acotada: ilustra un flujo de RL con GRPO sobre adaptadores de un VLA grande para el dominio sim-to-real, pero no ofrece evidencia robusta de generalizacion. El entrenamiento se realizo en simulacion MuJoCo sobre 24 layouts iniciales y se valido en hardware en una unica sesion supervisada.

Los adaptadores estan almacenados en Safetensors y se cargan con PEFT sobre una base congelada en BF16. No se trata de un modelo autonomo: el codigo de ejemplo solo carga parametros, y la ejecucion real requiere el runtime de la politica Ora, tokenizer de acciones, ficheros de normalizacion, configuracion de embodimiento y un controlador calibrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base VLA Amazon-FAR/Ora-BF16 (Transformers, clase Qwen3_5ForConditionalGeneration) |
| Parametros totales | no disponible (el repo ocupa 1,0 GB e incluye seis checkpoints LoRA, metricas y medios) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 65.536 tokens, con sesion nueva en cada intento |
| Tipos de cuantizacion | BF16 para la base; el despliegue de referencia en RTX 4090 usa fusion del adaptador y conversion online a FP8 mediante el servidor Ora SGLang |
| Idiomas soportados | ingles (instruccion en ingles) |
| Licencia | no disponible |
| Formato de pesos | Safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento

El modelo base es Amazon-FAR/Ora-BF16, un VLA que en la model card aparece asociado a Qwen3.5 (clase de Transformers Qwen3_5ForConditionalGeneration) y que predice acciones en chunks de cinco acciones a 30 Hz, hasta 360 chunks. Sobre ese modelo congelado se aplican adaptadores LoRA entrenados con GRPO on-policy en un entorno simulado en MuJoCo. Las entradas de la politica son una vista cenital RGB de 960 x 540 (recorte de una imagen de 1280 x 720 en x=160, y=180) y dos vistas RGB de las munecas de 640 x 360.

El conjunto de entrenamiento consta de 48 intentos repartidos en seis batches de ocho, con cuatro layouts iniciales distintos por batch, lo que suma 24 layouts. Se dispone de 38 inicios elegibles extraidos de una libreria mayor de 100 layouts; el criterio de visibilidad se evaluo proyectando centroides en el reset, no pixel a pixel ni por alcanzabilidad fisica. La instruccion se mantuvo sin cambios durante todo el entrenamiento: "pick up the sponge ball lift it up nicely then drop it in the box and make sure you use only 1 hand at a time and do not touch the box". En total, 12 de 48 intentos completaron la tarea, con una recompensa media de 0,50625. El checkpoint recomendado para hardware, step 04, corresponde al batch 5, ya que los rollouts se generan antes de la actualizacion de gradiente. El entorno de entrenamiento fue Python 3.12 con PEFT 0.22.0.

## Capacidades

- Generacion de acciones roboticas bimanuales en forma de chunks de cinco acciones a 30 Hz, condicionadas por imagen e instruccion textual en ingles.
- Percepcion visual con tres camaras: cenital y dos de muneca.
- Aprendizaje de una tarea concreta de pick-and-place de cuatro objetos esfericos de 69 mm en una caja fija, con restriccion de uso alterno de manos y evitacion del contacto con la caja.
- Terminacion por cuatro bolas contenidas, por 60 segundos de limite, por finalizacion de la politica o por parada de despeje de brazo.
- Soporte de tool calling y function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso generales: no documentadas; la instruccion permanece fija durante todo el entrenamiento.
- Multilingue: no; solo ingles.
- Capacidades especiales: modo thinking no documentado; vision activa; sin audio.

## Casos de uso

- Investigacion en sim-to-real para manipulacion bimanual: usar los adaptadores como punto de partida reproducible para estudiar como evoluciona el rendimiento de GRPO sobre un VLA congelado, cargando cada checkpoint de forma independiente.
- Evaluacion comparativa de checkpoints intermedios: los seis adaptadores permiten analizar la variabilidad entre politicas en un mismo dataset de 24 layouts y estudiar su estabilidad antes de la actualizacion de gradiente.
- Desarrollo de pipelines de evaluacion en MuJoCo: las metricas publicadas (rollouts.csv y updates.jsonl) sirven como linea base para construir un banco de pruebas fijo que el autor reconoce no haber implementado.
- Prototipado de carga de adaptadores PEFT: el script de carga y la fijacion de la revision de base ofrecen un ejemplo concreto de integracion de LoRA sobre un VLA grande con Qwen3.5.
- Despliegue cuantizado en GPU de consumo: la configuracion reportada, fusion del adaptador en BF16 y conversion a FP8 en un servidor Ora SGLang sobre RTX 4090, sirve como plantilla de despliegue de referencia.
- Estudio de restricciones de seguridad en robotica: la tarea penaliza el contacto con la caja y exige el uso de una sola mano por vez, lo que la convierte en un entorno acotado para investigar politicas con reglas explicitas.
- Generacion de datos sinteticos de rollouts: 48 trayectorias registradas con poses simuladas de juntas y objetos pueden reutilizarse como material de analisis o de entrenamiento posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos son observaciones internas de entrenamiento y una prueba en hardware, que no constituyen un banco de evaluacion fijo.

| Politica | Batch de entrenamiento | Completados de cuatro bolas | Recompensa media |
|---|---:|---:|---:|
| Base Ora | 1 | 1 / 8 | 0,48750 |
| Step 01 | 2 | 1 / 8 | 0,52500 |
| Step 02 | 3 | 2 / 8 | 0,45000 |
| Step 03 | 4 | 3 / 8 | 0,61875 |
| Step 04 | 5 | 3 / 8 | 0,45625 |
| Step 05 | 6 | 2 / 8 | 0,50000 |
| Step 06 | — | — | — |

En hardware, con step 04, el operador etiqueto 5 de 10 episodios como exitosos en una unica sesion supervisada; siete episodios terminaron antes de tiempo, incluidos cuatro de los etiquetados como exitosos. No hubo linea base aparcada ni revision independiente por video.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El tamano del repo es de 1,0 GB, pero los pesos de la base Amazon-FAR/Ora-BF16 se descargan aparte y dominan el consumo.
- GPU recomendadas: no disponibles como lista oficial. El unico despliegue reportado usa una RTX 4090 con el adaptador fusionado en BF16 y conversion online a FP8 mediante el servidor Ora SGLang.
- Cabe en GPU de consumo: si, segun el reporte del autor en RTX 4090, con cuantizacion FP8.
- Opciones de despliegue: PEFT mas Transformers con el runtime de la politica Ora y el servidor Ora SGLang con conversion FP8; vLLM, llama.cpp, Ollama y TGI no estan documentados para este modelo.
- Latencia y throughput: no disponibles; la politica emite cinco acciones por chunk a 30 Hz, con hasta 360 chunks y limites de 60 segundos por intento.

## Comparativa con modelos similares

No hay datos suficientes para comparar con alternativas concretas en parametros, contexto o rendimiento. La comparacion mas directa posible es contra el propio modelo base:

| Modelo | Tipo | Contexto | Rendimiento observado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpongeRL (step 04) | Adaptador LoRA sobre Ora-BF16 | 65.536 tokens | 3 / 8 completados en el batch 5; 5 / 10 en hardware | no disponible | Hugging Face, 6 checkpoints |
| Amazon-FAR/Ora-BF16 | Modelo base VLA | 65.536 tokens | 1 / 8 completados en el batch 1 | no disponible | Hugging Face |

## Limitaciones y advertencias

- El autor declara explicitamente que las observaciones de entrenamiento no ordenan los checkpoints sobre un banco de pruebas fijo y que step 06 no tiene evaluacion posterior.
- La evidencia en hardware proviene de una unica sesion supervisada de 10 episodios, sin linea base aparcada ni adjudicacion independiente por video, por lo que no establece una tasa de exito general ni una mejora causal sobre el modelo base.
- El criterio de visibilidad se evaluo proyectando centroides en el reset, no pixel a pixel ni comprobando alcanzabilidad fisica, lo que limita la validez de los layouts seleccionados.
- Las diferencias numericas tras cuantizacion FP8 pueden cambiar las acciones generadas; los adaptadores publicados estan pensados para la base en BF16.
- Solo se admite una instruccion en ingles y muy especifica; el uso en otras tareas o idiomas no esta documentado.
- La licencia no esta declarada, lo que impide asumir permisos de uso comercial en produccion.
- La carga de los ejemplos solo instancia parametros; ejecutar el robot exige runtime, tokenizer de acciones, normalizacion, configuracion de embodimiento, procesado de camaras y controlador calibrado, ninguno de los cuales se distribuye en el repo.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero la politica se entreno sobre un entorno simulado reducido a 24 layouts, sin cobertura demostrada de variaciones de iluminacion, texturas u obstaculos reales.
- No existe soporte ni comunidad: cero descargas y cero likes en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dimios45/spongerl
- Modelo base Amazon-FAR/Ora-BF16: https://huggingface.co/Amazon-FAR/Ora-BF16
- Checkpoint final step 06: https://huggingface.co/Dimios45/spongerl/tree/main/checkpoints/step-06
- Checkpoint probado en hardware step 04: https://huggingface.co/Dimios45/spongerl/tree/main/checkpoints/step-04
- Registros de rollouts: https://huggingface.co/Dimios45/spongerl/blob/main/metrics/rollouts.csv
- Metricas de entrenamiento: https://huggingface.co/Dimios45/spongerl/blob/main/metrics/updates.jsonl
- Script de carga: https://huggingface.co/Dimios45/spongerl/blob/main/load_adapter.py
- Reproduccion MuJoCo de 23 segundos: https://huggingface.co/Dimios45/spongerl/blob/main/media/scene-75-step-04.mp4
