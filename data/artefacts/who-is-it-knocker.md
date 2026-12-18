# Artefacts/who-is-it-knocker

## Resumen

Who Is It? knocker es una política de control robótico entrenada para derribar las solapas de un tablero del juego "Who Is It?" con un brazo SO-101. Lo publica Artefacts bajo licencia Apache 2.0 y se distribuye como módulos TorchScript que se cargan únicamente con PyTorch, sin dependencias de frameworks de robótica en tiempo de inferencia. El modelo recibe la imagen de una cámara de vista general, un recorte ampliado de la cara objetivo ("fovea"), la imagen de la cámara de muñeca y el estado propioceptivo del brazo, y devuelve acciones de articulación a 15 Hz.

La relevancia del modelo es metodológica más que de escala: demuestra un pipeline de destilación de políticas (profesor basado en estado entrenado con PPO en Isaac Lab, estudiante basado en imagen entrenado con DAgger) que generaliza sobre variaciones de tablero, masas de solapa, fricción de bisagra y poses de cámara, de modo que ninguna de las dos cámaras necesita calibración. Incluye dos checkpoints con distinto grado de robustez a la pose de cámara y, en ambos casos, una salida adicional que estima si la solapa objetivo ya ha caído, lo que permite encadenar varios objetivos por trayecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política neuronal de control robótico; codificador visual basado en la primera etapa de ResNet-18 (pesos ImageNet de torchvision, congelada) más fusión de estado propioceptivo y cabeza de acciones. Arquitectura interna exacta: no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control por fotograma; no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible; los artefactos son módulos TorchScript en punto flotante |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | TorchScript (`model_7300.policy.pt`, `model_10299.policy.pt`), con metadatos embebidos en el fichero extra `knockflap.json` |

## Arquitectura y entrenamiento

El modelo es una política de imitación por destilación. Primero se entrenó un profesor basado en estado con PPO dentro de KnockFlap, un entorno de Isaac Lab. Después se destiló un estudiante basado en imagen mediante DAgger. El estudiante procesa el color a través de la primera etapa de una ResNet-18 de ImageNet (congelada) y combina esa representación con el vector propioceptivo de 14 dimensiones y las entradas visuales auxiliares.

Las entradas son cuatro tensores: `image` (N, 4, 96, 128) uint8 con la vista general (fotograma 640 x 480 reducido 5 x 5) y una máscara con un blob gaussiano (σ ≈ 4,4 px) sobre la cara a derribar; `fovea` (N, 4, 64, 64) uint8 con un recorte circular de 64 x 64 px alrededor del blob al doble de resolución; `wrist` (N, 4, 96, 128) uint8 con la cámara de muñeca y una máscara vacía; y `proprio` (N, 14) float con las cuatro lecturas articulares, los cuatro objetivos articulares de la política, la última acción y el centro del blob normalizado en -1..1. La salida son acciones (N, 4) en -1..1 que, multiplicadas por `action_scale = 0.03` rad/act y recortadas, desplazan el objetivo de las cuatro primeras articulaciones (shoulder pan, shoulder lift, elbow y wrist flex); el wrist roll permanece fijo en `wrist_roll` y el gripper no se usa. Cada paso se ejecuta a 15 Hz.

El dominio de entrenamiento varía el tamaño, el color, la masa de las solapas y la fricción de la bisagra, mueve la cámara general en un rango amplio alrededor de su posición nominal, coloca props alrededor del tablero y varía el campo de visión y la inclinación de la cámara de muñeca. El checkpoint `model_7300.policy.pt` cubre tableros de 4 x 6 con solapas de 35 x 45 mm; `model_10299.policy.pt` añade poses de cámara más amplias y el tablero girado hasta ±10°. Ambos tienen `knock_time` de 5 s y ambos emiten la estimación de solapa caída (`switch`), con umbral y número de pasos configurables en los metadatos.

## Capacidades

- Control robótico de precisión para derribar solapas de un tablero de 4 x 6 con un brazo SO-101, con acciones articulares a 15 Hz.
- Percepción visual combinada: vista general, recorte foveal de alta resolución y cámara de muñeca, sin necesidad de calibración de cámaras.
- Detección de éxito: salida `down` (0-1) que estima si la solapa objetivo ha caído; al superar `switch["threshold"]` durante `switch["steps"]` pasos consecutivos, el blob se desplaza a la siguiente cara.
- Encadenamiento de objetivos: las políticas con `switch` pueden derribar varias caras por trayecto, hasta `max_targets`; las que no lo tienen derriban una cara por trayecto (inicio, golpe, vuelta).
- Inferencia por lotes: la dimensión N permite evaluar muchos brazos simulados a la vez.
- Ejecución en CPU con PyTorch puro: el módulo TorchScript se carga con `torch.jit.load` y metadatos en `_extra_files`.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión general ni capacidades multilingües: es exclusivamente una política de control.

