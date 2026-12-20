# huiwon/fred_robocasa_kitchen_blockcausal_cur1_actcon_attn_b64_100k

## Resumen

FRED (siglas que el autor no desarrolla en la model card) es un modelo de accion y mundo (*world-action model*) orientado a robotica, entrenado sobre el conjunto de datos RoboCasa de cocina (`robocasa_mg_gr00t_300`). Combina un DiT de video basado en Wan2.2-TI2V-5B con un DiT de acciones, de modo que el modelo predice tanto la evolucion visual de la escena como las acciones del robot a partir de la observacion actual. El checkpoint publicado corresponde a un entrenamiento de 100.000 pasos con batch global 64 sobre 4 GPU H200.

La variante concreta que se distribuye introduce tres decisiones de diseno: atencion auto-regresiva de tipo *block causal* dentro del DiT de video, uso del fotograma actual como unica condicion (sin historial de observaciones) y un termino contrastivo basado en distancia de acciones con *attention pooling* y peso 0,1. El repo ocupa 32,8 GB e incluye el checkpoint del paso 100.000, la configuracion resuelta de experimento, estadisticas del dataset y el procesador.

Es relevante ahora porque los modelos de accion y mundo estan desplazando a los politicas puramente reactivas en robotica: permiten planificar visualmente y evaluar acciones antes de ejecutarlas. FRED se publica como referencia reproducible de una receta concreta de entrenamiento, aunque con licencia "other" y sin documentacion publica de resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT de video (Wan2.2-TI2V-5B) + DiT de acciones, con atencion block causal en el DiT de video |
| Parametros totales | No disponible (el DiT de video base es de 5B; el total del conjunto no se indica) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (condicionado solo por el fotograma actual, sin historial) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors sin cuantizar) |
| Idiomas soportados | No aplica (modelo de robotica, sin capacidades de lenguaje) |
| Licencia | other |
| Formato de pesos | safetensors (checkpoint en `checkpoint-100000/`, sin `optimizer.pt`) |

## Arquitectura y entrenamiento

FRED acopla dos difusores transformer: un DiT de video derivado de Wan2.2-TI2V-5B y un DiT de acciones que genera las acciones del robot. El DiT de video emplea atencion auto-regresiva *block causal*, lo que permite procesar la secuencia visual de forma causal por bloques en lugar de atencion completa. La condicion de entrada se limita al fotograma actual, sin ventana de historial, lo que reduce el coste de contexto y simplifica el despliegue en bucle cerrado.

El entrenamiento se realizo sobre el dataset RoboCasa de cocina (`robocasa_mg_gr00t_300`) durante 100.000 pasos con batch global 64, distribuido en 4 GPU H200 con 16 clips por rank y sin acumulacion de gradientes. Ademas de la perdida de difusion, se anade un termino contrastivo de distancia de acciones con *attention pooling* y peso 0,1, registrado en las claves `ac_*` descritas en `docs/action_contrast.md`. No se documenta el numero total de tokens ni si hubo etapas de RLHF o DPO; al ser un modelo de robotica, no aplica el ajuste por preferencias humanas en el sentido de los LLM.

## Capacidades

- Generacion de video condicionada a la observacion actual (world model) mediante difusion.
- Prediccion de acciones del robot (action model) en tareas de manipulacion en cocina.
- Planificacion visual implicita: el DiT de video permite anticipar la evolucion de la escena antes de ejecutar la accion.
- Condicionamiento en un unico fotograma, sin necesidad de historial, lo que facilita el uso en bucle cerrado.
- Termino contrastivo de acciones que separa acciones con distinta distancia en el espacio de acciones.
- No dispone de capacidades de lenguaje natural, tool calling, agentes textuales, vision general ni audio.

## Casos de uso

