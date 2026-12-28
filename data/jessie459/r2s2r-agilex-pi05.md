# Jessie459/r2s2r-agilex-pi05

## Resumen

r2s2r-agilex-pi05 es un conjunto de politicas de vision-lenguaje-accion (VLA) para una tarea bimanual de "pick and place" (coger un objeto y dejarlo en una cesta) sobre tres brazos roboticos AgileX: PiPER, PiPER X y Nero, todos montados en el mismo puesto de trabajo de sobremesa. Lo publica el usuario Jessie459 en Hugging Face dentro del ecosistema StarVLA y se apoya en el proyecto InSpatio-R2S2R, que aporta la simulacion, los objetos y la cesta.

El modelo parte de `tenstep/pi_model_starvla`, un ajuste fino del π0.5 de openpi que incluye componentes PaliGemma. Cada checkpoint se entrena con aproximadamente 1.200 demostraciones generadas integramente en simulacion, en formato LeRobot v2.1 a 20 Hz, con tres camaras RGB (cabeza y ambas munecas) y acciones representadas como posiciones articulares absolutas en radianes mas apertura de pinza. El repo ocupa 44,6 GB e incluye tanto los pesos en bfloat16 (8,3 GB por modelo) como los datasets de entrenamiento.

Su relevancia es acotada pero util: es un caso reproducible de pipeline real2sim2real/sim2real para manipulacion bimanual, con metricas de exito publicadas sobre 60 configuraciones no vistas, y sirve como plantilla para adaptar politicas π0.5 a robots concretos. El propio autor advierte de que **nada se ha probado en un robot real**.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en π0.5 (openpi) con componentes PaliGemma y tokenizador; entrenada con StarVLA (no disponible mas detalle de la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (salida de acciones en chunks de 30 pasos a 20 Hz) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | zh, en |
| Licencia | other (`mixed-see-license-section`): datos CC BY 4.0 (derivados de InSpatio-R2S2R), codigo base Apache-2.0, componentes PaliGemma sujetos a Gemma Terms of Use |
| Formato de pesos | safetensors (`checkpoints/model.safetensors`, bfloat16, 8,3 GB por modelo), acompanado de `card.json`, `config.yaml`, `dataset_statistics.json` y `tokenizer.model` |

Datos adicionales del repo: tamano total 44,6 GB; cuatro carpetas de modelo (`piper`, `piper_x`, `nero`, `piper_reference_cell`) y sus datasets asociados en LeRobot v2.1; `card.json` incluye el SHA-256 de los pesos.

## Arquitectura y entrenamiento

Cada politica es un ajuste fino de `tenstep/pi_model_starvla`, a su vez derivado de openpi π0.5 e incluyendo PaliGemma y su tokenizador. La entrada consiste en tres imagenes RGB de 640x480 (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) mas el estado del robot: posiciones articulares absolutas en radianes y apertura de pinza en metros (rango 0–0,1), ordenadas como articulaciones izquierdas, pinza izquierda, articulaciones derechas y pinza derecha. La salida son chunks de 30 acciones a 20 Hz. El estado y la accion tienen 14 dimensiones para PiPER y PiPER X (6 articulaciones por brazo) y 16 para Nero (7 articulaciones por brazo).

El entrenamiento usa el framework StarVLA con datos generados por simulacion al estilo InSpatio-R2S2R y procesados en LeRobot v2.1. Volumenes: 1200 demostraciones para `piper`, 1200 para `piper_x`, 1199 para `nero` y 1200 para `piper_reference_cell` (esta ultima sobre el puesto original del proyecto, con layout distinto). No se documenta numero de tokens de entrenamiento, composicion del dataset, ni uso de RLHF o DPO. La innovacion practica del repo no es algoritmica sino de ingenieria: empaquetado reproducible de pesos (con SHA-256), datasets y configuracion de camaras/pinza para tres brazos distintos en un mismo puesto.

## Capacidades

- Generacion de acciones de manipulacion bimanual: prediccion de chunks de 30 pasos a 20 Hz en posiciones articulares absolutas y apertura de pinza.
- Percepcion visual multi-camara: tres flujos RGB 640x480 (cabeza D435 + una D435 por muneca).
- Ejecucion de una tarea concreta de pick-and-place: "coger el objeto y dejarlo en la cesta".
- Generalizacion a configuraciones nuevas dentro de la misma tarea: evaluada sobre 60 layouts no vistos.
- Independencia de apariencia del escenario: pruebas separadas con mesa blanca y con apariencia aleatoria.
- Compatibilidad con tres configuraciones de robot: PiPER (6 ejes), PiPER X (6 ejes) y Nero (7 ejes).
- Servicio de inferencia mediante `r2s2r serve starvla models/piper --host 127.0.0.1 --port 10093`.
- No se documentan capacidad de tool calling, agentes, razonamiento multi-paso, audio ni modo thinking.

## Casos de uso

- Punto de partida para proyectos sim2real en manipulacion bimanual: usar los checkpoints y los datasets publicados como linea base reproducible antes de adaptar la politica a un robot propio.
- Evaluacion de frameworks VLA en simulacion: medir el exito de StarVLA/π0.5 sobre la misma tarea y las mismas 60 configuraciones para comparar con otras politicas.
- Ajuste fino a un puesto de trabajo distinto: reutilizar el pipeline de datos LeRobot v2.1 y las configuraciones de camaras y pinza documentadas (mesa 1600x800 mm, bases a 612,4 mm, camara de cabeza a 724 mm de altura y 46 grados de inclinacion) para entrenar variantes.
- Estudio de robustez frente a apariencia visual: los resultados separados de mesa blanca y apariencia aleatoria permiten analizar sensibilidad a cambios de dominio.
- Prototipado en laboratorio con robot fisico supervisado: tras adaptar los drivers, usar `piper` o `piper_x` para validar en hardware a baja velocidad (el propio repo exige una comprobacion supervisada previa).
- Generacion de datasets sinteticos de demostraciones: los datos en `datasets/<name>/` (parquet + videos mp4 de tres camaras) sirven como material de entrenamiento o de referencia para otras politicas.
- Benchmark interno de instalaciones: las metricas 56/60 y 53/60 dan un umbral concreto de exito para comparar hardware de inferencia.

## Benchmarks y rendimiento

Cada modelo final se evaluo sobre 60 configuraciones nuevas, con exito si el objeto queda en la cesta en 60 segundos:

| Carpeta | Brazo | Estado/accion | Demos | Exito total | Mesa blanca | Apariencia aleatoria |
|---|---|---|---|---|---|---|
| `piper` | PiPER, 6 articulaciones | 14 | 1200 | 56/60 (93,3 %) | 26/30 | 30/30 |
| `piper_x` | PiPER X, 6 articulaciones | 14 | 1200 | 56/60 (93,3 %) | 28/30 | 28/30 |
| `nero` | Nero, 7 articulaciones | 16 | 1199 | 53/60 (88,3 %) | 28/30 | 25/30 |
| `piper_reference_cell` | PiPER, puesto original InSpatio-R2S2R | 14 | 1200 | 54/60 (otros layouts) | – | – |

Notas del autor: las diferencias entre brazos caen dentro del ruido (al repetir el test de PiPER, 7 de 56 layouts compartidos cambiaron de resultado) y la ultima fila usa layouts distintos, por lo que no es comparable con las tres primeras.

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros no aplicables). Los datos de evaluacion son los de la tabla anterior.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El checkpoint pesa 8,3 GB en bfloat16, por lo que en bfloat16 el estado de pesos ronda los 8,3 GB y el consumo real de GPU sera mayor por las tres imagenes 640x480 y el estado visual. En forma cuantizada (no publicada) cabria en tarjetas consumer con 16 GB o menos.
- GPU recomendadas: no disponible en la documentacion. Los tamanos de repo (8,3 GB por checkpoint, 44,6 GB totales) apuntan a GPUs de servidor tipo A100/H100 o, como minimo, tarjetas consumer de 16–24 GB si se dispone de bfloat16.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: `r2s2r serve starvla models/piper --host 127.0.0.1 --port 10093` desde el repo InSpatio-R2S2R; descargas con `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La politica produce 30 pasos de accion a 20 Hz por inferencia, lo que fija la cadencia de control a 20 Hz si se mantiene el chunk completo.
- Almacenamiento: 44,6 GB para el repo completo; un solo modelo requiere el checkpoint (8,3 GB) mas su dataset si se entrena o evalua.

## Comparativa con modelos similares

No hay comparativa cuantitativa en la informacion proporcionada. Alternativas de referencia dentro de la misma categoria de VLA para manipulacion, para las que no se dispone de datos comparativos en esta ficha:

| Modelo | Relacion con este repo | Datos disponibles |
|---|---|---|
| π0.5 (openpi) | Modelo base del que desciende `tenstep/pi_model_starvla` | no disponible |
| `tenstep/pi_model_starvla` | Checkpoint intermedio del que se ajustan las politicas | no disponible |
| InSpatio-R2S2R | Proyecto de origen de datos, simulacion y codigo de despliegue | no disponible |

## Limitaciones y advertencias

- **Sin pruebas en robot real**: el autor indica explicitamente que nada del repositorio se ha probado sobre hardware.
- Velocidad articular: las demostraciones alcanzan unos 1,65 rad/s, por encima del limite por defecto (0,3 rad/s) y del maximo (1,5 rad/s) del programa de robot real de InSpatio-R2S2R. No debe ejecutarse en hardware sin una comprobacion supervisada a baja velocidad.
- Generalizacion a objetos nula: solo 6 objetos y 1 cesta en simulacion; no se han probado objetos nuevos.
- Cobertura de tarea unica: solo la tarea "pick up the object and place it in the basket" en un puesto fijo.
- Ruido en la evaluacion: repetir el test de PiPER cambio 7 de 56 layouts compartidos, por lo que diferencias de pocos puntos entre brazos no son significativas.
- `piper_reference_cell` no es comparable con los otros tres modelos (puesto y layouts distintos).
- PiPER X: mismo formato de datos que PiPER, pero el driver real aguas arriba solo soporta PiPER; hay que adaptar modelo y limites de articulaciones.
- Nero: requiere una version de codigo de 7 articulaciones que el proyecto aguas arriba no soporta (asume 6) y que no se incluye en este repo. Ademas, las ganancias del driver se tomaron prestadas de PiPER y no se midieron en el robot real.
- Licencias cruzadas: los pesos incluyen componentes PaliGemma sujetos a Gemma Terms of Use; el codigo base es Apache-2.0; los datos son CC BY 4.0. Hay que revisar cumplimiento y atribucion antes de uso comercial.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible; al tratarse de una politica de control, el fallo se manifiesta como trayectorias erroneas o agarres fallidos mas que como texto incorrecto.
- Idiomas: zh y en; no aplica generacion de lenguaje libre en la tarea publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jessie459/r2s2r-agilex-pi05
- Codigo y despliegue InSpatio-R2S2R: https://github.com/inspatio/InSpatio-R2S2R
- Datasets de origen InSpatio-R2S2R: https://huggingface.co/datasets/inspatio/R2S2R
- Framework de entrenamiento StarVLA: https://github.com/starVLA/starVLA
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
