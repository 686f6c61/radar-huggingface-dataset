# geonmin-kim/GR00T-N1.7-chiron-seatswitch-A3-mxq-mla100

## Resumen

GR00T-N1.7-chiron-seatswitch-A3-mxq-mla100 es un artefacto de despliegue derivado de GR00T N1.7, la familia de modelos visión-lenguaje-acción (VLA) de NVIDIA Research para robótica. El autor, geonmin-kim, ha tomado un ajuste fino completo del modelo base (26.000 pasos, punto de control A3) especializado en la conmutación de interruptores de asientos de automóvil y lo ha compilado con qbcompiler 1.4.1 al formato MXQ, propietario de Mobilint, para su ejecución sobre la NPU MLA100 (Aries). No es, por tanto, un modelo entrenado desde cero ni un conjunto de pesos estándar, sino un paquete de cuatro bloques compilados (vision, language, encode y denoise_step) más los artefactos de verificación y el código de conversión.

El modelo resuelve una tarea robótica muy concreta: dado un par de cámaras (color de muñeca y mapa de profundidad), una instrucción en coreano y el estado articular de 6 ejes, predecir la posición de contacto, la dirección, el eje, la velocidad y el tiempo límite para accionar cinco interruptores de un asiento (deslizamiento, reclinador, inclinación, altura y reposapiés). La relevancia actual reside en que demuestra el pipeline completo de cuantización y compilación de un VLA de NVIDIA hacia una NPU de borde que no es GPU, un paso necesario para llevar políticas robóticas a hardware de bajo consumo.

El repositorio ocupa 2,8 GB y contiene pesos MXQ de 398 MB, 781 MB, 196 MB y 1.164 MB respectivamente. La información de idiomas no está disponible y la licencia es la NVIDIA Open Model License, heredada del modelo base. Es importante señalar que la verificación en NPU no se completó: el servidor de compilación (B300) no disponía de dispositivo Aries, por lo que el manifiesto marca `verified: false` y las métricas de precisión publicadas corresponden a la política original en bf16 sobre GPU, no al modelo cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) GR00T N1.7, dividida en cuatro bloques: vision, language, encode y denoise_step |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entrada de lenguaje dinámica, 140-153 tokens en las pruebas) |
| Tipos de cuantizacion | MXQ propietario de Mobilint; se incluyen ficheros `*.bits.json`, `*.options.json` y `*_quant_error_report.pdf` por bloque |
| Idiomas soportados | no disponible (las instrucciones de entrenamiento y evaluación están en coreano) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | MXQ (compilado para NPU MLA100/Aries); el modelo base está en formato Isaac-GR00T |

## Arquitectura y entrenamiento

El modelo base GR00T N1.7 es un VLA que combina un codificador visual, un modelo de lenguaje y un cabezal de difusión para generar acciones. En este paquete, esa arquitectura se descompone en cuatro subgrafos compilables de forma independiente: `vision` (entrada `[1, 1, 256, 1536]`, dos cámaras de 256 tokens cada una con rejilla 1×16×16), `language` (cuatro entradas dinámicas `[1, 1, -1, 2048]`), `encode` (`[1, 1, -1, 2048]` y estado `[1, 1, 1, 132]`) y `denoise_step`, que ejecuta el paso de difusión con entradas de acciones `[1, 1, 40, 132]`, embeddings visuales `[1, 1, 40, 1536]`, una imagen `[1, 1, 1, 256]` y el contexto de lenguaje, además de dos tensores `[1, 32, 1, -1]`. El chunk de acción es de 40 pasos y el estado/acción se rellena a 132 dimensiones (6 articulaciones reales, el resto ceros).

El ajuste fino se realizó sobre el punto de control A0 durante 26.000 pasos con el conjunto de datos `geonmin-kim/chiron-seat-switch-duco-gcr7`, con embodiment `new_embodiment` (id 10) en lugar del `libero_panda` de la guía de referencia. La calibración para la cuantización usó 32 fotogramas por tarea y 320 observaciones (repartidas 119/93/108 entre los tres niveles), con 640 muestras para vision, 320 para language, 320 para encode y 1.280 para denoise_step (320 × 4 pasos Euler). La conversión de pesos LeRobot GrootPolicy a Isaac `Gr00tN1d7` se validó con una paridad de 320 observaciones: coseno mínimo de 0,9998 en embeddings VL, coseno mínimo de 0,99991 en acciones y error absoluto máximo de 0,045. Los tiempos de compilación en una GPU B300 fueron de 12m21s (vision), 10m12s (language), 3m8s (encode) y 41m7s (denoise_step).

