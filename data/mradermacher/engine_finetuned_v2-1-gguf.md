# mradermacher/Engine_Finetuned_V2.1-GGUF

## Resumen
`mradermacher/Engine_Finetuned_V2.1-GGUF` es una coleccion de cuantizaciones en formato GGUF del modelo base `SpaceYL/Engine_Finetuned_V2.1`, publicada por el usuario mradermacher el 12 de abril de 2025. Se trata de una adaptacion conversacional afinada (finetune) orientada al idioma ingles, con aproximadamente 3.085 millones de parametros segun los metadatos del Hub, lo que la situa en la franja de los modelos de 3B. El repositorio no incluye pesos originales en safetensors, sino conversiones estaticas a GGUF listas para motores de inferencia locales como llama.cpp u Ollama.

La relevancia practica de esta ficha es acotada: el modelo base carece de documentacion publica sobre arquitectura, datos de entrenamiento o benchmarks, y la licencia no aparece declarada en la informacion disponible. Su utilidad radica en que permite ejecutar un finetune de 3B en hardware de consumo, con tamanos de cuantizacion que van de 1,4 GB (Q2_K) a 6,3 GB (f16). El repo completo ocupa 27,9 GB, principalmente por la suma de todos los ficheros GGUF parciales.

El autor advierte que solo se han generado cuantizaciones estaticas; las versiones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion y podrian no llegar a publicarse sin peticion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de `SpaceYL/Engine_Finetuned_V2.1`) |
| Parametros totales | 3.085.938.688 (~3,09B segun metadatos Hub) |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (estatico, sin imatrix) |

## Arquitectura y entrenamiento
No hay informacion publicada sobre la arquitectura del modelo base `SpaceYL/Engine_Finetuned_V2.1`: el repositorio GGUF no detalla si se trata de un transformer denso o de una variante hibrida, ni proporciona datos de longitud de contexto, embeddings o atencion. Por el numero de parametros (~3,09B) y el rango de cuantizaciones, todo apunta a un transformer denso de ~3B, pero es una inferencia no confirmada por la documentacion.

Respecto al entrenamiento, no se documenta el numero de tokens, la composicion del dataset, el ajuste por instrucciones o si hubo fases de RLHF o DPO. La model card solo indica que el modelo base es un finetune conversacional (`conversational` en los tags) y que mradermacher actua unicamente como cuantizador. Tampoco se describen innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento.

## Capacidades
- Generacion de texto conversacional en ingles (tag `conversational`).
- Compatibilidad con endpoints tipo OpenAI segun el tag `endpoints_compatible`.
- Inferencia local mediante llama.cpp y otros motores compatibles con GGUF.
- Razonamiento, codigo, matematicas, vision o audio: no disponible; no se documentan capacidades especificas mas alla del dialogo.
- Tool calling, function calling y modos de agentes: no disponible.
- Capacidades multilingues: limitadas al ingles según el campo `language`.
- Capacidad especial de thinking mode o etiquetas think: no documentada.

