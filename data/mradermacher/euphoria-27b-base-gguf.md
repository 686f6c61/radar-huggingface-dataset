# mradermacher/Euphoria-27B-Base-GGUF

## Resumen

Euphoria-27B-Base-GGUF es la version cuantizada en formato GGUF del modelo base ProjectEuphoria/Euphoria-27B-Base, un modelo de lenguaje de aproximadamente 26.896 millones de parametros (27B) especializado en escritura creativa y sometido a continued pretraining sobre el corpus ProjectEuphoria/Euphoria-Writing-Corpus-70M. La cuantizacion la firma mradermacher, un conocido generador de cuantizaciones GGUF para llama.cpp, y esta pensada para ejecutar el modelo en hardware de consumo y en entornos de inferencia local.

El modelo esta etiquetado como base (no instruct) y solo declara soporte de ingles. Su relevancia practica radica en que ofrece una alternativa de 27B orientada a generacion literaria y creativa con pesos GGUF listos para desplegar en llama.cpp, Ollama o servidores compatibles con la API de OpenAI (endpoints_compatible). No hay informacion publicada sobre licencia, arquitectura interna detallada, contexto maximo ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de tipo base, segun metadatos de transformers) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q3_K_S, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 (segun metadatos de la model card); mmproj Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base ProjectEuphoria/Euphoria-27B-Base) |

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos de la arquitectura en la informacion proporcionada: la model card solo indica que se trata de un modelo base (base_model: ProjectEuphoria/Euphoria-27B-Base) con aproximadamente 27B de parametros y que ha sido sometido a continued pretraining sobre el dataset ProjectEuphoria/Euphoria-Writing-Corpus-70M. No se especifica si emplea attention lineal, decodificacion especulativa, atencion completa o alguna variante hibrida, ni el numero total de tokens de entrenamiento, la composicion del dataset o si hubo etapas de RLHF o DPO.

La innovacion principal del repositorio es la cuantizacion: mradermacher ha generado cuantizaciones estaticas GGUF (Q2_K a Q8_0, mas IQ4_XS) junto con dos variantes del proyector multimodal (mmproj-Q8_0 de 0,7 GB y mmproj-f16 de 1,0 GB), lo que sugiere que el modelo base incorpora algun componente multimodal o de vision, aunque no se detalla en la informacion disponible. No constan cuantizaciones ponderadas ni imatrix en el momento de la publicacion.

## Capacidades

- Generacion de texto en ingles, con enfoque declarado en escritura creativa (creative-writing) y continuacion de texto.
- Modelo base: no esta ajustado para instrucciones ni conversacion, por lo que su uso natural es la continuacion de prompts, no el dialogo directo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales: la presencia de ficheros mmproj sugiere soporte multimodal (vision), aunque no se confirma en la model card.
- Endpoints compatibles con la API de OpenAI (etiqueta endpoints_compatible).

## Casos de uso

- Generacion literaria y narrativa: el modelo esta entrenado especificamente sobre un corpus de escritura creativa de 70M de tokens, por lo que es adecuado para continuar relatos, generar dialogos y producir prosa estilizada en ingles partiendo de un prompt semilla.
- Prototipado de asistentes de escritura: al ser un modelo base, puede integrarse como motor de sugerencias de continuacion en editores de texto o herramientas de escritura asistida, con la ventaja de que los pesos GGUF permiten ejecucion local sin enviar datos a terceros.
- Experimentacion en inferencia local: las cuantizaciones Q4_K_S (15,7 GB) y Q8_0 (28,7 GB) permiten probar el modelo en GPU de consumo y en estaciones de trabajo con 16-32 GB de VRAM mediante llama.cpp u Ollama.
- Investigacion en continued pretraining: el modelo y su corpus asociado (Euphoria-Writing-Corpus-70M) sirven como punto de partida para estudios sobre especializacion de LLM en dominios creativos y comparacion de tecnicas de cuantizacion.
- Despliegue en servidores compatibles con OpenAI: la etiqueta endpoints_compatible permite sustituir llamadas a la API de OpenAI por este modelo en pipelines existentes sin reescribir el codigo cliente.
- Evaluacion de cuantizaciones: la disponibilidad de 11 variantes GGUF (Q2_K a Q8_0, IQ4_XS) facilita estudios comparativos de calidad frente a tamano en modelos de ~27B.
- Generacion de contenido en lote: para tareas de produccion masiva de texto creativo en ingles (sinas, descripciones, guiones) donde el coste por token y la privacidad importan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12 GB con Q2_K (11,2 GB), 14-15 GB con Q3_K_M (13,6 GB), 16-17 GB con Q4_K_S (15,7 GB), 29-30 GB con Q8_0 (28,7 GB), mas overhead de contexto KV cache (no cuantificado en la informacion disponible).
- GPU recomendadas: para Q4_K_S, GPU de 24 GB como RTX 4090, RTX 3090 o A10G; para Q8_0, A100 40GB, H100 o configuraciones multi-GPU; para Q2_K/Q3_K_M, GPU de 16 GB como RTX 4080 o RTX 4060 Ti 16GB.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4_K_S o inferiores; en GPUs de 16 GB con Q2_K o Q3_K_M; en GPUs de 8-12 GB solo con cuantizaciones muy agresivas y descarga parcial a RAM (no recomendado).
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con la API de OpenAI (etiqueta endpoints_compatible), y en el modelo base original tambien transformers. No se menciona soporte explicito de vLLM o TGI para la version GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Euphoria-27B-Base-GGUF | ~27B | no disponible | no disponible | GGUF en HF (mradermacher) | Especializado en escritura creativa, solo ingles |
| Modelo base Euphoria-27B-Base | ~27B | no disponible | no disponible | safetensors en HF (ProjectEuphoria) | Version sin cuantizar |
| Alternativas de ~27B (p. ej. familias tipo Gemma/Llama/Qwen) | 27-32B | no disponible en esta ficha | varian | amplia | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Modelo base sin ajuste instructivo: no responde de forma fiable a instrucciones directas; requiere prompts de continuacion o un ajuste posterior (SFT/RLHF) para uso conversacional.
- Solo ingles: no se declara soporte de castellano ni de otros idiomas, por lo que su uso en espanol producira resultados de calidad no garantizada.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base ProjectEuphoria/Euphoria-27B-Base antes de desplegarlo en produccion.
- Riesgo de alucinacion: al ser un modelo base entrenado parcialmente sobre un corpus creativo, es probable que genere contenido plausible pero no verificado; no debe usarse como fuente de hechos sin validacion.
- Sesgos conocidos: no hay informacion sobre evaluaciones de sesgo o seguridad en la informacion disponible.
- Cuantizaciones de baja precision (Q2_K, Q3_K_M) pueden degradar notablemente la calidad; se recomienda Q4_K_S o superior para uso serio.
- No hay cuantizaciones ponderadas ni imatrix disponibles en el momento de la publicacion, lo que limita la optimizacion de calidad por bit.
- El repositorio tiene 119,5 GB en total (todas las cuantizaciones y ficheros), por lo que conviene descargar solo la variante necesaria.
- Sin datos de benchmarks publicados: no es posible comparar su rendimiento objetivo con alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Euphoria-27B-Base-GGUF
- Modelo base: https://huggingface.co/ProjectEuphoria/Euphoria-27B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/ProjectEuphoria/Euphoria-Writing-Corpus-70M
- Pagina de resumen del modelo (mradermacher): https://hf.tst.eu/model#Euphoria-27B-Base-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
