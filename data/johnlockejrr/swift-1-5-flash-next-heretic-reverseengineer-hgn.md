# johnlockejrr/Swift-1.5-Flash-Next-Heretic-ReverseEngineer-HGN

## Resumen

Swift-1.5-Flash-Next-Next-Heretic-ReverseEngineer-HGN es una conversión de pesos del modelo Swift 1.5 Flash-Next en su variante Heretic V2, una versión "abliterated" (sin mecanismos de rechazo) y afinada para programación e ingeniería inversa. El modelo parte de la arquitectura Qwen 3.8 Flash-Next, un transformer con mezcla de expertos (MoE), y ha pasado por una cadena de post-entrenamiento y modificaciones comunitarias antes de llegar a este repositorio. El autor de esta conversión concreta es johnlockejrr, que publica los pesos en el formato propietario HGN v2 para el motor halogen-flash-server.

El interés de esta ficha reside en que documenta un caso poco habitual: un modelo de 62 GiB en formato no estándar, empaquetado específicamente para hardware AMD Strix Halo (gfx1151), con una tabla de n-gramas de 47,7 GiB como componente obligatorio y un cabezal de visión opcional. No es un modelo que se pueda cargar con transformers, vLLM o llama.cpp; requiere el contenedor halogen-flash-server. Su relevancia es, por tanto, la de un artefacto de despliegue en hardware de consumo con memoria unificada, no la de un modelo de propósito general.

