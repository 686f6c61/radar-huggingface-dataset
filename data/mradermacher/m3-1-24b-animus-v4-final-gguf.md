# mradermacher/M3.1-24B-Animus-V4-Final-GGUF

## Resumen

M3.1-24B-Animus-V4-Final-GGUF es la version cuantizada en formato GGUF del modelo Darkhn/M3.1-24B-Animus-V4-Final, un ajuste fino (finetune) de un modelo de la familia Mistral con 23.572.403.200 parametros (aproximadamente 24B). El modelo esta especializado en roleplay y chat, entrenado sobre datasets relacionados con el universo "Wings of Fire" (WOF_QA_V2, WOF_Pretraining y WOF_V4_Combined_Dataset_deslopped_cleaned). Las cuantizaciones han sido generadas por mradermacher.

Este repositorio proporciona cuantizaciones estaticas en formato GGUF listas para usar con llama.cpp y herramientas compatibles, lo que permite ejecutar un modelo de 24B en hardware de consumo con requisitos de VRAM reducidos (desde 9 GB en Q2_K hasta 25,2 GB en Q8_0). El modelo base esta etiquetado como Mistral, lo que sugiere una arquitectura transformer densa derivada de esa familia, aunque no se especifican detalles de contexto ni de entrenamiento en la informacion disponible.

La relevancia de esta ficha radica en que permite evaluar rapidamente un modelo de roleplay especializado en un dominio concreto (Wings of Fire) y decidir si su cuantizacion GGUF encaja en un despliegue local. La licencia MNPL-0.1 (Mistral Non-Production License) restringe el uso comercial, un caveat importante para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetado como Mistral; detalles no disponibles) |
| Parametros totales | 23.572.403.200 (~24B) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; ademas mmproj-Q8_0 y mmproj-f16 (suplemento multimodal) |
| Idiomas soportados | Ingles (en) |
| Licencia | MNPL-0.1 (Mistral Non-Production License) |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base Darkhn/M3.1-24B-Animus-V4-Final es un finetune de un modelo de la familia Mistral con ~24B parametros, etiquetado con los tags "mistral", "finetune", "roleplay", "chat" y "wings-of-fire". No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si se aplicaron tecnicas de RLHF o DPO. Los datasets declarados son Darkhn/WOF_QA_V2, Darkhn/WOF_Pretraining y Darkhn/WOF_V4_Combined_Dataset_deslopped_cleaned, todos orientados al dominio de Wings of Fire.

La cuantizacion GGUF ha sido realizada por mradermacher mediante cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). Se ofrecen tambien cuantizaciones ponderadas/imatrix en un repositorio separado (M3.1-24B-Animus-V4-Final-i1-GGUF). La presencia de ficheros mmproj (Q8_0 y f16) indica que el modelo base podria tener componente multimodal (vision), aunque no se detalla en la informacion disponible. No se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y chat conversacional orientado a roleplay.
- Especializacion en el universo Wings of Fire (preguntas y respuestas, narrativa y personajes de ese dominio).
- Capacidad multimodal potencial: el repositorio incluye ficheros mmproj (suplemento multimodal), lo que sugiere soporte de vision en el modelo base, aunque no se detalla su funcionamiento.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo ingles declarado.
- Modo de razonamiento (thinking): no disponible en la informacion.

## Casos de uso

