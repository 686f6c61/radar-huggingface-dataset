# Jessie459/r2s2r-agilex-pi05

## Resumen
r2s2r-agilex-pi05 es un conjunto de politicas de vision-lenguaje-accion (VLA) derivadas de π0.5 y distribuidas por el usuario Jessie459, orientadas a una unica tarea bimanual de mesa: "Pick up the object and place it in the basket." Incluye checkpoints y datasets de demostracion para tres brazos AgileX (PiPER, PiPER X y Nero), generados integramente en simulacion mediante un flujo real2sim2real.

El modelo se sirve con la libreria starvla sobre el proyecto InSpatio-R2S2R y consume tres camaras RGB de 640x480 (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) para emitir trozos de 30 acciones a 20 Hz, con posiciones articulares absolutas en radianes y apertura de pinza en metros (0-0.1). Cada checkpoint en bfloat16 pesa 8,3 GB y el repositorio completo ocupa 55,8 GB, incluyendo los parrot/parquet y videos de LeRobot v2.1.

Su relevancia es acotada: publica un baseline reproducible de sim2real para brazos AgileX con metricas de exito sobre 60 disposiciones no vistas (56/60 para PiPER, 56/60 para PiPER X, 53/60 y 49/60 para las dos variantes de Nero), pero el autor advierte de forma explicita de que **nada se ha probado en un robot real**.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA derivada de π0.5 (fine-tune de `tenstep/pi_model_starvla`, que a su vez procede de openpi π0.5); incluye componentes PaliGemma y su tokenizer |
| Parametros totales | no disponible (el checkpoint en bfloat16 ocupa 8,3 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: 3 imagenes RGB 640x480 + estado articular y pinza) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en bfloat16; no se documentan variantes cuantizadas) |
| Idiomas soportados | zh, en |
| Licencia | other / mixed-see-license-section (Gemma Terms of Use para los componentes PaliGemma; datasets bajo CC BY 4.0; codigo de InSpatio-R2S2R Apache-2.0) |
| Formato de pesos | safetensors (bfloat16), acompanado de `card.json`, `config.yaml`, `dataset_statistics.json` y `tokenizer.model` |

Datos adicionales del horizonte de accion: 30 pasos por prediccion a 20 Hz; 14 dimensiones de estado y accion para las variantes de PiPER y PiPER X (6 articulaciones + pinza por brazo) y 16 para Nero (7 articulaciones + pinza por brazo). Datasets en formato LeRobot v2.1 a 20 Hz, con tres camaras en MP4 y datos en parquet.

## Arquitectura y entrenamiento
Los modelos son politicas VLA fine-tuneadas desde `tenstep/pi_model_starvla`, derivado de openpi π0.5,y entrenadas con el framework StarVLA. Heredan del backbone componentes PaliGemma y su tokenizer; no se especifican en la informacion disponible el numero de capas, dimensiones ocultas, mecanismo de atencion ni si existe alguna innovacion adicional (por ejemplo, decodificacion especulativa o atencion lineal).

El entrenamiento es enteramente en simulacion. Los datos se generaron con el flujo de InSpatio-R2S2R (codigo Apache-2.0, activos CC BY 4.0) sobre una estacion de mesa de 1600x800 mm con dos bases separadas 612,4 mm, una camara D435 frontal a 724 mm sobre la mesa inclinada 46 grados hacia abajo, dos D435 en muneca y pinza paralela AgileX de 100 mm de apertura maxima. Se generaron 1200 demostraciones para PiPER, 1200 para PiPER X, 1199 y 1198 para las dos variantes de Nero y 1200 adicionales para la celda de referencia de PiPER. No se informa del numero de tokens, de la composicion del dataset ni de si hubo RLHF o DPO.

## Capacidades
- Politica bimanual de pick-and-place: agarra un objeto de la mesa y lo deposita en una cesta, con un horizonte de 60 s por episodio.
- Prediccion de acciones en trozos de 30 pasos a 20 Hz, en posiciones articulares absolutas (rad) mas apertura de pinza (m, 0-0.1).
- Entrada multimodal con tres vistas RGB (frontal y dos munecas) y estado propioceptivo de ambos brazos.
- Soporte de tres configuraciones de hardware AgileX: PiPER (6 articulaciones, 14 dims), PiPER X (6 articulaciones, 14 dims) y Nero (7 articulaciones, 16 dims, dos variantes segun la orientacion de la base).
- Servicio local mediante `r2s2r serve starvla` en el puerto 10093.
- Ingles y chino en la documentacion; no se detallan capacidades linguisticas conversacionales.
- No se documentan tool calling, function calling, modo de razonamiento explicito ni capacidades de audio.