## Capacidades

- Percepción visual multimodal: procesa simultáneamente imagen de color de muñeca y mapa de profundidad de 8 bits, cada uno con 256 tokens.
- Comprensión de instrucciones en lenguaje natural (coreano en el conjunto de evaluación) para condicionar la acción.
- Predicción de acciones robóticas de 15 dimensiones (posición XYZ, eje, dirección, velocidad, fuerza, timeout y switch objetivo) empaquetadas en un vector de 132.
- Generación de chunks de acción de 40 pasos mediante muestreo de difusión con 4 pasos Euler.
- Razonamiento multi-paso: la evaluación emplea un pipeline de tres etapas con recorte y reencuadre sucesivo de la región de interés.
- Especialización en una única tarea de manipulación (conmutación de interruptores de asiento), no es un modelo de propósito general.
- No se documenta soporte de tool calling, function calling ni capacidades de agente más allá del bucle de percepción-acción descrito.
- Capacidades multilingües: no disponibles; el único idioma evidenciado en los datos es el coreano.

## Casos de uso

- Automatización de pruebas de asientos en línea de montaje: el modelo predice la posición de contacto con error mediano de 3,24 mm en la tercera etapa, suficiente para validar interruptores sin intervención humana en estaciones de control de calidad.
- Robótica de asistencia en entornos de borde: al compilarse para NPU MLA100, permite ejecutar la política en hardware de bajo consumo integrado en el propio brazo o en una celda compacta, sin depender de una GPU dedicada.
- Generación de datos sintéticos de interacción: el modelo puede usarse como política de referencia para producir trayectorias de contacto sobre los cinco interruptores, útiles para aumentar el conjunto de entrenamiento de otros controladores.
- Investigación en cuantización de VLA: el paquete incluye informes de error de cuantización por bloque y artefactos de verificación, lo que lo convierte en material directo para estudiar la pérdida de precisión al pasar de bf16 a MXQ.
- Teleoperación asistida: con instrucciones en lenguaje natural ("el asiento está demasiado atrás, tira hacia delante"), el modelo puede sugerir la acción correctora en un bucle de supervisión humano-máquina.
- Integración en pipelines de simulación Isaac: los ficheros `isaac_config/` y `code/convert_ckpt.py` permiten reutilizar el modelo convertido dentro de Isaac-GR00T para evaluación en simulación antes de desplegarlo en la NPU.
- Benchmark de referencia para VLA en NPU: sirve como caso de estudio de portabilidad de un modelo NVIDIA a un acelerador Mobilint, con métricas de paridad y latencia documentadas por etapa.

## Benchmarks y rendimiento

Las cifras siguientes corresponden a la política original en bf16 ejecutada en una NVIDIA B300, no al modelo MXQ cuantizado. Se evaluaron 102 episodios hold-out con 20 fotogramas equiespaciados (2.040 consultas).

| Métrica | A0 | A3 |
|---|---|---|
| Error etapa 1, mediana / media (mm) | 6,02 / 11,65 | 4,12 / 8,85 |
| Error etapa 2, mediana / media (mm) | 4,55 / 5,86 | 3,29 / 4,51 |
| Error etapa 3, mediana / media (mm) | 4,13 / 4,98 | 3,24 / 4,16 |
| Error etapa 3, p90 (mm) | 7,11 | 6,18 |
| Dentro de 5 mm / 10 mm | 66,8 % / 97,1 % | 80,3 % / 98,3 % |
| Acierto de interruptor objetivo | 100,0 % | 100,0 % |
| Acierto de dirección | 99,0 % | 99,0 % |
| Error de ángulo de eje, mediana | 3,18° | 3,10° |
| Error de velocidad, mediana (mm/s) | 1,17 | 0,94 |
| Error de timeout, mediana (s) | 0,70 | 0,54 |
| Consultas con píxel de sustitución | 22,5 % | 17,9 % |

Desglose por interruptor (etapa 3, A3):

