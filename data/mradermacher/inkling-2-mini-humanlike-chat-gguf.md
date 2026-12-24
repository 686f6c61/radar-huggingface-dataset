# mradermacher/Inkling-2-Mini-Humanlike-Chat-GGUF

## Resumen

Inkling-2-Mini-Humanlike-Chat-GGUF es la version cuantizada en formato GGUF del modelo LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat, publicada por mradermacher. Se trata de un modelo conversacional orientado a roleplay, personajes y llamadas a herramientas (tool calling / function calling), con soporte para ingles y ruso, publicado bajo licencia Apache 2.0.

La informacion disponible en la model card es muy limitada: no se detallan el numero de parametros, la longitud de contexto, el numero de tokens de entrenamiento ni los datos de entrenamiento. Las etiquetas del repositorio indican que el modelo base es de tipo MoE (mixture of experts) y que incorpora adaptadores LoRA/PEFT sobre una arquitectura denominada inkling2-loop, pero no se especifican dimensiones ni configuracion de expertos.

El repositorio incluye cuantizaciones estaticas del modelo original para su uso con llama.cpp y otras herramientas compatibles con GGUF, con un tamano total de repo de 27.9 GB y un fichero Q4_K_S de 16.2 GB. No hay datos de benchmarks publicados ni informacion sobre el pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) segun etiquetas del repositorio (variante inkling2-loop); detalle de configuracion no disponible |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado y no debe usarse para inferir tamano) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_S, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 (y mmproj-f16 / mmproj-Q8_0 para el componente multimodal) |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien safetensors en el modelo base) |

## Arquitectura y entrenamiento

La unica informacion disponible sobre la arquitectura procede de las etiquetas del repositorio, que indican un modelo de tipo MoE (mixture of experts) con el identificador "inkling2" y la variante "inkling2-loop". El modelo base incorpora un adaptador LoRA/PEFT sobre dicha arquitectura, segun las etiquetas `lora` y `peft`. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, numero de expertos ni sobre innovaciones tecnicas concretas.

Tampoco hay datos sobre el entrenamiento: ni numero de tokens, ni composicion del dataset, ni si se aplico RLHF, DPO u otras tecnicas de alineacion. El modelo base se distribuye en safetensors con etiquetas que mencionan `nvfp4` y `mxfp8`, lo que sugiere formatos de cuantizacion de baja precision para el modelo original, pero no se detalla el uso.

## Capacidades

- Generacion de texto conversacional orientada a roleplay y personajes (etiquetas `conversational`, `roleplay`, `character`, `humanlike`).
- Soporte de tool calling y function calling (etiquetas `tool-calling`, `function-calling`).
- Capacidad multimodal: el repositorio incluye ficheros `mmproj` (f16 y Q8_0) para un componente multimodal, aunque no se detalla que modalidades cubre.
- Multilingue restringido a ingles y ruso.
- Integracion compatible con vLLM y transformers segun las etiquetas `vllm` y `transformers`.
- No se especifican capacidades de razonamiento avanzado, modo de pensamiento, codigo o matematicas.

## Casos de uso

- Chatbots de personaje y roleplay: el modelo esta etiquetado especificamente para roleplay y personajes, por lo que encaja en aplicaciones de entretenimiento conversacional o agentes de caracter.
- Asistentes conversacionales en produccion: al soportar tool calling y function calling, puede integrarse en flujos que requieran invocar APIs o funciones externas durante una conversacion.
- Despliegue en local con llama.cpp u Ollama: al ofrecer cuantizaciones GGUF desde Q2_K hasta Q8_0, permite ejecutar el modelo en equipos con recursos moderados.
- Aplicaciones multilingues ingles-ruso: util para productos dirigidos a usuarios de ambos idiomas.
- Servidores de inferencia con vLLM: la etiqueta `vllm` indica compatibilidad con este motor para despliegues de alta concurrencia.
- Experimentacion con adaptadores LoRA: al tratarse de un modelo base con adaptador LoRA/PEFT, puede servir de punto de partida para ajuste fino o investigacion sobre la arquitectura inkling2-loop.
- Sistemas con componente multimodal: los ficheros mmproj permiten habilitar entrada multimodal en herramientas compatibles, aunque la modalidad concreta no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la cuantizacion Q4_K_S ocupa 16.2 GB, por lo que se necesita aproximadamente esa cifra mas overhead de contexto y KV cache. Las cuantizaciones Q2_K y Q3_K son sensiblemente menores, pero no se publican sus tamanos exactos. El repositorio completo ocupa 27.9 GB.
- GPU recomendadas: no disponible (no se especifican GPU concretas en la informacion).
- Cabe en consumer GPU: la cuantizacion Q4_K_S (16.2 GB) no cabe en GPUs con menos de 24 GB, como RTX 4090 (24 GB), donde encajaria con margen limitado para contexto. En GPUs de 16 GB o menos seria necesario usar cuantizaciones de menor precision (Q3_K, Q2_K).
- Opciones de despliegue: llama.cpp, Ollama u otras herramientas compatibles con GGUF; vLLM y transformers para el modelo base en safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria o tamano con datos verificables.

## Limitaciones y advertencias

- La model card no proporciona informacion sobre sesgos conocidos ni evaluaciones de seguridad.
- No hay datos de benchmarks que permitan evaluar el riesgo de alucinacion o la calidad del razonamiento.
- La longitud de contexto no esta documentada, por lo que no se puede planificar su uso en tareas de contexto largo sin verificacion previa.
- Soporte de idiomas limitado a ingles y ruso; no se garantiza el rendimiento en castellano.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del adaptador LoRA original (LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat) ante posibles restricciones adicionales.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar notablemente la calidad respecto a Q4_K_S.
- No estan disponibles las cuantizaciones ponderadas/imatrix en el momento de publicacion de esta ficha.
- El recuento de parametros del repositorio no esta verificado; no debe usarse para inferir el tamano del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Inkling-2-Mini-Humanlike-Chat-GGUF
- Vista general de cuantizaciones: https://hf.tst.eu/model#Inkling-2-Mini-Humanlike-Chat-GGUF
- Modelo base: https://huggingface.co/LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes y FAQ de cuantizaciones: https://huggingface.co/mradermacher/model_requests
- Comparativa de calidad de cuantizaciones (grafico): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Proveedor de infraestructura: https://www.nethype.de/
