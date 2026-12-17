# MethosPi/aurelia-9b-GGUF

## Resumen

Aurelia 9B es un modelo de lenguaje de 9.197.093.888 parametros (unos 9,2 mil millones) afinado por MethosPi a partir de Qwen3.5-9B. El modelo se presenta como un asistente conversacional en italiano con un caracter estoico, entrenado con enfasis en la cultura italiana, el latin y el mundo grecorromano. Esta ficha corresponde especificamente al repositorio de cuantizaciones GGUF (`MethosPi/aurelia-9b-GGUF`), que permite ejecutar el modelo con llama.cpp, Ollama y LM Studio en hardware de consumo.

El modelo esta disenado para responder en italiano moderno, explicando conceptos a partir de su etimologia latina o griega y empleando imagenes del mundo clasico. La version v2 rehizo la etapa de SFT (ajuste supervisado) respecto a v1: segun el autor, en 55 prompts fijos el 69% de las respuestas de v2 comienzan con una etimologia latina o griega (frente al 4% de v1), sin formas arcaicas ni bucles de repeticion, y con una precision de 77,3% en ITALIC, en linea con el modelo base (77,8%).

Su relevancia actual radica en que ofrece un modelo afinado de proposito para humanidades y filosofia en italiano y latin, con licencia Apache-2.0 y cuantizaciones listas para desplegar en equipos de 8 a 16 GB de memoria. No obstante, el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el modelo presenta limitaciones documentadas por el autor en tareas practicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base es Qwen3.5-9B; la model card no detalla la arquitectura) |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el ejemplo de llama.cpp usa `-c 8192`, pero no se declara como contexto maximo) |
| Tipos de cuantizacion | GGUF: Q4_K_M (5,8 GB) y Q8_0 (9,8 GB) |
| Idiomas soportados | Italiano (it), latin (la) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (convertido con llama.cpp; solo el modelo de texto, sin la torre de vision de Qwen3.5) |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura interna del modelo; indica unicamente que es un fine-tune de Qwen3.5-9B y que las cuantizaciones GGUF contienen solo el modelo de texto, sin la torre de vision del modelo base. Los detalles de arquitectura, datos de entrenamiento y licencias de las fuentes se remiten a la model card principal de `MethosPi/aurelia-9b`, no incluida en la informacion disponible.

Respecto al entrenamiento, la informacion disponible indica que la version v2 rehizo la etapa de SFT: Aurelia ahora se dirige al interlocutor en italiano moderno, explica conceptos partiendo de su etimologia latina o griega y utiliza imagenes del mundo grecorromano. El autor reporta que, sobre 55 prompts fijos, el 69% de las respuestas de v2 comienzan con una etimologia latina o griega (frente al 4% en v1), sin formas arcaicas ni bucles de repeticion, y con una precision de 77,3% en ITALIC, comparable al 77,8% del modelo base. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en italiano moderno y en latin.
- Explicacion de conceptos a partir de su etimologia latina o griega, con imagenes y referencias del mundo grecorromano.
- Caracter estoico y orientacion a humanidades, filosofia y cultura clasica.
- Modo de razonamiento desactivable mediante las etiquetas think: el autor recomienda mantenerlo desactivado, ya que el modelo fue entrenado para responder directamente (`--think=false` en Ollama, `"reasoning_effort": "none"` en la API compatible con OpenAI, o `{"enable_thinking": false}` en llama.cpp).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso como modelo conversacional (`pipeline_tag: text-generation`).
- No incluye capacidades de vision: las cuantizaciones GGUF omiten la torre de vision de Qwen3.5.
- No se menciona soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional en italiano con caracter filosofico: el modelo responde en italiano moderno manteniendo una personalidad estoica, adecuado para aplicaciones de chat o educacion donde se busque un tono reflexivo y culturalmente anclado.
- Explicacion etimologica de terminos: el 69% de las respuestas de v2 comienzan con una etimologia latina o griega, lo que lo hace util para herramientas de aprendizaje de vocabulario italiano y latin.
- Divulgacion de cultura grecorromana: el modelo emplea imagenes y referencias del mundo clasico, adecuado para contenidos educativos de historia, filosofia o literatura.
- Apoyo a la ensenanza de latin: al estar entrenado en italiano y latin y explicar conceptos desde su raiz clasica, puede servir de apoyo en cursos de latin o humanidades.
- Prototipado local en equipos de consumo: con la cuantizacion Q4_K_M (5,8 GB) puede ejecutarse en Macs y PCs con 8-16 GB de memoria mediante Ollama o llama.cpp, lo que facilita pruebas y demos sin GPU dedicada.
- Despliegue con Ollama o servidor OpenAI-compatible: el repositorio incluye un `Modelfile` con el prompt de sistema y los ajustes recomendados, y el ejemplo de `llama-server` expone una API compatible con OpenAI con interfaz web en el puerto 8093, util para integrar el modelo en aplicaciones existentes.
- Generacion de contenido filosofico o reflexivo: con temperatura 0,7, top_p 0,8, top_k 20 y repeat penalty 1,1, el modelo puede producir textos de tono estoico para blogs o redes, siempre con revision humana por el riesgo de atribuciones inexactas.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados en la informacion disponible son los reportados por el autor en la model card:

