# cagataydev/microduck-sock-models

## Resumen

MicroDuck Sock Models es un paquete de modelos de simulación para robótica publicado por el usuario cagataydev en Hugging Face, orientado al reto "MicroDuck Sock Challenge". El repositorio agrupa 14 modelos de simulación en formato ONNX (más un visor 3D en HTML y un cliente Python) que controlan un robot tipo pico articulado para manipular una tira de tela de 60 mm en un entorno de física simulado con MuJoCo y Newton. No es un modelo de lenguaje: es un conjunto de políticas de control motor entrenadas para simulación, con 15 articulaciones controladas a 50 Hz en el caso de los modelos de cuerpo completo.

El pack incluye diez kits de cuerpo completo (Cradle, Pivot, Range, Sight, Trim, Loft, Tender, Furl, Ease, Unfold) y catorce referencias de simulación para el panel de control (Range, Sight, Pivot, Trim, Loft, Tender, Unfold, Ease, Furl, Bow, Arc, Edge, Keel, Single), con duraciones de episodio entre 4 y 12,08 segundos. El autor advierte explícitamente de que ningún modelo ha superado las pruebas detalladas de mandíbula y recuperación necesarias para una prueba física, y de que los grafos ONNX no deben renombrarse a `policy.onnx` ni ejecutarse sobre hardware real.

