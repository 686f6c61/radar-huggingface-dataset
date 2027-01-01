# misanthropic-ai/Glasswings-0.9

## Resumen

Glasswings-0.9 es una publicacion de Misanthropic AI, etiquetada por sus propios autores como parodia y sin modelo funcional asociado. El repositorio de Hugging Face declara 39.956.004.000.000.000 parametros (39,96 cuatrillones), una ventana de contexto de 0 tokens, 0 tokens de salida maxima y ninguna modalidad de entrada o salida. No existe arquitectura real, datos de entrenamiento ni proceso de inferencia descritos.

El interes de la ficha es practico: sirve para documentar un caso de repositorio satirico dentro del ecosistema de Hugging Face, con tarjeta de modelo que imita el formato de lanzamientos reales, incluye tablas de benchmarks con puntuaciones de 0,0 y recomienda explicitamente no clonar el repositorio. A pesar del tono, el repositorio ocupa 499,5 GB en disco y declara 9.999 fragmentos safetensors, con licencia AGPL-3.0 y etiquetas de `compressed-tensors` y `region:us`.

Para desarrolladores e investigadores, la relevancia esida como advertencia: el nombre y la pinta de ficha tecnica pueden llevar a confundirlo con un lanzamiento real, por lo que conviene verificar la seccion final de la tarjeta, donde se indica que no hay modelo, antes de integrar o descargar nada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la tarjeta no describe ninguna; el propio autor indica que no hay modelo funcional) |
| Parametros totales | 39.956.004.000.000.000 |
| Parametros activos | No disponible (no se indica si es MoE; no hay arquitectura descrita) |
| Longitud de contexto | 0 tokens |
| Tipos de cuantizacion | No disponible (`compressed-tensors` aparece como etiqueta, sin detalles) |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (9.999 fragmentos segun la tarjeta; repo de 499,5 GB) |

## Arquitectura y entrenamiento

La tarjeta no describe arquitectura alguna: no se indica que sea transformer, MoE, SSM ni hibrida, y se afirma explicitamente que el deposito no contiene un modelo funcional. Tampoco hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni procesos de ajuste como RLHF o DPO.

Las unicas referencias tecnicas son dos articulos citados en la seccion "Related work": *Scaling Laws for Neural Language Models* (Kaplan et al., arXiv:2001.08361) y *Training Compute-Optimal Large Language Models* (Hoffmann et al., arXiv:2203.15556). La propia tarjeta hace un uso humoristico de ambos ("escalamos los parametros" y "hemos tomado nota de sus recomendaciones"), sin asociarlos a ningun procedimiento real. No se documenta ninguna innovacion tecnica como decodificacion especulativa, atencion lineal ni modos de razonamiento.

## Capacidades

- Generacion de texto: no disponible. La tarjeta indica 0 tokens de salida maxima y 0 tokens de contexto.
- Razonamiento, codigo y matematicas: no disponible. Los benchmarks de tarea puntuan 0,0.
- Vision, audio u otras modalidades: no disponibles. Se declara "Input and output modalities: none".
- Soporte de tool calling / function calling: no disponible; el benchmark "HLE-Full with tools" puntua 0,0.
- Soporte de agentes y razonamiento multi-paso: no disponible; los benchmarks de terminal y automatizacion puntuan 0,0.
- Capacidades multilingues: no disponibles; no se listan idiomas.
- Modo de razonamiento o etiquetas think: no disponible.
- Ejecucion: el ejemplo de inicio rapido es `model = None` y la tarjeta indica que el modelo no se puede ejecutar.

## Casos de uso

- Auditoria de repositorios en Hugging Face: usar esta ficha como plantilla para detectar tarjetas de modelo que imitan fichas de lanzamiento real con tablas de benchmarks y requisitos de hardware. Es adecuado porque la propia tarjeta declara al final que es una parodia y que no hay modelo funcional.
- Gestion de cuotas de almacenamiento en organizaciones: identificar repositorios que declaran cientos de GB o petabytes de pesos sin contenido util para priorizar limpiezas. El repo ocupa 499,5 GB y la tarjeta menciona 5 PB de fragmentos; conviene verificar antes de clonar.
- Formacion sobre licencias de modelos: ilustrar como un repositorio con licencia AGPL-3.0 puede aparecer en una ficha aparentemente tecnica y por que ese dato no debe confundirse con una autorizacion de uso sobre un modelo real, que no existe.
- Documentacion de benchmarking honesto: exponer el problema de comparar puntuaciones de modelos que no las han publicado (los ceros de la tarjeta) frente a resultados ajenos citados de terceros (Claude, Kimi). Sirve de caso practico sobre trazabilidad de metricas.
- Analisis de seguridad de la cadena de suministro: revisar el apartado de "Safety" de la tarjeta, donde se declaran resultados como resistencia a jailbreak del 100% y ausencia de intentos de copia de pesos, y contrastarlo con la ausencia total de entorno de ejecucion.
- Referencia conceptual sobre escalado de parametros: primero como critica de la ley de escalado de Kaplan et al. y de la recomendacion de calculo optimo de Hoffmann et al.; util en discusiones sobre por que el tamanio de parametros sin datos ni arquitectura no implica ninguna capacidad.

## Benchmarks y rendimiento

La tarjeta publica una tabla comparativa. Las cifras de Claude Opus 5.6, Claude Fable 5.2 y Kimi K3.1 Pro las reportan sus respectivos desarrolladores en sus propios ajustes; los ceros marcan resultados no reportados.

