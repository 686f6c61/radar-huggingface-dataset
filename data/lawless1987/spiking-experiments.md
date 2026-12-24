# Lawless1987/spiking-experiments

## Resumen

`Lawless1987/spiking-experiments` no es un modelo entrenado al uso, sino un repositorio de experimentos reproducibles de redes neuronales de impulsos (SNN) escritos desde cero por el usuario Lawless1987. El repositorio agrupa scripts independientes (hasta `exp19`) que ejecutan simulaciones de aprendizaje en CPU de portátil con snnTorch 1.0.0, PyTorch 2.14.1 (build CPU) y Brian2 2.10.1, sin necesidad de hardware neuromórfico especializado.

Su relevancia es metodológica más que de rendimiento: cada experimento de aprendizaje fija su criterio de éxito o fracaso antes de ejecutarse y conserva tanto los resultados nulos como los éxitos (`exp5` a `exp12` son fallos declarados; `exp17` y `exp19` son los únicos pases limpios). El caso más tangible es `exp1_mnist_snn.py`, una red de dos capas que clasifica dígitos MNIST propagando la información únicamente como impulsos durante 25 pasos temporales y pasa del 9,0 % (azar) al 91,2 % tras dos pasadas cortas en 19 s de CPU.

El tamaño del repositorio es de 0,0 GB en el momento de la consulta, sin descargas ni valoraciones, y la model card no describe pesos preentrenados ni un pipeline de inferencia: es documentación de experimentos de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de impulsos (SNN); en `exp1`, red de 2 capas con dinámica LIF y 25 pasos temporales. Otros experimentos usan neuronas LIF biológicas en Brian2 y aprendizaje STDP |
| Parametros totales | no disponible (los scripts definen topologías concretas, p. ej. una neurona de salida con 100 entradas en `exp3`) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el horizonte temporal de las simulaciones es de 25 pasos en `exp1`) |
| Tipos de cuantizacion | no aplica; no hay pesos publicados |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio contiene código Python y scripts, sin ficheros de pesos) |

## Arquitectura y entrenamiento

Los experimentos se apoyan en dos frameworks: snnTorch 1.0.0 sobre PyTorch 2.14.1 para las redes de impulsos entrenables y Brian2 2.10.1 para neuronas LIF con comportamiento biológico. En `exp1`, una red de dos capas aprende dígitos MNIST con codificación temporal: la información viaja solo en forma de impulsos a lo largo de 25 pasos, con un 9,1 % de los pasos neurona ocultos activándose.

El bloque principal de investigación es el aprendizaje no supervisado por plasticidad dependiente del tiempo de disparo (STDP) con inhibición competitiva. Los experimentos `exp3` a `exp12` exploran un problema clásico: una neurona de salida escucha 100 entradas, de las cuales 20 disparan de forma sincronizada, y debe aprender a responder solo al grupo correlacionado. Se probaron normalización de pesos por neurona (Diehl & Cook 2015), olvido uniforme, consolidación de sinapsis reforzadas recientemente, calentamiento previo, población inhibitoria dedicada y un nodo inhibitorio global tipo Mahowald; ninguno superó el listón preinscrito de 2× sobre el resto en los 8 semillas.

La iteración posterior añadió controles nulos (`exp14`, `exp15`), una medición del estado inicial de los pesos (`exp16`) y una validación en semillas nuevas (`exp17`), que sí pasa el criterio (selectividad ≥ 2,0 en 7 de 8 semillas y por encima de un nulo de 1000 reetiquetados en 8 de 8). `exp18` (umbral de potenciación a largo plazo) y `exp19` (jitter de salva reducido a 0,5 ms) completan la serie; `exp19` pasa en 4 de 8 semillas frente al 0 de 8 del control. No se emplean RLHF, DPO ni datos de entrenamiento a gran escala: los datos son MNIST y patrones sintéticos.

## Capacidades

