# helen9975/pi05_telearms_v5_exp_elo_1000

## Resumen

`helen9975/pi05_telearms_v5_exp_elo_1000` es un checkpoint de ajuste fino completo del modelo de robotica π₀.₅ (`lerobot/pi05_base`) orientado a manipulacion bimanual con brazos YAM en simulacion. Lo publica el usuario `helen9975` dentro de una campana de escalado de datos (v5) que compara distintas estrategias de seleccion de demostraciones (aleatoria, por ELO y por puntuacion) con el mismo presupuesto de entrenamiento.

El modelo se ha entrenado sobre el dataset `mliu48/telearms-yam-cube-v5-exp-elo-1000`: 10.000 demostraciones simuladas bimanuales repartidas en 10 tareas, 6.826.499 fotogramas a 30 Hz y tres camaras de 224×224, sin aleatorizacion de dominio. El checkpoint final corresponde al paso 30.000, equivalente a 15,36 millones de muestras vistas, y tiene 4.143.404.816 parametros en `safetensors` (9,4 GB de repositorio).

Su relevancia es metodologica: forma parte de una familia de ejecuciones controladas (selecciones Random, Elo y Score con 50, 100, 500, 1.000 y 1.500 demostraciones por tarea) que permiten aislar el efecto de la seleccion de datos en el rendimiento de una politica visuomotora. No obstante, el propio autor indica que el modelo aun no se ha evaluado en simulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π₀.₅ (modelo vision-language-action con experto de acciones, segun `lerobot/pi05_base`) |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en `safetensors`; el entrenamiento uso bf16) |
| Idiomas soportados | no disponible (modelo de robotica, no de texto general) |
| Licencia | no disponible |
| Formato de pesos | `safetensors` (carpeta `pretrained_model/` del checkpoint) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y se somete a un ajuste fino completo que abarca el LLM, el codificador visual y el experto de acciones. El entrenamiento se realizo en bf16 con gradient checkpointing, sobre 8 GPU H100 (un nodo), con lote de 64 por GPU (lote global de 512) y 30.000 pasos, lo que suma 15,36 millones de muestras. El optimizador es AdamW (β = 0,9 y 0,95, weight decay 0,01), con LR pico de 1e-4 (calculado como 2,5e-5 × sqrt(512/32)), 1.000 pasos de calentamiento y decaimiento coseno hasta 1e-5 a lo largo de los 30.000 pasos.

La formulacion de la tarea usa trozos de accion de 50 pasos, acciones relativas con pinzas absolutas y variantes de prompt por tarea definidas en `meta/task_prompt_variants.json`. No se reservaron episodios de validacion, por lo que no existe perdida de validacion; la perdida de entrenamiento reciente reportada es 0,019. El codigo procede de `helen9975/RoboEval-telearms`, rama `PI05_training` en el commit `9dc9e9f`, con cambios locales (guardas de NaN, correccion de registro con PyAV para acelerar la carga de datos y numero minimo de episodios por tarea configurable), sobre LeRobot 0.6.1 en el commit `e40b58a8` con el parche del repositorio (`tools/install_lerobot_patch.py`).

La seleccion de datos es el eje del experimento: se toman las primeras 1.000 demostraciones de cada tarea del conjunto ELO-1500 en orden de UUID (es decir, orden aleatorio). ELO-1500 muestrea 1.500 demostraciones por tarea al azar del tercio superior segun el ELO del jugador en el momento de la grabacion, dentro de las demostraciones exitosas con puntuacion y ELO registrados. Los conjuntos ELO estan anidados: ELO-50 esta contenido en ELO-100, y asi sucesivamente hasta ELO-1500.

## Capacidades