## Casos de uso
- Prototipado de politicas sim2real en un banco AgileX: usar los checkpoints como punto de partida y validar en simulacion antes de cualquier traslado a hardware, aprovechando que el autor ya caracteriza el exito sobre 60 disposiciones no vistas.
- Generacion de datos sinteticos de demostracion: reutilizar los datasets LeRobot v2.1 (1200 episodios por brazo, 3 camaras, 20 Hz) para entrenar politicas propias o para augmentar datasets reales escasos.
- Evaluacion de robustez a apariencia: los resultados separan "clean look" y "random look" (por ejemplo, PiPER pasa de 26/30 a 30/30), lo que permite medir sensibilidad a texturas y variacion de iluminacion antes de desplegar.
- Estudio de sensibilidad a la calibracion de la base: las dos variantes de Nero cuantifican el efecto de montar la base 16 mm desplazada y con el panel de conectores en orientacion opuesta (53/60 frente a 49/60), util para disenar protocolos de calibracion.
- Referencia interna para pipelines CI de simulacion: ejecutar la tarea en Isaac Sim con las mismas especificaciones de estacion y comparar el exito frente a los numeros publicados, detectando regresiones en el entorno antes de generar nuevos datos.
- Benchmarking de modelos VLA bimanuales: el repositorio proporciona una tarea, una estacion y una metrica de exito bien definidas (objeto en la cesta en menos de 60 s), reutilizables para comparar otros fine-tunes de π0.5.

## Benchmarks y rendimiento
Resultados de exito de la tarea (objeto en la cesta en 60 s) sobre 60 disposiciones no vistas, mas el desglose por aspecto de la escena:

| Carpeta | Brazo | Dims estado/accion | Demos | Exito | Clean look | Random look |
|---|---|---|---|---|---|---|
| `piper` | PiPER, 6 articulaciones | 14 | 1200 | 56/60 | 26/30 | 30/30 |
| `piper_x` | PiPER X, 6 articulaciones | 14 | 1200 | 56/60 | 28/30 | 28/30 |
| `nero` | Nero, 7 articulaciones, panel alejado de la mesa | 16 | 1199 | 53/60 | 28/30 | 25/30 |
| `nero_panel_to_desk` | Nero, 7 articulaciones, panel hacia la mesa | 16 | 1198 | 49/60 | 27/30 | 22/30 |
| `piper_reference_cell` | PiPER, estacion original InSpatio-R2S2R | 14 | 1200 | 54/60 (otras disposiciones) | no disponible | no disponible |

Advertencias del autor sobre estas cifras: las diferencias entre filas son pequenas y 60 disposiciones no bastan para establecer un ranking; repetir el test de PiPER cambio el resultado en 7 de 56 disposiciones compartidas. La ultima fila usa otra estacion y otras disposiciones, por lo que no es comparable con el resto.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el modelo es una politica robotica, no un modelo de lenguaje generalista.

## Requisitos de hardware
- Carga del checkpoint indicado en la model card: 8,3 GB en bfloat16 por variante, mas los componentes PaliGemma y el tokenizer.
- VRAM estimada: no disponible de forma explicita; una inferencia en bfloat16 con tres imagenes 640x480 mas el backbone suele requerir del orden de 12 a 16 GB por encima del peso, pero es una estimacion no confirmada por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Un unico checkpoint en bfloat16 cabe en tarjetas de 24 GB como la RTX 4090, aunque el autor no la cita como soportada.
- Despliegue: `r2s2r serve starvla models/<name> --host 127.0.0.1 --port 10093`, con InSpatio-R2S2R y StarVLA. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni variantes GGUF.
- Latencia y throughput: no disponible (el control se emite a 20 Hz en trozos de 30 pasos, sin mediciones de latencia del modelo publicadas).
- Repositorio completo: 55,8 GB, dominado por los datasets (`data.tar`, `videos.tar` en MP4 parquet por carpeta).
- Espacio en disco y red: descarga selectiva con `hf download --include "models/piper/*"` y `--include "datasets/piper/*"`; los tars se desempaquetan aparte.

## Comparativa con modelos similares

