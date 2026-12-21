# cagataydev/microduck-arena-hammer

## Resumen

Hammer es una política de control para robótica simulada desarrollada por el usuario cagataydev dentro del ecosistema MicroDuck Arena de Pollen Robotics. Se trata de un controlador entrenado específicamente para la prueba de "tug of war" (tira y afloja) del evento de simulación MicroDuck, donde dos patos robóticos compiten por arrastrar al oponente hacia una fosa. El modelo se distribuye como un archivo ONNX que mapea 61 valores de entrada a 14 objetivos articulares a 50 Hz, y no es un modelo de lenguaje ni una red neuronal de propósito general.

La relevancia de Hammer reside en su rendimiento en la competición: logró una puntuación oficial de 152,890 cm con 5/5 victorias por caída en fosa, y en una validación ampliada de 256 nuevos inicios ganó 253 combates por fosa. La política fue optimizada mediante búsqueda evolutiva en MuJoCo partiendo del controlador de referencia T20-500 y del controlador previo Counterpull del mismo autor.

Es importante señalar que se trata de un artefacto de competición: el propio autor advierte explícitamente de que no debe usarse en robots físicos, ya que no ha sido validado para hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política feed-forward (red neuronal) exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de 61 valores, salida de 14 objetivos articulares a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) |

## Arquitectura y entrenamiento

Hammer es una política feed-forward que controla todos los inicios y ambos lados de la competición sin entradas para semilla, lado ni estado del oponente. La entrada consta de 61 valores y la salida especifica 14 objetivos articulares a una frecuencia de 50 Hz. La política se apoya en la retroalimentación de equilibrio del controlador de referencia T20-500 de Pollen Robotics y en el controlador previo Counterpull del mismo autor, y utiliza la señal de fase continua proporcionada por el comando de giro de cabeza anterior.

El entrenamiento se realizó mediante búsqueda evolutiva en MuJoCo, optimizando los objetivos de piernas y cuello para aprender extensiones de piernas acopladas y movimientos de cuello que permiten cruzar la fosa a mayor velocidad. La optimización empleó inicios aleatorizados independientes y un reloj acortado. Los finalistas se cribaron en inicios separados y se seleccionaron por la puntuación de cinco inicios en Linux entre candidatos que además ganaron 13 comprobaciones extra. El autor advierte de que ese proceso de selección puede sobrestimar las ganancias. La validación separada se realizó con 32 inicios no vistos desde ambos lados con el reloj completo de 45 segundos.

## Capacidades

- Control de política para la prueba de tug of war en MicroDuck Arena (simulación).
- Generación de 14 objetivos articulares a 50 Hz a partir de 61 valores de entrada.
- Control feed-forward válido para todos los inicios y ambos lados sin conocer semilla, lado ni estado del oponente.
- Aprendizaje de extensiones de piernas acopladas y movimientos de cuello para cruzar la fosa con mayor velocidad.
- No dispone de capacidades de lenguaje, visión, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Evaluación de políticas en MicroDuck Arena: el modelo se carga como `policy.onnx` y se puntúa con el comando `uv run arena score policy.onnx --event tug-of-war` dentro del checkout de la Arena, permitiendo reproducir la puntuación oficial de 152,890 cm.
- Investigación en optimización evolutiva de controladores: sirve como caso de estudio de búsqueda evolutiva en MuJoCo con cribado de finalistas y validación en inicios no vistos.
- Benchmark de referencia para nuevos controladores: Hammer y Counterpull están congelados antes de las pruebas, por lo que pueden usarse como líneas base comparables en evaluaciones pareadas sobre los inicios 8668201 a 8668456.
- Estudio de transferencia de controladores de simulación: el modelo ilustra el proceso de partir de un controlador de referencia (T20-500) y optimizar objetivos articulares específicos.
- Análisis de comportamiento emergente en simulación: la política produce inclinaciones profundas y contacto con el suelo, lo que permite estudiar estrategias que ganan en la plataforma incluso tras caer.
- Reproducción de resultados de competición: los archivos `official.json`, `paired.json`, `evaluation.json` y `SHA256SUMS` permiten verificar los resultados publicados de forma independiente.

## Benchmarks y rendimiento

| Modelo | Arena | Victorias por fosa | Mediana en éxitos | Media en todos los inicios |
|---|---:|---:|---:|---:|
| Counterpull | 147,459 cm | 256/256 | 145,506 cm | 144,814 cm |
| Hammer | 152,890 cm | 253/256 | 149,929 cm | 144,384 cm |

