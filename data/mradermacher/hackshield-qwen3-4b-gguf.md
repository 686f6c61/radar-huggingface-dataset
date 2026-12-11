# mradermacher/hackshield-qwen3-4b-GGUF

## Resumen

hackshield-qwen3-4b-GGUF es la version cuantizada en formato GGUF del modelo NotoriousYang/hackshield-qwen3-4b, un modelo de 4.022 millones de parametros afinado especificamente para la deteccion de prompt injection y la seguridad de agentes. Lo publica mradermacher, un conocido generador de cuantizaciones estaticas para la comunidad llama.cpp, y deriva de la familia Qwen3 en su variante de 4B. Su proposito es actuar como guardrail: clasificar o filtrar entradas maliciosas antes de que lleguen a un agente o a un LLM principal.

El modelo se enmarca en la competicion White Circle Halo, orientada a construir defensas para agentes autonomos frente a ataques de inyeccion de instrucciones. Frente a un LLM generalista, un modelo especializado de este tamano permite desplegar un filtro de seguridad local, con baja latencia y sin depender de APIs externas, lo que resulta relevante para pipelines de agentes en produccion donde cada milisegundo y cada token cuentan.

Esta ficha cubre la version GGUF, que incluye cuantizaciones desde Q2_K (1,8 GB) hasta f16 (8,2 GB), lo que permite ejecutarlo en hardware de consumo. La licencia Apache 2.0 facilita su integracion comercial, aunque la informacion publicada sobre datos de entrenamiento, contexto y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-4B; detalles no disponibles) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo original en safetensors/transformers) |

## Arquitectura y entrenamiento

El modelo base es NotoriousYang/hackshield-qwen3-4b, un fine-tune de la familia Qwen3 en su variante de 4.022 millones de parametros. Se trata, por tanto, de un transformer decoder-only con atencion causal estandar, aunque la model card no detalla la configuracion exacta de capas, cabezas ni dimension oculta. El prefijo "qwen3" sugiere que hereda el tokenizador y la configuracion base de Qwen3-4B, pero este dato no se confirma explicitamente en la informacion disponible.

No se han publicado detalles sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos ni si se aplicaron tecnicas de RLHF, DPO o SFT. Los tags indican que el afinamiento se orienta a prompt-injection, agent-security y guardrail, en el contexto de la competicion White Circle Halo. La cuantizacion la realiza mradermacher con su pipeline habitual (convert_type hf, quantize_version 2, output_tensor_quantised 1), que genera cuantizaciones estaticas sin imatrix; el autor indica que las versiones ponderadas con imatrix no estan disponibles por el momento.

## Capacidades

- Clasificacion y deteccion de prompt injection: el modelo esta afinado para identificar intentos de inyeccion de instrucciones en entradas de usuario, herramientas o documentos.
- Guardrail para agentes: pensado para actuar como filtro previo o posterior en pipelines de agentes autonomos.
- Generacion de texto conversacional: al derivar de Qwen3, conserva capacidad generativa basica, aunque su especializacion principal es la seguridad.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Razonamiento multi-paso y agentes: no confirmado; su rol esperado es el de componente de seguridad dentro de un sistema agentico, no el de agente principal.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Filtro de entrada en agentes LLM: colocar el modelo como primera capa que analiza el mensaje del usuario y detecta patrones de inyeccion antes de que llegue al agente principal, aprovechando su bajo coste computacional (2,5 GB en Q4_K_S).
- Proteccion de tool outputs: inspeccionar las respuestas de herramientas externas (resultados de busqueda, correos, APIs) para detectar instrucciones maliciosas embebidas antes de que el agente las ejecute.
- Moderacion en aplicaciones de chat: clasificar mensajes sospechosos en un chatbot de atencion al cliente y derivarlos a revision humana o a un modelo mayor.
- Evaluacion de robustez de agentes: usar el modelo como juez automatico en pruebas de red teaming para medir la resistencia de un sistema a prompt injection.
- Guardrail en pipelines RAG: analizar documentos recuperados antes de insertarlos en el contexto del LLM principal, evitando ataques de inyeccion indirecta.
- Despliegue en el borde: al caber en GPUs de consumo y en CPU con llama.cpp, permite filtros de seguridad en entornos locales o air-gapped sin depender de servicios cloud.
- Preprocesado en sistemas multiagente: cada agente puede validar los mensajes que recibe de otros agentes con este modelo antes de actuar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en Q4_K_S, 3,0 GB en Q5_K_M, 4,4 GB en Q8_0 y 8,2 GB en f16 (mas overhead de contexto).
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para cuantizaciones Q4/Q5 (RTX 3060, RTX 4060, RTX 4090); A100/H100 solo necesarias para despliegues de alto throughput o f16.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 6-8 GB de VRAM, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; tambien vLLM o TGI si se usa el modelo original en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (4B) se espera latencia baja en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| hackshield-qwen3-4b-GGUF | 4,02B | no disponible | Prompt injection / guardrail | Apache 2.0 | GGUF |
| Qwen3-4B (base) | 4,02B | no disponible | Generico | Apache 2.0 | safetensors, GGUF |
| Llama Guard 3 (8B) | 8,03B | 128k (segun model card publica) | Moderacion de contenido | Llama 3 Community License | safetensors, GGUF |
| Prompt Guard (86M/22M) | 86M / 22M | 512 tokens | Deteccion de prompt injection | Apache 2.0 | safetensors |

La comparativa con Llama Guard y Prompt Guard se incluye como referencia de categoria; los datos de esos modelos no provienen de la informacion proporcionada en esta busqueda y deben verificarse en sus model cards oficiales.

## Limitaciones y advertencias

- Idiomas: solo se declara soporte de ingles; su eficacia en castellano u otros idiomas no esta verificada.
- Datos de entrenamiento no publicados: no se conoce la composicion del dataset, lo que dificulta evaluar sesgos y cobertura de ataques.
- Riesgo de falsos positivos y negativos: como clasificador de seguridad, puede bloquear entradas legitimas o dejar pasar ataques novedosos (evasion).
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente a otros guardrails.
- Contexto desconocido: se desconoce la ventana de contexto, lo que limita el diseno de integraciones con documentos largos.
- Cuantizaciones estaticas sin imatrix: las versiones de baja precision (Q2_K, Q3_K) pueden degradar la calidad de clasificacion; se recomienda Q4_K_M o superior para uso en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias; conviene validar el modelo en el dominio propio antes de desplegarlo.
- No es un modelo generalista: no debe usarse como LLM principal para tareas generativas complejas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/hackshield-qwen3-4b-GGUF
- Modelo base: https://huggingface.co/NotoriousYang/hackshield-qwen3-4b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#hackshield-qwen3-4b-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de calidad de cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
