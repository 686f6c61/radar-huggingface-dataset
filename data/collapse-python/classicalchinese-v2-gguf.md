# collapse-python/ClassicalChinese-v2-GGUF

## Resumen

ClassicalChinese-v2-GGUF es la distribucion en formato GGUF del modelo ClassicalChinese-V2, publicado por el usuario collapse-python. Se trata de un modelo conversacional de caracteres (character-level) orientado a chino clasico (文言文), con soporte para chino tradicional y simplificado, y con una plantilla de chat integrada que fuerza respuestas en chino clasico tradicional.

El modelo es de pequeno tamano: los metadatos del Hub indican 74.861.568 parametros totales y el repositorio ocupa 0,5 GB, repartido en cuatro ficheros GGUF (NVFP4 QAT, Q4_K_M, Q8_0 y F32). Su relevancia es acotada: no es un modelo de proposito general, sino una herramienta especializada para preguntas y respuestas, definiciones y conversacion breve en chino clasico, con una licencia AGPL-3.0 que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de caracteres; no se detalla la arquitectura en la informacion proporcionada) |
| Parametros totales | 74.861.568 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 512`) |
| Tipos de cuantizacion | NVFP4 (QAT), Q4_K_M, Q8_0, F32 |
| Idiomas soportados | zh (chino clasico 文言文, chino tradicional 繁體中文, chino simplificado 簡體中文) |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF (los safetensors y el codigo Transformers estan en el repo `collapse-python/ClassicalChinese-V2`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna (tipo de transformer, numero de capas, dimensiones de atencion ni atencion lineal). La model card solo indica que se trata de un modelo pequeno de nivel de caracter ("小型字符級模型"), lo que implica que el tokenizador opera sobre caracteres y no sobre subpalabras BPE. Los metadatos del Hub reportan 74.861.568 parametros totales.

Tampoco se publican datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. El unico detalle tecnico destacable es que existe una version NVFP4 con QAT (quantization-aware training), es decir, entrenada teniendo en cuenta la cuantizacion a 4 bits en formato NVFP4, lo que permite desplegarla con menor perdida de calidad que una cuantizacion post-entrenamiento equivalente.

## Capacidades

- Generacion de texto en chino clasico (文言文), con la plantilla de chat forzando respuestas en chino clasico tradicional.
- Preguntas y respuestas, definiciones y conversacion breve de uso diario en chino clasico.
- Soporte de chino tradicional y simplificado como idiomas de entrada y salida.
- Plantilla de chat embebida en el GGUF: formatea el mensaje del usuario como `問：{contenido}\n` y anade `答：` al generar, con la instruccion "以繁體文言答。".
- Compatible con endpoints (`endpoints_compatible`) y con el pipeline conversacional.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Asistente de preguntas y respuestas en chino clasico: el modelo responde consultas breves formuladas en 文言文 gracias a su plantilla de chat que prefija "問：" y "答：", adecuado para aplicaciones educativas de lectura de textos clasicos.
- Diccionario o glosario interactivo: dado que la model card menciona definiciones entre sus usos previstos, puede integrarse en una interfaz que explique terminos clasicos a estudiantes, con respuestas cortas y en registro formal.
- Practica de conversacion en chino clasico: util en aplicaciones de aprendizaje de idioma para que el usuario practique la redaccion en 文言文 y reciba respuestas en el mismo registro.
- Generacion de respuestas para foros o bots tematicos de literatura china: el modelo cabe en cualquier maquina (46,04 MiB en Q4_K_M) y puede desplegarse con `llama-server` detras de una API compatible con endpoints.
- Prototipado rapido de juguetes conversacionales: por su tamano minimo y su licencia AGPL-3.0, es adecuado para proyectos personales o de investigacion que necesiten un bot de chino clasico sin infraestructura GPU.
- Filtrado o clasificacion de estilo en corpus de chino clasico: puede usarse como generador de referencia para comparar registros o para generar pares de ejemplo en tareas de estilo, siempre que no se requiera precision historica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones. El fichero Q4_K_M ocupa 46,04 MiB, el NVFP4 83,03 MiB, el Q8_0 76,49 MiB y el F32 227,40 MiB; con la sobrecarga de contexto (el ejemplo usa `-c 512`) el consumo total se mantiene muy por debajo de 1 GB.
- GPU recomendadas: cualquier GPU consumer sirve; el modelo cabe en tarjetas integradas y en CPU. El ejemplo de la model card usa `-ngl 99`, es decir, descarga todas las capas a GPU, pero no es necesario.
- Cabe en consumer GPU: si, en cualquier RTX, GTX o incluso en CPU sin GPU.
- Opciones de despliegue: `llama-server` (ejemplo oficial con `--jinja`, `--temp 0.10`, `--top-p 0.90`, `--top-k 40`, `--repeat-penalty 1.10`, `--repeat-last-n 128`), `llama.cpp`, Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles. Por el tamano (74,8 M de parametros) se espera una latencia muy baja en CPU y GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| ClassicalChinese-v2-GGUF | 74.861.568 | no disponible | AGPL-3.0 | GGUF | no disponible |
| Alternativas de chino clasico | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card advierte explicitamente de que no garantiza conocimiento moderno, razonamiento largo ni precision historica.
- Entradas en chino vernacular (白話) o en idiomas distintos del chino pueden producir respuestas inestables.
- Es un modelo de nivel de caracter y de muy pocos parametros, por lo que la coherencia en conversaciones largas y la fidelidad factual son limitadas.
- Riesgo de alucinacion en preguntas historicas o de conocimiento general: el modelo no esta disenado para esas tareas.
- La licencia AGPL-3.0 impone obligaciones de copyleft: si se ofrece como servicio en red, hay que publicar el codigo fuente modificado, lo que restringe su uso en productos propietarios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/collapse-python/ClassicalChinese-v2-GGUF
- Repositorio safetensors y codigo Transformers: https://huggingface.co/collapse-python/ClassicalChinese-V2
