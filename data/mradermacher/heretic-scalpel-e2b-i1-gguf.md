# mradermacher/Heretic-Scalpel-E2B-i1-GGUF

## Resumen

Heretic-Scalpel-E2B-i1-GGUF es una coleccion de cuantizaciones GGUF del modelo base aifeifei798/Heretic-Scalpel-E2B, publicada por mradermacher, un conocido creador de cuantizaciones para el ecosistema llama.cpp. El modelo original tiene 4.647.450.147 parametros totales (segun los safetensors del repo base) y esta construido sobre la familia Gemma (la model card enlaza a la licencia de Gemma 4). El nombre "E2B" sugiere una variante eficiente de 2B parametros activos, aunque el dato real de safetensors indica 4,6B totales, lo que apunta a una arquitectura con parametros compartidos o embeddings de gran tamano.

La relevancia de esta publicacion es practica: ofrece 15 cuantizaciones con imatrix (desde Q2_K hasta Q6_K, incluyendo variantes IQ) que permiten ejecutar el modelo en hardware de consumo, desde equipos con 4 GB de VRAM hasta estaciones con 8 GB. El uso de imatrix ponderado mejora la calidad de las cuantizaciones de baja precision respecto a las estaticas, que estan disponibles en un repo separado.

Este repo no contiene pesos en safetensors ni el modelo original: es exclusivamente un paquete de distribucion de cuantizaciones GGUF para inferencia local. Para entrenamiento o fine-tuning hay que acudir al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de la familia Gemma; detalles no publicados en la informacion disponible) |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas fichero imatrix |
| Idiomas soportados | en |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | GGUF (cuantizaciones) y fichero imatrix |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. El nombre del modelo base (Heretic-Scalpel-E2B) y el enlace a la licencia de Gemma 4 sugieren una derivacion de la familia Gemma, pero no se confirma si se trata de un transformer denso, un modelo con atencion lineal o una arquitectura hibrida. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La unica informacion tecnica concreta de este repo es el proceso de cuantizacion: mradermacher ha generado las cuantizaciones con el metodo i1 (imatrix ponderado), que calcula una matriz de importancia a partir de un corpus de calibracion para preservar mejor los pesos relevantes en precisiones bajas. El fichero imatrix incluido (0,1 GB) permite a otros usuarios generar sus propias cuantizaciones con el mismo esquema. Las cuantizaciones i1 suelen superar a las estaticas equivalentes en perplejidad, especialmente en el rango Q2-Q4.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" del repo indica que el modelo esta ajustado para dialogos multi-turno.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede servirse a traves de APIs compatibles con el formato de Hugging Face.
- Inferencia local en CPU y GPU mediante llama.cpp y derivados (Ollama, LM Studio, etc.).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se dispone de informacion sobre tool calling, function calling, agentes, vision, audio ni modos de razonamiento extendido.

## Casos de uso

- Asistentes conversacionales locales: el modelo puede ejecutarse en un portatil con 8 GB de RAM usando la cuantizacion i1-Q4_K_M (3,5 GB), lo que permite desplegar un chatbot de ingles sin conexion ni coste de API.
- Prototipado rapido de aplicaciones de chat: gracias a su reducido tamano, se puede integrar en un backend con llama.cpp u Ollama para validar flujos conversacionales antes de escalar a modelos mayores.
- Generacion de texto en dispositivos con recursos limitados: la cuantizacion i1-Q2_K (3,1 GB) permite ejecucion en equipos con 4 GB de VRAM o RAM, adecuada para tareas de redaccion asistida de baja exigencia.
- Educacion e investigacion: sirve como caso de estudio de cuantizacion con imatrix, comparando la calidad de las distintas variantes i1 frente a las estaticas del repo hermano.
- Filtrado y clasificacion de texto en ingles: tareas de etiquetado o resumen simple que no requieren razonamiento complejo y se benefician de la baja latencia de un modelo de ~4,6B parametros cuantizado.
- Despliegue en entornos air-gapped: al ser un GGUF autocontenido, se puede distribuir en redes aisladas sin dependencias de servicios en la nube, util en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: i1-Q2_K ~3,1 GB; i1-IQ3_M ~3,2 GB; i1-Q4_K_M ~3,5 GB; i1-Q5_K_M ~3,7 GB; i1-Q6_K ~3,9 GB (mas overhead de contexto y KV cache, tipicamente 0,5-2 GB adicionales).
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070) para las cuantizaciones Q4-Q6; GPUs con 4 GB (GTX 1650, RTX 3050) solo para Q2-Q3.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6 GB o mas usando Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF. No es compatible con vLLM ni TGI en formato GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Heretic-Scalpel-E2B (este repo, GGUF) | 4,6B | no disponible | apache-2.0 | GGUF | Cuantizaciones i1 con imatrix, solo ingles |
| Heretic-Scalpel-E2B-GGUF (estatico) | 4,6B | no disponible | apache-2.0 | GGUF | Mismo modelo, cuantizaciones estaticas sin imatrix |
| Modelo base aifeifei798/Heretic-Scalpel-E2B | 4,6B | no disponible | apache-2.0 | safetensors | Pesos originales para entrenamiento o conversion |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- No hay informacion publica sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base.
- La licencia apache-2.0 convive con un enlace a la licencia de Gemma 4; conviene verificar las condiciones reales del modelo base antes de un uso comercial, ya que la licencia de Gemma impone restricciones adicionales de uso aceptable.
- Al ser una cuantizacion de baja precision, las variantes Q2 y Q3 degradan la calidad respecto al modelo original; para produccion se recomienda Q4_K_M o superior.
- El repo pesa 50,2 GB en total por incluir todas las variantes; hay que descargar solo el fichero GGUF necesario.
- No se confirma soporte de tool calling, agentes ni contexto largo; no asumir estas capacidades sin validacion empirica.
- El modelo base tiene 0 likes y pocas senales de validacion comunitaria; tratarlo como experimental.

## Enlaces

- Repo Hugging Face: https://huggingface.co/mradermacher/Heretic-Scalpel-E2B-i1-GGUF
- Modelo base: https://huggingface.co/aifeifei798/Heretic-Scalpel-E2B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Heretic-Scalpel-E2B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Heretic-Scalpel-E2B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