| Modelo | Base | Brazo / hardware | Contexto o horizonte | Exito reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `piper` (este repo) | π0.5 via tenstep/pi_model_starvla, StarVLA | AgileX PiPER, 6 articulaciones | chunks de 30 acciones a 20 Hz | 56/60 | other / mixed (Gemma Terms + CC BY 4.0 + Apache-2.0) | Hugging Face, 0 descargas, 1 like |
| `piper_reference_cell` (este repo) | igual | PiPER, estacion original InSpatio-R2S2R | chunks de 30 acciones a 20 Hz | 54/60 (otras disposiciones) | other / mixed | Hugging Face |
| `tenstep/pi_model_starvla` | openpi π0.5, fine-tune | no especificado | no disponible | no disponible | Apache-2.0 (segun el autor) | Hugging Face |
| openpi π0.5 (referencia de backbone) | π0.5 | no especificado | no disponible en esta informacion | no disponible | no disponible en esta informacion | openpi |

No se dispone de datos publicados en esta informacion para comparar parametros totales, contexto de lenguaje ni benchmarks estandar frente a otros VLA de la misma categoria (por ejemplo, PoliGRaf o SmolVLA), por lo que esas filas quedan como "no disponible".

## Limitaciones y advertencias
- **No probado en robot real.** La model card lo declara explicitamente en ingles y en chino; todos los datos son simulados.
- **Solo 6 objetos y 1 cesta**, y no se han probado objetos nuevos; el rendimiento con geometrias fuera del conjunto de entrenamiento es desconocido.
- **Velocidades articulares fuera de limites.** Las demostraciones alcanzan alrededor de 1,65 rad/s, por encima del defecto (0,3 rad/s) y del maximo (1,5 rad/s) del programa real de referencia. No ejecutar en hardware sin una comprobacion supervisada a baja velocidad.
- **Ganancias de Nero prestadas de PiPER**, sin medir en el robot fisico.
- **Las dos variantes de Nero no son intercambiables.** Hay que elegir segun la orientacion de la base: `nero_panel_to_desk` (panel hacia la mesa, ejes de base 16 mm mas atras que PiPER) o `nero` (panel alejado, como PiPER). Con la variante equivocada los angulos articulares son completamente distintos.
- **Nero requiere codigo de 7 articulaciones** que el proyecto upstream (InSpatio-R2S2R) no soporta; ese cambio no esta incluido en el repositorio.
- **PiPER X sin driver real.** Comparte formato de datos con PiPER, pero el driver upstream solo soporta PiPER; hace falta adaptar modelo y limites articulares.
- **Varianza de evaluacion alta.** 60 disposiciones no permiten ordenar los modelos; repetir la prueba de PiPER cambio el resultado en 7 de 56 casos compartidos.
- **La fila `piper_reference_cell` no es comparable** con las demas porque usa otra estacion y otras disposiciones.
- **Riesgo de alucinacion y sesgo:** no se documentan; al tratarse de una politica de control y no de un modelo generativo de texto abierto, el riesgo se traslada a fallos fisicos (agarres al aire, colisiones), no a texto inventado.
- **Licencia mixta.** Los modelos contienen componentes PaliGemma y tokenizer sujetos a las Gemma Terms of Use (ai.google.dev/gemma/terms); los datasets se comparten bajo CC BY 4.0 y el codigo de InSpatio-R2S2R es Apache-2.0. Revisar la seccion de licencias antes de uso comercial.
- **Adopcion practicamente nula:** 0 descargas y 1 like en el momento de la consulta; no hay una comunidad que haya validado los artefactos.
- **Estado temporal:** repositorio creado el 2026-12-28 y actualizado el 2026-12-29; es un experimento muy reciente y sin garantia de mantenimiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Jessie459/r2s2r-agilex-pi05
- Codigo de servicio InSpatio-R2S2R: https://github.com/inspatio/InSpatio-R2S2R
- Datasets base InSpatio/R2S2R (CC BY 4.0): https://huggingface.co/datasets/inspatio/R2S2R
- Framework de entrenamiento StarVLA: https://github.com/starVLA/starVLA
- Modelo base `tenstep/pi_model_starvla`: https://huggingface.co/tenstep/pi_model_starvla
- Terminos de uso de Gemma (componentes PaliGemma): https://ai.google.dev/gemma/terms
- openpi (origen de π0.5): no disponible en la informacion proporcionada