Su relevancia es limitada fuera del ámbito del reto: se trata de un artefacto de investigación y demostración para simulación de manipulación textil, sin licencia declarada, sin idiomas ni benchmarks publicados, y con un tamaño de repositorio de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política de control motor exportada a ONNX (arquitectura interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (grafos de simulación); parámetros de lane en formato microduck-sock-v1 |

## Arquitectura y entrenamiento

Los modelos son políticas de control para un robot con pico articulado que operan en simulación física. Los grafos de cuerpo completo controlan 15 articulaciones, incluida la del pico, a una frecuencia de 50 Hz. Cada kit incluye un clip de prueba y una comprobación de reproducción offline. Los modelos de "lane" (Pivot, Sight, Range, Trim, Unfold, Loft, Tender, Furl, Ease) comparten cámara, puerta de comandos, red de cuerpo y lógica de retorno de simulación del simulador público, y cada carpeta de lane contiene un archivo de parámetros acotado en formato microduck-sock-v1.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento, ni sobre si se emplearon técnicas de RL, imitación o ajuste fino. El autor menciona pruebas de humo sobre un arranque concreto (tira centrada de 60 mm a 65 mm de la línea del dedo, semilla 1015108): los nueve modelos de lane tocaron la carcasa inferior de la cabeza con contactos detallados de mandíbula, y ocho de nueve tuvieron una sujeción revisada con almohadillas simplificadas; ninguno produjo un ciclo completo en ese arranque. Cradle alcanzó una transición estable de pie en 128 de 128 arranques CAD cercanos al centro, con cero sujeciones verificadas y cero ciclos limpios.

## Capacidades

- Control motor simulado de un robot con pico articulado de 15 articulaciones a 50 Hz.
- Manipulación de una tira de tela de 60 mm en entorno de física simulado (MuJoCo / Newton).
- Reproducción offline de episodios mediante el visor `studio.html` incluido en el paquete.
- Cambio entre mandíbulas detalladas y almohadillas divididas en el visor.
- Exploración del acercamiento y salto al primer contacto del cuerpo.
- Carga de ejecuciones descargadas del Space o de grabaciones nuevas mediante el cliente Python incluido.
- Modelos de lane con parámetros acotados seleccionables en el Space (opción Candidate → Run trial).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión ni tool calling: no es un modelo de lenguaje.

## Casos de uso

- Investigación en manipulación textil simulada: usar los grafos ONNX en MuJoCo o Newton para estudiar estrategias de agarre de una tira de 60 mm sin riesgo de dañar hardware físico.
- Evaluación de políticas de control en simulación: comparar los modelos de lane (Pivot, Sight, Range, etc.) sobre el mismo arranque y semilla para analizar diferencias en las decisiones de liberación.
- Reproducción y depuración de episodios: abrir `studio.html` en un navegador de escritorio para revisar el acercamiento, el contacto inicial y las transiciones de postura de cada modelo sin conexión.
- Análisis de contacto mandíbula-objeto: alternar entre mandíbulas detalladas y almohadillas simplificadas en el visor para comparar supuestos de contacto distintos sobre el mismo episodio.
- Docencia y demostración de robótica simulada: emplear el paquete y el visor offline como material didáctico sobre control de articulaciones y física de contacto.
- Integración en pipelines de simulación: cargar los grafos ONNX desde el cliente Python incluido para generar grabaciones y ejecutar comprobaciones de retorno de simulación de forma automatizada.
- Pruebas de humo de arranque: replicar el arranque con tira centrada a 65 mm de la línea del dedo y semilla 1015108 para verificar que los modelos tocan la carcasa inferior antes de cualquier experimento adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos cuantitativos aportados por el autor son pruebas de humo sobre un arranque concreto:

| Prueba | Resultado |
|---|---|
| Contacto con carcasa inferior (9 modelos de lane, arranque semilla 1015108) | 9 de 9 con contactos detallados de mandíbula |
| Sujeción revisada con almohadillas simplificadas | 8 de 9 |
| Ciclo completo en ese arranque | 0 de 9 |
| Cradle: transición estable de pie en 128 arranques CAD cercanos al centro | 128 de 128 |
| Cradle: sujeciones verificadas / ciclos limpios | 0 / 0 |
| Cradle: retención de la tira durante un segundo en un inicio de entrenamiento | Conseguida, pero falló la liberación |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,1 GB, por lo que el paquete completo cabe con holgura en cualquier GPU de consumo y probablemente en CPU.
- GPU recomendadas: no disponible. Al tratarse de grafos ONNX de control a 50 Hz, no se especifican requisitos de GPU.
- Cabe en GPU de consumo: sí, por el tamaño del paquete (0,1 GB), aunque no se detallan modelos concretos.
- Opciones de despliegue: ejecución en el Space de Hugging Face (versión completa y versión full-body), visor offline `studio.html` en navegador de escritorio y cliente Python incluido en el paquete. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponible. Se conoce la frecuencia de control de 50 Hz para los grafos de cuerpo completo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un paquete de políticas de simulación específico de un reto concreto, sin alternativas identificadas en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MicroDuck Sock Models | no disponible | no aplica | pruebas de humo sin ciclo completo | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor advierte explícitamente de que ningún modelo del paquete ha superado las pruebas detalladas de mandíbula y recuperación necesarias para una prueba física: mantener el movimiento deshabilitado.
- Los grafos ONNX no son políticas de motor para el panel de control; nunca deben renombrarse a `policy.onnx`.
- El paquete es una descarga para ordenador: buscar el ID del bundle en "Find moves" provoca un error de manifiesto ausente. Deben usarse los repositorios individuales.
- Los modelos del panel ejecutan un ensayo de pie solo de mandíbula: no hay recogida, locomoción ni transferencia a cesta en esos grafos. Mantener los controles deshabilitados y usar Simulate; Run now puede activar hardware.
- Las trazas de ensayo no establecen un agarre ni predicen el equilibrio de un robot que se estira.
- Arc, Bow y Edge comparten el mismo perfil de mandíbula en sus ejemplos seleccionados; sus distintas decisiones de liberación residen en los archivos de simulación.
- Las dos revisiones de contacto (mandíbulas detalladas y almohadillas simplificadas) miden supuestos de contacto distintos y son pruebas de humo, no estimaciones de rendimiento.
- Licencia no declarada: no se puede asumir uso comercial.
- Sin idiomas ni benchmarks publicados; el repositorio registra 0 descargas y 0 likes en el momento de la consulta.
- La versión anterior de tres segundos de `microduck-sock-jaw-check` puede saltarse la apertura si la boca está inicialmente a más de 4°; se recomienda la versión 2 de cuatro segundos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cagataydev/microduck-sock-models
- Descarga del paquete completo (14 modelos y visor 3D): https://huggingface.co/cagataydev/microduck-sock-models/resolve/main/MicroDuck-Sock-Models.zip?download=true
- Space del reto: https://cagataydev-microduck-sock-challenge.hf.space/?open=kit&policy=range
- Guía de entrenamiento: https://huggingface.co/cagataydev/microduck-sock-training-guide
- Space de cuerpo completo: https://cagataydev-microduck-sock-challenge.hf.space/full-body/
- Descarga de los diez kits de cuerpo completo: https://huggingface.co/cagataydev/microduck-sock-models/resolve/main/full-body/MicroDuck-Full-Body.zip?download=true
- Modelos de cuerpo completo: https://huggingface.co/cagataydev/microduck-sock-body-cradle · https://huggingface.co/cagataydev/microduck-sock-body-pivot · https://huggingface.co/cagataydev/microduck-sock-body-range · https://huggingface.co/cagataydev/microduck-sock-body-sight · https://huggingface.co/cagataydev/microduck-sock-body-trim · https://huggingface.co/cagataydev/microduck-sock-body-loft · https://huggingface.co/cagataydev/microduck-sock-body-tender · https://huggingface.co/cagataydev/microduck-sock-body-furl · https://huggingface.co/cagataydev/microduck-sock-body-ease · https://huggingface.co/cagataydev/microduck-sock-body-unfold
- Modelo de comprobación de mandíbula: https://huggingface.co/cagataydev/microduck-sock-jaw-check
- Modelos de lane: https://huggingface.co/cagataydev/microduck-sock-range · https://huggingface.co/cagataydev/microduck-sock-sight · https://huggingface.co/cagataydev/microduck-sock-pivot · https://huggingface.co/cagataydev/microduck-sock-trim · https://huggingface.co/cagataydev/microduck-sock-loft · https://huggingface.co/cagataydev/microduck-sock-tender · https://huggingface.co/cagataydev/microduck-sock-unfold · https://huggingface.co/cagataydev/microduck-sock-ease · https://huggingface.co/cagataydev/microduck-sock-furl · https://huggingface.co/cagataydev/microduck-sock-bow · https://huggingface.co/cagataydev/microduck-sock-arc · https://huggingface.co/cagataydev/microduck-sock-edge · https://huggingface.co/cagataydev/microduck-sock-keel · https://huggingface.co/cagataydev/microduck-sock-single
