# larql/pythia-410m

## Resumen
`larql/pythia-410m` es un contenedor VINDEX3 publicado por el usuario `larql` que empaqueta los pesos F16 sin modificar del modelo `EleutherAI/pythia-410m` (checkpoint final) junto con la estructura del modelo como grafo ejecutable e inspeccionable. No es un modelo nuevo entrenado desde cero: es una recodificación del Pythia-410M original para el runtime LARQL, una herramienta de interpretabilidad e intervención sobre modelos de lenguaje, orientada a la inspección de activaciones y la ejecución de intervenciones (capture e intervenciones LQL).

El interés de este contenedor reside en la herramienta que lo consume, no en una mejora de capacidades respecto al Pythia original: permite ejecutar en CPU (y, desde LARQL v0.8.0, en GPU de Apple mediante `--metal`) el mismo modelo, con un error máximo de log-probabilidad de 7,7e-3 en Metal y 5,9e-3 en CPU para secuencias de hasta 300 tokens. El contenedor requiere LARQL v0.7.0 o superior y está pensado para flujos de trabajo de interpretabilidad y análisis estructural en lugar de despliegues de producción estándar.

Con 410 millones de parámetros, una ventana de contexto de 2.048 tokens (propia de la familia Pythia) y licencia Apache 2.0, este contenedor tiene un público nicho: investigadores y desarrolladores que trabajan con LARQL y quieren inspeccionar o intervenir sobre el grafo del modelo sin exportar manualmente los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención y FFN en paralelo sobre el residual de cada capa; rotación de un cuarto de cada cabeza de atención (Pythia) |
| Parametros totales | aproximadamente 410 millones (heredados de EleutherAI/pythia-410m) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens (heredada de Pythia-410m) |
| Tipos de cuantizacion | Pesos F16 sin modificar; exportación GGUF no soportada (rechazada por LARQL) |
| Idiomas soportados | no disponible en la model card; Pythia se entrenó principalmente en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor VINDEX3 (grafo ejecutable e inspeccionable consumido por LARQL); pesos F16 originales en su interior |

## Arquitectura y entrenamiento
El contenedor reproduce la arquitectura Pythia-410M: un transformer decoder-only de 410 millones de parámetros, con 24 capas y un esquema particular en el que la atención y la red feed-forward se calculan en paralelo sobre el residual de entrada de cada capa, además de rotar un cuarto de cada cabeza de atención. LARQL ejecuta este bloque según esa declaración, de modo que las diferencias respecto a una implementación estándar no provienen del contenedor sino del runtime.

Los pesos del checkpoint final de `EleutherAI/pythia-410m@9879c9b5f8bea9051dcb0e68dff21493d67e9d4f` se incluyen sin modificar y sin nuevo entrenamiento, ajuste fino posterior ni RLHF adicional en este contenedor. La model card no detalla el corpus ni el número de tokens de entrenamiento del modelo base; esa información corresponde a la documentación de EleutherAI y no está reproducida en esta ficha. Las verificaciones y los digests de la recodificación se documentan en el archivo `PROVENANCE.md` del repositorio.

## Capacidades
- Generación de texto autoregresiva como modelo base (completion), sin plantilla de chat.
- Captura de activaciones e intervenciones mediante LQL (*LARQL Query Language*) sobre el grafo del modelo.
- Ejecución en CPU con LARQL v0.7.0 o superior.
- Ejecución en GPU de Apple con `larql run --metal` a partir de LARQL v0.8.0.
- Inspección estructural del modelo como grafo ejecutable.
- No dispone de soporte de chat, tool calling, razonamiento multi-paso ni capacidades de visión o audio documentadas.
- Exportación a GGUF y componer mediante `INSERT` no están soportados en la versión actual.