- Generacion de comandos de accion para manipulacion robotica bimanual en simulacion (brazos YAM), en forma de trozos de 50 pasos con acciones relativas y pinzas absolutas.
- Politica visuomotora que consume tres camaras de 224×224 y un prompt de tarea, con variantes de prompt por tarea.
- Control bimanual coordinado sobre 10 tareas distintas del dataset `telearms-yam-cube-v5-exp-elo-1000`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes, modo de razonamiento ni audio.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre escalado de datos en robotica: el checkpoint sirve como punto de comparacion frente a las demas ejecuciones v5 (Random, Elo, Score con 50/100/500/1000/1500 demostraciones por tarea) para medir el efecto de la seleccion de demostraciones con el mismo presupuesto de 15,36 millones de muestras.
- Estudio del sesgo por calidad del demostrador: al estar entrenado con el subconjunto ELO-1000 (tercio superior por ELO del jugador), permite analizar si filtrar por habilidad del operador mejora la politica frente a seleccion aleatoria.
- Reproduccion de pipelines de ajuste fino de π₀.₅ en LeRobot: el modelo documenta la receta completa (LR, batch, pasos, formulacion de acciones, variantes de prompt) y el codigo asociado, util como referencia para entrenar variantes en otros datasets.
- Evaluacion de politicas bimanuales en simulacion: una vez completada la evaluacion pendiente, el checkpoint puede integrarse en entornos simulados con brazos YAM para medir tasas de exito por tarea.
- Analisis de datos de teleoperacion: el modelo puede usarse para inspeccionar como la politica responde a prompts de tarea y a observaciones de tres camaras, ayudando a depurar la calidad del dataset.
- Linea base para experimentos de aleatorizacion de dominio: al haberse entrenado sin aleatorizacion, sirve de referencia para cuantificar la ganancia que aporta dicha tecnica en las mismas 10 tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo aun no se ha evaluado en simulacion. El unico dato de rendimiento reportado es la perdida de entrenamiento reciente de 0,019, que no equivale a una metrica de exito en tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 4.143.404.816 parametros, en bf16 los pesos ocupan aproximadamente 8,3 GB, a los que hay que sumar el estado de inferencia y los búferes de las tres camaras de 224×224; en cuantizaciones de 8 bits o 4 bits el peso se reduciria a unos 4,1 GB y 2,1 GB respectivamente, aunque no se han publicado pesos cuantizados.
- GPU recomendadas: el entrenamiento se realizo en 8 × H100; para inferencia no se especifican GPU recomendadas.
- Cabe en GPU de consumo: no disponible (no se documenta).
- Opciones de despliegue: el modelo usa la libreria `lerobot` (LeRobot 0.6.1 con parche del repositorio); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `helen9975/pi05_telearms_v5_exp_elo_1000` | 4.143.404.816 | no disponible | no evaluado en simulacion | no disponible | Hugging Face, 0 descargas, 0 likes |
| `lerobot/pi05_base` | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base del ajuste fino) |
| Resto de ejecuciones v5 (Random, Elo, Score a 50/100/500/1000/1500 demostraciones) | misma receta y presupuesto de 15,36M muestras | no disponible | no disponible | no disponible | mencionadas en la model card, sin enlaces directos |

No se dispone de datos de rendimiento de ninguno de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a parametros, origen y disponibilidad.

## Limitaciones y advertencias

- El modelo no ha sido evaluado en simulacion; no existe evidencia publicada de su tasa de exito en las 10 tareas.
- No se reservaron episodios de validacion, por lo que no hay perdida de validacion ni estimacion de generalizacion fuera del conjunto de entrenamiento.
- El entrenamiento se hizo sin aleatorizacion de dominio, lo que limita la robustez esperada ante variaciones de iluminacion, texturas, posiciones iniciales o fisica distintas de las del simulador de origen.
- La licencia no esta disponible: no puede asumirse uso comercial sin consultar al autor.
- El ajuste fino es completo sobre π₀.₅, pero el modelo esta especializado en las 10 tareas del dataset `telearms-yam-cube-v5-exp-elo-1000` y en brazos YAM; no se documenta transferencia a otras tareas o morfologias.
- La seleccion ELO-1000 filtra por habilidad del demostrador (tercio superior de ELO), lo que puede introducir sesgo hacia estilos de manipulacion concretos y reducir la diversidad de comportamientos.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay senales de uso o mantenimiento por parte de la comunidad.
- Los pesos ocupan 9,4 GB en `safetensors`; no se publican versiones cuantizadas ni formatos alternativos para despliegue en hardware limitado.
- No se documentan idiomas soportados ni capacidades de texto general; no debe emplearse como modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_exp_elo_1000
- Dataset de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-elo-1000 (revision `21311786`)
- Dataset ELO-1500: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-elo-1500
- Modelo base: `lerobot/pi05_base` (referenciado en la model card, sin URL directa)
- Codigo de entrenamiento: `helen9975/RoboEval-telearms`, rama `PI05_training`, commit `9dc9e9f` (sin URL directa en la informacion disponible)
- Libreria: LeRobot 0.6.1, commit `e40b58a8`, con parche `tools/install_lerobot_patch.py` (sin URL directa en la informacion disponible)
