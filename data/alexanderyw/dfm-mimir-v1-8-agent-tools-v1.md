# alexanderyw/DFM-mimir-v1.8-agent-tools-v1

## Resumen
DFM-mimir-v1.8-agent-tools-v1 es un ajuste fino supervisado (SFT) de parámetros completos sobre el modelo danés DFM-Mimir-v1.8, desarrollado por el usuario alexanderyw a partir del trabajo de Danish Foundation Models. El modelo resultante, de 1.786 millones de parámetros y arquitectura HrmTextForCausalLM con atención PrefixLM, está especializado en tool calling y function calling nativo para danés e inglés. Resuelve el problema de que el modelo base, aunque competente, alucina llamadas a herramientas irrelevantes y comete errores de formato en conversaciones agénticas, algo crítico cuando se integra en pipelines de agentes.

El ajuste se realizó exclusivamente sobre conjuntos de datos con licencia Apache-2.0 (50.000 conversaciones curadas, 1 época, 107,8 millones de tokens empaquetados), lo que hace que todo el linaje sea permisivo para uso comercial. La relevancia actual radica en que el modelo demuestra que es posible conseguir mejoras sustanciales en fiabilidad de llamadas a herramientas (por ejemplo, +30,2 puntos en detección de irrelevancia en BFCL v3) con un presupuesto computacional modesto y sin datos privativos, manteniendo un tamaño de 1,79B que cabe en una GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HrmTextForCausalLM con PrefixLM (atención bidireccional sobre el prompt) |
| Parametros totales | 1.786.775.040 (~1,79B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (metadatos indican safetensors en bfloat16; cuantizaciones disponibles no declaradas) |
| Idiomas soportados | danés (da), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura HrmTextForCausalLM de DFM-Mimir-v1.8 con configuración prefix_lm activada: la atención es bidireccional sobre los tokens del prompt y causal durante la generación. Esta configuración impide usar FlashAttention 2/3 (incompatible con PrefixLM); el autor recomienda sdpa para inferencia y flex_attention para entrenamiento. El ajuste fue SFT de parámetros completos con la librería TRL, 1 época sobre 50.000 conversaciones curadas en danés e inglés (107,8M tokens empaquetados), con máscara de atención PrefixLM exacta por turno. Los datasets utilizados son jensjepsen/danish-tool-dialogues-v9 y birgermoell/openeurollm-tool-use-v1, ambos Apache-2.0. No se empleó RLHF ni DPO; el autor documenta regresiones en tareas de llamada paralela en el conjunto live de BFCL.

## Capacidades
- Generación de texto conversacional en danés e inglés.
- Tool calling y function calling nativos mediante formato Gemma-4 de tokens especiales (`<|tool>`, `<|tool_call>`, `<|tool_response>`).
- Razomiento multi-turno para agentes y cadenas de llamadas a herramientas.
- Detección de relevancia: decide cuándo no debe llamar a una herramienta (relevancy 100% en BFCL v3).
- Soporte de múltiples herramientas y argumentos tipados (cadenas, enteros, etc.).
- Respuesta directa sin herramienta cuando la petición no la requiere.
- Integración con chat templates de transformers (`chat_template.jinja` incluido).

## Casos de uso
- Atención al cliente en danés: el modelo gestiona diálogos multi-turno con llamadas a funciones de consulta de pedidos, estado de envío o cambios de datos, y evita alucinar herramientas inexistentes gracias a su mejora en detección de irrelevancia (74,4% en BFCL hallucination frente al 44,3% del base).
- Asistente de consultas SQL en producción: el modelo puede traducir peticiones en lenguaje natural a SQL parametrizado y ejecutar el resultado vía tool calling dentro de un pipeline de BI.
- Búsqueda y reserva de servicios (vuelos, hoteles, mesas): con 92,3% de exact call en herramientas vistas y 93,9% en herramientas no vistas, es adecuado para flujos con catálogos cambiantes.
- Automatización de conversión de divisas y cálculo financiero básico: una de las verificaciones de sanity del modelo pasa correctamente cálculos de divisa mediante funciones.
- Agentes de integración en sistemas internos: soporta llamadas encadenadas (simple, multiple, parallel) con alta precisión en los conjuntos no-live (90,6% AST).
- Prototipado de asistentes en danés para mercados minoritarios: al ser Apache-2.0 y de 1,79B, permite despliegue en infraestructura propia sin costes de licencia.

## Benchmarks y rendimiento
Datos declarados por el autor (greedy decoding, bfloat16, sin verificación independiente):

| Metrica (%) | Base DFM-Mimir-v1.8 | Este modelo | Delta |
|---|---:|---:|---:|
| BFCL v3 Overall | 78,2 | 84,18 | +5,98 |
| BFCL v3 Non-live AST | 90,5 | 90,56 | +0,06 |
| BFCL v3 Live AST | 78,2 | 71,72 | -6,48 |
| BFCL v3 Hallucination (irrelevance) | 44,3 | 74,43 | +30,13 |
| BFCL v3 Relevance | 100,0 | 100,0 | 0,0 |
| Danish held-out, seen tools turn accuracy | 87,9 | 94,94 | +7,04 |
| Danish held-out, seen tools exact call | 82,8 | 92,75 | +9,95 |
| Danish held-out, unseen tools turn accuracy | 91,7 | 93,85 | +2,15 |
| Danish held-out, unseen tools exact call | 89,4 | 92,30 | +2,90 |

## Requisitos de hardware
- VRAM estimada en bfloat16: ~3,6 GB de pesos más activaciones y caché KV (contexto no declarado); presupuesto realista de 6-8 GB en una GPU de 8 GB con sdpa y lotes moderados.
- GPU recomendadas: cualquier GPU con ≥8 GB (RTX 3060/4060/4090, A10, L4); A100/H100 sobradas para producción.
- Cabe en GPU de consumo: sí, en RTX 3060 8 GB o superiores con bfloat16; con cuantización a 8 bits cabría en 6 GB (cuantizaciones no publicadas por el autor).
- Opciones de despliegue: transformers >= 5.24.0 (requisito), vLLM y TGI (si soportan HrmTextForCausalLM), llama.cpp/Ollama no confirmados porque no hay GGUF publicado.
- Latencia y throughput: no disponibles en la información publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Nota |
|---|---|---|---|---|---|
| DFM-mimir-v1.8-agent-tools-v1 | 1,79B | no disponible | Nativo (Gemma-4) | Apache-2.0 | BFCL 84,18 |
| DFM-Mimir-v1.8 (base) | 1,79B | no disponible | Formatos heredados | Apache-2.0 | BFCL 78,2 |
| Alternativas multilingües de 1-3B con tool calling | no disponible | no disponible | no disponible | varias | no disponible |

No se han identificado en la información proporcionada modelos comparables de tamaño similar con evaluación pública de tool calling en danés.

## Limitaciones y advertencias
- Regresiones documentadas en BFCL live_ast (-6,5 puntos) y en live_parallel/live_parallel_multiple; el modelo puede fallar en llamadas paralelas sobre herramientas del conjunto live.
- Sesgos y alucinaciones: aunque la detección de irrelevancia mejora mucho, la tasa de error en tool calling live sigue en 71,7% de precisión AST, insuficiente para agentes críticos sin validación.
- No se ha publicado longitud de contexto; usos con prompts muy largos pueden degradar el rendimiento de PrefixLM.
- Sin cuantizaciones GGUF ni safetensors de 8/4 bits publicados; el despliegue fuera de transformers exige conversión manual.
- Requiere transformers >= 5.24.0 para HrmTextForCausalLM nativo (sin remote code); versiones anteriores no funcionan.
- FlashAttention 2/3 incompatible con PrefixLM; usar sdpa o flex_attention.
- Cobertura lingüística limitada exclusivamente a danés e inglés.
- Datos de benchmark sin verificación independiente (verified: false en model-index); no replicado por terceros.

## Enlaces
- Hugging Face: https://huggingface.co/alexanderyw/DFM-mimir-v1.8-agent-tools-v1
- Modelo base: https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.8
- Dataset principal: https://huggingface.co/datasets/jensjepsen/danish-tool-dialogues-v9
- Dataset secundario: https://huggingface.co/datasets/birgermoell/openeurollm-tool-use-v1
- Paper BFCL: https://gorilla.cs.berkeley.edu/leaderboard.html
- Repositorio TRL: https://github.com/huggingface/trl
