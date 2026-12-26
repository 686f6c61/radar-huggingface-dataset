# mradermacher/LFM3-1.7B-Hermessubagent-Finetune-GGUF

## Resumen

LFM3-1.7B-Hermessubagent-Finetune-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo LFM3-1.7B-Hermessubagent-Finetune, un ajuste fino de Liquid AI LFM3 de 1.728.801.600 parametros orientado a function calling, tool calling y uso como subagente dentro de sistemas de agentes. La cuantizacion la publica mradermacher, mientras que el modelo base ajustado lo firma user12814324.

El ajuste se ha realizado sobre el dataset NousResearch/hermes-function-calling-v1, lo que explica la especializacion en invocacion de herramientas y conversaciones estructuradas con llamadas a funciones. El modelo esta etiquetado como conversacional y compatible con endpoints, y su licencia es lfm1.0.

Su relevancia practica radica en el tamano: con 1,7 mil millones de parametros y cuantizaciones desde 0,9 GB (Q2_K) hasta 3,6 GB (f16), puede desplegarse en GPU de consumo y en entornos de CPU con llama.cpp, lo que lo hace util como subagente economico en pipelines multi-agente que no requieren un modelo grande para elegir y formatear herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LFM3 de Liquid AI; arquitectura concreta no especificada en la informacion) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (etiqueta `language: en`) |
| Licencia | lfm1.0 (etiqueta `license: other`, con enlace a LICENSE) |
| Formato de pesos | GGUF (cuantizado a partir de pesos Hugging Face del modelo base) |

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos sobre la arquitectura interna en la informacion proporcionada: no se especifica si LFM3 emplea transformer denso, atencion lineal, arquitectura hibrida u otra variante, ni el numero de capas o cabezas de atencion. Lo unico confirmado es que el modelo cuenta con 1.728.801.600 parametros y que se distribuye en formato GGUF, cuantizado por mradermacher a partir de `user12814324/LFM3-1.7B-Hermessubagent-Finetune`.

El ajuste fino se ha llevado a cabo sobre el dataset `NousResearch/hermes-function-calling-v1`, una coleccion orientada a llamadas a funciones y tool calling. No se informa del numero de tokens de entrenamiento, de la composicion del dataset, ni de si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales. Las cuantizaciones publicadas son estaticas, sin variantes ponderadas o imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto en ingles con formato conversacional.
- Function calling y tool calling: el ajuste sobre `hermes-function-calling-v1` esta disenado para emitir llamadas estructuradas a herramientas.
- Uso como subagente: la denominacion "subagent" sugiere su empleo como componente delegado dentro de orquestaciones de agentes.
- Conversaciones multi-turno con rol de asistente, segun la etiqueta `conversational`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Despliegue en entornos locales de inferencia via GGUF con llama.cpp y derivados.
- Capacidades de razonamiento, codigo, matematicas o vision no documentadas en la informacion disponible.

## Casos de uso

- Enrutado de herramientas en agentes multi-paso: el modelo selecciona y formatea la llamada a funcion adecuada en cada turno, delegando en un modelo mayor las respuestas complejas.
- Asistente de automatizacion de flujos en local: integrado via llama.cpp en un servidor domestico, gestiona peticiones que requieren invocar scripts o APIs internas sin depender de la nube.
- Subagente de bajo coste en pipelines RAG: recibe consultas acotadas, decide que funcion de recuperacion ejecutar y devuelve resultados estructurados al orquestador.
- Prototipado rapido de aplicaciones de function calling: con cuantizaciones de 1,2 GB (Q4_K_M) puede cargarse en portatiles para validar esquemas de herramientas antes del despliegue en produccion.
- Evaluacion comparativa de datasets de tool calling: sirve como referencia ajustada sobre Hermes para comprobar la calidad de otros modelos en la misma tarea.
- Pruebas de integracion en CI: su tamano reducido permite cargarlo en runners con poca VRAM para validar contratos de llamadas a funciones en pruebas automatizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Con cuantizacion Q4_K_M o Q4_K_S (1,2 GB de archivo), la VRAM necesaria para inferencia ronda los 2-3 GB incluyendo el contexto, aunque la cifra exacta no esta documentada.
- Con Q8_0 (1,9 GB) o f16 (3,6 GB) los requisitos crecen proporcionalmente; se desconoce el consumo exacto con ventanas de contexto largas.
- Cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4060, RTX 4070 o superiores; con Q4_K_M encaja en GPU de 4 GB.
- Tambien es viable en CPU mediante llama.cpp, dado el tamano de las cuantizaciones (desde 0,9 GB en Q2_K).
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF (Ollama, LM Studio, servidores GGUF); no se documenta soporte especifico de vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Hermessubagent-Finetune-GGUF (este) | 1.728.801.600 | No disponible | lfm1.0 | GGUF | Ajustado sobre hermes-function-calling-v1 |
| LFM3-1.7B-Hermessubagent-Finetune (base sin cuantizar) | 1.728.801.600 | No disponible | lfm1.0 | safetensors (Hugging Face) | Version de referencia del autor user12814324 |
| Otros modelos de tool calling de ~1-2B | No disponible | No disponible | No disponible | No disponible | No se aportan datos comparativos en la informacion |

## Limitaciones y advertencias

- Licencia lfm1.0 con enlace a `LICENSE`: es necesario revisar sus terminos antes de cualquier uso comercial, ya que puede imponer condiciones distintas a las licencias permisivas habituales.
- El modelo esta etiquetado unicamente en ingles; su rendimiento en castellano no esta documentado y probablemente sea limitado.
- Al ser un ajuste fino de 1,7B sobre un dataset de function calling, el riesgo de alucinacion en llamadas a herramientas (nombres de funcion inventados o argumentos mal formados) es relevante y debe validarse con esquemas estrictos.
- No se documenta la longitud de contexto, por lo que no puede asumirse un soporte amplio en conversaciones largas o documentos extensos.
- Las cuantizaciones Q2_K y Q3_K_S/M degradan la calidad; para aplicaciones criticas se recomienda Q4_K_M o superior.
- No hay variantes imatrix/ponderadas publicadas, lo que puede afectar a la calidad relativa de cuants pequenos.
- No se han publicado benchmarks que avalen el rendimiento real frente a otros modelos de la misma tarea.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/LFM3-1.7B-Hermessubagent-Finetune-GGUF
- Modelo base ajustado: https://huggingface.co/user12814324/LFM3-1.7B-Hermessubagent-Finetune
- Dataset de entrenamiento: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#LFM3-1.7B-Hermessubagent-Finetune-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa responsable de la cuantizacion: https://www.nethype.de/
