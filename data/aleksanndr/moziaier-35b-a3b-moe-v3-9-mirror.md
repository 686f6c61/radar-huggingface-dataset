# Aleksanndr/MoziAier-35B-A3B-MOE-V3.9-Mirror

## Resumen

MoziAier-35B-A3B-MOE-V3.9 es un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros totales, desarrollado por el equipo MoziAier y distribuido en este repositorio como espejo no oficial tras la retirada del repositorio original. Está construido sobre la arquitectura Occamy-1.0-35B-A3B, derivada a su vez de Qwen3.6-35B-A3B, y combina esa base con la metodología de entrenamiento propia del equipo, un marco de razonamiento de siete dimensiones y un mecanismo de agente denominado LOOP.

La versión V3.9 se centra en tareas de horizonte largo: mantiene la coherencia en tareas de múltiples pasos dentro de una ventana de contexto de clase 250K (262.144 tokens), lo que lo hace adecuado para agentes que ejecutan decenas de llamadas a herramientas, análisis de documentos extensos o trabajo de ingeniería entre archivos. Incorpora además la cuantización híbrida propietaria MoziSmartBit, que reduce el archivo principal a 13,95 GB frente a los 21-22 GB de un Q4_K_M convencional.

El modelo soporta visión (lectura de capturas de pantalla y gráficos locales) y tool calling, y hereda del base Qwen3.6 el soporte de 201 idiomas y dialectos, con especial solidez en chino e inglés. Se distribuye en formato GGUF para llama.cpp y está pensado para despliegue local en GPUs de consumo, con un mínimo de 8 GB de VRAM mediante offload a RAM del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Occamy-1.0-35B-A3B, base Qwen3.6-35B-A3B) |
| Parametros totales | 35B (MoE) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | MoziSmartBit hybrid (IQ3_XXS en capas de expertos + imatrix occamy); KV cache q4_0 |
| Idiomas soportados | 201 idiomas y dialectos (herencia Qwen3.6); card declara en, zh |
| Licencia | other (uso comercial libre, conservando README y ficheros de licencia) |
| Formato de pesos | GGUF (llama.cpp); mmproj Q8_0 para visión |
| Tamano del fichero principal | 13,95 GB (12,99 GiB) |
| Fichero de vision | 0,61 GB (mmproj Q8_0) |
| Calidad de cuantizacion | PPL 8,3044 (+0,47% respecto a BF16) |
| Plantilla de chat | Incluida en GGUF + fichero `.jinja` separado |
| Decodificacion especulativa | No soportada (sin cabecera MTP; debe desactivarse) |
| VRAM minima | 8 GB (con offload a RAM) |
| VRAM recomendada | 12 GB (250K completo con ~3,5 GB offloaded) / 16 GB (residente, ~15,5 GB) / 24 GB+ (250K + visión) |

## Arquitectura y entrenamiento

El modelo parte de Occamy-1.0-35B-A3B, una arquitectura Mixture of Experts de 35B parámetros totales derivada de Qwen3.6-35B-A3B. Sobre esa base, el equipo MoziAier aplica su propia metodología de entrenamiento, que incluye un marco de razonamiento de siete dimensiones (adaptación del esfuerzo de razonamiento a la complejidad de la tarea) y un mecanismo de agente LOOP orientado a la autoverificación en trabajos complejos. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica más destacable es MoziSmartBit, un algoritmo de cuantización híbrida multinivel que combina cuantización IQ3_XXS en las capas de expertos con una imatrix específica (occamy). Según la model card, esta cuantización introduce una degradación de perplejidad de solo +0,47% respecto a BF16, manteniendo el archivo en 13,95 GB. El modelo no incorpora cabecera MTP, por lo que la decodificación especulativa debe permanecer desactivada. El soporte multimodal se implementa mediante un proyector mmproj Q8_0 de 0,61 GB.

## Capacidades

- Generación de texto y razonamiento estructurado con adaptación del esfuerzo cognitivo a la complejidad de la tarea (marco de siete dimensiones).
- Ejecución de tareas de horizonte largo: cadenas de decenas de llamadas a herramientas y análisis de documentos extensos dentro de 256K tokens.
- Tool calling / function calling, con formato gestionado a través de la plantilla de chat `.jinja`.
- Capacidades de agente y razonamiento multi-paso con autoverificación mediante el mecanismo LOOP.
- Visión: lectura de capturas de pantalla locales y gráficos (requiere el fichero mmproj Q8_0).
- Multilingüe: 201 idiomas y dialectos heredados de Qwen3.6, con comprensión excelente en chino e inglés según el autor.
- Orientación específica al dominio financiero según la descripción del equipo.

