# mradermacher/ferdowsi-2b-v1-GGUF

## Resumen

Ferdowsi 2B v1 es un modelo de lenguaje bilingue persa-ingles desarrollado por ClueyLabs, en fase de vista previa de investigacion (research preview). Esta orientado a tareas de conversacion, razonamiento con modo thinking, llamada a herramientas (tool calling) e inferencia multimodal, segun indican los metadatos del repositorio. El modelo base cuenta con 1.942.653.248 parametros en pesos completos segun los metadatos del Hub, lo que lo situa en la categoria de modelos pequenos aptos para ejecucion local.

La ficha que nos ocupa corresponde a la version cuantizada en formato GGUF publicada por mradermacher, que ofrece un abanico de cuantizaciones estaticas desde Q2_K hasta f16, junto con ficheros mmproj que apuntan a un componente multimodal. El repositorio ocupa 19,7 GB en total y acumula 2307 descargas desde su creacion el 23 de diciembre de 2026.

Su relevancia actual radica en la escasez de modelos pequenos con soporte nativo de persa y capacidades de tool calling y thinking, lo que permite desplegar asistentes en entornos con recursos limitados y sin dependencia de APIs en la nube. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (los tags sugieren una familia derivada de Qwen3.5; no se confirma el detalle arquitectonico) |
| Parametros totales | 1.942.653.248 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16; tambien existen cuantizaciones ponderadas/imatrix en un repositorio separado (sufijo i1) |
| Idiomas soportados | Persa (fa) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio cuantizado); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

No se dispone de detalles oficiales sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni la aplicacion de tecnicas de alineacion como RLHF o DPO. El modelo aparece etiquetado con la familia Qwen3.5, lo que sugiere que deriva de la arquitectura de esa familia, pero la model card no confirma tipos de atencion, capas, dimensiones ocultas ni estrategia de ventana de contexto.

Los elementos distintivos documentados en la informacion disponible son su caracter bilingue persa/ingles, la inclusion de capacidades de tool calling y de razonamiento con modo thinking (etiquetas think), asi como un componente multimodal que se manifiesta en los ficheros mmproj del repositorio GGUF. Igualmente se menciona que el modelo soporta despliegue mediante vLLM y transformers, lo que implica compatibilidad con safetensors en la version original.

## Capacidades

- Generacion de texto conversacional en persa e ingles.
- Razonamiento con modo thinking (segun los tags del repositorio).
- Soporte de tool calling / function calling.
- Capacidad multimodal, evidenciada por los ficheros mmproj en el repositorio GGUF.
- Orientacion a investigacion (research preview), no a produccion estable.
- Compatibilidad con transformers, vLLM y endpoints compatibles.
- No se documentan capacidades de audio ni de codigo especializadas.

## Casos de uso

- Asistentes conversacionales en persa para atencion al cliente: el modelo ofrece conversacion multi-turno en persa con soporte de cine de herramientas, apto para flujos de resolucion de incidencias en entornos donde impera el idioma local.
- Agentes ligeros con tool calling: dada su capacidad declarada de function calling, puede integrarse en orquestadores que invoquen APIs externas para consultas de datos, reservas o busquedas.
- Traduccion y asistencia bilingue persa-ingles: util en documentacion tecnica, atencion internacional y revisiones cruzadas de contenido entre ambos idiomas.
- Procesamiento multimodal de documentos escaneados: gracias a los ficheros mmproj, puede procesar imagenes combinadas con texto para extraer informacion de formularios o capturas.
- Despliegue local en portatiles o equipos modestos: al tratarse de un modelo de ~2B parametros con cuantizaciones de 1,1 a 1,6 GB, cabe en GPUs consumer y computo CPU con llama.cpp u Ollama.
- Razonamiento asistido con modo thinking: util para tareas de analisis breve donde el modelo explicita su cadena de razonamiento antes de responder.
- Prototipado de investigacion en PLN persa: como research preview, permite experimentar con modelos pequenos en este idioma antes de escalar a versiones mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 1,1 y 1,6 GB para cuantizaciones Q2_K a Q5_K_M; aproximadamente 2,2 GB en Q8_0 y 4,0 GB en f16 (sin contar el coste de la clave KV y el contexto).
- GPU recomendadas: cualquier GPU consumer con al menos 3-4 GB de VRAM (GTX 1660, RTX 3060 en adelante, RTX 4090 sobrada). Para maximizar throughput, A10, L4 o A100 si se sirve en produccion con vLLM.
- Cabe en GPU consumer: si, con holgura en cuantizaciones Q4 a Q5.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (para pesos en safetensors), transformers, servidores compatibles con endpoints GGUF.
- Latencia y throughput: no disponibles en la documentacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ferdowsi 2B v1 (este) | 1,94B | No disponible | Persa, ingles | Apache 2.0 | GGUF (mradermacher) y safetensors (ClueyLabs) |
| Qwen2.5 1.5B Instruct | 1,54B | 32K (segun documentacion publica de Qwen) | Multilingue | Apache 2.0 | Hugging Face |
| Gemma 2 2B | 2,6B | 8K | Multilingue | Gemma Terms | Hugging Face |

Nota: la comparativa con Qwen y Gemma se ofrece como referencia de categoria, pero no se dispone de evaluaciones publicas comparativas del modelo Ferdowsi frente a ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo en fase research preview: no se garantiza estabilidad ni mantenimiento continuado.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: inherente a modelos de ~2B parametros; no se publican evaluaciones específicas.
- Idioma: soporte limitado a persa e ingles; el rendimiento en otros idiomas no esta garantizado.
- Contexto: la longitud de contexto no esta publicada, por lo que es arriesgado asumir ventanas amplias.
- Licencia: Apache 2.0 permite uso comercial, pero al ser un modelo de investigacion conviene revisar la model card del modelo base por si hubiera condiciones adicionales.
- Multimodalidad: la documentacion no detalla que modalidades cubre el componente mmproj (por ejemplo, imagen o audio); conviene verificar antes de ponerlo en produccion.
- No hay evaluaciones de seguridad ni de robustez publicadas.

## Enlaces

- Modelo cuantizado GGUF: https://huggingface.co/mradermacher/ferdowsi-2b-v1-GGUF
- Modelo base (ClueyLabs): https://huggingface.co/ClueyLabs/ferdowsi-2b-v1
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/ferdowsi-2b-v1-i1-GGUF
- Vista general de cuantizaciones: https://hf.tst.eu/model#ferdowsi-2b-v1-GGUF
- Guia de uso de GGUFs (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
