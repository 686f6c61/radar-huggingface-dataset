# Artefacts/who-is-it-knocker

## Resumen

Who Is It? knocker es una política de control robótico entrenada para ejecutar la fase de golpeo del juego de mesa "Who Is It?". El modelo recibe imágenes de una cámara de vista general y de la cámara de muñeca de un brazo robótico SO-101, junto con la propiocepción del brazo y la posición de la cara objetivo, y devuelve las acciones articulares necesarias para derribar la solapa correspondiente. Lo desarrolla el usuario Artefacts y se publica bajo licencia Apache 2.0.

Técnicamente no es un modelo de lenguaje, sino una política de aprendizaje por refuerzo destilada a partir de un profesor basado en estado mediante DAgger, entrenada en el entorno de simulación KnockFlap sobre Isaac Lab. El resultado se exporta como módulo TorchScript que se carga únicamente con PyTorch, sin dependencias de frameworks de robótica en tiempo de inferencia.

Su relevancia es acotada: se trata de un artefacto muy específico (un único gesto sobre un tablero concreto), con 0 descargas y 0 likes en el momento de la consulta, y sin datos publicados de benchmarks. Resulta útil como ejemplo de pipeline completo sim-a-real para manipulación con SO-101 y como referencia de destilación de políticas visuales, más que como componente de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal visual (CNN ResNet-18 congelada como extractor + cabeza de política), entrenada con PPO y destilada por DAgger; exportada a TorchScript |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje); ventana de observación por paso, sin memoria recurrente declarada |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen como TorchScript en precisión original) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | TorchScript (`.policy.pt`), cargable con `torch.jit.load` |

Otros datos técnicos relevantes:

| Parametro | Valor |
|---|---|
| Entradas | `image` (1, 4, 96, 128) uint8; `fovea` (1, 4, 64, 64) uint8; `wrist` (1, 4, 96, 128) uint8; `proprio` (1, 14) float |
| Salida | `(1, 4)` acciones en rango -1..1 (primeras cuatro articulaciones del SO-101) |
| Frecuencia de control | 15 Hz |
| Ficheros publicados | `model_6550.policy.pt` (action_scale 0,03 rad/act, knock_time 5 s) y `model_6550_x075.policy.pt` (action_scale 0,0225 rad/act, knock_time 6,66667 s) |
| Metadatos embebidos | `knockflap.json` accesible vía `_extra_files` |
| Tamaño del repo | 0,0 GB (según Hugging Face) |

## Arquitectura y entrenamiento

La política es una red neuronal que procesa tres flujos visuales (imagen general, recorte de fóvea a doble resolución y cámara de muñeca) más un vector de propiocepción de 14 dimensiones. El color se procesa a través de la primera etapa de una ResNet-18 de ImageNet (pesos de torchvision) congelada, lo que reduce el coste de entrenamiento y actúa como regularizador visual. La salida son cuatro acciones continuas que, escaladas por `action_scale` y recortadas a ±1, definen los objetivos articulares de hombro (pan y lift), codo y flexión de muñeca; el roll de muñeca se mantiene fijo y el gripper no se usa.

El entrenamiento se realizó en KnockFlap, un entorno de Isaac Lab, con dominio aleatorizado: tableros de distinto tamaño, color, masa de solapa y fricción de bisagra, cámara general desplazada en un amplio rango alrededor de su posición nominal, props alrededor del tablero y cámara de muñeca con variación de campo de visión e inclinación, de modo que ninguna de las dos cámaras requiere calibración. Primero se entrenó un profesor basado en estado con PPO y después se destiló un alumno visual mediante DAgger. La política knocker del repositorio del juego (`who_is_it_robot/knocker.py`) construye las entradas y ejecuta un ciclo de un solo rostro: desde la pose de reposo, golpear y volver a reposo.

## Capacidades