La conversión no parte de pesos BF16 originales sino de un GGUF ya cuantizado en IQ4_XS-plus, de modo que el resultado acumula dos pasos de redondeo. El autor documenta explícitamente el error de conversión por familia de tensores y advierte de que la calidad no está validada con benchmarks. Se trata, en suma, de un experimento de ingeniería de formatos más que de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), basado en Qwen 3.8 Flash-Next; incluye cabezal MTP (multi-token prediction) y torre de visión |
| Parametros totales | no disponible (el checkpoint ocupa 62,1 GiB en formato HGN v2; la tabla n-grama añade 51B parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | I4R (expertos enrutados), HT4 (proyecciones densas, LM head, embeddings), Q6G64 (mezcladores de hiperconexión), FP8 (tabla n-grama), BF16 (torre de visión, normas) |
| Idiomas soportados | en, zh |
| Licencia | swift-open-license-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | .hgn (HGN v2, spec 1.1.0); no compatible con safetensors, GGUF ni transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen 3.8 Flash-Next, un transformer con mezcla de expertos que incorpora un cabezal de predicción multi-token (MTP) para decodificación especulativa y una torre de visión separada. Sobre esa base, ukisai aplicó un post-entrenamiento (Swift 1.5), jeffpeng3 realizó la abliteración (Heretic V2) y trubisky produjo el GGUF en IQ4_XS-plus afinado para ingeniería inversa. La conversión final a HGN v2 la ejecutó johnlockejrr con el conversor Quat3rnion/bf16-to-hgn, perfil v2, política `bf16-hgn-v2-rtn-nf4-signed-rms-trellis-v1`, `--ht-beam 128` y semilla 0, sobre una RTX 3090 (sm_86) en 35 minutos y 35 segundos.

El detalle técnico más relevante es que la conversión no parte de BF16: decodifica los valores del GGUF IQ4_XS-plus y los recodifica en los formatos HGN v2, añadiendo un segundo redondeo. El error relativo de energía medido por `bf16-to-hgn verify` es del 0,94 % en los expertos enrutados de todas las capas, del 0,6–1,1 % en proyecciones densas, LM head y embeddings, del ~0,06 % en los mezcladores de hiperconexión y del 0,07 % en la tabla n-grama; normas, router, estado SSM y torre de visión quedan exactos. El cabezal MTP no procede del modelo Heretic: se copió byte a byte desde el checkpoint stock de peonist-ai/halogen-qwen3.8-flash-next, por lo que está entrenado contra el tronco original y no contra los pesos abliterated.

## Capacidades

- Generación de texto en inglés y chino, con sesgo declarado hacia programación e ingeniería inversa.
- Razonamiento multi-paso y resolución de problemas técnicos, heredado del post-entrenamiento Swift 1.5.
- Generación y análisis de código, incluyendo tareas de reversing.
- Procesamiento de imágenes mediante la torre de visión opcional (0,84 GiB en BF16); sin ella el motor funciona solo con texto.
- Decodificación especulativa vía cabezal MTP, que acelera la generación a costa de memoria adicional.
- Comportamiento sin rechazos (abliterated): no aplica filtros de seguridad en las respuestas.
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta soporte de agentes ni de razonamiento multi-turno con herramientas en la información disponible.
- Capacidades multilingües limitadas a inglés y chino según los metadatos del Hub.

## Casos de uso

- Análisis de binarios y ingeniería inversa: el modelo está afinado específicamente para esta tarea, de modo que puede asistir en la descompilación, identificación de rutinas y explicación de código ensamblador en flujos de trabajo de seguridad ofensiva y defensiva.
- Despliegue local en hardware AMD Strix Halo: al estar empaquetado para gfx1151 y el motor halogen-flash-server, permite ejecutar un MoE de 62 GiB en un equipo con 124 GiB de memoria unificada sin GPU dedicada de datacenter.
- Generación de código en entornos aislados: al no requerir conexión ni servicios en la nube, encaja en estaciones de trabajo con requisitos de confidencialidad donde no se pueden enviar fuentes a APIs externas.
- Experimentación con formatos de pesos: sirve como caso de estudio reproducible de conversión GGUF a HGN v2, con manifiesto, comando de reproducción y métricas de error por familia de tensores.
- Investigación sobre alineación y abliteración: al ser una variante sin rechazos, permite estudiar el efecto de la eliminación de mecanismos de negativa sobre la calidad y la coherencia del modelo.
- Procesamiento de documentación técnica bilingüe inglés-chino: la ventana de contexto no está documentada, pero el soporte de ambos idiomas permite tareas de traducción y resumen técnico.
- Evaluación comparativa de motores de inferencia: útil para medir throughput y latencia de halogen-flash-server frente a otras alternativas en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la información disponible. El autor indica explícitamente que "quality benchmarks pending" y que no se ha ejecutado ninguna prueba de calidad.

Los únicos datos de rendimiento disponibles son de velocidad, medidos con halogen-flash-server 0.18.22 en Strix Halo con 124 GiB, prompts cortos y 512 tokens de salida, con MTP activado:

| Metrica | Valor |
|---|---|
| Throughput monousuario | ~56 tok/s |
| Throughput agregado a 4 concurrentes | 93 tok/s |
| Prefill a 6,1K tokens | ~1.800 tok/s |
| Tiempo de arranque | 12,5 s |
| Duracion de la conversion | 35 min 35 s (RTX 3090, sm_86) |

## Requisitos de hardware

- VRAM/memoria: aproximadamente 62 GiB residentes para `model.hgn`, más la tabla n-grama de 47,7 GiB mapeada en memoria; total del repositorio ~111 GiB. El autor indica que el modelo necesita unos 62 GiB residentes más la tabla mapeada.
- Hardware objetivo: AMD Strix Halo (gfx1151) con 124 GiB de memoria unificada, según las pruebas del autor.
- GPU dedicadas: no se documenta funcionamiento en A100, H100 ni RTX 4090; la conversión se generó en una RTX 3090 (sm_86), pero el motor de destino es halogen-flash-server sobre AMD.
- GPU de consumo: no cabe en ninguna GPU de consumo con memoria dedicada convencional (24 GiB o menos); requiere memoria unificada de gran capacidad.
- Opciones de despliegue: exclusivamente halogen-flash-server (versión 0.18.22 probada). No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: ~56 tok/s monousuario y 93 tok/s a 4 concurrentes en Strix Halo; ~1.800 tok/s de prefill a 6,1K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (HGN v2) | no disponible (62,1 GiB) | no disponible | .hgn | swift-open-license-1.0 | Solo halogen-flash-server |
| trubisky/Swift-1.5-Flash-Next-Heretic-ReverseEngineer | no disponible (GGUF 94,7 GB) | no disponible | GGUF IQ4_XS-plus | no disponible | llama.cpp y derivados |
| peonist-ai/halogen-qwen3.8-flash-next | no disponible | no disponible | .hgn | no disponible | halogen-flash-server |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | safetensors | no disponible | transformers, vLLM |

La comparación cuantitativa de rendimiento no es posible porque no hay benchmarks publicados para este modelo ni datos de contexto o parámetros en la información disponible. La diferencia principal frente a las alternativas es el formato: el GGUF de origen es portable a llama.cpp, mientras que esta conversión queda atada al motor halogen-flash-server y al hardware Strix Halo.

## Limitaciones y advertencias

- Modelo sin censura: el comportamiento de rechazo se ha eliminado deliberadamente; el autor declara que el usuario es el único responsable del uso y debe cumplir la legislación aplicable.
- Calidad no validada: no se ha ejecutado ningún benchmark de calidad; el propio autor califica la conversión como "community conversion" no cualificada por los proyectos upstream.
- Doble redondeo: al partir de un GGUF ya cuantizado, el error de conversión se suma al de la cuantización original; no hay equivalencia con BF16.
- Compatibilidad restringida: los pesos .hgn no cargan en transformers, vLLM ni llama.cpp, ni en el widget del Hub.
- Cabezal MTP desalineado: procede del modelo stock y no fue entrenado contra los pesos Heretic, lo que puede degradar la calidad de la decodificación especulativa.
- Verificación incompleta: la comparación byte a byte de la salida CUDA con el backend CPU no se realizó, y el conversor solo está cualificado en sm_89 mientras la conversión se hizo en sm_86.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- Licencia swift-open-license-1.0: es necesario revisar sus términos antes de cualquier uso comercial, ya que se etiqueta como "other" y no se detallan restricciones en la información disponible.
- Riesgo de alucinación: no cuantificado por falta de benchmarks; en tareas de ingeniería inversa, la verificación manual de las respuestas es imprescindible.
- Longitud de contexto no documentada, lo que impide planificar su uso en tareas de contexto largo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/Swift-1.5-Flash-Next-Heretic-ReverseEngineer-HGN
- Modelo base de la conversión: https://huggingface.co/trubisky/Swift-1.5-Flash-Next-Heretic-ReverseEngineer
- Licencia: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next/blob/main/LICENSE
- Conversor bf16-to-hgn: https://github.com/Quat3rnion/bf16-to-hgn
- Especificación HGN: https://github.com/jtsylve/hgn-spec
- Motor halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
- Checkpoint HGN de referencia: https://huggingface.co/peonist-ai/halogen-qwen3.8-flash-next
