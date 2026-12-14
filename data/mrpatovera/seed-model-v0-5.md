# MrPatoVera/seed-model-v0.5

## Resumen

Seed Model v0.5 es un modelo de vida artificial y etología computacional desarrollado por MrPatoVera. No es un modelo de lenguaje ni una red neuronal: se trata de un simulador en Python puro, ejecutable en CPU, que modela un organismo mínimo (una larva simulada) con cuerpo fijo, dos ojos, reglas de movimiento heredadas y memoria asociativa. El objetivo declarado por el autor es responder a la pregunta de cuánto necesita aprender un organismo de la experiencia para mostrar diferencias conductuales individuales persistentes.

El modelo opera en un entorno de 12 × 10 con dos presas móviles y paredes, y su mecánica se basa en asociar estímulos visuales (77 bins angulares por ojo) con resultados de alimentación, almacenar una ubicación de comida en un marco de coordenadas integrado y aplicar una regla de dirección de hasta 20° hacia ese lugar. Cada paso activo consume energía, incluso en reposo, lo que introduce una presión de supervivencia realista.

Su relevancia actual es metodológica: ofrece un banco de pruebas reproducible y sin dependencias de GPU para estudiar memoria, forrajeo y emergencia de diferencias conductuales, con 16 casos publicados (E00–E15), 22 intervenciones de transferencia de memoria de referencia y un manuscrito en preparación para arXiv.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Simulador en Python no neuronal (agente basado en reglas con memoria asociativa) |
| Parametros totales | No aplica (sin pesos entrenados; reglas explicitas) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica; horizonte de simulacion configurable de 1 a 1.024 pasos |
| Tipos de cuantizacion | No aplica (sin pesos) |
| Idiomas soportados | Ingles (documentacion y codigo) |
| Licencia | MIT |
| Formato de pesos | No aplica; codigo Python y salidas en JSON |

## Arquitectura y entrenamiento

El modelo no emplea redes neuronales ni pesos entrenados. La arquitectura es un agente basado en reglas con estado interno: un cuerpo fijo, dos ojos que muestrean 77 bins angulares cada uno, un aprendizaje asociativo entre señales visuales y resultados de alimentación, y una memoria de ubicación de comida expresada en un marco de coordenadas integrado cuyo origen es la pose inicial. La política de control y la regla de escritura de memoria son heredadas; lo que varía entre individuos es qué ubicaciones almacena cada organismo según su propia historia.

No hay entrenamiento en el sentido habitual: no se optimizan parámetros con descenso de gradiente ni se aplica RLHF o DPO. El "aprendizaje" son reglas explícitas de asociación y almacenamiento. El experimento EXP-003 comparó 384 vidas simuladas, y un análisis posterior examinó 128 pares emparejados Y/U, seleccionando 11 pares cuyos primeros comandos divergentes eran ambos retornos. En las dos direcciones de transferencia, las 22 copias reprodujeron el siguiente comando y la pose del donante, y solo una cambió la supervivencia. El autor advierte que los ajustes de rango visual, demanda de mantenimiento y energía inicial no están calibrados con el desarrollo real de animales.

## Capacidades