## Casos de uso
- Investigación en interpretabilidad mecanicista: ejecutar el modelo con LARQL para capturar activaciones por capa y cabeza, y estudiar circuitos o representaciones sin necesidad de reescribir el modelo en un framework distinto.
- Intervenciones experimentales sobre activaciones: aplicar operaciones LQL para modificar estados internos (ablaciones, edición de direcciones) y observar el efecto sobre las log-probabilidades, útil para estudiar cómo cambia la predicción del token siguiente.
- Validación de ruta de ejecución en CPU: comprobar en entornos sin GPU (CI, portátiles, servidores de investigación) que el modelo se ejecuta con un error de log-probabilidad acotado (5,9e-3 en CPU) frente a la referencia.
- Reproducibilidad y auditoría: al incluir los pesos F16 sin modificar y los digests en `PROVENANCE.md`, el contenedor sirve para auditar que el grafo ejecutable corresponde al checkpoint original de EleutherAI.
- Prototipado de herramientas LARQL: como modelo pequeño y rápido de instalar (repo de 0,8 GB), sirve de banco de pruebas para desarrollar extensiones del runtime o consultas LQL antes de escalar a modelos mayores.
- Docencia y experimentación con arquitecturas: al exponer la estructura como grafo inspeccionable, resulta útil para enseñar el funcionamiento de un transformer decoder-only de 410M y ver cómo se ejecuta capa a capa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de fidelidad numérica del runtime LARQL frente a la referencia: un error máximo de log-probabilidad de 7,7e-3 en Apple GPU (`--metal`) y 5,9e-3 en CPU para secuencias de hasta 300 tokens. El modelo no supera la prueba de registro de LARQL `hf-f64-accuracy/2`, por lo que carece de nombre corto en el registro.

## Requisitos de hardware
- Inferencia en CPU: soportada oficialmente y probablemente suficiente para un modelo de 410M en F16; el contenedor no publica requisitos mínimos de RAM, aunque el repositorio ocupa 0,8 GB.
- GPU de Apple: soportada a partir de LARQL v0.8.0 con `larql run --metal`; la model card no especifica qué chips concretos se han probado.
- GPU CUDA (A100, H100, RTX 4090, etc.): no documentada para este runtime; el modelo de 410M cabría sobradamente en cualquier GPU consumer actual, pero el soporte depende de LARQL, no del tamaño.
- Despliegue: solo mediante el runtime LARQL; la exportación a GGUF está rechazada por el propio runtime, por lo que no se puede usar con llama.cpp, Ollama, vLLM ni TGI a partir de este contenedor.
- Latencia y throughput: no publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime compatible | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| larql/pythia-410m | ~410M | 2.048 tokens (heredado) | LARQL >= v0.7.0 | Apache 2.0 | Contenedor VINDEX3 en Hugging Face |
| EleutherAI/pythia-410m | ~410M | 2.048 | transformers, PyTorch, etc. | Apache 2.0 | Checkpoint estándar en Hugging Face |
| Pythia-410M en formato GGUF (conversiones de terceros) | ~410M | 2.048 | llama.cpp, Ollama y derivados | Apache 2.0 del modelo base | Requiere conversión no soportada por LARQL |

La diferencia principal frente a Pythia-410M estándar no es de rendimiento ni de contexto, sino de formato: el contenedor expone el modelo como grafo inspeccionable para LARQL, lo que facilita intervenciones y captura, pero restringe el despliegue a ese runtime.

## Limitaciones y advertencias
- Es un modelo base: completa texto y no tiene plantilla de chat; no debe usarse como asistente conversacional sin un pipeline adicional.
- No supera `hf-f64-accuracy/2` en el registro de LARQL por errores de redondeo en float32 (también presentes en transformers), lo que puede introducir pequeñas discrepancias numéricas en tareas sensibles a log-probabilidades.
- Requiere LARQL v0.7.0 o superior; versiones anteriores no pueden ejecutar el contenedor.
- No soporta exportación a GGUF ni la operación componer `INSERT`.
- No se declaran capacidades multilingües; Pythia se entrenó principalmente en inglés, por lo que el uso en otros idiomas es poco fiable.
- Riesgo de alucinación y sesgos propios de un modelo preentrenado de 410M con corpus no documentado en esta model card; no debe usarse en producción para tareas factuales sin verificación.
- El uso comercial está permitido por la licencia Apache 2.0, pero el comportamiento y la exactitud quedan bajo responsabilidad del usuario y del runtime LARQL.
- El contenedor repacketea los pesos sin modificar; cualquier ajuste fino deberá realizarse sobre el modelo base de EleutherAI y no sobre este formato.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/larql/pythia-410m
- Modelo base: https://huggingface.co/EleutherAI/pythia-410m
- Proyecto VINDEX3: https://vindex3.org
- Repositorio LARQL: https://github.com/chrishayuk/larql
- Procedencia y digests: https://huggingface.co/larql/pythia-410m/blob/main/PROVENANCE.md
- Licencia: https://huggingface.co/larql/pythia-410m/blob/main/LICENSE
