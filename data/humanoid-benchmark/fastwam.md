# humanoid-benchmark/fastwam

## Resumen

FastWAM es un modelo de política robótica (visión-lenguaje-acción) desarrollado por el colectivo humanoid-benchmark, orientado a tareas de manipulación con robots humanoides. Se construye sobre una arquitectura de "world action model" de mezcla de transformers: un experto de vídeo basado en Wan2.2-TI2V-5B y un experto de acción de 1,02 mil millones de parámetros, combinados en un único Diffusion Transformer (DiT) que se entrena de extremo a extremo mientras el VAE de Wan2.2 y el codificador de texto T5 permanecen congelados.

El modelo parte de los pesos base de Wan-AI/Wan2.2-TI2V-5B y se afina por imitación sobre tareas del Humanoid Benchmark, con 100 demostraciones por tarea (o el número de episodios indicado en cada caso), batch global de 512 y 4000 pasos de entrenamiento. Se publican checkpoints en los pasos 2000 y 4000 para cada tarea, empaquetados de forma autocontenida para evaluación y despliegue.

Es relevante porque aplica el paradigma de modelos de mundo generativos (predicción conjunta de vídeo y acción) a control de robots humanoides reales (Unitree G1 con manos Inspire y plataforma H2 con manos Sharpa), un campo donde la mayoría de políticas se limitan a acción pura. El repositorio ocupa 1216,4 GB, reflejo de los múltiples checkpoints por tarea y de los pesos del experto de vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-transformers world action model: DiT con experto de vídeo (Wan2.2-TI2V-5B) y experto de acción de 1,02 B |
| Parametros totales | 1,02 B en el experto de acción; total del DiT no disponible (el experto de vídeo parte de Wan2.2-TI2V-5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada de texto vía codificador T5 congelado) |
| Licencia | no disponible |
| Formato de pesos | no disponible (checkpoints con pesos, configuración, estadísticas de normalización y protocol.json; formato de fichero no especificado) |

## Arquitectura y entrenamiento

FastWAM es un modelo de mundo de acción ("world action model") con arquitectura de mezcla de transformers. Combina un experto de vídeo derivado de Wan2.2-TI2V-5B con un experto de acción de 1,02 mil millones de parámetros dentro de un único DiT. Durante el ajuste fino se entrena la totalidad del DiT (experto de vídeo y experto de acción), mientras que el VAE de Wan2.2 y el codificador de texto T5 se mantienen congelados. Los pesos base provienen de Wan-AI/Wan2.2-TI2V-5B y el código adaptador corresponde al upstream github.com/yuantianyuan01/FastWAM en el commit 7faa711.

El entrenamiento es por imitación sobre tareas del Humanoid Benchmark, con 100 demostraciones por tarea (salvo tareas con recuento explícito, como A10 v3 con 148 episodios, A3 v4 con 125 o B1 con 115). Se usa batch global de 512 (16 por GPU en 32 GPUs, el mayor que cabe), 4000 pasos y checkpoints en los pasos 2000 y 4000. La aumentación de propiocepción está alineada con la receta GR00T A20. Las entradas del modelo son homogéneas entre todos los modelos del benchmark: estado del G1 de 44 dimensiones (29 ángulos articulares del cuerpo + 6 + 6 valores medidos de manos + 3 de gravedad proyectada) o estado del H2 de 78 dimensiones (75 ángulos articulares + 3 de gravedad proyectada), sin velocidades articulares. Las cámaras son ego view + pecho en el G1 y cabeza + pecho en el H2; FastWAM coloca las vistas lado a lado en un único fotograma, igual que Delta Flow y DiT4DiT.

## Capacidades

- Control robótico por imitación: genera acciones motoras para brazos y manos de humanoides a partir de observaciones visuales y de propiocepción.
- Manipulación diestra: tareas de agarre, vertido, desenroscado, inserción y empuje con manos Inspire y Sharpa.
- Percepción visual multi-cámara: procesa vistas ego y de pecho (G1) o cabeza y pecho (H2) combinadas en un solo fotograma.
- Modelado de mundo: el experto de vídeo predice la evolución visual junto con la acción, lo que aporta una señal generativa conjunta.
- Condicionamiento por lenguaje: el codificador T5 congelado permite condicionar la política mediante instrucciones textuales.
- Generalización entre plataformas: checkpoints para Unitree G1 (manos Inspire) y H2 (manos Sharpa).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en el sentido de agentes de software; el modelo ejecuta políticas de control, no razonamiento simbólico.
- Capacidades multilingües: no disponible.

## Casos de uso