- Simulacion de un organismo forrajeador minimo con cuerpo fijo, dos ojos y reglas de movimiento heredadas.
- Aprendizaje asociativo visual-alimentario durante la vida del agente.
- Memoria de una ubicacion de comida en un marco de coordenadas integrado, con posibilidad de edicion manual (`--place`, `--forget-at`).
- Transferencia de memoria entre individuos (`--transfer`) para comparaciones emparejadas.
- Ejecucion completa de la vida del organismo en CPU, sin GPU ni servicio de inferencia externo.
- Interfaz de linea de comandos (`seed.py`) e interfaz Python (`run`, `summary`) para ejecutar casos y experimentos.
- Generacion de casos exploratorios a partir de semillas enteras no negativas (`--seed N`).
- Salida en JSON con parametros, resumen, pose inicial, todos los fotogramas y digests de estado inicial y final.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision real, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Estudio de memoria y forrajeo: ejecutar `seed.py` con distintos perfiles (B, Y, U) y horizontes para medir capturas y supervivencia, aprovechando que cada paso consume energia y el agente debe decidir entre explorar y volver a una ubicacion recordada.
- Experimentos de transferencia de memoria: usar `--transfer` con las 22 intervenciones de referencia para comparar pares donante-receptor y aislar el efecto de una sola ubicacion recordada sobre la conducta posterior.
- Docencia en etologia computacional: el modelo sirve como ejemplo ejecutable y sin dependencias para explicar aprendizaje asociativo, memoria espacial y presion energetica en un aula o taller.
- Reproducibilidad de resultados: los JSON con digests de estado inicial y final permiten verificar que una simulacion se reproduce de forma determinista con la misma semilla y configuracion.
- Analisis de sensibilidad de parametros: variar `--vision`, `--metabolism`, `--energy` y `--yolk` para estudiar como interactuan con los umbrales heredados del agente.
- Generacion de datos sinteticos de trayectorias: producir conjuntos de vidas simuladas (pose, fotogramas, comandos emitidos) para entrenar o evaluar analisis conductuales posteriores.
- Comparacion de politicas de retorno: editar la ubicacion almacenada con `--place` o borrarla con `--forget-at` para medir el impacto de la memoria en la tasa de captura y la supervivencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de resultados del caso E14 con comida desde el nacimiento, que se reproduce a continuacion como dato experimental del autor:

| E14 con comida desde el nacimiento | Giro en el paso 27 | Siguiente captura | Capturas | Estado final |
|---|---:|---:|---:|---|
| U, ubicacion propia | +20° | 39 | 7 | Agotado en 398 |
| U, ubicacion copiada | −20° | 42 | 41 | Vivo en 1.024 |
| Y, ubicacion propia | −20° | 42 | 36 | Vivo en 1.024 |
| Y, ubicacion copiada | +20° | 39 | 39 | Vivo en 1.024 |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo no usa GPU ni pesos.
- GPU recomendadas: ninguna; se ejecuta en CPU.
- Cabe en cualquier equipo consumer: requiere Python 3.12 y las dependencias de `requirements.txt`.
- Opciones de despliegue: ejecucion local con `python seed.py` o mediante la interfaz Python (`from seed import run, summary`); tambien hay un Space interactivo que reproduce trayectorias grabadas y calcula un turno en vivo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El horizonte maximo por ejecucion es de 1.024 pasos.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (simuladores de vida artificial no neuronales con memoria asociativa y forrajeo).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones en lenguaje natural.
- Los ajustes de rango visual, demanda de mantenimiento y energia inicial no estan calibrados con el desarrollo real de animales; el propio autor lo advierte.
- Los casos personalizados y las semillas nuevas son exploratorios y pueden interactuar de forma no prevista con los umbrales heredados.
- Una edicion de memoria requiere que exista una ubicacion almacenada en ese paso; de lo contrario, la operacion no es valida.
- La transferencia (`--transfer`) exige las condiciones originales del caso de referencia.
- El manuscrito esta en preparacion para arXiv; los resultados publicados son preliminares.
- La licencia MIT permite uso comercial, pero el modelo no tiene aplicacion comercial directa como generador; su valor es de investigacion y docencia.
- No se han publicado benchmarks estandar ni comparativas con otros simuladores en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MrPatoVera/seed-model-v0.5
- Space de demostracion: https://huggingface.co/spaces/MrPatoVera/seed-model
- Dataset de forrajeo: https://huggingface.co/datasets/MrPatoVera/seed-model-foraging
- Tabla de transferencias de referencia: https://huggingface.co/datasets/MrPatoVera/seed-model-foraging/blob/main/tables/transfers.csv
- Codigo fuente y cronologia: https://github.com/patriciomvera/seed-model
- Ficha tecnica (PDF): https://huggingface.co/spaces/MrPatoVera/seed-model/resolve/main/Seed-Model-Technical-Sheet.pdf
