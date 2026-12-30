# mradermacher/slime-0.8B-GGUF

## Resumen

slime-0.8B-GGUF es la version cuantizada en formato GGUF del modelo slime-0.8B, desarrollado por pinoutlabs (linaje qwen3_5 segun las etiquetas) y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 752 millones de parametros disenado para tareas de codigo, matematicas, razonamiento y conversacion en ingles, con licencia Apache 2.0.

La relevancia de esta publicacion reside en que ofrece el modelo en una amplia gama de cuantizaciones GGUF (desde Q2_K de 0,5 GB hasta f16 de 1,6 GB), lo que permite ejecutarlo en hardware modesto, incluidos portatiles sin GPU dedicada o GPU de consumo de gama media. El modelo puede desplegarse con llama.cpp, Ollama u otros motores compatibles con GGUF, con endpoints compatibles segun las etiquetas del repositorio.

La arquitectura mencionada en las etiquetas es qwen3_5 y el lenguaje de la model card es transformers, aunque no se detalla la estructura interna, la longitud de contexto ni los datos de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (linaje qwen3_5 segun etiquetas; detalle no disponible) |
| Parametros totales | 752.393.024 (~0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (y safetensors para el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es un transformer basado en la familia qwen3_5 segun las etiquetas del repositorio, con 752 millones de parametros en total. El repositorio cuantizado emplea quantize_version 2, output_tensor_quantised 1 y convert_type hf, lo que indica una conversion directa desde pesos Hugging Face a GGUF. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal en la informacion proporcionada.

Las cuantizaciones disponibles abarcan desde Q2_K hasta f16, pasando por variantes K-quant e IQ4_XS. El autor indica que no hay cuantizaciones weighted/imatrix disponibles por el momento, y que se pueden solicitar mediante una discusion en la comunidad. Las cuantizaciones recomiendas por el autor (marcadas como "fast, recommended") son Q4_K_S y Q4_K_M; Q6_K se anota como "very good quality" y Q8_0 como "fast, best quality".

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento (reasoning) y resolucion de problemas matematicos.
- Generacion y asistencia en codigo.
- Capacidades conversacionales segun las etiquetas `conversational`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitado a ingles segun el campo `language`.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Autocompletado y asistencia de codigo en editores ligeros: el modelo, con 0,8B parametros en cuantizacion Q4_K_M (~0,6 GB), cabe en memoria y puede ofrecer sugerencias de codigo en local con baja latencia.
- Generacion de scripts y snippets en pipelines de CI/CD: al ser pequeno y con licencia Apache 2.0, puede integrarse en herramientas de automatizacion para tareas de codigo repetitivas sin coste de API.
- Tutoria de matematicas en ingles: las etiquetas indican capacidades de math y reasoning; puede usarse para explicar problemas paso a paso en entornos educativos locales.
- Chatbot de proposito general en ingles: soporta conversacion y puede desplegarse con Ollama o llama.cpp en portatiles para asistentes locales.
- Prototipado rapido y evaluacion de pipelines: sirve como modelo de referencia ligero para validar infraestructura de inferencia (vLLM no soporta GGUF de forma nativa; llama.cpp y Ollama si).
- Educacion e investigacion en modelos pequenos: util para experimentos de cuantizacion, comparativas de calidad Q2-Q8 y estudios de eficiencia en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (los tamanos de archivo son la referencia principal de memoria):
  - Q2_K: 0,5 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: 0,5-0,6 GB
  - Q4_K_S / IQ4_XS / Q4_K_M: 0,6 GB
  - Q5_K_S / Q5_K_M: 0,7 GB
  - Q6_K: 0,7 GB
  - Q8_0: 0,9 GB
  - f16: 1,6 GB
- Cabe en cualquier GPU de consumo, incluida una RTX 3060 (12 GB) o incluso una RTX 3050 (8 GB); con cuantizaciones Q2-Q4 puede ejecutarse en iGPU o CPU.
- GPU recomendadas: no requiere GPU dedicada; con GPU de consumo (RTX 3060/4060/4090) la inferencia sera mas rapida, pero el modelo es apto para CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier motor compatible con GGUF; los endpoints compatibles estan indicados en las etiquetas. La libreria transformers aplica al modelo base en safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| slime-0.8B-GGUF | 752M | No disponible | Apache 2.0 | GGUF | Hugging Face |
| Modelos de ~0,5-1B comparables (p. ej. Qwen3-0.6B, Llama 3.2 1B) | 0,5-1B | No disponible en esta ficha | Apache 2.0 / Llama license | GGUF, safetensors | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada para realizar una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Tamano reducido (752M parametros): la profundidad de razonamiento y la precision en codigo y matematicas sera inferior a la de modelos de mayor tamano; el riesgo de alucinacion es considerable.
- No se dispone de longitud de contexto documentada; los usos conversacionales largos pueden degradarse.
- Riesgo de sesgos: no se documenta el dataset de entrenamiento ni filtros de sesgo.
- Licencia Apache 2.0: permitido uso comercial, modificacion y redistribucion con atribucion y aviso de licencia; no hay restricciones adicionales conocidas.
- Las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun las notas del autor; para produccion se recomienda Q4_K_M o superior.
- El autor no ha publicado cuantizaciones weighted/imatrix; la calidad de las cuantizaciones IQ4_XS puede variar frente a las K-quant.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: modelo sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/slime-0.8B-GGUF
- Modelo base: https://huggingface.co/pinoutlabs/slime-0.8B
- Pagina de descarga del autor: https://hf.tst.eu/model#slime-0.8B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