- Recogida y depósito de objetos en contenedores (tarea B6): el modelo aprende a coger un barril de fichas, pisar el pedal de un cubo y soltarlo, usando las vistas ego y de pecho del G1 para localizar el objeto y coordinar mano y pie.
- Limpieza de superficies (tarea B8): limpiar la mesa con un bloque plano sujeto en la mano derecha, aprovechando la predicción visual del experto de vídeo para mantener el contacto con la superficie.
- Manipulación de ropa (tareas B7): retirar una prenda de un soporte o percha y depositarla en un cesto, una tarea de deformables donde la señal de vídeo ayuda a modelar la evolución del tejido.
- Tareas de apertura y cierre de puertas y armarios (A3, A7, C6): abrir la nevera, cerrar un armario o abrir la puerta del baño y transportar un objeto, con políticas entrenadas para cada tarea concreta.
- Vertido de líquidos (A18): verter agua de una jarra a un vaso con la plataforma H2, donde la predicción visual del resultado permite ajustar la inclinación.
- Desenroscado e inserción fina (A17, A14): desenroscar un tapón o insertar y enroscar una bombilla hasta que se encienda, tareas que requieren control fino de la mano.
- Empuje de objetos grandes (A10, B5): empujar un carro de plataforma o una silla, incluyendo el arranque desde parado justo delante de la silla, útil para logística en interiores.
- Transferencia de carga (A20): trasladar un cesto entre ubicaciones, un caso representativo de manipulación de objetos voluminosos con ambas manos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la configuración de entrenamiento (batch global 512, 4000 pasos, checkpoints en 2000 y 4000) y las tareas, pero no incluye tasas de éxito ni métricas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El experto de acción tiene 1,02 B de parámetros, pero el DiT incluye además el experto de vídeo de Wan2.2-TI2V-5B; el coste conjunto no se especifica.
- GPU recomendadas: el entrenamiento se realizó con 32 GPUs y 16 muestras por GPU (batch global 512); el modelo de referencia Wan2.2-TI2V-5B sugiere GPUs de datacenter (A100/H100). No se detalla el modelo exacto de GPU empleado.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: el repositorio incluye código adaptador de entrenamiento e inferencia en `code/` con `code/VERSIONS.json` (commits upstream y versiones de paquetes); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastWAM | 1,02 B (experto de acción) + experto de vídeo Wan2.2-TI2V-5B | no disponible | World action model (vídeo + acción) | no disponible | Hugging Face (humanoid-benchmark/fastwam) |
| GR00T (receta A20) | no disponible | no disponible | Política VLA para humanoides | no disponible | Referenciado como receta de aumentación en la model card |
| pi0.5 | no disponible | no disponible | Política VLA | no disponible | Referenciado en el protocolo del benchmark (batch 256) |
| Delta Flow | no disponible | no disponible | Política con vistas en un solo fotograma | no disponible | Referenciado en el protocolo del benchmark (batch 256) |
| DiT4DiT | no disponible | no disponible | Política basada en DiT | no disponible | Referenciado en el protocolo del benchmark (batch 64) |

Los modelos comparables aparecen mencionados en la model card como parte del protocolo del Humanoid Benchmark (batch global 256 para GR00T, pi0.5, Delta Flow y ACT; 512 para Psi-Zero; 64 para DiT4DiT), pero no se aportan sus especificaciones completas ni resultados comparativos.

## Limitaciones y advertencias

- Especialización por tarea: cada checkpoint está entrenado para una tarea concreta con unas 100 demostraciones; no es un modelo generalista y no se documenta transferencia entre tareas.
- Dependencia de la plataforma: los checkpoints están ligados a configuraciones específicas de robot (G1 con manos Inspire, H2 con manos Sharpa) y a sus dimensiones de estado (44-D y 78-D).
- Sin datos de rendimiento: no se publican tasas de éxito ni comparativas, por lo que no es posible evaluar la calidad de las políticas a partir de la información disponible.
- Licencia no especificada: al no indicarse licencia, el uso comercial queda sin marco claro y requiere consulta con el autor.
- Idiomas no disponibles: aunque hay un codificador T5, no se documenta qué idiomas acepta el condicionamiento textual.
- Tamaño del repositorio: 1216,4 GB, lo que implica requisitos de almacenamiento considerables para descargar todos los checkpoints.
- Riesgo de alucinación visual: al tratarse de un modelo generativo de vídeo, las predicciones pueden divergir de la realidad en escenarios fuera de la distribución de entrenamiento.
- Sesgos: no disponibles; no se documenta análisis de sesgos.
- Estado del benchmark: el protocolo se actualizó el 2026-11-12 y los checkpoints bajo carpetas `bNNN/` son los recomendados; los checkpoints directamente bajo la carpeta de tarea son de una ronda anterior y se conservan solo como referencia.

## Enlaces

- Hugging Face: https://huggingface.co/humanoid-benchmark/fastwam
- Repositorio upstream de FastWAM: https://github.com/yuantianyuan01/FastWAM (commit 7faa711)
- Pesos base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
