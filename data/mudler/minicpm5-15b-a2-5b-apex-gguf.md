# mudler/MiniCPM5-15B-A2.5B-APEX-GGUF

## Resumen

MiniCPM5-15B-A2.5B-APEX-GGUF es la version cuantizada en formato GGUF del modelo openbmb/MiniCPM5-15B-A2.5B, un Mixture-of-Experts disperso de 15.000 millones de parametros totales con unos 2.500 millones activos por token, desarrollado por OpenBMB y orientado a agentes que se ejecutan en dispositivo. Esta ficha concreta la publica el equipo de LocalAI (mudler) bajo el esquema de cuantizacion APEX (Adaptive Precision for EXpert Models), que asigna precision en funcion del rol de cada tensor y de su posicion en la red.

El modelo base tiene 28 capas: la primera es densa y las 27 restantes emplean 160 expertos enrutados con 16 activos por token mas un experto compartido. Su ventana de contexto alcanza los 524.288 tokens, soporta modo de pensamiento hibrido (activado por defecto) y tool calling, lo que lo hace adecuado para flujos agenticos de varios pasos con contexto muy largo.

La relevancia de esta publicacion radica en que ofrece ocho variantes GGUF de entre 5,33 GB y 11,13 GB, lo que permite ejecutar un MoE de 15B en hardware de consumo con llama.cpp, LocalAI u Ollama. Es importante senalar que el autor declara explicitamente que se trata de una vista previa sin evaluar: no se han medido perplejidad, KL ni benchmarks sobre estos ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts disperso (27 de 28 capas con 160 expertos enrutados, 16 activos por token, mas 1 experto compartido; primera capa densa) |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | Aproximadamente 2,5B por token |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | IQ4_XS, Q5_K, Q4_K, Q3_K, IQ2_S, IQ2_XXS (combinaciones por capa y rol de tensor); variantes con y sin imatrix |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (8 ficheros; tamano del repo 110,2 GB) |
| Modelo base | openbmb/MiniCPM5-15B-A2.5B |
| Pipeline | text-generation |
| Requisito minimo de runtime | llama.cpp b12847 o posterior; LocalAI 5.1.1 o posterior |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts disperso de 28 capas. La primera capa es densa y las 27 siguientes contienen 160 expertos enrutados, de los que se activan 16 por token, junto con un experto compartido adicional. Con 15B parametros totales y unos 2,5B activos, el coste computacional por token se mantiene en el rango de un modelo de 2-3B, mientras la capacidad de representacion corresponde a un 15B.

La cuantizacion APEX, aplicada por el equipo de LocalAI, explota esa estructura: los expertos enrutados concentran la mayor parte de los pesos pero solo unos pocos se activan por token, por lo que toleran menor precision. APEX mantiene las primeras y ultimas capas en mayor precision, comprime con mas agresividad las capas intermedias, conserva el experto compartido en precision alta y aplica el mismo gradiente a la atencion. Las variantes con prefijo `I-` usan cuantizacion guiada por matriz de importancia (APEX v2 imatrix).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo de pensamiento hibrido (thinking activado por defecto).
- Tool calling y function calling, segun la model card del modelo base.
- Flujos agenticos multi-paso, con soporte de contexto muy largo (524.288 tokens).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el pipeline declarado es text-generation.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso mediante plantilla Jinja (`--jinja` en llama.cpp).
- Muestreo recomendado por los autores: `--min-p 0` con llama.cpp.

## Casos de uso