- Roleplay conversacional local: el modelo puede mantener conversaciones multi-turno interpretando personajes del universo Wings of Fire, ejecutandose en local via llama.cpp con cuantizaciones Q4_K_M (14,4 GB) en una GPU de consumo.
- Generacion de fanfiction y narrativa: dado su entrenamiento sobre WOF_QA_V2 y WOF_Pretraining, es adecuado para generar relatos coherentes con el lore de Wings of Fire en ingles.
- Asistente de preguntas y respuestas sobre Wings of Fire: el dataset WOF_QA_V2 sugiere capacidad para responder preguntas factuales del dominio; util como chatbot tematico.
- Prototipado de chatbots de personaje en entornos de desarrollo: con cuantizaciones Q2_K (9 GB) o Q3_K_S (10,5 GB) se puede desplegar en GPUs de 12 GB para pruebas rapidas sin coste de API.
- Evaluacion de finetunes de dominio: investigadores pueden comparar el comportamiento de este finetune frente al modelo base Mistral para medir el efecto del ajuste en un dominio concreto.
- Integracion en pipelines de generacion de contenido creativo: mediante la API compatible de llama.cpp o servidores como Ollama, se puede integrar en herramientas de escritura asistida en ingles.
- Experimentos multimodales (si se confirma el soporte): los ficheros mmproj permiten probar entrada de imagenes junto con texto en llama.cpp, aunque la informacion disponible no detalla el alcance.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~9,0 GB; Q3_K_S ~10,5 GB; Q3_K_M ~11,6 GB; Q3_K_L ~12,5 GB; IQ4_XS ~13,0 GB; Q4_K_S ~13,6 GB; Q4_K_M ~14,4 GB; Q5_K_S ~16,4 GB; Q5_K_M ~16,9 GB; Q6_K ~19,4 GB; Q8_0 ~25,2 GB. A estos valores hay que sumar overhead de contexto KV cache y el suplemento multimodal (0,6-1,0 GB) si se usa.
- GPU recomendadas: para Q4_K_M (~14,4 GB) se necesita al menos una GPU de 16 GB (RTX 4080/4090 16-24 GB, A10, L4). Para Q8_0 (~25,2 GB) se recomienda A100 40 GB, H100 o RTX 4090 24 GB con offload parcial.
- Cabe en consumer GPU: si, en RTX 3090/4090 (24 GB) con cuantizaciones hasta Q6_K (~19,4 GB) o Q8_0 con margen ajustado; en GPUs de 12 GB con Q2_K/Q3_K_S.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base en transformers puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M3.1-24B-Animus-V4-Final-GGUF | ~24B | No disponible | Sin benchmarks publicados | MNPL-0.1 (no produccion) | GGUF en HF |
| Mistral Small 24B (referencia de familia) | ~24B | No disponible en esta ficha | No disponible | Apache 2.0 (segun version) | Pesos en HF |
| Finetunes de roleplay de 20-30B en GGUF | ~20-30B | Variable | Sin benchmarks comparables | Variable | GGUF en HF |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa cuantitativa fiable; la comparativa se limita a parametros, licencia y formato. El modelo se diferencia de alternativas genericas por su especializacion en Wings of Fire y su licencia restrictiva MNPL-0.1.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion; al ser un finetune de dominio (Wings of Fire), puede presentar sesgos hacia ese universo y vocabulario.
- Riesgo de alucinacion: no evaluado; los modelos de roleplay tienden a generar contenido plausible pero no verificado, especialmente fuera del dominio de entrenamiento.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto no se especifica, lo que impide garantizar conversaciones largas.
- Restricciones de licencia: MNPL-0.1 (Mistral Non-Production License) restringe el uso comercial; es un caveat critico para produccion.
- Caveats para produccion: sin benchmarks publicados, sin datos de contexto, sin informacion sobre tool calling ni agentes; el modelo no esta disenado para tareas generales de codigo o matematicas. La cuantizacion Q3_K_M esta marcada como "lower quality" por el autor. El tamano del repo (162,8 GB) incluye todas las cuantizaciones, no solo una.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/M3.1-24B-Animus-V4-Final-GGUF
- Modelo base: https://huggingface.co/Darkhn/M3.1-24B-Animus-V4-Final
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/M3.1-24B-Animus-V4-Final-i1-GGUF
- Pagina de resumen de descargas: https://hf.tst.eu/model#M3.1-24B-Animus-V4-Final-GGUF
- Licencia MNPL-0.1: https://mistral.ai/static/licenses/MNPL-0.1.md
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