- Manipulacion de objetos en cocina simulada: el modelo predice acciones y su efecto visual en RoboCasa, adecuado para entrenar o evaluar politicas en tareas como abrir cajones, coger utensilios o colocar objetos.
- Planificacion a corto horizonte en bucle cerrado: al condicionar solo con el fotograma actual, puede integrarse en un controlador que reconsulta el modelo en cada paso sin acumular contexto.
- Generacion de datos sinteticos de video para aumento de dataset: el DiT de video produce rollouts visuales que pueden usarse para preentrenar otras politicas.
- Evaluacion de politicas en simulacion: comparar acciones propuestas por un controlador externo frente a las del DiT de acciones usando el termino contrastivo como metrica de similitud.
- Investigacion en world-action models: punto de partida reproducible con receta, configuracion resuelta y estadisticas de dataset incluidas en el repo.
- Transferencia a robot real como paso previo: el modelo puede servir de inicializacion para ajuste fino en un entorno fisico con datos propios, aunque no se documenta validacion en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo pesa 32,8 GB en safetensors, lo que da una cota inferior aproximada de 33 GB solo para cargar los pesos; con activaciones y buffers de difusion se supera con holgura ese valor.
- GPU recomendadas: el entrenamiento se realizo en 4 x H200; para inferencia se requiere al menos una GPU de clase数据中心 con 40-80 GB (A100 80GB, H100, H200).
- Cabe en GPU de consumo: no de forma directa en configuracion sin cuantizar; no se documentan pesos GGUF ni cuantizaciones que permitan RTX 4090 (24 GB) o inferiores.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de robotica con DiT de video y de acciones, el despliegue esperado es mediante el codigo de entrenamiento/inferencia del propio proyecto FRED.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / condicion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FRED (este checkpoint) | No disponible (DiT video 5B + DiT acciones) | Fotograma actual, sin historial | World-action model en RoboCasa | other | Hugging Face, repo 32,8 GB |
| Wan2.2-TI2V-5B | 5B (DiT de video) | Texto/imagen a video | Generacion de video | No disponible en la informacion | Base publica del DiT de video |
| Politicas tipo diffusion policy en RoboCasa | No disponible | Observacion actual | Prediccion de acciones | No disponible | Multiples implementaciones en la literatura de robotica |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas de la misma categoria; la tabla anterior solo refleja relaciones estructurales conocidas.

## Limitaciones y advertencias

- Licencia "other": no se especifican los terminos exactos, por lo que el uso comercial requiere revisar el texto de licencia del repo antes de adoptarlo.
- El codigo de entrenamiento e inferencia referenciado (`huiwon-jang/FRED`, rama `huiwon/robodojo`, commit `33010bf`) es privado, lo que limita la reproducibilidad fuera del autor.
- El modelo esta especializado en el dataset RoboCasa de cocina (`robocasa_mg_gr00t_300`); su generalizacion a otros entornos o tareas no esta documentada.
- No se han publicado benchmarks ni metricas de exito en tareas, por lo que no hay evidencia publica de rendimiento.
- La condicion sin historial puede degradar el rendimiento en tareas que requieran memoria de la trayectoria.
- No se documentan sesgos, riesgos de alucinacion visual ni evaluaciones de seguridad en robotica real.
- El checkpoint se distribuye sin `optimizer.pt`, por lo que no es directamente reanudable para continuar el entrenamiento.
- El tamano del repo (32,8 GB) y la ausencia de cuantizaciones publicadas dificultan el despliegue en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/huiwon/fred_robocasa_kitchen_blockcausal_cur1_actcon_attn_b64_100k
- Codigo de FRED (privado, referenciado en la model card): huiwon-jang/FRED, rama `huiwon/robodojo`, commit `33010bf`
- Codigo base referenciado: suhyeok-jang/FRED
- Documentacion del termino contrastivo: `docs/action_contrast.md` (dentro del repo de codigo, no enlazado publicamente)
- Modelo base del DiT de video: Wan2.2-TI2V-5B (no se proporciona URL en la informacion disponible)
