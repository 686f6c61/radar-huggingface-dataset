# alinalabaz/microduck-duck-can-can

## Resumen

MicroDuck Duck Can-Can es una entrada de la categoría "MicroDuck Got a Talent" para la Microduck Arena de Pollen Robotics. No es un modelo de lenguaje ni un modelo fundacional en el sentido habitual: es un paquete de política robótica para el robot cuadrúpedo educativo MicroDuck, empaquetado como un grafo ONNX que orquesta seis habilidades motrices preexistentes y una coreografía sincronizada con música. Lo publica el usuario alinalabaz bajo licencia Apache-2.0 y deriva del repositorio oficial pollen-robotics/microduck-policies.

El artefacto contiene `policy.onnx`, que integra sin modificar los pesos de seis habilidades de Pollen Robotics (`velstand`, `alpha_sitstand`, `roulade`, `ball_kick_left`, `ball_kick_right` y `alpha_ground_pick`), y `timeline.json`, que define la coreografía: ocho patos ejecutan veinte segundos del *Galop infernal* de Offenbach con patadas, volteretas en dominó y una reverencia final. La innovación no está en el aprendizaje sino en la composición: un selector en `body[5]` del comando elige la habilidad en cada paso y cada una lee el comando con ese índice a cero.

Es relevante como ejemplo de ingeniería de políticas para robótica de simulación: demuestra cómo reutilizar habilidades publicadas y encadenarlas con correcciones de trayectoria medidas en el simulador de la Arena. No debe confundirse con un controlador para un robot físico; el propio autor lo restringe a simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX que orquesta seis políticas de control motriz (no es un transformer ni un LLM) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX; se desconoce si hay cuantización adicional) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`) más `timeline.json` con la coreografía |

## Arquitectura y entrenamiento

El modelo no entrena ninguna red nueva. `policy.onnx` es un grafo que envuelve seis habilidades publicadas por Pollen Robotics en el repositorio `microduck-policies` (revisión `236d1835`, Apache-2.0), con pesos sin cambios y verificados bit a bit contra los ficheros originales. El mecanismo de selección es explícito: el campo `body[5]` del vector de comando elige la habilidad en cada paso (0 caminar/estar de pie, 1 sentarse, 2 voltereta, 3 patada izquierda, 4 patada derecha, 5 recoger del suelo), y cada habilidad recibe el comando con `body[5]` puesto a cero para que no interprete el selector como parte de su entrada.

La capa de coreografía vive en `timeline.json`: define el acto de veinte segundos, el arreglo musical a tres voces y los desplazamientos laterales que devuelven a cada pato a su marca. Como una patada gira al pato entre 25 y 50 grados y una voltereta hasta 60, tras cada fase el autor añade alrededor de un segundo de velocidad lateral y de giro específicos por pato, ajustados mediante repetición en el simulador de escenario de la Arena (herramienta `reform.py`). El autor reconoce que el vocabulario visual (línea de ocho, olas de patadas, dominó de volteretas y reverencia) lo estableció antes GinDuck con `acrobat-troupe`; aquí cambian música, tiempos y política.

## Capacidades

- Ejecución de seis habilidades motrices del MicroDuck: caminar y mantenerse de pie, sentarse y levantarse, voltereta, patada izquierda, patada derecha y recogida del suelo.
- Composición coreográfica de veinte segundos sincronizada con una pieza musical de dominio público.
- Coordinación de ocho agentes simultáneos en línea, con olas de patadas, dominó de volteretas desde el centro hacia los extremos y reverencia final.
- Corrección de trayectoria tras acciones que alteran la orientación (patadas y volteretas), con velocidades laterales y de giro por pato.
- Arreglo musical a tres voces interpretado por los propios patos (tres voces: melodía en el centro, acordes a contratiempo y bajo en los extremos).
- No soporta tool calling, ni agentes de razonamiento multi-paso, ni capacidades multilingües, ni visión, audio o modo de pensamiento: no es un modelo de lenguaje.

## Casos de uso

- Demostración educativa de robótica: el paquete sirve para mostrar en clase cómo se encadenan habilidades motrices publicadas y cómo se sincroniza una secuencia con eventos temporales mediante `timeline.json`.
- Participación en la Microduck Arena: es una entrada lista para la categoría "Got a Talent", evaluable con el comando `arena score --event got-a-talent` en MuJoCo 3.10.0.
- Base para coreografías propias: el patrón de selector en `body[5]` y el formato de `timeline.json` se pueden reutilizar para montar otras secuencias con las mismas seis habilidades.
- Estudio de corrección de deriva: los ajustes de velocidad lateral y giro por pato tras patadas y volteretas son un caso práctico de compensación de error acumulado en control de locomoción.
- Pruebas de estrés de coordinación multiagente en simulación: ocho políticas idénticas ejecutando acciones desfasadas permiten medir tolerancias de posición (10 cm) y orientación (6-18 grados) en un escenario reproducible.
- Evaluación comparativa de entradas de la Arena: sirve como referencia de referencia para comparar estrategias de composición frente a otras entradas como `acrobat-troupe`.
- Docencia sobre reutilización de artefactos: ilustra buenas prácticas de atribución y verificación bit a bit de pesos de terceros antes de publicar un derivado.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Duración reproducida | 20,00 s |
| Entorno de medida | x86-64 Linux, MuJoCo 3.10.0, `arena score --event got-a-talent` |
| Error de posición tras cada paseo correctivo | dentro de 10 cm de la marca |
| Error de orientación tras la ola de patadas | dentro de 18° |
| Error de orientación tras el dominó de volteretas | dentro de 6° |
| Error de orientación tras las últimas patadas | dentro de 6° |
| Error de orientación al final del acto | dentro de 6° |
| Patos en pie a los 20 s | 8 de 8 |
| Verificación de pesos | salida de cada habilidad idéntica bit a bit a su fichero origen |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no se trata de un modelo de lenguaje. El autor advierte que nadie ha escuchado la canción en el escenario real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere un paquete muy ligero, pero no se publica el tamaño del grafo ONNX.
- GPU recomendadas: no disponible. Al ser un grafo ONNX de control motriz, es probable que funcione en CPU, pero el autor no lo especifica.
- Cabe en GPU de consumo: no disponible; no hay datos de consumo de memoria.
- Opciones de despliegue: el paquete está pensado para la librería `microduck` y el simulador de la Microduck Arena (MuJoCo 3.10.0). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles. La única métrica temporal publicada es la duración de la reproducción (20,00 s) en el simulador.

## Comparativa con modelos similares

| Modelo | Tipo | Habilidades | Duración | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alinalabaz/microduck-duck-can-can | Coreografía compuesta sobre políticas de Pollen Robotics | 6 habilidades reutilizadas sin cambios | 20 s | Apache-2.0 | Hugging Face |
| GinDuck/microduck-acrobat-troupe | Coreografía compuesta (referencia previa del mismo vocabulario) | no disponible en detalle | no disponible | no disponible | Hugging Face |
| pollen-robotics/microduck-policies | Repositorio base de habilidades | Incluye `velstand`, `alpha_sitstand`, `roulade`, `ball_kick_left`, `ball_kick_right`, `alpha_ground_pick` y otras | no aplica | Apache-2.0 | Hugging Face |

La comparación se limita a entradas de la misma Arena y al repositorio base, porque no existen alternativas de propósito general equivalentes. No hay datos públicos de rendimiento de `acrobat-troupe` en la información disponible para comparar puntuaciones.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no es un controlador para un robot real; no se ha validado en hardware físico.
- Sin validación auditiva real: nadie ha escuchado la canción en el escenario real, según el propio autor.
- Dependencia de terceros: seis de las habilidades provienen de Pollen Robotics y no fueron entrenadas por el autor; cualquier cambio en el repositorio base puede afectar a la reproducibilidad.
- Deuda de atribución: el vocabulario coreográfico (línea de ocho, olas de patadas, dominó de volteretas, reverencia) se reconoce como previo de GinDuck; la originalidad se limita a música, tiempos y política.
- Precisión acotada: tolerancias de 10 cm en posición y de 6 a 18 grados en orientación; no es adecuado para tareas que exijan precisión submétrica.
- Sin datos de sesgos, alucinación o multilingüismo: no aplican a un modelo de control motriz, pero tampoco se documentan análisis de robustez ante perturbaciones del entorno.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución, pero conviene verificar las condiciones del repositorio base `microduck-policies` al redistribuir.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-duck-can-can
- Repositorio base de políticas: https://huggingface.co/pollen-robotics/microduck-policies
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Entrada de referencia acrobat-troupe: https://huggingface.co/GinDuck/microduck-acrobat-troupe