| Interruptor | Consultas | Mediana (mm) | Media (mm) | Dentro de 10 mm | Acierto dirección | Ángulo mediana |
|---|---|---|---|---|---|---|
| Deslizamiento | 440 | 3,72 | 6,33 | 94,8 % | 95,5 % | 1,3° |
| Reclinador | 340 | 3,08 | 3,80 | 98,8 % | 100,0 % | 3,3° |
| Inclinación | 400 | 3,10 | 3,45 | 100,0 % | 100,0 % | 4,1° |
| Altura | 440 | 3,01 | 3,17 | 99,3 % | 100,0 % | 6,5° |
| Reposapiés | 420 | 3,52 | 3,88 | 99,0 % | 100,0 % | 3,7° |

No se han publicado resultados de benchmarks del modelo cuantizado MXQ en NPU MLA100; la sección de latencia por etapas del model card está truncada en la información disponible.

## Requisitos de hardware

- Despliegue objetivo: NPU Mobilint MLA100 (Aries), destino `aries-rb`, un solo núcleo, según el manifiesto.
- Compilación: realizada en una NVIDIA B300 SXM6 AC; no se requiere GPU para la inferencia final.
- VRAM estimada para inferencia en GPU: no disponible para el modelo MXQ; el paquete completo ocupa 2,8 GB y los bloques suman aproximadamente 2,54 GB en disco.
- GPU recomendadas para ejecutar la política bf16 de referencia: NVIDIA B300 (usada en la evaluación); no se documentan pruebas en A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? No disponible; no se han publicado mediciones.
- Opciones de despliegue: el runtime propietario de Mobilint para MXQ; el modelo base puede ejecutarse con Isaac-GR00T y LeRobot GrootPolicy.
- Latencia y throughput: no disponibles en la información proporcionada; el model card incluye una tabla de latencia por etapas que aparece truncada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-N1.7-chiron-seatswitch-A3-mxq-mla100 | no disponible | no disponible | Conmutación de interruptores de asiento | NVIDIA Open Model License | MXQ para NPU MLA100 |
| GR00T-N1.7-chiron-seatswitch-fullft-fromA0-step26000 | no disponible | no disponible | Igual, en bf16 | NVIDIA Open Model License | Pesos Isaac-GR00T / LeRobot |
| GR00T N1.7 base (NVIDIA) | no disponible | no disponible | VLA generalista | NVIDIA Open Model License | Pesos originales |
| Políticas VLA de referencia tipo OpenVLA / π0 | no disponible en esta información | no disponible | Manipulación generalista | no disponible | no disponible |

La comparación cuantitativa con alternativas no está disponible: no se han publicado métricas de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo no está verificado en la NPU de destino: el manifiesto marca `verified: false` porque el servidor de compilación no tenía dispositivo Aries. Hay que medir de nuevo precisión y latencia en MLA100.
- Las métricas de precisión publicadas corresponden a bf16 en GPU, no al modelo cuantizado; la degradación introducida por MXQ es desconocida.
- Especialización extrema: solo cubre cinco interruptores de asiento de un vehículo concreto; no generaliza a otras tareas de manipulación.
- El error de dirección del 1 % se concentra en un único episodio con una instrucción atípica ("el asiento está demasiado atrás, tira hacia delante"), que el modelo predice al revés tanto en A0 como en A3.
- El 17,9 % de las consultas requirió usar un píxel de sustitución por profundidad no válida, lo que indica fragilidad ante oclusiones o lecturas defectuosas del sensor.
- El error de etapa 3 supera los 20 mm en 24 consultas (máximo 59,8 mm), concentradas en el episodio de deslizamiento y en casos de altura y reclinador.
- Idiomas soportados no documentados; el rendimiento fuera del coreano no está evaluado.
- Licencia NVIDIA Open Model License: conviene revisar las condiciones de uso comercial y de redistribución antes de integrarlo en producto.
- El formato MXQ es propietario y dependiente del compilador qbcompiler 1.4.1 y del runtime de Mobilint; no es portable a otras plataformas sin recompilación.
- Riesgo de alucinación de acciones: al ser un modelo generativo de difusión, puede producir trayectorias plausibles pero incorrectas en configuraciones no vistas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geonmin-kim/GR00T-N1.7-chiron-seatswitch-A3-mxq-mla100
- Modelo base (ajuste fino completo A3): https://huggingface.co/geonmin-kim/GR00T-N1.7-chiron-seatswitch-fullft-fromA0-step26000
- Conjunto de datos: https://huggingface.co/datasets/geonmin-kim/chiron-seat-switch-duco-gcr7
- Guía de referencia para MLA100: https://github.com/nota-github/xpu-vla-for-mla100
