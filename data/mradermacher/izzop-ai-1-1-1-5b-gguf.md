# mradermacher/izzop-ai-1.1-1.5b-GGUF

## Resumen

izzop-ai-1.1-1.5b es un modelo de lenguaje de tipo decoder-only basado en la familia Qwen2.5, desarrollado originalmente por Izzop-AI y cuantizado en formato GGUF por mradermacher. Con aproximadamente 1.543 millones de parametros totales segun los metadatos del Hub, esta disenado para tareas conversacionales en ruso e ingles, y su licencia Apache 2.0 permite uso comercial sin restricciones de redistribucion.

La relevancia de esta ficha radica en la disponibilidad de versiones cuantizadas para llama.cpp/Ollama que reducen el peso en disco desde 3,2 GB (f16) hasta 0,8 GB (Q2_K), lo que permite ejecutar el modelo en hardware de consumo, incluidas maquinas sin GPU dedicada o con GPUs modestas. Es una opcion practica para quien necesite un asistente conversacional ligero en ruso e ingles y con despliegue sencillo.

La informacion disponible no incluye detalles sobre la composicion del dataset de entrenamiento ni sobre el pipeline de post-entrenamiento (RLHF/DPO) del modelo original; esta ficha refleja unicamente lo publicado en el repositorio cuantizado y en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5) |
| Parametros totales | 1.543.714.304 (aprox. 1,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors/fp16 en el modelo base |

## Arquitectura y entrenamiento

El modelo base pertenece a la arquitectura Qwen2.5, un transformer decoder-only con atencion completa y tokenizador de la familia Qwen. Los tags del repositorio identifican la arquitectura como `qwen2.5`, y el modelo base original es `Izzop-AI/izzop-ai-1.1-1.5b`. Los metadatos del Hub confirman 1.543.714.304 parametros de pesos completos. No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales en la informacion disponible.

Este repositorio concreto no contiene un modelo entrenado desde cero, sino una recopilacion de cuantizaciones estaticas generadas por mradermacher a partir del modelo base en formato Hugging Face (`convert_type: hf`, `quantize_version: 2`). Las cuantizaciones son estaticas (no se han publicado variantes imatrix/weighted por parte de este autor). No se ha incluido un archivo mmproj, por lo que no hay soporte multimodal; las cuantizaciones abarcan desde Q2_K (0,8 GB) hasta f16 (3,2 GB).

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con etiqueta `conversational` en el Hub.
- Razonamiento en lenguaje natural y respuesta a instrucciones basicas en el rango de ~1,5B parametros.
- Soporte de inferencia en llama.cpp, Ollama y servidores compatibles con endpoints (tag `endpoints_compatible`).
- Ejecucion local en CPU y GPU de consumo gracias al formato GGUF y a las 12 variantes de cuantizacion.
- Capacidad multilingue limitada a ruso e ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Atencion al cliente en ruso e ingles: el modelo puede gestionar conversaciones multi-turno basicas en ambos idiomas con un coste de hardware minimo; es adecuado para respuestas frecuentes y categorizacion de intenciones en entornos donde la ventana de contexto (no especificada) sea suficiente para el historial de la sesion.
- Chatbot local en portatiles sin GPU: la cuantizacion Q4_K_S (1,0 GB) permite ejecutar el modelo en CPU con llama.cpp u Ollama, ofreciendo un asistente conversacional en ruso/ingles sin conexion a internet.
- Prototipado rapido de interfaces conversacionales: al tener licencia Apache 2.0 y cuantizaciones de hasta 0,8 GB (Q2_K), es util para validar flujos de chat en desarrollo antes de migrar a modelos mayores.
- Generacion de borradores de texto en ruso: redaccion asistida de correos, resumenes cortos y reescritura simple en entornos ofimaticos o herramientas de escritorio que integren llama.cpp.
- Filtrado y clasificacion ligera de texto: al caber en 1-2 GB de memoria, puede desplegarse como microservicio en contenedores pequenos para tareas de clasificacion de contenido o normalizacion de entradas.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes (de Q2_K a f16) que permiten medir la perdida de calidad por cuantizacion en un mismo modelo, util para investigacion aplicada en compresion de LLM.
- Asistencia offline en entornos embebidos o airgapped: con un unico archivo GGUF de 1 GB y sin llamadas a API externas, encaja en escenarios con requisitos de privacidad o ausencia de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion del repositorio): Q2_K ~0,8 GB de pesos, Q4_K_M ~1,1 GB, Q8_0 ~1,7 GB, f16 ~3,2 GB; anadir 0,2-1,0 GB adicionales para la KV cache y overhead segun la longitud de contexto efectiva (no disponible).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1050 Ti/1650, RTX 3050, etc.) ejecuta comodamente Q4_K_M o Q5_K_M; para f16 se recomienda >= 6 GB (RTX 2060, RTX 3050 8GB). No es necesario A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en practicamente toda GPU consumer moderna, y tambien en CPU (por ejemplo, Ryzen/Intel con 8 GB de RAM para Q4_K_M).
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (tag `ollama` en el repo; requiere Modelfile o pull desde el registro), cualquier frontend compatible con GGUF; el tag `endpoints_compatible` sugiere uso con servidores tipo TGI/llama-server en modo OpenAI-compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en un modelo de ~1,5B cuantizado a 4 bits cabe esperar decenas de tokens por segundo en CPU moderna y varios cientos en GPU consumer, aunque no se ha publicado una medicion concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| izzop-ai-1.1-1.5b (este repo, GGUF) | ~1,54B | no disponible | ru, en | Apache 2.0 | Disponible en HF (GGUF, 12 cuants) |
| Qwen2.5-1.5B-Instruct (modelo de partida de la familia) | ~1,54B | no disponible en esta ficha | multilingue (segun Qwen) | Apache 2.0 (segun Qwen2.5) | Disponible en HF |
| Alternativa ligera en ruso de ~1,5B | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelo conversacional de ~1-2B de otra familia | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa verificable en la informacion disponible es con su propia familia Qwen2.5, ya que los tags identifican el modelo base como `qwen2.5`. No se dispone de datos de benchmarks ni de otros modelos rusos de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al tratarse de un modelo derivado de Qwen2.5 y afinado para ruso/ingles, puede heredar sesgos culturales y linguisticos del dataset original.
- Riesgo de alucinacion: acentuado por el tamano (1,5B parametros) y por la cuantizacion de baja precision (Q2_K, Q3_K_S); se recomienda usar Q4_K_M o superior en produccion.
- Limitaciones de contexto e idioma: solo se declaran ruso e ingles; el castellano no figura como idioma soportado. La longitud de contexto no esta documentada, por lo que no debe asumirse un tamano concreto.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribucion, pero conviene revisar la licencia y condiciones del modelo base original (`Izzop-AI/izzop-ai-1.1-1.5b`) por si hereda restricciones adicionales o de terceros.
- Caveats para produccion: las cuantizaciones son estaticas y no hay variantes imatrix/weighted del autor; el comportamiento con tool calling, agentes o razonamiento de varios pasos no esta garantizado. El repositorio ocupa 14,2 GB por albergar todas las variantes; en despliegue solo hay que descargar el GGUF necesario.
- Se desconoce el pipeline de post-entrenamiento (RLHF/DPO) y los datos utilizados; no hay evidencia publicada de evaluaciones de seguridad o sesgo.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/mradermacher/izzop-ai-1.1-1.5b-GGUF
- Modelo base: https://huggingface.co/Izzop-AI/izzop-ai-1.1-1.5b
- Pagina de descargas del autor (overview): https://hf.tst.eu/model#izzop-ai-1.1-1.5b-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Pensamientos de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa patrocinadora del cuantizador: https://www.nethype.de/
