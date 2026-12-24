# cagataydev/microduck-arena-mooring

## Resumen

Mooring es una política de control para robótica desarrollada por el usuario cagataydev dentro del entorno de simulación MicroDuck Arena, concretamente para la prueba de "tug of war" (tira y afloja). El modelo se distribuye como un fichero ONNX y está diseñado para ser ejecutado por el runner de simulación de MicroDuck, no como un modelo de lenguaje: su tarea es generar comandos motores (posición articular y orientación) en un bucle de control de tiempo real frente al oponente congelado T20-500.

La relevancia del modelo radica en su enfoque de especialización: fue entrenado y optimizado específicamente sobre los cinco arranques puntuados de la competición, combinando selección offline de secuencias de movimiento, ajuste fino de la trayectoria del último paso del oponente y un pequeño cabezal de corrección entrenado por regresión ridge sobre 288 características coseno. La model card reporta un resultado oficial de 165,739 cm con 5/5 victorias por foso, además de una evaluación de transferencia sobre 1.024 arranques adicionales con media de 148,2166 cm y 1.013/1.024 victorias.

El repositorio ocupa 0,0 GB (solo el fichero `policy.onnx`, manifiestos y datos de evaluación), lo que confirma que no es un modelo de parámetros masivos ni de propósito general, sino un artefacto de control compacto para simulación. No hay información publicada sobre número de parámetros, contexto ni idiomas, ya que esas categorías no aplican a una política robótica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (política de control exportada a ONNX; incluye una red añadida que usa velocidad angular, orientación, posición y velocidad articular, más regresión ridge sobre 288 características coseno en cada fase) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es un MoE) |
| Longitud de contexto | No aplica / no disponible (política de control en bucle, sin ventana de contexto textual) |
| Tipos de cuantización | No disponible (formato ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

Mooring no es una red neuronal de propósito general, sino una política de control compuesta. Según la model card, parte de los controladores propios previos del autor (Hammer, Snapback, Capstan, Anchor, Winch y Windlass) y del controlador de referencia T20-500 de Pollen Robotics. La búsqueda de movimiento combinó dos vías: variación de la trayectoria del último paso y del colapso del pato de referencia para controlar el momento y la velocidad de impacto, y aprendizaje de empujes coordinados con ambas patas más contrarrotación. De las cinco secuencias finales, tres provinieron de la primera vía y dos de la segunda. La selección se realizó puntuando victorias por foso y posición real del marcador, y se priorizaron secuencias con resultados similares en Apple silicon y Linux.

Sobre esas trayectorias se añadió un cabezal de corrección entrenado con demostraciones: una por cada uno de los cinco arranques estándar, más 80 ejemplos aleatorizados de la respuesta habitual de Capstan. El cabezal toma velocidad angular, orientación, posición y velocidad articular, y usa el comando previo de giro de cabeza como fase. En cada fase, una regresión ridge mapea 288 características coseno a correcciones en incrementos de 1/2048 de comando articular; la salida acotada se eleva a la quinta potencia para suprimir correcciones débiles en poses no familiares. El controlador no recibe semilla, lado de la arena, estado del oponente ni información del árbitro.

## Capacidades

- Control motor en simulación para la prueba de tug of war de MicroDuck Arena, con comandos articulares y de orientación a alta frecuencia.
- Desplazamiento deliberado del marcador de cuerda con una fase inicial rápida y un cambio de postura temporizado ante la aproximación del oponente al foso.
- Corrección reactiva basada en el estado propio (velocidad angular, orientación, posición y velocidad articular), sin observación del oponente ni del árbitro.
- Ejecución determinista y ligera en formato ONNX, apta para runners de simulación en Linux y Apple silicon.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión, audio, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Evaluación de políticas en competiciones simuladas: ejecutar Mooring en el runner de MicroDuck Arena para reproducir el resultado oficial de 165,739 cm y comparar contra el oponente congelado T20-500.
- Estudio de transferencia entre arranques: usar los 1.024 arranques adicionales del fichero `replication.json` para medir la generalización fuera de los cinco arranques de competición, con media reportada de 148,2166 cm.
- Línea base para entrenamiento de nuevas políticas: emplear Mooring como referencia congelada frente a la que comparar controladores candidatos en tug of war, del mismo modo que el autor usó Windlass y T20-500.
- Análisis de robustez multiplataforma: replicar la comprobación del autor en Apple silicon y Linux para verificar que la política produce resultados equivalentes en ambos entornos.
- Investigación sobre ajuste de fase en control motor: reutilizar el esquema de fase por comando previo de giro de cabeza y regresión ridge sobre características coseno para otras tareas de control con estados propios acotados.
- Verificación de integridad de artefactos: validar `policy.onnx` contra `SHA256SUMS` y el manifiesto antes de desplegarlo en pipelines de evaluación automatizada.
- Docencia en robótica simulada: ilustrar cómo una política compacta puede mejorar el rendimiento mediante selección offline de trayectorias y un cabezal de corrección pequeño, sin reentrenar la política base completa.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Resultado oficial (5 arranques estándar) | 165,7388 cm |
| Victorias por foso (oficial) | 5/5 |
| Validación separada | 62/64 victorias por foso, media 144,014 cm |
| Media en 1.024 arranques extra | 148,2166 cm |
| Mediana en 1.024 arranques extra | 151,9163 cm |
| Victorias por foso en arranques extra | 1.013/1.024 |
| Diferencia frente a Windlass (arranques extra) | -0,0441 cm (IC 95%: -1,1178 a +1,0456 cm) |
| Diferencia frente a Windlass (tras recarga ONNX en Linux) | +0,066 cm |

| Política | Oficial (cm) | Media extra (cm) | Mediana extra (cm) | Fosos ganados |
|---|---:|---:|---:|---:|
| Mooring | 165,7388 | 148,2166 | 151,9163 | 1.013/1.024 |
| Windlass | 165,6724 | 148,2607 | 151,9925 | 1.013/1.024 |
| Líder en tiempo de test | 169,0012 | 121,9541 | 121,0812 | 1.023/1.024 |

No se han publicado resultados de benchmarks en el sentido habitual (MMLU, HumanEval, GSM8K); las métricas anteriores son las únicas disponibles y corresponden a la tarea de simulación.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y la política es un ONNX compacto, por lo que se espera consumo mínimo de memoria.
- GPU recomendadas: no disponible; el autor verificó ejecución en Apple silicon y en Linux, sin especificar GPU concretas (A100, H100, RTX 4090 u otras).
- GPU de consumo: no se documenta compatibilidad específica; por el tamaño del artefacto es plausible su ejecución en CPU o GPU de gama baja, pero no está confirmado en la información disponible.
- Opciones de despliegue: runner de simulación de MicroDuck / MicroDuck Arena (basado en el repositorio `microduck-challenges` de Pollen Robotics); ejecución vía runtime ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles; la model card solo indica que es una política "rápida" y que se comprobó en Apple silicon y Linux, sin cifras.

## Comparativa con modelos similares

| Política | Resultado oficial (cm) | Media en 1.024 arranques (cm) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Mooring | 165,7388 | 148,2166 | No disponible | Hugging Face (`cagataydev/microduck-arena-mooring`) |
| Windlass | 165,6724 | 148,2607 | No disponible | Hugging Face (`cagataydev/microduck-arena-windlass`) |
| Líder en tiempo de test | 169,0012 | 121,9541 | No disponible | Enlace de Arena citado en la model card |
| T20-500 (referencia de Pollen Robotics) | No disponible | No disponible | No disponible | Repositorio `microduck-challenges` |

Mooring y Windlass son prácticamente equivalentes en los arranques extra (diferencia de -0,0441 cm, sin significación estadística con el intervalo del 95%). Mooring supera ampliamente al líder en tiempo de test en transferencia (148,2166 frente a 121,9541 cm de media) pese a quedar por detrás en el resultado oficial.

## Limitaciones y advertencias

- Entrenado y optimizado sobre los cinco arranques puntuados de la competición: el resultado oficial de 165,7388 cm mide rendimiento sobre esos mismos arranques y no debe interpretarse como generalización.
- La ventaja frente a Windlass en arranques extra (-0,0441 cm) no es estadísticamente distinguible de cero según el bootstrap emparejado del autor.
- El controlador no observa semilla, lado de arena, estado del oponente ni árbitro; depende únicamente de su propio estado y de la fase, lo que limita su adaptación a oponentes distintos de T20-500.
- Es un especialista de simulación: la model card indica explícitamente "Simulation only", sin evidencia de transferencia a hardware físico.
- Licencia no disponible: no puede asumirse uso comercial ni redistribución sin consultar al autor.
- No hay datos de parámetros, cuantizaciones ni latencia, lo que dificulta planificar requisitos de despliegue en producción.
- Riesgo de sobreajuste a las condiciones de reinicio estándar y a la física del runner de MicroDuck; comportamientos fuera de poses familiares se atenúan mediante la elevación a la quinta potencia de las correcciones, lo que puede dejar sin respuesta correcciones necesarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-mooring
- Resultado en MicroDuck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABSQ85H56RG4NX185DA
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-mooring/tree/18a10677cb58eb0e139969ad6028290a5727f965
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-mooring/resolve/main/policy.onnx
- Manifiesto: https://huggingface.co/cagataydev/microduck-arena-mooring/resolve/main/manifest.json
- Datos de test: https://huggingface.co/cagataydev/microduck-arena-mooring/resolve/main/evaluation.json
- Checksums: https://huggingface.co/cagataydev/microduck-arena-mooring/resolve/main/SHA256SUMS
- Arranques oficiales: https://huggingface.co/cagataydev/microduck-arena-mooring/resolve/main/official.json
- Resumen de transferencia: https://huggingface.co/cagataydev/microduck-arena-mooring/resolve/main/field-check.json
- Replicación en 1.024 arranques: https://huggingface.co/cagataydev/microduck-arena-mooring/resolve/main/replication.json
- Vídeo de previsualización: https://huggingface.co/cagataydev/microduck-arena-mooring/resolve/main/media/preview.mp4
- Repetición: https://huggingface.co/cagataydev/microduck-arena-mooring/resolve/main/replay.mp4
- Simulación local: https://huggingface.co/cagataydev/microduck-arena-mooring/resolve/main/race.mp4
- Detalles del film: https://huggingface.co/cagataydev/microduck-arena-mooring/resolve/main/film.json
- Póster: https://huggingface.co/cagataydev/microduck-arena-mooring/resolve/main/poster.png
- Referencia T20-500 y repositorio de retos: https://github.com/pollen-robotics/microduck-challenges/blob/5cee942d8b434aafd395070facb659034aac3b5e/src/microduck_challenges/tug_of_war/reference.onnx
- Políticas previas citadas: https://huggingface.co/cagataydev/microduck-arena-hammer, https://huggingface.co/cagataydev/microduck-arena-snapback, https://huggingface.co/cagataydev/microduck-arena-capstan, https://huggingface.co/cagataydev/microduck-arena-anchor, https://huggingface.co/cagataydev/microduck-arena-winch, https://huggingface.co/cagataydev/microduck-arena-windlass
- Windlass en Arena: https://pollen-robotics-microduck-arena.hf.space/#/r/01MABRHHVGGMKTT1Y6E2XX
- Líder en tiempo de test en Arena: https://pollen-robotics-microduck-arena.hf.space/#/r/01MAB5Q0VNF17BYZE6DAAY