## Casos de uso

- Agentes de automatización con muchas llamadas a herramientas: el modelo mantiene el hilo a lo largo de decenas de pasos dentro de una ventana de 256K, lo que permite pipelines de agente con contexto acumulado sin truncamiento.
- Análisis de documentos financieros extensos: informes anuales, prospectos o transcripciones de varias decenas de miles de tokens caben en una sola pasada de contexto, con razonamiento estructurado sobre cifras y comparativas.
- Ingeniería entre archivos: revisión y modificación de bases de código repartidas en múltiples ficheros, aprovechando el contexto largo y el tool calling para leer y escribir archivos.
- Extracción de datos de capturas y gráficos: la capacidad de visión permite procesar screenshots de paneles financieros o gráficos y convertirlos en datos estructurados.
- Asistencia en atención al cliente multi-turno: conversaciones largas con historial completo residente en contexto, en inglés o chino, con posible integración de herramientas de consulta.
- Despliegue local en estaciones de trabajo con GPU de consumo: con 12-16 GB de VRAM se ejecuta el modelo completo con contexto largo, útil para entornos con requisitos de privacidad que impiden usar APIs en la nube.
- Prototipado de agentes de investigación: combinación de razonamiento multi-paso, visión y contexto largo para tareas de recopilación y síntesis de información.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado es la perplejidad de la cuantización: PPL 8,3044, un +0,47% respecto a BF16.

## Requisitos de hardware

- VRAM mínima: 8 GB, con offload de capas a RAM del sistema (contexto de 16K-32K, KV cache q4_0; más lento).
- VRAM recomendada: 12 GB para contexto completo de 250K con ~3,5 GB offloaded a RAM (más lento); 16 GB para mantener el modelo residente (~15,5 GB de VRAM).
- VRAM para contexto completo más visión: 24 GB o más.
- La KV cache debe ser q4_0; con q8_0 no cabe en una tarjeta de 16 GB.
- Aceleración por GPU: `-ngl 999` en llama.cpp para descargar todas las capas posibles.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio y Jan, entre otros clientes compatibles con GGUF.
- Es obligatorio configurar la plantilla de chat: pasar `--chat-template-file MoziAier-35B-V3.9-chat-template.jinja` en llama.cpp o apuntar el cliente al fichero `.jinja`; sin ella, llama.cpp puede fallar al arrancar o emitir salida mal formada.
- Parámetros recomendados: temperatura 0,6-0,7, top_p 0,9-0,95, top_k 20, repeat_penalty 1,0-1,05, flash attention activada, un solo slot paralelo y decodificación especulativa desactivada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Es un espejo no oficial: el repositorio original fue retirado por su creador y este archivo se ofrece tal cual, sin garantías de mantenimiento ni soporte.
- La licencia es "other" con permiso de uso comercial, pero exige conservar el README y los ficheros de licencia al redistribuir; conviene revisar los términos completos antes de un uso en producción.
- La plantilla de chat no se lee de forma fiable por los clientes principales (LM Studio, Ollama, Jan); sin configurarla explícitamente pueden aparecer marcadores de rol incorrectos o tool calls mal formateados.
- La decodificación especulativa no está soportada (sin cabecera MTP) y debe desactivarse.
- La KV cache debe ser q4_0; usar q8_0 rompe el ajuste en GPUs de 16 GB.
- El offload a RAM en configuraciones de 8-12 GB reduce la velocidad de forma notable.
- La cuantización IQ3_XXS introduce una degradación de perplejidad de +0,47% respecto a BF16; en tareas sensibles a la precisión numérica conviene validar los resultados.
- No se han publicado benchmarks independientes; el rendimiento en tareas concretas no está verificado más allá de las afirmaciones del autor.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben asumirse los habituales de los modelos base Qwen3.6.
- La información sobre parámetros activos, datos de entrenamiento y composición del dataset no está disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aleksanndr/MoziAier-35B-A3B-MOE-V3.9-Mirror
- Fichero de plantilla de chat: MoziAier-35B-V3.9-chat-template.jinja (incluido en el repositorio)
- Fichero de visión: MoziAier-35B-V3.9-mmproj-Q8_0.gguf (incluido en el repositorio)
- Pesos principales: MoziAier-35B-A3B-3.9-MOE-IQ3_XXS.gguf (incluido en el repositorio)
