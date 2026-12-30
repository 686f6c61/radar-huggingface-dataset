# LGTEAMai/Nano-1.4-Fast-1229-GGUF

## Resumen

Nano-1.4-Fast-1229-GGUF es la version cuantizada en formato GGUF de Nano-1.4-Fast-1229, un modelo de lenguaje conversacional compacto de 594,3 millones de parametros desarrollado por LGTEAMai. El modelo es bilingue (ingles y ruso), emplea una ventana de contexto de 8.192 tokens y dispone de un modo de razonamiento adaptativo mediante etiquetas think, pensado para su uso en dispositivos con recursos limitados a traves de llama.cpp.

La relevancia de esta publicacion reside en que ofrece pesos ya cuantizados en tres niveles (F16, Q8_0 y Q4_K_M) listos para ejecutarse en CPU o en GPU de baja VRAM, con el tokenizador y la plantilla de chat incrustados en cada archivo. El autor declara mejoras de entre 0,8 y 4,9 puntos porcentuales en los seis benchmarks de conocimiento evaluados frente a la version anterior Nano 1.4-Fast, ademas de un incremento de 37,1 puntos en una metrica propia denominada NMAC v1.0.

El modelo se publica bajo licencia Apache 2.0 con pesos abiertos, si bien la model card advierte de que no se trata de un modelo de codigo completamente abierto. Esta ficha cubre exclusivamente la variante GGUF; las especificaciones de arquitectura y entrenamiento no detalladas en la informacion disponible se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (transformer decoder-only segun la terminologia habitual de modelos de texto de llama.cpp; no confirmado en la model card) |
| Parametros totales | 594.334.080 (594,3 M) |
| Parametros activos | No aplica (no hay indicios de ser MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Tamano de los archivos publicados:

| Archivo | Cuantizacion | Tamano |
|---|---|---:|
| Nano-1.4-Fast-1229-F16.gguf | F16 | 1.137,4 MiB |
| Nano-1.4-Fast-1229-Q8_0.gguf | Q8_0 | 606,1 MiB |
| Nano-1.4-Fast-1229-Q4_K_M.gguf | Q4_K_M | 440,6 MiB |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo (tipo de atencion, capas, dimensiones de los estados ocultos ni cabeceras), ni los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO u otras tecnicas de alineacion). Tampoco se especifica si el modelo emplea atencion completa o alguna variante eficiente. La unica informacion disponible sobre el comportamiento tecnico es que se trata de un modelo de chat de 594,3 millones de parametros con una ventana de 8.192 tokens y un mecanismo de razonamiento adaptativo controlado mediante etiquetas think, que el propio autor describe como ``adaptive reasoning''.

Los archivos GGUF incluyen el tokenizador incrustado, la plantilla de chat nativa y los metadatos de contexto de 8.192 tokens. El autor recomienda para llama-cli una configuracion de generacion con temperatura 0,3, top-p 0,9, top-k 40 y penalizacion de repeticion 1,1, con un maximo de 1.024 tokens generados. La model card menciona tambien una variante NNFY para el runtime Nanonify y la aplicacion NanoChat, orientadas a ejecucion nativa en dispositivo.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y ruso.
- Razonamiento adaptativo mediante etiquetas think: el modelo puede emitir un bloque de razonamiento interno antes de la respuesta final.
- Resolucion de tareas basicas de aritmetica y sentido comun, como ilustra el ejemplo de la model card con la suma 63 + 29.
- Capacidades bilingues (en, ru) declaradas en los metadatos y en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes, planificacion multi-paso o modo thinking forzado: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modalidades distintas del texto: no disponibles.
- Ajuste por sistema de instrucciones (rol system) para fijar idioma de respuesta y estilo conciso.

## Casos de uso

- Asistente de chat en dispositivo para ingles y ruso: el modelo puede ejecutarse con llama.cpp en CPU o en GPU de 2-4 GB de VRAM gracias a la cuantizacion Q4_K_M (440,6 MiB) y Q8_0 (606,1 MiB), lo que lo hace apto para portatiles, mini-PC y dispositivos embebidos con 8.192 tokens de contexto.
- Pruebas locales de pipelines conversacionales: util como modelo de humo (smoke test) para validar plantillas de chat, configuraciones de sampling (temp 0,3, top-p 0,9, top-k 40, repeat-penalty 1,1) y la integracion con llama-cpp-python antes de escalar a modelos mayores.
- Generacion de respuestas concisas con contexto de hasta 8.192 tokens: adecuado para resumen de documentos cortos o conversaciones con historial medio en aplicaciones de escritorio, donde el coste de inferencia debe ser minimo.
- Clasificacion de preguntas y respuestas de cultura general en ingles y ruso: el modelo obtiene 88,3% en SciQ y 66,2% en PIQA, por lo que puede emplearse como primer filtro en pipelines de enrutamiento o en tareas de QA de baja criticidad.
- Prototipado de agentes con razonamiento explicito: el bloque de etiquetas think permite inspeccionar el proceso intermedio del modelo, lo que resulta util para depurar cadenas de razonamiento en entornos de investigacion.
- Aplicaciones educativas y de demostracion en NanoChat: la model card enlaza esta aplicacion web, por lo que el modelo puede desplegarse como backend de demo interactiva sin coste de GPU dedicada.
- Entornos aislados con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial, modificacion y redistribucion, lo que facilita su inclusion en productos de terceros siempre que se respeten las condiciones de la licencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Benchmark | Nano 1.4-Fast | Nano 1.4-Fast 1229 | Delta |
|---|---:|---:|---:|
| ARC-Easy | 50,6% | 53,2% | +2,6 pp |
| ARC-Challenge | 29,7% | 31,2% | +1,5 pp |
| HellaSwag | 32,7% | 37,6% | +4,9 pp |
| PIQA | 61,3% | 66,2% | +4,9 pp |
| SciQ | 86,6% | 88,3% | +1,7 pp |
| Winogrande | 52,6% | 53,4% | +0,8 pp |
| NMAC v1.0 | 22,9% | 60,0% | +37,1 pp |

