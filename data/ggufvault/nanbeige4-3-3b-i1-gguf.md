# ggufvault/Nanbeige4.3-3B-i1-GGUF

## Resumen

Nanbeige4.3-3B es un modelo de lenguaje de tipo causal (arquitectura `NanbeigeForCausalLM`) desarrollado por Nanbeige, orientado a generación de texto, conversación y flujos de tipo agente. La versión aquí descrita es una cuantización GGUF publicada por ggufvault bajo la edición `i1-GGUF`, que aplica cuantizaciones no lineales con calibración por matriz de importancia (iMatrix) para preservar la precisión en pesos pequeños. El modelo base cuenta con 4.169.800.704 parámetros reales (etiquetado comercialmente como "3B") y una ventana de contexto máxima de 524.288 tokens, lo que lo sitúa en la franja de modelos compactos con contexto muy extendido.

El problema que resuelve es el de disponer de un modelo conversacional y para agentes que pueda ejecutarse en hardware de consumo con una huella de memoria reducida (2,5-2,9 GB en las cuantizaciones IQ3_M a IQ4_NL) sin renunciar a una ventana de contexto amplia. La relevancia actual radica en que combina licencia Apache 2.0, soporte de tool calling mediante formato ChatML y compatibilidad con los principales runtimes locales (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

Esta ficha documenta específicamente la cuantización `ggufvault/Nanbeige4.3-3B-i1-GGUF`, no el modelo base original, por lo que los datos de entrenamiento y benchmarks del modelo upstream no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanbeigeForCausalLM (transformer causal, `custom_code`) |
| Parametros totales | 4.169.800.704 (4,17B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edición i1-GGUF con iMatrix); K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repo separado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (modelo base en safetensors) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal identificado como `NanbeigeForCausalLM`, con código personalizado (`custom_code`) que requiere confiar en la implementación del autor para su carga en `transformers`. El modelo base declara una ventana de contexto máxima de 524.288 tokens. La información proporcionada no incluye detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación; estos datos deben consultarse en la model card del modelo base original.

La innovación destacable de esta publicación es el proceso de cuantización: se emplean cuantizaciones no lineales `IQ*` con calibración por matriz de importancia (iMatrix) y protección de tensores de salida y de embedding en `Q8_0` (perfil `sota_protect`, corpus de referencia `bartowski_v6`). Según el autor, IQ4_NL (~4,50 bpw) supera a Q4_K_S con tamaño similar, e IQ3_M (~3,66 bpw) supera a Q3_K_M gracias a la calibración por importancia. No se documentan técnicas de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto y conversación multi-turno mediante formato ChatML (`<|im_start|>` / `<|im_end|>`).
- Soporte de tool calling / function calling nativo, con bloque `<tools>` en el system prompt y respuestas en `<tool_call>` con JSON.
- Orientación a flujos de agente y razonamiento multi-paso (etiquetas del repositorio: `agent`, `conversational`).
- Capacidad multilingüe limitada a inglés y chino.
- Contexto muy extendido (hasta 512K tokens declarados), útil para documentos largos y conversaciones con historial extenso.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Asistente conversacional local: con cuantización IQ4_XS (2,80 GB) puede ejecutarse en un portátil con GPU modesta u offload parcial a CPU, gestionando diálogos multi-turno gracias a su ventana de contexto amplia.
- Agente con tool calling en local: el formato ChatML con bloque `<tools>` permite definir funciones y recibir llamadas estructuradas en JSON, adecuado para automatizaciones que invocan APIs o scripts sin depender de la nube.
- Procesamiento de documentos largos en inglés o chino: la ventana de 512K tokens permite resumir o extraer información de contratos, informes o bases de conocimiento extensas en una sola pasada.
- Chatbot de soporte para mercados anglófonos y sinófonos: el soporte nativo de en/zh lo hace apto para atención al cliente bilingüe en esos idiomas.
- Despliegue en entornos con recursos limitados: con IQ3_M (2,53 GB, ~3,1 GB de RAM/VRAM mínimos) puede servirse en equipos de gama baja o en contenedores con poca memoria.
- Integración en pipelines de desarrollo: mediante `llama-server` con API compatible con OpenAI (`http://127.0.0.1:8080/v1`) puede conectarse a Open WebUI, LM Studio o herramientas que consuman la API de OpenAI.
- Prototipado de agentes multi-paso en investigación: al ser Apache 2.0 y ejecutable con llama.cpp, permite experimentar con razonamiento encadenado y llamadas a herramientas sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `eval-results`, pero la model card no presenta tablas de MMLU, HumanEval, GSM8K ni métricas comparativas con otros modelos.

## Requisitos de hardware

- VRAM/RAM mínima estimada según cuantización: IQ3_M ~3,1 GB; IQ4_XS ~3,4 GB; IQ4_NL ~3,5 GB.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) para las cuantizaciones IQ3_M e IQ4_XS; con 6-8 GB (RTX 3060, RTX 4060 Ti) se puede usar IQ4_NL con margen para contexto.
- GPU profesionales: A100, H100 y similares no son necesarias para este tamaño; se recomiendan solo si se busca throughput alto con contexto muy largo.
- Despliegue: llama.cpp (CLI y servidor), Ollama (`ollama run hf.co/ggufvault/Nanbeige4.3-3B-i1-GGUF:IQ4_XS`), LM Studio, Jan, KoboldCpp, Open WebUI y llama-swap.
- Latencia y throughput: no disponibles en la información proporcionada. El autor recomienda `-ngl 99` para offload completo a GPU y `--jinja` para tool calling nativo en `llama-server`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-3B (i1-GGUF) | 4,17B | 512K | Apache 2.0 | GGUF (IQ3_M, IQ4_XS, IQ4_NL) |
| Nanbeige4.2-3B | no disponible | no disponible | no disponible | safetensors en Hugging Face (linaje upstream) |
| Nanbeige4.3-3B (K-quants) | 4,17B | 512K | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repo separado |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento objetiva.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse principalmente en inglés y chino, puede presentar sesgos culturales y lingüísticos de esos corpus.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede producir información falsa, especialmente en contextos largos o dominios especializados.
- Limitaciones de idioma: solo se declaran inglés y chino; el rendimiento en castellano no está garantizado ni evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base original y el cumplimiento de las condiciones de atribución.
- La cuantización introduce pérdida de precisión respecto al modelo en safetensors; las cuantizaciones de 3 bits (IQ3_M) pueden degradar tareas sensibles al razonamiento o al código.
- La arquitectura `custom_code` requiere confiar en el código del autor para cargar el modelo en `transformers`; para GGUF se usa llama.cpp, que evita esa dependencia.
- El contexto de 512K es una cifra declarada; el rendimiento real en ventanas muy largas puede degradarse y exige memoria proporcional al contexto (KV cache), no incluida en las cifras mínimas de VRAM indicadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del proceso de cuantización.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/ggufvault/Nanbeige4.3-3B-i1-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Linaje upstream (Nanbeige4.2-3B): https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- K-quants estándar del mismo modelo: https://huggingface.co/ggufvault/Nanbeige4.3-3B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