- Simulación de redes neuronales de impulsos en CPU, sin aceleradores dedicados.
- Clasificación de dígitos MNIST con codificación temporal en una red LIF de dos capas (91,2 % de precisión tras dos pasadas).
- Modelado de neuronas LIF biológicas y curvas tasa-tensión de entrada (0 spikes/s entre 5 y 14 mV; 45-155 spikes/s entre 17 y 32 mV).
- Aprendizaje no supervisado por STDP a partir del instante de disparo, no de etiquetas.
- Mecanismos de competición entre neuronas: winner-take-all, inhibición directa, població inhibitoria y nodo inhibitorio global.
- Currículos de aprendizaje, umbrales LTP y control de jitter de salva.
- Controles nulos y protocolos de evaluación con criterios preinscritos y comparación por semillas.
- No incluye generación de texto, visión, tool calling, capacidades de agente ni multilingüismo: no es un modelo de lenguaje.

## Casos de uso

- Validación metodológica de protocolos de aprendizaje: los scripts sirven de plantilla para experimentos con criterio de éxito fijado de antemano y resultados nulos publicados, útil en investigación reproducible.
- Docencia y formación en SNN: `exp1` y `exp2` ilustran en pocos minutos de CPU la codificación temporal y la dinámica LIF sin requerir hardware neurológico.
- Investigación en aprendizaje local: `exp3` a `exp19` permiten reproducir y extender el estudio de STDP, competición sin supervisión y selectividad de sinapsis.
- Evaluación de controles estadísticos: `exp14`, `exp15` y `exp17` muestran cómo construir nulos por reetiquetado y por desincronización de disparos para desmontar conclusiones optimistas.
- Punto de partida para simuladores propios en Björn/Brian2: las rutinas de neuronas LIF y estímulos en rampa se reutilizan para diseñar modelos cognitivos y de atención selectiva.
- Prototipado de procesamiento neuromórfico en CPU: sirve para depurar codificaciones de impulsos y métricas (tasa de disparo, selectividad) antes de portar el trabajo a hardware neuromórfico real.
- Regresión y pruebas de entorno: el repositorio incluye comprobaciones de dependencias e índices (`test_requirements_index.py`) que sirven de referencia para fijar entornos reproducibles.

## Benchmarks y rendimiento

| Experiment | Metrica | Resultado |
|---|---|---|
| `exp1_mnist_snn.py` | Precisión MNIST | 9,0 % antes de entrenar → 91,2 % tras 2 pasadas cortas en 19 s; 9,1 % de pasos neurona ocultos dispararon |
| `exp2_brian2_neurons.py` | Tasa de disparo LIF | 0 spikes/s a 5-14 mV; 45→155 spikes/s a 17-32 mV |
| `exp7_curriculum.py` | Semillas que superan el listón 2× | Control 0/8, currículo 0/8 |
| `exp8_forget.py` | Semillas que superan el listón 2× | Normalización 0/8, olvido 0/8 |
| `exp9_consolidate.py` | Semillas que superan el listón 2× | Normalización 0/8, consolidación 0/8 (normalización en torno a 1,9×) |
| `exp10_warmup.py` | Semillas que superan el listón 2× | Normalización 0/8, warmup-forget 0/8 |
| `exp11_inhib_pop.py` | Semillas que superan el listón 2× | Directa 0/8, població inhibitoria 0/8 |
| `exp12_mahowald_wta.py` | Semillas que superan el listón 2× | Directa 0/8, nodo global 0/8 |
| `exp14_shuffled_null.py` | Ratio de selectividad | 1,64 frente a 1,84 |
| `exp15_desync_null.py` | Ratio de selectividad | 1,07 (salidas casi silenciosas, 0-9 spikes) |
| `exp16_rescore.py` | Ratio antes de aprender | 1,07 |
| `exp17_selectivity_new_seeds.py` | Semillas con ratio ≥ 2,0 | 7/8; por encima del inicio 8/8; por encima de nulo de 1000 reetiquetados 8/8 (PASS) |
| `exp18_ltp_threshold.py` | Semillas que superan el listón | Control 0/8, umbral 0/8 (ratio medio 1,839 en ambos brazos) |
| `exp19_volley_jitter.py` | Semillas que superan el listón | Control 0/8, salva más estrecha 4/8 (ratio medio 2,130 frente a 1,839) |

No hay comparaciones de benchmark con modelos de terceros en la información disponible.

## Requisitos de hardware