Resultados adicionales publicados:

- Puntuación oficial en Arena: 152,890 cm con 5/5 victorias por fosa (los lados alternan entre los cinco combates).
- Validación separada: 64/64 victorias por fosa con una media de 146,186 cm.
- Sobre 256 nuevos inicios (cada lado 128 veces contra la referencia integrada): 253 victorias por fosa y 1 por marcador; dos ensayos contabilizados como faltas a −200 cm cada uno.
- En las 13 comprobaciones extra de Linux: 13 victorias por fosa y 0 por marcador.

Las pruebas pareadas se reprodujeron en Arena 0.7.0, runner 5, sobre Linux x86-64, con inicios 8668201 a 8668456. El autor indica que Counterpull obtuvo mejor media global en todos los inicios, mientras que Hammer obtuvo mejor puntuación de Arena y mejor mediana en éxitos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 0.0 GB y el modelo es un archivo ONNX de política de control, no un modelo de lenguaje).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; por el tamaño del artefacto, la inferencia es viable en CPU.
- Opciones de despliegue: ejecución mediante el evaluador de MicroDuck Arena con Python 3.12 y runner versión 5; el comando de prueba es `uv run arena score policy.onnx --event tug-of-war`.
- Latencia y throughput estimados: no disponible; la política opera a 50 Hz según la especificación de salida.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación Arena | Victorias por fosa (256 inicios) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Hammer | Política ONNX tug of war | 152,890 cm | 253/256 | no disponible | Hugging Face (cagataydev/microduck-arena-hammer) |
| Counterpull | Política ONNX tug of war | 147,459 cm | 256/256 | no disponible | Hugging Face (cagataydev/microduck-arena-counterpull) |
| T20-500 (referencia Pollen Robotics) | Controlador de referencia | no disponible | no disponible | no disponible | GitHub pollen-robotics/microduck-challenges |

## Limitaciones y advertencias

- El autor advierte explícitamente de que se mantenga este controlador fuera de robots físicos: no ha sido validado para hardware real.
- El proceso de selección de finalistas por la puntuación de cinco inicios en Linux puede sobrestimar las ganancias; la validación separada con 32 inicios no vistos es la referencia más fiable.
- La política no recibe información de semilla, lado ni estado del oponente, lo que limita su adaptación a condiciones no vistas durante el entrenamiento.
- El movimiento exportado puede implicar inclinaciones profundas y contacto con el suelo; un pato puede ganar en la plataforma incluso después de caer.
- Hammer tiene peor media global en todos los inicios que Counterpull (144,384 cm frente a 144,814 cm), pese a su mejor puntuación de Arena.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- El modelo es específico de la simulación MicroDuck Arena y no es transferible a otras tareas de robótica o de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-arena-hammer
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-hammer/resolve/main/policy.onnx
- Manifest: https://huggingface.co/cagataydev/microduck-arena-hammer/resolve/main/manifest.json
- Datos de evaluación: https://huggingface.co/cagataydev/microduck-arena-hammer/resolve/main/evaluation.json
- Resultados oficiales: https://huggingface.co/cagataydev/microduck-arena-hammer/resolve/main/official.json
- Resultados pareados: https://huggingface.co/cagataydev/microduck-arena-hammer/resolve/main/paired.json
- Checksums: https://huggingface.co/cagataydev/microduck-arena-hammer/resolve/main/SHA256SUMS
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-hammer/tree/e001c3f2055c7cfaea35af248b058c048f8afb79
- Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABAG9HS6AKNE75HXWTG
- Repositorio de challenges de Pollen Robotics: https://github.com/pollen-robotics/microduck-challenges/tree/5cee942d8b434aafd395070facb659034aac3b5e
- Controlador de referencia T20-500: https://github.com/pollen-robotics/microduck-challenges/blob/5cee942d8b434aafd395070facb659034aac3b5e/src/microduck_challenges/tug_of_war/reference.onnx
- Controlador Counterpull: https://huggingface.co/cagataydev/microduck-arena-counterpull
- Vídeo de vista previa: https://huggingface.co/cagataydev/microduck-arena-hammer/resolve/main/media/preview.mp4
- Replay: https://huggingface.co/cagataydev/microduck-arena-hammer/resolve/main/replay.mp4