| Metrica | Aurelia 9B v2 | Aurelia 9B v1 | Qwen3.5-9B (base) |
|---|---|---|---|
| Respuestas que comienzan con etimologia latina o griega (55 prompts fijos) | 69% | 4% | No disponible |
| Precision ITALIC | 77,3% | No disponible | 77,8% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: Q4_K_M ocupa 5,8 GB en disco; Q8_0 ocupa 9,8 GB. El autor sugiere Q4_K_M para Macs y PCs con 8-16 GB de memoria, y Q8_0 para equipos con 16 GB o mas (calidad cercana a bf16).
- GPU recomendadas: no disponible. La model card no especifica GPU concretas (A100, H100, RTX 4090, etc.); las recomendaciones se expresan en terminos de memoria del equipo.
- Cabe en GPU de consumo: si, segun el autor, en equipos con 8-16 GB de memoria para Q4_K_M y 16 GB o mas para Q8_0; no se detallan modelos de GPU concretos.
- Opciones de despliegue: llama.cpp (`llama-server` con API compatible con OpenAI e interfaz web en http://127.0.0.1:8093), Ollama (`ollama run pizzodavide93/aurelia:v2 --think=false` o creacion local con el `Modelfile`) y LM Studio. El ejemplo de llama.cpp usa `-c 8192`, `--jinja`, temperatura 0,7, top_p 0,8, top_k 20 y repeat penalty 1,1.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aurelia 9B v2 (GGUF) | ~9,2 B | No disponible | ITALIC 77,3%; 69% de respuestas con etimologia en 55 prompts fijos | Apache-2.0 | Hugging Face (0 descargas), biblioteca de Ollama |
| Qwen3.5-9B (modelo base) | ~9 B (no confirmado en la informacion) | No disponible | ITALIC 77,8% | Apache-2.0 | Hugging Face |
| Aurelia 9B v1 | ~9,2 B | No disponible | 4% de respuestas con etimologia en 55 prompts fijos | Apache-2.0 | Hugging Face (tag v1) |

No se dispone de datos de otros modelos comparables de la misma categoria (asistentes en italiano o latin) en la informacion proporcionada.

## Limitaciones y advertencias

- Etimologias erroneas: en palabras fuera de sus datos de entrenamiento el modelo puede producir etimologias verosimiles pero incorrectas.
- Deriva en tareas practicas: con el prompt de Aurelia tiende a introducir etimologias e imagenes antiguas incluso en tareas practicas, y puede fallar en aritmetica sencilla; el autor recomienda usar un prompt de sistema generico para tareas practicas.
- Errores de detalle en imagenes del mundo antiguo: las imagenes clasicas que emplea pueden contener pequenos errores de detalle.
- Atribuciones inexactas: puede atribuir citas de forma incorrecta; el autor recomienda verificarlas siempre.
- Sin vision: las cuantizaciones GGUF contienen solo el modelo de texto, sin la torre de vision de Qwen3.5.
- Contexto e idioma: no se declara la longitud maxima de contexto; los idiomas soportados son italiano y latin, por lo que el rendimiento en otros idiomas no esta garantizado.
- Licencia: Apache-2.0, igual que el modelo base Qwen3.5-9B; las fuentes de datos y sus licencias se detallan en la model card principal.
- Adopcion: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/MethosPi/aurelia-9b-GGUF
- Modelo base (fine-tune): https://huggingface.co/MethosPi/aurelia-9b
- Modelo original: Qwen3.5-9B (referenciado en la model card; no se proporciona URL)
- Ollama: `ollama run pizzodavide93/aurelia:v2 --think=false`
