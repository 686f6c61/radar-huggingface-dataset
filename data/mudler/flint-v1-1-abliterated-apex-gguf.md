# mudler/Flint-v1.1-abliterated-APEX-GGUF

## Resumen

Flint-v1.1-abliterated-APEX-GGUF es una coleccion de cuantizaciones GGUF del modelo Flint v1.1 abliterado, un Mixture-of-Experts (MoE) de 39.800 millones de parametros totales y aproximadamente 2.500 millones de parametros activos por token, desarrollado originalmente por Recursive (RecursiveSI) y modificado por orcarouter para eliminar el comportamiento de rechazo (abliteration). Las cuantizaciones las produce el equipo de LocalAI, liderado por mudler, mediante la tecnica APEX (Adaptive Precision for EXpert Models), que asigna distinta precision a cada tensor segun su rol y posicion en la red.

El modelo esta disenado especificamente para agentes de programacion (coding agents), con una ventana de contexto de 262.144 tokens y un modo de razonamiento previo a la respuesta. La relevancia de esta publicacion radica en que permite ejecutar un MoE de casi 40.000 millones de parametros en hardware de consumo gracias a la compresion selectiva de los expertos enrutados, que son la mayor parte de los pesos pero solo activan una fraccion por token.

Es importante senalar que el autor declara explicitamente que se trata de un "preview sin evaluar": no se han realizado mediciones de perplejidad, divergencia KL ni benchmarks sobre estos ficheros. La unica validacion es un smoke test con un prompt corto sobre dispersion atmosferica para comprobar que los ficheros cargan y generan texto coherente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion de ventana deslizante e hibrida |
| Parametros totales | 39.785.287.456 (~39,8 B) |
| Parametros activos | ~2,5 B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_XS, Q5_K, Q4_K, Q3_K, IQ2_S, IQ2_XXS (variantes con y sin imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); pesos originales en BF16 |

## Arquitectura y entrenamiento

Flint 1.1 es un transformer MoE de 49 capas. Las dos primeras capas son densas y el resto contienen 256 expertos enrutados con 6 activos por token, mas un experto compartido. La mayoria de las capas de atencion emplean ventana deslizante, intercalando una capa de atencion completa a intervalos regulares para preservar el contexto global. El modelo razona antes de responder, por lo que requiere un limite de tokens generoso para aprovechar su modo de pensamiento.

La tecnica APEX, aplicada en estas cuantizaciones, explota la estructura del MoE: los expertos enrutados concentran la mayor parte de los pesos pero solo unos pocos se activan por token, de modo que toleran menor precision. APEX mantiene mayor precision en las capas primera y ultima, comprime mas agresivamente las capas intermedias, conserva el experto compartido en alta precision y aplica el mismo gradiente a la atencion. Las variantes con prefijo `I-` usan cuantizacion guiada por imatrix.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La variante abliterated fue publicada por orcarouter como modificacion de terceros de RecursiveSI/flint-v1.1; el equipo de LocalAI solo cuantizo y no realizo ni evaluo la modificacion subyacente.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento previo a la respuesta.
- Programacion y asistencia a agentes de codigo, proposito principal declarado del modelo.
- Capacidad de razonamiento extendido gracias a los 262.144 tokens de contexto.
- Soporte de plantillas de chat mediante `--jinja` en llama.cpp.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Capacidades multilingues: no disponible (los idiomas no estan declarados en la ficha).
- Tool calling / function calling: no confirmado en la informacion disponible.
- Vision, audio: no disponible.

## Casos de uso