La metrica NMAC v1.0 no esta descrita en la informacion disponible; se reproduce tal cual la publica el autor. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otras tareas de razonamiento y codigo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,45 GB con Q4_K_M, 0,6 GB con Q8_0 y 1,14 GB con F16, sin contar el espacio adicional de KV cache para los 8.192 tokens de contexto, que depende de la arquitectura (no disponible).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060 o superiores) puede ejecutar las cuantizaciones Q4_K_M y Q8_0 con todas las capas en GPU; F16 requiere cerca de 1,2 GB solo para los pesos. Tambien funciona en CPU sin GPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU de los ultimos anos; tambien en Apple Silicon y en dispositivos ARM con al menos 1 GB de RAM libre.
- Opciones de despliegue: llama.cpp (llama-cli), llama-cpp-python, y cualquier runtime compatible con GGUF que respete la plantilla de chat incrustada; el autor enlaza ademas Nanonify y NanoChat como alternativas nativas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor no publica mediciones de tokens por segundo.
- Recomendacion del autor: usar Q8_0 como opcion por defecto (calidad practicamente sin perdida y buen comportamiento en CPU y GPU de baja VRAM); Q4_K_M para minimizar RAM y tiempo de descarga.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La unica comparativa publicada es la del propio autor frente a su version anterior Nano 1.4-Fast, incluida en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks publicados |
|---|---|---|---|---|---|
| Nano-1.4-Fast-1229-GGUF | 594,3 M | 8.192 | Apache 2.0 | GGUF | ARC-Easy 53,2 / SciQ 88,3 / PIQA 66,2 |
| Nano 1.4-Fast (version anterior) | No disponible | No disponible | Apache 2.0 (base del mismo autor) | No disponible | ARC-Easy 50,6 / SciQ 86,6 / PIQA 61,3 |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. Al ser un modelo entrenado predominantemente en ingles y ruso, es previsible un sesgo linguistico y cultural hacia esos dos idiomas, pero no se han publicado analisis de sesgo.
- Riesgo de alucinacion: alto en un modelo de 594,3 millones de parametros; los resultados en ARC-Challenge (31,2%) y HellaSwag (37,6%) indican un razonamiento limitado en tareas que requieren conocimiento complejo o sentido comun fino.
- Limitaciones de contexto: 8.192 tokens fijos; no se documenta soporte de extension de contexto ni de RoPE scaling.
- Limitaciones de idioma: solo ingles y ruso declarados; no hay garantia de calidad en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card aclara explicitamente que se trata de pesos abiertos y no de un modelo completamente abierto, sin detallar que componente queda fuera del alcance abierto.
- Benchmarks no verificados: todos los resultados del model-index figuran con `verified: false`; deben tomarse como cifras declaradas por el autor, no replicadas de forma independiente.
- Metrica NMAC v1.0 sin definicion publica: el salto de 22,9% a 60,0% no puede interpretarse sin la descripcion de dicha metrica.
- Caveat de produccion: las cifras de calidad en tareas de conocimiento son modestas; el modelo es adecuado para demos, prototipos y entornos de bajos recursos, pero no se recomienda para tareas de alta fiabilidad sin validacion adicional.
- Ausencia de datos de entrenamiento: no se puede evaluar el riesgo de contaminacion de benchmarks ni la composicion del corpus.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion practicamente nula y ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face (variante GGUF): https://huggingface.co/LGTEAMai/Nano-1.4-Fast-1229-GGUF
- Modelo base: https://huggingface.co/LGTEAMai/Nano-1.4-Fast-1229
- Variante NNFY: https://huggingface.co/LGTEAMai/Nano-1.4-Fast-1229-NNFY
- Runtime Nanonify: https://github.com/lgteamai/nanonify
- Aplicacion NanoChat: https://nanochat.lgteamai.xyz
- Sitio del autor: https://lgteamai.xyz
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
