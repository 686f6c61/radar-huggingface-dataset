# gwest-eng/moose-qwen-r3-GGUF

## Resumen

moose-qwen-r3-GGUF es un ajuste fino por LoRA (ronda 3) de Qwen3.5-9B, desarrollado por el usuario gwest-eng, especializado en generar ficheros de entrada para MOOSE (Multiphysics Object-Oriented Simulation Environment), el framework de elementos finitos del Idaho National Laboratory. El modelo recibe una descripción en inglés de un problema físico y devuelve el fichero de entrada completo en sintaxis HIT, listo para ejecutarse en MOOSE.

El modelo cuenta con 8.953.803.264 parámetros (aproximadamente 8,95 mil millones), está cuantizado en GGUF Q6_K (7,4 GB) y se distribuye bajo licencia Apache-2.0. Está pensado para usarse junto con MOOSE Writer, una aplicación de escritorio de chat que proporciona ejemplos resueltos, ejecuta cada fichero generado con MOOSE y devuelve los errores al modelo para repararlos en un bucle de comprobación y corrección.

Su relevancia es acotada pero concreta: no es un modelo de propósito general, sino una herramienta vertical para ingeniería computacional. En problemas de una sola física (conducción y elasticidad en 1D/2D/3D) alcanza 30/30 aciertos en la evaluación del autor, mientras que en problemas acoplados complejos baja a 6/30, lo que delimita con claridad dónde es utilizable y dónde no.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-9B, ajuste fino LoRA fusionado) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8k en el Modelfile de Ollama; 16k en MOOSE Writer |
| Tipos de cuantizacion | GGUF Q6_K (7,4 GB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de aproximadamente 8,95 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino LoRA en su tercera ronda ("r3") con pares de ficheros de entrada de MOOSE y sus descripciones en inglés. Los pesos LoRA se fusionaron con el modelo base y el resultado se cuantizó a Q6_K, generando el fichero GGUF de 7,4 GB publicado en el repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni la presencia de etapas de RLHF o DPO. El autor indica que los ejemplos de entrenamiento derivan de los propios ficheros de entrada de MOOSE, distribuidos bajo LGPL-2.1. El Modelfile de Ollama fija un prompt de sistema que instruye al modelo a responder únicamente con el fichero de entrada completo en sintaxis HIT, con temperatura 0 y contexto de 8k; MOOSE Writer lo ejecuta con contexto de 16k y el modo de razonamiento desactivado (etiquetas think desactivadas).

## Capacidades

- Generación de ficheros de entrada en sintaxis HIT para el framework MOOSE a partir de descripciones de problemas físicos en inglés.
- Modelado de problemas de conducción térmica y elasticidad en 1D, 2D y 3D.
- Problemas de física única con malla proporcionada por el usuario.
- Problemas de dificultad media: expansión térmica, transitorios, pared estratificada y cilindro grueso en coordenadas axisimétricas (RZ).
- Integración en un bucle de comprobación y reparación: el modelo puede recibir mensajes de error de MOOSE y corregir el fichero.
- Conversación multi-turno (etiqueta conversational en el Hub).
- No soporta visión, audio ni otros idiomas distintos del inglés.

## Casos de uso

- Generación asistida de ficheros de entrada para MOOSE: a partir de una descripción textual del problema (geometría, materiales, condiciones de contorno), el modelo produce el fichero HIT completo. Es adecuado para prototipado rápido de simulaciones de conducción o elasticidad en problemas de una sola física.
- Docencia e investigación en elementos finitos: permite a estudiantes obtener un fichero de partida funcional a partir de un enunciado en inglés, que luego revisan y ejecutan con MOOSE para comprobar resultados frente a soluciones analíticas conocidas.
- Integración en MOOSE Writer: el modelo está diseñado para operar dentro de esta aplicación, que aporta ejemplos resueltos, ejecuta el fichero con MOOSE y realimenta los errores. Es el modo de uso previsto y donde el autor reporta las tasas de acierto.
- Automatización de estudios paramétricos sencillos: con temperatura 0 y salida determinista, el modelo puede generar variantes de un mismo fichero cambiando parámetros de material o condiciones de contorno descritos en lenguaje natural.
- Reparación iterativa de ficheros con errores: el bucle comprobación-corrección de MOOSE Writer permite que el modelo corrija errores de sintaxis o de objetos inexistentes a partir del mensaje de error devuelto por el solver.
- Punto de partida para problemas acoplados termo-mecánicos: aunque el rendimiento en la categoría difícil es bajo (6/30), el fichero generado puede servir como esqueleto que un ingeniero completa y depura manualmente.

## Benchmarks y rendimiento

El autor publica una evaluación propia dentro de MOOSE Writer sobre 90 problemas con respuesta exacta, con 4 intentos por problema. Un problema se considera correcto solo si todos los valores solicitados quedan dentro del 1 % (fácil) o del 2 % (medio y difícil).

| Nivel | Descripcion | Correctos |
|---|---|---|
| Facil | Conduccion y elasticidad 1D/2D/3D | 30/30 |
| Medio | Expansion termica, transitorio, pared estratificada, cilindro grueso (RZ) | 21/30 |
| Dificil | Termo-mecanica acoplada, cuerpo rotante, esfera, barra bimaterial, conveccion (RZ) | 6/30 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que, usado en solitario y sin el bucle de comprobación y reparación, la precisión es notablemente inferior.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF Q6_K ocupa 7,4 GB en disco; se necesita además memoria para el contexto (hasta 16k según la configuración de MOOSE Writer) y la caché KV, por lo que conviene disponer de entre 9 y 12 GB de VRAM para una ejecución completamente en GPU.
- GPU recomendadas: tarjetas con 12 GB o más de VRAM, como RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en modelos con al menos 12 GB de VRAM; con menos se puede recurrir a descarga parcial a CPU (offload), a costa de latencia.
- Opciones de despliegue: Ollama (instrucciones oficiales en la model card mediante descarga del GGUF y un Modelfile), llama.cpp y otros motores compatibles con GGUF. El repo indica compatibilidad con endpoints.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| moose-qwen-r3-GGUF | ~8,95 mil millones | 8k-16k | Ajuste fino para MOOSE (elementos finitos) | Apache-2.0 |
| Qwen3.5-9B (base) | ~8,95 mil millones | no disponible | Modelo generalista de propósito múltiple | Apache-2.0 |
| Otros modelos especializados en MOOSE | no disponible | no disponible | no disponible | no disponible |

La comparación directa más pertinente es con su modelo base, Qwen3.5-9B: el ajuste fino sacrifica generalidad a cambio de formato y vocabulario específicos de MOOSE, sin cambiar el tamaño de parámetros ni la licencia. No se ha identificado en la información disponible otro modelo equivalente especializado en generación de ficheros de entrada para MOOSE.

## Limitaciones y advertencias

- Los ficheros generados no están garantizados como correctos: un fichero que se ejecuta sin errores puede estar modelando un problema distinto del solicitado. El autor recomienda revisar cada fichero y contrastar resultados con soluciones conocidas.
- El modelo puede referenciar objetos de MOOSE que no existen, sobre todo para funcionalidades poco representadas en sus datos de entrenamiento.
- Debilidad marcada en la generación de mallas no triviales, en cargas de cuerpo (body forces), en coordenadas esféricas y en la notificación de tensión circunferencial (hoop stress) en coordenadas RZ.
- Rendimiento en problemas acoplados termo-mecánicos: solo 6/30 en la categoría difícil de la evaluación del autor.
- Sin el bucle de comprobación y reparación de MOOSE Writer, la tasa de acierto cae de forma apreciable.
- Idioma: solo inglés; no hay soporte multilingüe declarado.
- Riesgo de alucinación de parámetros de material y de sintaxis HIT plausible pero incorrecta.
- Licencia: Apache-2.0 para los pesos; los ejemplos de entrenamiento derivan de ficheros de MOOSE bajo LGPL-2.1, y el autor lo hace constar como caveat.
- El modelo tiene 0 descargas y 0 likes en el momento de redactar la ficha: no existe validación externa independiente de los resultados publicados.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/gwest-eng/moose-qwen-r3-GGUF
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Aplicación MOOSE Writer (GitHub): https://github.com/Grant-West/moose-writer
- Sitio oficial del framework MOOSE: https://mooseframework.inl.gov
- Descarga directa del fichero GGUF: https://huggingface.co/gwest-eng/moose-qwen-r3-GGUF/resolve/main/moose-qwen-r3-q6_k.gguf
- Descarga del Modelfile: https://huggingface.co/gwest-eng/moose-qwen-r3-GGUF/resolve/main/Modelfile
