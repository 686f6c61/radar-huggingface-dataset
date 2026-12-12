# mradermacher/hemma-gemma-4-12b-v0.5-GGUF

## Resumen

hemma-gemma-4-12b-v0.5-GGUF es la cuantizacion estatica en formato GGUF del modelo RenaissanceLabsEU/hemma-gemma-4-12b-v0.5, un modelo de lenguaje de aproximadamente 11.900 millones de parametros construido sobre la familia Gemma y afinado mediante tecnicas de RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO (Group Relative Policy Optimization). El trabajo de cuantizacion lo firma mradermacher, un mantenedor habitual de cuantizaciones GGUF en Hugging Face, y esta pensado para ejecutar el modelo en entornos de inferencia local con llama.cpp y derivados.

El modelo esta especializado en sueco (sv) e ingles (en), y las etiquetas de la model card lo vinculan con el ecosistema NAISS y con un uso conversacional. El repositorio ofrece un abanico amplio de cuantizaciones, desde Q2_K (4,9 GB) hasta Q8_0 (12,8 GB), lo que permite desplegarlo desde estaciones de trabajo modestas hasta servidores con GPU dedicadas.

Su relevancia actual radica en que pone a disposicion de la comunidad un modelo afinado con RL para tareas verificables, empaquetado en formatos ligeros y faciles de integrar en pipelines locales, sin depender de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 4, segun etiquetas del autor) |
| Parametros totales | 11.907.350.576 (11,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes imatrix en repositorio i1 |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Gemma (terminos de uso de Gemma) |
| Formato de pesos | GGUF (modelo base original en safetensors) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es RenaissanceLabsEU/hemma-gemma-4-12b-v0.5, construido sobre la arquitectura Gemma 4 con 11,9 mil millones de parametros. Las etiquetas del repositorio mencionan RLVR y GRPO, lo que sugiere un proceso de ajuste mediante aprendizaje por refuerzo con recompensas verificables, orientado a mejorar el razonamiento y la correccion de respuestas en tareas con criterio objetivo.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO adicional ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal u otras). La model card del repositorio de cuantizacion no incluye esta informacion; solo documenta el proceso de conversion a GGUF y los tipos de cuantizacion generados.

## Capacidades

- Generacion de texto conversacional en sueco e ingles, segun los idiomas declarados.
- Razonamiento reforzado mediante RLVR/GRPO, orientado a tareas con verificacion objetiva.
- Uso conversacional multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte explicito de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente conversacional en sueco: el modelo puede gestionar dialogos multi-turno en sueco e ingles, adecuado para productos de atencion al cliente dirigidos al mercado nordico.
- Generacion de texto en local: gracias a las cuantizaciones Q4_K_S y Q4_K_M (7,1-7,5 GB), puede ejecutarse en estaciones de trabajo sin GPU dedicada de gran capacidad para tareas de redaccion y resumen.
- Prototipado de aplicaciones NLP en sueco: util para experimentar con un modelo afinado especificamente para este idioma antes de invertir en infraestructura mayor.
- Evaluacion de modelos con RL: sirve como referencia para estudiar el efecto de RLVR/GRPO en el rendimiento conversacional frente al modelo base.
- Despliegue en entornos con recursos limitados: la cuantizacion Q2_K (4,9 GB) permite ejecutar el modelo en hardware modesto para pruebas de concepto.
- Integracion en pipelines de llama.cpp: al estar en GGUF, encaja en herramientas como llama.cpp, Ollama o servidores compatibles con GGUF para inferencia local reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): Q2_K ~5-6 GB, Q4_K_M ~8-9 GB, Q6_K ~10-11 GB, Q8_0 ~13-14 GB, incluyendo overhead de contexto.
- GPU recomendadas: RTX 3060 12 GB o RTX 4070 para Q4_K_M; RTX 4090 24 GB para Q6_K/Q8_0; A100 o H100 para despliegues concurrentes con contexto largo.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas para cuantizaciones Q4; con 12 GB o mas para Q6_K y Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF; el modelo base en safetensors puede servirse con transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| hemma-gemma-4-12b-v0.5 (este) | 11,9 B | no disponible | sv, en | Gemma | GGUF, safetensors |
| Gemma 2 9B | 9 B | 8k | multilingue | Gemma | safetensors, GGUF |
| Qwen2.5 14B | 14 B | 32k | multilingue | Apache 2.0 | safetensors, GGUF |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos: no documentados en la informacion disponible; al estar entrenado principalmente en sueco e ingles, puede tener un conocimiento limitado de otras culturas e idiomas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto e idioma: solo se declaran sueco e ingles; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: la licencia Gemma impone condiciones de uso comercial que deben revisarse antes de un despliegue en produccion.
- Caveat de cuantizacion: las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse para pipelines que dependan de estas capacidades.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/hemma-gemma-4-12b-v0.5-GGUF
- Modelo base: https://huggingface.co/RenaissanceLabsEU/hemma-gemma-4-12b-v0.5
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/hemma-gemma-4-12b-v0.5-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#hemma-gemma-4-12b-v0.5-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
