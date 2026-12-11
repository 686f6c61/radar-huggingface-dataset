# muyleanging/Mukha-LipSync-Khmer

## Resumen

Mukha-LipSync-Khmer (មុខ) es un modelo ONNX de clasificación de audio desarrollado por el usuario muyleanging, orientado a la sincronización labial (lip-sync) en tiempo real y en dispositivo para el idioma jemer. Convierte ventanas de espectrograma log-mel en dos salidas simultáneas: un vector de logits sobre 15 visemas articulatorios del jemer y cinco blendshapes de estilo ARKit (`jawOpen`, `mouthFunnel`, `mouthSmile`, `mouthPucker`, `mouthClose`), lo que permite animar la boca de personajes 2D o 3D en motores como Unity o Godot.

El modelo es extremadamente compacto (221 KB) y está diseñado para ejecutarse en CPU con ONNX Runtime a una latencia declarada de 0,03 ms por fotograma, lo que lo hace adecuado para aplicaciones de juego con NPC en local y sin conexión. Forma parte de una cadena de herramientas del mismo autor junto con Katha-Lite-TTS-Khmer (síntesis de voz) y Citta-NPC-Khmer (comportamiento de NPC), pensada para crear personajes conversacionales en jemer que funcionen íntegramente offline.

Su relevancia actual radica en la escasez de recursos de animación facial específicos para jemer y en su enfoque de despliegue en el borde: un modelo de apenas unos cientos de kilobytes que evita dependencias de nube y permite integrar lip-sync en dispositivos de gama baja. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para clasificación de audio sobre ventanas de espectrograma log-mel (detalle interno de capas no disponible) |
| Parametros totales | no disponible (tamaño del modelo: 221 KB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de entrada de 11 fotogramas de espectrograma (contexto por ventana); longitud de secuencia total no disponible |
| Tipos de cuantizacion | no disponible (el artefacto distribuido es ONNX) |
| Idiomas soportados | Jemer (km) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible describe únicamente la interfaz de entrada y salida del modelo: recibe un tensor `mel_window` de forma `[batch, 40, 11]`, correspondiente a un espectrograma log-mel de 40 bandas con 11 fotogramas de contexto, y produce `viseme_logits` de forma `[batch, 15]` y `blendshapes` de forma `[batch, 5]`. No se especifica el tipo de red (si es una CNN, un transformer ligero o un modelo híbrido), ni el número de capas, ni la composición del dataset de entrenamiento, ni si se emplearon técnicas de ajuste como RLHF o DPO.

El dato de rendimiento declarado por el autor es una precisión del 100,0 % en visemas sobre el conjunto de validación (held-out), junto con una latencia de 0,03 ms por fotograma en CPU con ONNX Runtime. No se detalla el tamaño del conjunto de validación ni el procedimiento de evaluación, por lo que esa cifra debe interpretarse con cautela. Tampoco se documentan innovaciones técnicas adicionales más allá del diseño compacto orientado a inferencia en dispositivo.

## Capacidades

- Clasificación de audio en 15 visemas articulatorios específicos del jemer a partir de ventanas de espectrograma log-mel.
- Predicción simultánea de cinco blendshapes faciales (`jawOpen`, `mouthFunnel`, `mouthSmile`, `mouthPucker`, `mouthClose`) compatibles con el estándar ARKit.
- Inferencia en tiempo real en CPU mediante ONNX Runtime, con latencia declarada de 0,03 ms por fotograma.
- Ejecución en dispositivo y offline, sin dependencia de servicios en la nube.
- Integración prevista con motores de juego (Unity, Godot) para animación facial de NPC.
- Encadenamiento con los modelos del mismo autor Katha-Lite-TTS-Khmer (voz) y Citta-NPC-Khmer (comportamiento de NPC).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; el modelo es exclusivamente de clasificación de audio.

## Casos de uso

- Animación facial de NPC en videojuegos en jemer: el modelo recibe el audio del personaje y devuelve visemas y blendshapes por fotograma, permitiendo que la boca se mueva de forma coherente con el habla sin conexión.
- Integración con síntesis de voz local: combinado con Katha-Lite-TTS-Khmer, permite generar voz y animación labial en cadena sobre el mismo dispositivo, útil para asistentes o personajes conversacionales offline.
- Aplicaciones educativas de aprendizaje del jemer: visualización articulatoria de visemas para mostrar cómo se pronuncia cada sonido, apoyándose en la salida de 15 visemas.
- Prototipado rápido en Unity o Godot: al ser un modelo ONNX de 221 KB, se puede incorporar en proyectos de juego sin infraestructura de servidor y con requisitos mínimos de hardware.
- Dispositivos de gama baja o embebidos: la latencia de 0,03 ms por fotograma en CPU permite ejecutar el lip-sync en hardware modesto, como consolas portátiles o sistemas de bajo consumo.
- Avatares y VTubers en jemer: el modelo puede alimentar la animación de un avatar en tiempo real a partir del audio del usuario, con blendshapes ARKit compatibles con pipelines de captura facial existentes.
- Investigación en animación procedural multilingüe: sirve como referencia de un pipeline ligero de audio a visema para idiomas con pocos recursos, comparable con adaptaciones a otros idiomas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision de visemas (held-out) | 100,0 % |
| Latencia en CPU (ONNX Runtime) | 0,03 ms por fotograma |
| Tamano del modelo | 221 KB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje general. Las cifras anteriores son las declaradas por el autor en la model card y no se acompañan de detalles sobre el conjunto de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente despreciable; el modelo ocupa 221 KB y se ejecuta en CPU, por lo que no requiere GPU dedicada.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente según la latencia declarada.
- Compatibilidad con GPU de consumo: irrelevante para el funcionamiento, aunque puede ejecutarse en GPU mediante ONNX Runtime si se desea.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integración en Unity o Godot mediante plugins ONNX, y otros runtimes compatibles con ONNX.
- Latencia y throughput: 0,03 ms por fotograma en CPU según el autor; el throughput dependerá del tamaño de lote y del hardware concreto, no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Mukha-LipSync-Khmer | Clasificador audio a visema/blendshape (ONNX) | 221 KB | Jemer | Apache 2.0 | Lip-sync en dispositivo para juegos |
| Katha-Lite-TTS-Khmer (mismo autor) | Síntesis de voz | no disponible | Jemer | no disponible en la información | Generación de voz para encadenar con el lip-sync |
| Citta-NPC-Khmer (mismo autor) | Comportamiento de NPC | no disponible | Jemer | no disponible en la información | Lógica de personaje no jugable |

No se dispone de información sobre otros modelos comparables de lip-sync específicos para jemer ni sobre sus métricas, por lo que la comparativa cuantitativa con alternativas de la misma categoría no está disponible.

## Limitaciones y advertencias

- La precisión del 100,0 % en visemas held-out debe tomarse con cautela: no se documenta el tamaño ni la composición del conjunto de evaluación, por lo que podría reflejar un conjunto pequeño o poco representativo.
- El modelo está especializado exclusivamente en jemer; no se ha validado su comportamiento con otros idiomas ni con audio ruidoso o con acentos distintos.
- No se documentan sesgos conocidos, pero al entrenarse presumiblemente con un corpus limitado de jemer, puede presentar un rendimiento desigual entre hablantes, registros y calidades de micrófono.
- Al ser un clasificador de audio, no genera texto ni razona; cualquier expectativa de capacidades lingüísticas generales es improcedente.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos de los datos de entrenamiento, no documentados.
- No se detalla el pipeline de preprocesado (normalización, tasa de muestreo, tamaño de ventana temporal), lo que puede dificultar la reproducción exacta de la latencia y precisión declaradas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB, lo que sugiere que los artefactos podrían no estar publicados o ser de acceso muy reciente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muyleanging/Mukha-LipSync-Khmer
- Modelo TTS asociado: https://huggingface.co/muyleanging/Katha-Lite-TTS-Khmer
- Modelo de NPC asociado: https://huggingface.co/muyleanging/Citta-NPC-Khmer
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
