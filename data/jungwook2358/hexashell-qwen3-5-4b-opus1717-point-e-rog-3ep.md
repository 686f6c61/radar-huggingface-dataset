# jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Point-E-ROG-3ep

## Resumen

HexaShell-Qwen3.5-4B-Opus1717-Point-E-ROG-3ep es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario jungwook2358 bajo el proyecto HexaShell y orientado a robótica manipulativa. El modelo actúa como el rol "Point E-ROG" de un pipeline de generación y validación de acciones robóticas: predice candidatos medidos y residuales (o un escalar simple) a partir de una tabla desordenada de mediciones de objetos visibles, y genera fragmentos de Python que se sustituyen en una plantilla antes de ejecutarse en un simulador.

El ajuste se ha realizado sobre 1.717 pares de tarea y semilla extraídos de LIBERO (una colección de benchmarks de manipulación robótica), con 11.268 ejemplos por época y 1.059 actualizaciones de optimizador en 3 épocas, partiendo del modelo base con el codificador de visión y el merger congelados. El resultado es un modelo de aproximadamente 4.539 millones de parámetros con capacidad de entrada imagen-texto y salida textual estructurada.

Su relevancia es acotada y de nicho: no es un asistente generalista, sino un componente especializado dentro de un sistema de planeación robótica que debe combinarse con el modelo hermano Code-E-3ep y validarse en simulación. La licencia Apache 2.0 y el formato safetensors lo hacen técnicamente desplegable, pero el modelo no cuenta con descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B), ajuste fino supervisado con codificador de visión y merger congelados |
| Parametros totales | 4.539.265.536 (4,54 mil millones) |
| Parametros activos | No disponible (no se indica arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el repositorio contiene pesos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), con processor incluido |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Modelo base | Qwen/Qwen3.5-4B (revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) |
| Tamano del repositorio | 9,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen3.5-4B, que procesa entradas de imagen y texto y produce salida textual. En este ajuste se han congelado el codificador de visión y el merger, de modo que las representaciones visuales no se actualizan durante el entrenamiento; sólo se ajustan las capas de lenguaje para la tarea de predicción de coordenadas y residuales geométricos. La salida del modelo se integra en una plantilla de código Python que debe completarse y validarse antes de ejecutarla en un simulador.

El corpus de entrenamiento consta de 1.717 pares exitosos de tarea y semilla procedentes de la colección original LIBERO. Este rol concreto se entrenó con 11.268 ejemplos por época, tamaño de lote global de 32 (con un último lote parcial) y 1.059 actualizaciones de optimizador repartidas en 3 épocas. El corpus incluye 66 episodios con índices de estado inicial 25 o 26, y el autor advierte explícitamente que cualquier comparación debe interpretarse en el contexto de las tareas y entornos evaluados. No se menciona el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Predicción de coordenadas geométricas a partir de mediciones visibles: selecciona un candidato medido según objeto, relación y geometría del gripper y emite pares XY (Rindex|dx e Y|dy en metros relativos al centro) o valores de altura (Cindex|dz desde el centro o Tindex|dz desde la parte superior).
- Generación de escalares simples para valores no "grounded": desplazamientos, ángulos y píxeles.
- Reconstrucción de geometría: el modelo asume la reconstrucción de XY a partir de R e Y, y de Z a partir de C o T, antes de ejecutar el código Python.
- Formato de salida estructurado: cada predicción termina con la etiqueta `<NUM>`.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text).
- Integración con un pipeline de dos roles: este modelo (Point E-ROG) se empareja con jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Code-E-3ep para la generación de código.
- Soporte de instrucciones de rol mediante plantilla de texto (role instruction) y protocolo de generación específico.
- Tool calling / function calling: no disponible en la información.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (thinking mode): no disponible.

## Casos de uso