| Benchmark | Glasswings-0.9 | Claude Opus 5.6 | Claude Fable 5.2 | Kimi K3.1 Pro | my-grandma-stinks |
|---|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 0,0 | 73,0 | 68,0 | 0 | 0,0 |
| Terminal-Bench 4.0 | 0,0 | 0 | 0 | 65,7 | 0,0 |
| Terminal-Bench-Science 0.1 | 0,0 | 79,3 | 74,6 | 38,1 | 0,0 |
| FrontierCode 2.0 | 0,0 | 57,6 | 50,2 | 0 | 0,0 |
| AutomationBench 1.5 | 0,0 | 63,0 | 45,0 | 0 | 0,0 |
| DeepSWE v1.1 | 0,0 | 0 | 0 | 75,5 | 0,0 |
| HLE-Full with tools | 0,0 | 0 | 0 | 70,0 | 0,0 |
| Being Cool On HF | 30,1 | 0 | 0 | 0,0021 | 29,80 |
| Being Huge On The Hub | 101,0 | 0 | 0 | 0 | 100,0 |

"Being Cool On HF" es una metrica interna de la tarjeta, definida como 30,1 multiplicado por el numero de parametros del modelo y dividido por el de Glasswings-0.9. "Being Huge On The Hub" procede del repositorio my-grandma-stinks y se escala aqui por numero de parametros. Ninguna de las dos corresponde a una tarea evaluable.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La tarjeta declara "GPU: none" y que el modelo no se puede ejecutar.
- GPU recomendadas: ninguna. La tarjeta no propone aceleradores denominators.
- GPU de consumo: no disponible; el modelo no puede cargarse ni cuantizarse por falta de arquitectura y de pesos funcionales.
- Opciones de despliegue: ninguna. No hay indicacion de vLLM, llama.cpp, Ollama ni TGI; el inicio rapido es `model = None`.
- Latencia y throughput: no disponibles.
- Hardware declarado por la tarjeta: GPU "none", memoria de sistema 0 GB, disco 0 GB y alimentacion "desconectada", con "una computadora apagada" como minimo recomendado.
- Almacenamiento: el repositorio ocupa 499,5 GB; la tarjeta advierte de que los fragmentos suman 5 PB y recomienda no clonarlo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glasswings-0.9 (Misanthropic AI) | 39.956.004.000.000.000 (declarados) | 0 tokens | 0,0 en todos los benchmarks de tarea | AGPL-3.0 | Repo de 499,5 GB; sin modelo funcional segun la tarjeta |
| Claude Opus 5.6 (Anthropic) | No disponible | No disponible | Terminal-Bench 4.1: 73,0; FrontierCode 2.0: 57,6; AutomationBench 1.5: 63,0 | No disponible | No disponible (resultados reportados por Anthropic) |
| Claude Fable 5.2 (Anthropic) | No disponible | No disponible | Terminal-Bench 4.1: 68,0; FrontierCode 2.0: 50,2; AutomationBench 1.5: 45,0 | No disponible | No disponible |
| Kimi K3.1 Pro (Moonshot AI) | No disponible | No disponible | DeepSWE v1.1: 75,5; HLE-Full with tools: 70,0; Terminal-Bench 4.0: 65,7 | No disponible | Hugging Face (moonshotai/Kimi-K3.1-Pro) |

La comparativa solo es valida como ejercicio de lectura de la tarjeta: los datos de los modelos de terceros estan representados tal y como los citan sus desarrolladores y la tarjeta no aporta detalles de configuracion para contrastarlos.

## Limitaciones y advertencias

- El propio repositorio indica: "contains no functional model. Not affiliated with or endorsed by Anthropic or any other company." No es un modelo desplegable.
- Los datos de arquitectura, entrenamiento, idiomas y cuantizacion no estan disponibles; cualquier integracion que los asuma es un error.
- Las cifras de benchmarks de terceros (Claude Opus 5.6, Claude Fable 5.2, Kimi K3.1 Pro) se recogen de las fuentes que cita la tarjeta y no estan verificadas en este documento.
- La licencia AGPL-3.0 se declara en la tarjeta, pero no hay modelo sobre el que ejercer derechos de uso; para un uso comercial real conviene comprobar la naturaleza parodica del repositorio.
- El repositorio pesa 499,5 GB y la tarjeta advierte de que los fragmentos suman 5 PB: clonarlo puede consumir almacenamiento y ancho de banda sin aportar nada.
- La tarjeta declara "jailbreak resistance 100%" y "no outputs of any kind were observed", advertencias que se derivan de la ausencia de ejecucion y no de una evaluacion de seguridad.
- Los apartados humoristicos (metricas "Being Cool On HF", "Being Huge On The Hub", comparativa con "my-grandma-stinks") no constituyen resultados tecnicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/misanthropic-ai/Glasswings-0.9
- my-grandma-stinks: https://huggingface.co/CreitinGameplays/my-grandma-stinks
- The-Quettamind: https://huggingface.co/yeths/The-Quettamind
- Kimi K3.1 Pro: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Documentacion de safetensors: https://huggingface.co/docs/safetensors
- Anuncio de Anthropic citado por la tarjeta: https://www.anthropic.com/news/claude-opus-5-6
- Kaplan et al., Scaling Laws for Neural Language Models: https://arxiv.org/abs/2001.08361
- Hoffmann et al., Training Compute-Optimal Large Language Models: https://arxiv.org/abs/2203.15556