## Casos de uso

- Automatización de partidas del juego "Who Is It?": la política ejecuta la mitad de golpeo del juego mientras una persona o un modelo de lenguaje decide qué caras caen; el blob de la máscara indica la cara en turno y la salida `down` gestiona el cambio de objetivo.
- Demostración de destilación profesor-estudiante en robótica: sirve como referencia reproducible de un pipeline PPO en Isaac Lab seguido de DAgger con estudiante visual, útil para investigadores que quieran replicar el método en otras tareas de manipulación.
- Evaluación masiva en simulación: gracias a la dimensión de lote N, se pueden lanzar cientos de brazos simulados en paralelo para medir tasas de éxito, tiempos de golpeo y robustez frente a variaciones de tablero o cámara.
- Control de brazo de bajo coste con SO-101: el modelo está pensado para un brazo de 4 articulaciones activas más wrist roll fijo, lo que lo hace adecuado para plataformas educativas y de prototipado con hardware asequible.
- Investigación en robustez a pose de cámara: la comparación entre `model_7300` y `model_10299` permite estudiar cómo varía el rendimiento al desplazar o inclinar la cámara general, con el segundo checkpoint cubriendo giros del tablero de hasta ±10°.
- Integración en el repositorio del juego: el knocker de `who_is_it_robot/knocker.py` construye las entradas (máscara, fovea, propiocepción) y consume las acciones, de modo que la política se puede sustituir o comparar con otras dentro del mismo bucle de control.
- Banco de pruebas para aprendizaje por imitación con entradas multimodales: el diseño de tres vistas más vector propioceptivo es un caso de estudio concreto de fusión de observaciones heterogéneas en políticas visuomotoras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo es pequeño (codificador ResNet-18 con primera etapa congelada más una cabeza de acciones) y el repositorio ocupa 0,0 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer; el autor indica que se carga con `map_location="cpu"`.
- GPU recomendadas: no disponible. Al ser una política de control a 15 Hz con entradas de 96 x 128 y 64 x 64, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente; también es viable en CPU.
- Cabe en GPU consumer: sí, con margen amplio; el tamaño exacto de los ficheros no está disponible en la información proporcionada.
- Opciones de despliegue: PyTorch con `torch.jit.load` (forma prevista por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible. La frecuencia de control es de 15 Hz por paso (aproximadamente 66,7 ms por acción), y el lote N permite evaluar varios brazos simultáneamente en simulación.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. Se trata de una política de control específica para el tablero "Who Is It?" y el brazo SO-101, no de un modelo de propósito general; no hay datos de parámetros, contexto ni benchmarks que permitan una comparación cuantitativa con alternativas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Artefacts/who-is-it-knocker | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cada trayecto comienza con el brazo aparcado en su pose de inicio; no se ha entrenado para arrancar desde posiciones arbitrarias.
- Un golpe desplazado más de aproximadamente un tercio del ancho de la solapa respecto al centro de la cara, o dirigido a una cara ya caída, queda fuera de la distribución de entrenamiento.
- Derriba ocasionalmente una solapa vecina por error.
- La política solo funciona en el tablero con el que se entrenó (4 x 6, solapas de 35 x 45 mm); no generaliza a otros tableros.
- La cámara general debe situarse cerca de la pose de entrenamiento, detrás del brazo y a su derecha; el rendimiento se degrada si la cámara gira más hacia atrás o mira el tablero con una inclinación mucho más plana o más pronunciada.
- La generalización a giros del tablero de hasta ±10° solo está documentada para `model_10299.policy.pt`, no para `model_7300.policy.pt`.
- El gripper no se utiliza y el wrist roll permanece fijo, lo que restringe la tarea a golpeo con las cuatro primeras articulaciones.
- No hay información sobre sesgos, alucinación o comportamiento multilingüe porque el modelo no procesa lenguaje.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías de rendimiento en entornos físicos reales distintos del simulado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Artefacts/who-is-it-knocker
- Resultados de búsqueda web no relacionados con el modelo (homónimos de "Artefacts"): https://artefacts.mom.fr/ , https://artefacts.mom.fr/fr/home.php , https://www.artefacts.coop/
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales del modelo.