- Todo el conjunto se ejecuta en CPU de portátil; `exp1` completa 2 pasadas de MNIST en 19 s.
- No se especifican requisitos de VRAM ni de GPU: los scripts fijan builds `+cpu` de PyTorch y torchvision.
- No requiere hardware neuromórfico (no se usan Intel Loihi, SpiNNaker ni BrainChip Akida).
- Entorno: CPython 3.12 para el conjunto completo fijado (Brian2 2.10.1 y NumPy 2.5.2 exigen 3.12 o superior); Python 3.10 solo cubre las comprobaciones de biblioteca estándar y la reproducción archivada.
- Instalación: `requirements.txt` incluye `--extra-index-url https://download.pytorch.org/whl/cpu` para resolver los pins `+cpu`.
- Despliegue: no procede; no hay servidor de inferencia. Solo se requiere el intérprete de Python con el entorno virtual y ejecutar cada script `exp*.py`.
- Latencia y throughput: únicamente los 19 s reportados para `exp1`; no hay más cifras disponibles.

## Comparativa con modelos similares

| Herramienta | Enfoque | Framework | Licencia | Disponibilidad | Reproducibilidad |
|---|---|---|---|---|---|
| `Lawless1987/spiking-experiments` | Experimentos SNN desde cero, con controles nulos y resultados negativos publicados | snnTorch 1.0.0, Brian2 2.10.1 | Apache 2.0 | Repositorio Hugging Face, 0 descargas | Criterio preinscrito, 8 semillas por experimento |
| Tutoriales y ejemplos de snnTorch | Ejemplos de referencia de redes LIF y SNN | snnTorch | MIT | Amplia | No aplica |
| Modelos Diehl & Cook 2015 | SNN no supervisada con normalización de pesos e inhibición | Brian2 o implementación propia | Publicación académica | Código de terceros | Depende de la implementación |
| Frameworks neuromórficos (Nengo, lava) | Simulación de SNN orientada a hardware neuromórfico | Propios | Diversas | Amplia | No disponible |

## Limitaciones y advertencias

- No es un modelo preentrenado: no hay pesos, ni modelo base, ni pipeline de inferencia; cualquier uso implica ejecutar o adaptar los scripts.
- Varios experimentos están explícitamente no superados (`exp5`, `exp6`, `exp7`, `exp8`, `exp9`, `exp10`, `exp11`, `exp12`, `exp18`); sus mecanismos no deben citarse como solución y `exp13` no aparece descrito en la model card.
- `exp5` y `exp6` usan código con un fallo de sinapsis detectado en `exp7` (SE-R1), por lo que sus números no son fiables.
- El resultado de `exp19` no identifica el mecanismo responsable: el aumento de eventos de depresión en la salva se observó en 6 de 8 semillas.
- El nulo `exp15` deja las salidas casi silenciosas (0-9 spikes), de modo que su veredicto sobre aprendizaje de patrones queda descartado.
- El criterio de éxito no se fijó de antemano en `exp1` y `exp2` (corregido el 2026-11-09), así que sus cifras son demostrativas, no validación metodológica.
- El ahorro de la normalización queda en torno a 1,9×, justo por debajo del listón de 2×; márgenes estrechos en 8 semillas y ratios con diferencia de 0,08 entre brazos sugieren poca potencia estadística.
- Entorno restringido: los pins requieren Python 3.12; la comprobación aislada de filelock en Python 3.10 usa una versión con avisos de seguridad conocidos y no debe mezclarse en entornos de experimentación.
- Licencia Apache 2.0 en la model card; verificar el aviso legal y los términos reales del repositorio antes de reutilización comercial.
- No se reportan sesgos, pero los datos son MNIST y patrones sintéticos: cualquier conclusión sobre capacidad de generalización es inaplicable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lawless1987/spiking-experiments
- snnTorch: https://github.com/jeshraghian/snntorch
- Brian2: https://github.com/brian-team/brian2
- Índice de builds CPU de PyTorch referenciado en `requirements.txt`: https://download.pytorch.org/whl/cpu
- Diehl & Cook 2015 (referencia citada para normalización de pesos e inhibición): no disponible en los datos proporcionados
- Artículos, demos o papers propios del autor: no disponibles en la información proporcionada