- Agentes locales de codigo: con 2,5B parametros activos y tool calling, el modelo puede ejecutarse en una estacion de trabajo con GPU de consumo y orquestar llamadas a herramientas (busqueda, ejecucion de comandos, edicion de ficheros) en bucles multi-paso.
- Analisis de repositorios y documentos extensos: la ventana de 524.288 tokens permite cargar codebases completos o contratos largos en una sola pasada sin chunking agresivo.
- Asistentes de atencion al cliente autoalojados: el modo conversacional y el contexto largo permiten mantener historiales multi-turno extensos con conocimiento de producto inyectado en el prompt.
- Automatizacion de back-office con herramientas: integracion via llama-server o LocalAI exponiendo una API compatible con OpenAI para clasificacion, extraccion estructurada y generacion de respuestas con function calling.
- Prototipado de agentes en portatiles o equipos sin GPU dedicada: las variantes Compact (7,38 GB), Mini (6,20 GB) y Nano (5,33 GB) permiten inferencia en CPU o en GPU con poca VRAM.
- Razonamiento con modo de pensamiento en tareas de matematicas y logica: el modo thinking hibrido permite activar cadenas de razonamiento cuando la tarea lo requiere y desactivarlo para respuestas rapidas.
- Despliegue en entornos air-gapped: al ser pesos GGUF con licencia Apache 2.0 y runtime llama.cpp, puede ejecutarse sin conexion ni dependencias de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las cuantizaciones son una vista previa sin evaluar: no se ha ejecutado perplejidad, KL ni ningun benchmark sobre estos ficheros, y no se emite ninguna afirmacion sobre su calidad. Tampoco se ofrecen datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 5,3 GB y 11,1 GB solo para los pesos, segun la variante elegida (Nano 5,33 GB, Mini 6,20 GB, Compact 7,38 GB, Quality 10,54 GB, Balanced 11,13 GB). Hay que sumar la cache KV para el contexto; con 524.288 tokens la cache KV puede dominar el consumo y requerira cuantizacion de cache o reducir el contexto efectivo.
- GPU recomendadas: cualquier GPU con al menos 12-16 GB de VRAM para las variantes Balanced o Quality con contexto moderado; RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores. Para contexto muy largo, GPU de 24 GB o mas (RTX 4090, A6000) o configuraciones multi-GPU.
- Cabe en GPU de consumo: si, las variantes Compact, Mini y Nano caben en GPUs de 8-12 GB; Balanced y Quality requieren 12-16 GB o descarga parcial de capas a CPU.
- Opciones de despliegue: llama.cpp (b12847 o posterior, con `--jinja --min-p 0`), llama-server, LocalAI 5.1.1 o posterior (`local-ai run huggingface://mudler/MiniCPM5-15B-A2.5B-APEX-GGUF/...`), y Ollama u otros frontales basados en llama.cpp. vLLM y TGI no estan confirmados para este formato en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-APEX-GGUF (esta ficha) | 15B | ~2,5B | 524.288 | Apache 2.0 | GGUF | Cuantizacion APEX sin evaluar; 8 variantes de 5,33 a 11,13 GB |
| openbmb/MiniCPM5-15B-A2.5B | 15B | ~2,5B | 524.288 | Apache 2.0 | Pesos originales | Modelo base; referencia de calidad para comparar las cuantizaciones |
| Otros MoE de ~15B con cuantizacion GGUF | No disponible | No disponible | No disponible | No disponible | GGUF | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de esta cuantizacion frente a alternativas.

## Limitaciones y advertencias

- Vista previa sin evaluar: el autor declara que no se han medido perplejidad, KL ni benchmarks; no hay garantia de calidad de las cuantizaciones.
- Los nombres de tier (Quality, Balanced, Compact, Mini, Nano) no ordenan calidad medida; Balanced es mayor que Quality por diseno (Q5_K frente a IQ4_XS en los expertos intermedios), no porque sea mejor.
- Riesgo de degradacion en las variantes agresivas: Mini (Q3_K/IQ2_S) y Nano (IQ2/IQ2_XXS) pueden perder precision de forma notable en tareas sensibles.
- Riesgo de alucinacion: inherente a modelos de lenguaje; no hay evaluaciones publicadas para este modelo que lo cuantifiquen.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingue.
- Contexto de 524.288 tokens: requiere cache KV muy grande; en la practica habra que reducir el contexto o cuantizar la cache, lo que puede afectar a la calidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene conservar los avisos de licencia y atribucion al modelo base de OpenBMB.
- Dependencia de version de runtime: requiere llama.cpp b12847 o posterior (LocalAI 5.1.1 o posterior); versiones anteriores no soportan la arquitectura.
- Muestreo: los autores recomiendan `--min-p 0`; otros ajustes pueden degradar la calidad.
- El modelo base activa el modo thinking por defecto, lo que incrementa el numero de tokens generados y la latencia si no se desactiva.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/mudler/MiniCPM5-15B-A2.5B-APEX-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Proyecto APEX: https://github.com/localai-org/apex-quant
- LocalAI: https://github.com/mudler/LocalAI
- Patreon del autor: https://www.patreon.com/cw/mudler
- Buy Me a Coffee del autor: https://www.buymeacoffee.com/mudler
- GitHub Sponsors del autor: https://github.com/sponsors/mudler