- Agentes de programacion autonoma: el modelo puede mantener tareas de refactorizacion o depuracion multi-paso apoyandose en su ventana de 262.144 tokens y su modo de razonamiento previo, lo que permite analizar repositorios completos en una sola sesion.
- Asistente de codigo en IDE o CLI: integrable mediante llama.cpp o LocalAI, ofrece generacion y explicacion de codigo con contexto amplio para proyectos medianos.
- Analisis de bases de codigo extensas: la ventana de contexto permite cargar multiples ficheros y trazar dependencias entre modulos sin truncar.
- Despliegue local en estaciones de trabajo: las variantes Compact, Mini y Nano (12,4-18,5 GB) permiten ejecutar el modelo en equipos con 16-24 GB de VRAM o memoria unificada, sin depender de la nube.
- Prototipado de pipelines de agentes: la compatibilidad con endpoints y con LocalAI facilita montar servicios de inferencia autoalojados para pruebas de agentes.
- Investigacion sobre abliteration: util para estudiar el comportamiento de modelos sin rechazo en entornos controlados de evaluacion de sesgos y seguridad.
- Servicio de generacion de texto autoalojado: con la variante Balanced (28,6 GB) se obtiene un equilibrio entre calidad y huella de memoria para despliegues en servidores con una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se han ejecutado mediciones de perplejidad, divergencia KL ni benchmarks sobre estos ficheros, y que la unica prueba realizada es un smoke test de coherencia con un prompt corto.

## Requisitos de hardware

- VRAM estimada segun variante (tamano del fichero GGUF): Nano 12,42 GB; Mini 14,84 GB; Compact 18,47 GB; Quality 24,99 GB; Balanced 28,60 GB.
- Para cargar completamente en GPU se necesita VRAM igual o superior al tamano del fichero mas el overhead de contexto KV; con 262.144 tokens de contexto el coste de KV cache es significativo y conviene reducirlo en configuraciones ajustadas.
- GPU recomendadas: H100/H200 o A100 para despliegues con contexto completo; RTX 4090 (24 GB) para variantes Compact o Quality con contexto moderado; RTX 3090/4080 para variantes Mini o Nano.
- Cabe en GPU de consumo: si, las variantes Nano, Mini y Compact en tarjetas de 16-24 GB; Quality y Balanced requieren 24-32 GB o descarga parcial a CPU.
- El autor dispone de una NVIDIA DGX Spark (122 GB de memoria unificada) para pruebas de MoE de 30-50 B.
- Opciones de despliegue: llama.cpp (build b11803 o superior), llama-server, LocalAI 5.1.1 o superior, y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Flint-v1.1-abliterated APEX (este) | ~39,8 B | ~2,5 B | 262.144 | Apache 2.0 | GGUF |
| Flint v1.1 (base, RecursiveSI) | ~39,8 B | ~2,5 B | 262.144 | Apache 2.0 | BF16 / safetensors |
| orcarouter/Flint-v1.1-abliterated | ~39,8 B | ~2,5 B | 262.144 | Apache 2.0 | BF16 |

No se dispone de datos de rendimiento comparado con otras familias de modelos en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Preview sin evaluar: no hay perplejidad, KL ni benchmarks; la calidad real de las cuantizaciones no esta medida y los nombres de los tiers (Quality, Balanced, etc.) no implican un ranking de calidad.
- La variante abliterated elimina el comportamiento de rechazo, lo que puede aumentar el riesgo de generar contenido danino o inapropiado; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion inherente a los modelos generativos, no cuantificado en esta publicacion.
- Idiomas soportados no declarados; el rendimiento en castellano no esta verificado.
- El modo de razonamiento previo consume tokens adicionales; con limites de generacion bajos puede producir respuestas truncadas.
- La cuantizacion agresiva de expertos (IQ2_XXS en Nano) puede degradar la coherencia y la capacidad de codigo respecto al modelo BF16.
- El contexto completo de 262.144 tokens exige una KV cache grande; en GPUs de consumo conviene reducirlo.
- Requiere llama.cpp b11803 o superior; versiones anteriores no soportan la arquitectura.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre los ficheros cuantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mudler/Flint-v1.1-abliterated-APEX-GGUF
- Modelo base abliterated: https://huggingface.co/orcarouter/Flint-v1.1-abliterated
- Modelo original Flint v1.1: https://huggingface.co/RecursiveSI/flint-v1.1
- Proyecto APEX: https://github.com/localai-org/apex-quant
- LocalAI: https://github.com/mudler/LocalAI
- Patreon del autor: https://www.patreon.com/cw/mudler
- Buy Me a Coffee: https://www.buymeacoffee.com/mudler
- GitHub Sponsors: https://github.com/sponsors/mudler