- **Predicción de puntos de agarre en simulación robótica**: el modelo selecciona el candidato medido correcto y emite los residuales dx, dy y dz en metros, que luego se sustituyen en la plantilla Python y se validan en el simulador LIBERO antes de cualquier uso en hardware.
- **Generación asistida de código de manipulación**: combinado con HexaShell-Qwen3.5-4B-Opus1717-Code-E-3ep, permite separar la generación de geometría (este modelo) de la generación de código (el modelo hermano), reduciendo la carga de una única llamada y facilitando la depuración por rol.
- **Evaluación de tareas de manipulación en LIBERO**: sirve como componente de un pipeline experimental para reproducir tareas y semillas de la colección LIBERO, incluidos los 66 episodios con índices de estado inicial 25 o 26.
- **Investigación en ajuste fino multimodal para robótica**: el modelo documenta una receta concreta de SFT con codificador de visión congelado y 3 épocas sobre 1.717 pares de tarea; es un punto de partida reproducible para experimentos similares.
- **Validación de protocolos de salida estructurada**: el requisito de terminar cada predicción con `<NUM>` y de usar índices locales a la lista de candidatos lo convierte en un banco de pruebas para parsers de salida restringida.
- **Prototipado de reconstrucción geométrica**: permite probar la reconstrucción de XY desde R e Y y de Z desde C o T en un entorno controlado antes de portar la lógica a un sistema real.
- **Análisis de sensibilidad a índices de estado inicial**: al conocer que el corpus incluye episodios con índices 25 y 26, se puede diseñar un experimento que compare el rendimiento del modelo en esas condiciones frente a otras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 4,54 mil millones de parámetros en BF16, el modelo requiere aproximadamente 9,1 GB solo para los pesos, más el overhead de activaciones y caché KV; se estima un mínimo práctico de 12-16 GB en BF16. En cuantización de 8 bits bajaría a unos 5-6 GB y en 4 bits a unos 3-4 GB, aunque la model card no documenta cuantizaciones oficiales.
- **GPU recomendadas**: A100 40/80 GB, H100, L40S o RTX 4090 para inferencia en BF16 sin cuantizar. Para cuantización a 8 o 4 bits, tarjetas consumer de 8-12 GB podrían ser suficientes, si bien no hay datos oficiales que lo confirmen.
- **Cabe en GPU consumer**: en BF16 es ajustado en tarjetas de 16 GB (por ejemplo, RTX 4080/4090) y no cabe en tarjetas de 8 GB sin cuantización. No hay datos publicados sobre el comportamiento en cuantización.
- **Opciones de despliegue**: el repositorio incluye pesos safetensors y processor, por lo que es compatible con `transformers`. vLLM, llama.cpp, Ollama y TGI no están confirmados como soportados en la información disponible; llama.cpp y Ollama requerirían una conversión a GGUF no documentada.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus1717-Point-E-ROG-3ep | 4,54 mil millones | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4 mil millones (aprox.) | No disponible | Apache 2.0 | Hugging Face |
| jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Code-E-3ep (rol hermano) | No disponible | No disponible | No disponible | Hugging Face |

La comparación con modelos generalistas de 4B no resulta directa porque este ajuste está especializado en una tarea de predicción geométrica con protocolo propio. El base Qwen3.5-4B comparte arquitectura pero no ha sido ajustado para la tarea LIBERO, y el modelo hermano Code-E-3ep cubre el rol complementario de generación de código. No se dispone de benchmarks que permitan comparar el rendimiento entre ellos.

## Limitaciones y advertencias

- **Sesgos y dominio limitado**: el entrenamiento se ha hecho únicamente sobre 1.717 pares de tarea y semilla de LIBERO; el modelo está especializado en ese dominio y no se documenta su comportamiento fuera de él.
- **Riesgo de alucinación**: el modelo emite coordenadas y residuales; cualquier valor generado debe validarse en el simulador antes de ejecutarse, tal como advierte el autor ("validate the fully substituted Python before execution in the simulator").
- **Restricciones de protocolo**: cada predicción debe terminar con `<NUM>`, los índices son locales a la lista de candidatos y pueden cambiar, y los tags semánticos deben descartarse. Saltarse estas reglas produce salidas inválidas.
- **Dependencia de un pipeline de dos modelos**: este rol debe combinarse con el modelo Code-E-3ep; usarlo de forma aislada no produce el código completo.
- **Índices de estado inicial específicos**: la inclusión de 66 episodios con índices 25 o 26 implica que las comparativas deben contextualizarse por tarea y entorno.
- **Idiomas y contexto no declarados**: no se ha documentado el soporte multilingüe ni la longitud de contexto.
- **Licencia**: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad en producción y recomienda validación en simulación antes de usar hardware físico.
- **Adopción nula**: 0 descargas y 0 likes en el Hub en la fecha de creación; no hay evidencia externa de uso ni validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Point-E-ROG-3ep
- Modelo hermano (Code-E-3ep): https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Code-E-3ep
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Colección LIBERO: no disponible enlace en la información suministrada
- Paper / blog / demo: no disponible