- Control robótico de manipulación: genera comandos articulares para un brazo SO-101 a 15 Hz.
- Percepción visual multi-cámara: combina vista general, recorte de fóvea a doble resolución y cámara de muñeca.
- Localización de objetivo por máscara: recibe un blob gaussiano (σ ≈ 4,4 px) que indica la cara a derribar.
- Robustez a variaciones de escena: entrenado con cambios de tamaño, color, masa y fricción del tablero, así como desplazamientos de cámara y props.
- Ejecución de un gesto específico: derribar una solapa del tablero "Who Is It?".
- Carga autónoma de metadatos: el módulo TorchScript expone `knockflap.json` con parámetros de despliegue.
- No soporta tool calling, agentes multi-paso, razonamiento simbólico, matemáticas, generación de texto, visión general, audio ni capacidades multilingües.

## Casos de uso

- Demostración de pipeline sim-a-real con SO-101: usar la política como referencia de cómo entrenar en Isaac Lab con PPO y destilar a un alumno visual con DAgger, y desplegar el resultado como TorchScript en CPU.
- Automatización de demostraciones del juego: integrar el knocker en una instalación robótica que juegue la mitad de golpeo del "Who Is It?" mientras un humano o un modelo de lenguaje elige la cara objetivo.
- Banco de pruebas de robustez visual: evaluar cómo se comporta la política ante cambios de iluminación, posición de cámara o presencia de props, aprovechando que no requiere calibración de cámaras.
- Investigación en destilación de políticas: comparar el profesor basado en estado con el alumno visual para estudiar la pérdida de rendimiento en la transferencia.
- Prototipado de control a 15 Hz con acciones articulares escaladas: servir de plantilla para otras tareas de manipulación de un solo gesto con brazos de bajo coste.
- Docencia en robótica de aprendizaje: ejemplo completo y reproducible de observaciones multimodales, metadatos embebidos y carga con `torch.jit.load` sin dependencias pesadas.
- Integración en el repositorio del juego: el script `who_is_it_robot/knocker.py` ya construye las entradas y gestiona el ciclo de reposo-golpe-reposo, lo que facilita el despliegue en una celda existente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de éxito, tasas de derribo ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repo (0,0 GB) y el uso de una ResNet-18 congelada más una cabeza pequeña, es esperable que quepa en GPUs de consumo, aunque no se confirma en la información proporcionada.
- GPU recomendadas: no disponibles. La carga de ejemplo se hace con `map_location="cpu"`, lo que sugiere que la inferencia en CPU es viable a 15 Hz.
- Cabe en GPU de consumo: probablemente sí, pero no confirmado.
- Opciones de despliegue: `torch.jit.load` con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; solo se especifica la frecuencia de control de 15 Hz.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada políticas comparables de la misma categoría (manipulación con SO-101 sobre tablero "Who Is It?"), ni datos de parámetros, contexto o rendimiento de alternativas.

## Limitaciones y advertencias

- Funciona con una sola cara por trayecto y exige que el brazo esté aparcado en su pose de reposo entre caras.
- Un toque descentrado respecto al centro de la cara o sobre una cara ya derribada queda fuera de la distribución de entrenamiento.
- Derriba ocasionalmente una solapa vecina, según reconoce el autor.
- No procesa lenguaje, por lo que no puede interpretar instrucciones textuales; la selección de la cara objetivo debe venir de un sistema externo que genere la máscara.
- No hay información sobre sesgos, alucinación (no aplica en el sentido habitual) ni evaluación de seguridad en entornos reales.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni condiciones adicionales de responsabilidad.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validación comunitaria ni reportes de terceros.
- Los pesos dependen de la versión de PyTorch y de torchvision para la ResNet-18 congelada; conviene fijar versiones en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Artefacts/who-is-it-knocker
- Repositorio del juego (referenciado en la model card): `who_is_it_robot/knocker.py` (no se proporciona URL)
- Entorno de entrenamiento KnockFlap sobre Isaac Lab (no se proporciona URL)
- Artefacts (resultado de búsqueda no relacionado): https://artefacts.mom.fr/
- Artefacts, enciclopedia en línea (resultado de búsqueda no relacionado): https://artefacts.mom.fr/fr/home.php