## Casos de uso
- Asistente conversacional local: el modelo puede desplegarse en un portatil o equipo de escritorio de consumo con Q4_K_M (2,0 GB) y usarse como chatbot en ingles sin envio de datos a terceros, gracias a que todo el peso cabe en memoria.
- Prototipado rapido de aplicaciones de chat: la variante Q4_K_S se etiqueta como "fast, recommended" y permite iterar sobre prompts con latencia baja en CPUs modernas con AVX2 o GPU basicas, antes de invertir en modelos mayores.
- Evaluacion de finetunes propietarios: sirve para experimentar con el finetune `SpaceYL/Engine_Finetuned_V2.1` sin necesidad de disponer de GPUs de datacenter, usando cuantizaciones Q3_K_S o IQ4_XS en entornos con VRAM reducida.
- Integracion en herramientas de escritorio compatibles con GGUF: editores, IDEs o clientes de chat que consumen ficheros GGUF pueden cargar directamente cualquiera de las cuantizaciones ofrecidas, incluida Q8_0 (3,4 GB) cuando se busca maxima fidelidad.
- Educacion y pruebas de cuantizacion: la tabla de cuantizaciones de la model card permite comparar perplejidad y calidad percibida entre Q2_K, Q3_K y Q4_K para estudiar el impacto en un modelo de ~3B, sin necesidad de datos propietarios.
- Servicio de inferencia en hardware heterogeneo: con formatos que van de 1,4 GB a 6,3 GB, el modelo se adapta a configuraciones diversas (Raspberry Pi con RAM suficiente para Q2_K, mini-PC para Q4_K_M, GPU consumer para Q8_0/f16).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada (solo pesos, sin margen para KV cache ni activaciones): Q2_K ~1,4 GB; Q3_K_S ~1,6 GB; Q3_K_M ~1,7 GB; Q3_K_L ~1,8 GB; IQ4_XS ~1,9 GB; Q4_K_S y Q4_K_M ~2,0 GB; Q5_K_S y Q5_K_M ~2,3 GB; Q6_K ~2,6 GB; Q8_0 ~3,4 GB; f16 ~6,3 GB.
- GPU consumer: todas las cuantizaciones hasta Q8_0 caben en GPUs con 4-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, GTX 1660 Super). Las variantes Q2_K a Q4_K_M incluso podrian ejecutarse completamente en iGPU con memoria unificada.
- GPU profesionales: A100, H100, RTX 4090 o L40S soportan con holgura cualquier cuantizacion; para f16 (6,3 GB) basta una GPU con 8 GB o mas.
- Despliegue: llama.cpp, Ollama, LM Studio y otros motores que consumen GGUF. No se proporciona informacion sobre soporte en vLLM o TGI (no disponible).
- Latencia y throughput: no disponibles; no se publican mediciones de tokens por segundo ni tiempos de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Engine_Finetuned_V2.1-GGUF (este modelo) | ~3,09B | no disponible | no disponible | GGUF (estatico) |
| Llama 3.2 3B Instruct (Meta) | 3,21B | 128K | Llama 3.2 Community | GGUF safetensors, ampliamente cuantizado |
| Qwen2.5 3B Instruct | 3,09B | 32K | Apache 2.0 | safetensors y GGUF |
| Phi-3.5-mini (Microsoft) | 3,8B | 128K | MIT | safetensors y GGUF |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo evaluado, y la licencia del finetune no aparece declarada, lo que impide confirmar si es apto para uso comercial en terminos equivalentes a Qwen2.5 o Phi-3.5-mini.

## Limitaciones y advertencias
- Ausencia total de informacion sobre arquitectura, contexto y dataset, lo que dificulta evaluar su idoneidad en produccion.
- No se publican benchmarks; no es posible comparar objetivamente su calidad con modelos de 3B conocidos.
- Licencia no declarada: no se puede asumir uso comercial permitido. La licencia del finetune tambien depende de la del modelo base `SpaceYL/Engine_Finetuned_V2.1`, que no consta en la informacion disponible.
- Solo ingles: no hay evidencia de soporte multilingue.
- Riesgo de alucinacion no cuantificado; en un finetune conversacional sin documentacion de datos, es esperable un comportamiento errático en dominios especializados.
- Las cuantizaciones Q2_K y Q3_K_S pueden degradar notablemente la calidad (la propia model card marca Q3_K_M como "lower quality").
- No se han generado cuantizaciones imatrix ni ponderadas; las static quants tienen peor relacion calidad/tamano que las segundas.
- La fecha de creacion (abril de 2025) y el bajo numero de descargas (80) sugieren un modelo de nicho con escaso soporte comunitario.
- f16 (6,3 GB) se etiqueta como "overkill" para un modelo de 3B; no aporta calidad adicional relevante frente a Q8_0.

## Enlaces
- Hugging Face (modelo GGUF): https://huggingface.co/mradermacher/Engine_Finetuned_V2.1-GGUF
- Modelo base: https://huggingface.co/SpaceYL/Engine_Finetuned_V2.1
- Pagina de resumen del autor: https://hf.tst.eu/model#Engine_Finetuned_V2.1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones del autor: https://huggingface.co/mradermacher/model_requests
