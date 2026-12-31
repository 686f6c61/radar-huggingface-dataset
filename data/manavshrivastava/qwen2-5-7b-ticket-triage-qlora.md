# manavshrivastava/qwen2.5-7b-ticket-triage-qlora

## Resumen

`manavshrivastava/qwen2.5-7b-ticket-triage-qlora` es un adaptador QLoRA (PEFT/LoRA) sobre el modelo base `Qwen/Qwen2.5-7B-Instruct` que resuelve una tarea concreta de empresa: enrutar tickets de soporte a una de cuatro colas predefinidas (billing, technical, account o feature_request) devolviendo estrictamente JSON. Lo publica Manav Shrivastava, arquitecto de soluciones de IA empresarial, dentro de su coleccion "Enterprise AI Fine-Tuning Ladder", en la que aborda una misma tarea de triaje con cinco metodos distintos de fine-tuning y evaluacion honesta.

El artefacto no es un modelo completo, sino un adaptador de 0,2 GB que se carga sobre el base de 7B en 4 bits, lo que lo hace ejecutable en hardware de consumo (el autor lo entreno en una T4 gratuita de Colab). Su relevancia practica es doble: sirve como ejemplo reproducible de entrenamiento de un adaptador de 7B con recursos limitados y como pieza de primera pasada en un flujo de triaje humano-en-el-bucle.

La evaluacion se limita a 8 tickets sinteticos retenidos y el propio autor la califica de comprobacion de aprendizaje de formato, no de garantia de produccion. Por tanto, debe tratarse como plantilla metodologica y experimento, no como solucion lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA; base congelado en 4 bits NF4 double-quantized, computo bf16 |
| Parametros totales | No disponible (base Qwen2.5-7B; el adaptador LoRA ocupa ~0,2 GB en repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del base Qwen2.5-7B-Instruct; no se especifica en la model card) |
| Tipos de cuantizacion | 4-bit NF4 double-quantized durante entrenamiento; cuantizacion de inferencia no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 con dropout 0,05 aplicado a las proyecciones q/k/v/o y gate/up/down del bloque Qwen2.5-7B-Instruct, que se mantiene congelado en formato 4-bit NF4 de doble cuantizacion con computo en bf16. El entrenamiento es SFT con perdida solo sobre los tokens de la sala adivinada (completion-only SFT) sobre 576 filas sinteticas del dataset `manavshrivastava/enterprise-ticket-triage`, con batch efectivo 16, learning rate 1e-4, optimizador paged_adamw_8bit y 2 epocas, todo en una GPU T4 gratuita de Colab.

No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa. La innovacion del publico objetivo es practica: mostrar un flujo reproducible de QLoRA sobre un base de 7B con hardware gratuito y una evaluacion comparativa frente al base con adaptador deshabilitado, en lugar de introducir cambios de arquitectura.

## Capacidades

- Generacion de texto orientada a produccion de JSON estricto para triaje de tickets.
- Clasificacion de tickets en cuatro colas: billing, technical, account y feature_request.
- Generacion de motivos ("reasons") con plantillas a partir de datos sinteticos.
- Aprendizaje de formato: la evaluacion reporta 8/8 de validez JSON tras el ajuste.
- Uso conversacional (hereda la naturaleza chat del base Qwen2.5-7B-Instruct).
- Capacidades generales del base (razonamiento, codigo, matematicas) no se reivindican; el adaptador esta especializado en la tarea de triaje.
- Soporte de tool calling, agentes y vision: no disponible en la informacion proporcionada.

## Casos de uso

- Triaje de primera pasada en una mesa de ayuda: el adaptador recibe el texto del ticket y devuelve una cola asignada en JSON estricto, reduciendo el trabajo manual inicial en volumen alto. Es adecuado porque garantiza validez JSON segun la evaluacion y coincide con la intencion declarada (first-pass routing).
- Enrutamiento en un pipeline de ticketing (Zendesk, Jira Service Management, Freshdesk): integrable como llamada de inferencia previa a la creacion del ticket o como webhook que fija la cola por defecto antes de la revision humana.
- Confirmacion mediante revision humana: casos ambiguos derivan a un operador, tal como recomienda el autor al excluir el cierre automatico.
- Prototipo interno para explorar umbrales de clasificacion: 4 colas predefinidas permiten medir la tasa de acierto y calibrar antes de invertir en un modelo propio.
- Base para fine-tuning posterior: el adaptador sirve de punto de partida o como referencia de configuraccion QLoRA (r=16, alpha=32, dropout 0.05) aplicable a otros dominios de la misma organizacion.
- Ejemplo educativo y de evaluacion reproducible: apropiado como caso de estudio en formacion interna sobre QLoRA y evaluacion honesta con conjuntos retenidos.
- Comparativa metodologica: al compararse con el base con adaptador deshabilitado, permite analizar cuanto aporta SFT en una tarea de formato y clasificacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (evaluacion sobre 8 tickets sinteticos retenidos, decodificacion greedy; base medido con adaptador deshabilitado). **No verificados.**

| Modelo | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| qwen2.5-7b-ticket-triage-qlora | Ticket queue routing | Enterprise Ticket Triage (split test) | Queue accuracy (8/8) | 1.00 |
| qwen2.5-7b-ticket-triage-qlora | Ticket queue routing | Enterprise Ticket Triage (split test) | JSON validity (8/8) | 1.00 |
| Qwen/Qwen2.5-7B-Instruct (adaptador deshabilitado) | Ticket queue routing | Enterprise Ticket Triage (split test) | Queue accuracy (7/8) | 0.875 |
| Qwen/Qwen2.5-7B-Instruct (adaptador deshabilitado) | Ticket queue routing | Enterprise Ticket Triage (split test) | JSON validity (8/8) | 1.00 |

No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial; al ser un adaptador sobre Qwen2.5-7B-Instruct en 4-bit, la huella de pesos ronda los 4-5 GB en cuantizacion NF4 (estimacion orientativa; el autor no la reporta).
- GPU recomendadas: no especificadas por el autor; en entrenamiento se uso una T4 gratuita de Colab (16 GB).
- Compatibilidad en GPU de consumo: cabe en GPUs de consumo con al menos 8 GB de VRAM en cuantizacion 4-bit (cifra orientativa, no confirmada en la model card).
- Opciones de despliegue: libreria `peft` para cargar el adaptador sobre el base; se puede combinar con `transformers` y cuantizacion bitsandbytes. Soporte en vLLM, llama.cpp, Ollama o TGI no se menciona en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-7b-ticket-triage-qlora | Base 7B + adaptador LoRA (~0,2 GB) | No disponible | Queue accuracy 1.00 (8 tickets); JSON validity 1.00 | Apache-2.0 | Hugging Face (36 descargas) |
| Qwen/Qwen2.5-7B-Instruct | 7B | No disponible en la informacion | Queue accuracy 0.875; JSON validity 1.00 | Apache-2.0 | Hugging Face (referencia base) |
| Otros modelos de triaje de tickets comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de otros modelos de la misma tarea en la informacion proporcionada para establecer una comparativa externa fiable.

## Limitaciones y advertencias

- Conjunto de evaluacion minimo: 8 tickets sinteticos retenidos; el propio autor indica que no soporta ninguna afirmacion de precision en produccion.
- Datos sinteticos y en ingles: solo texto en ingles, plantillas y motivos generados sinteticamente; no se ha validado con tickets reales multilingues.
- Cuatro colas gruesas: la tarea cubre solo billing, technical, account y feature_request; no ofrece subclasificacion ni prioridad.
- Riesgo de alucinacion y formato: aunque la validez JSON fue 8/8 en la prueba, no hay historial en entradas fuera de la distribucion; debe validarse el JSON en la aplicacion.
- Uso previsto restringido: no se recomienda para cierre automatico de tickets ni para respuestas dirigidas al cliente; requiere revision humana en casos ambiguos.
- Restricciones de licencia: licencia Apache-2.0 (uso comercial permitido segun la licencia declarada), pero la idoneidad legal para entornos regulados no se ha evaluado ni documentado.
- Advertencia operativa: los valores de benchmark figuran como no verificados por el autor y deben reproducirse antes de integrarlos en un flujo de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manavshrivastava/qwen2.5-7b-ticket-triage-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset: https://huggingface.co/datasets/manavshrivastava/enterprise-ticket-triage
- Coleccion "Enterprise AI Fine-Tuning Ladder": https://huggingface.co/collections/manavshrivastava/enterprise-ai-fine-tuning-ladder-6b3213ac16faac3c93e31aae
- Sitio personal del autor: https://manavshrivastavagit.github.io
- GitHub del autor: https://github.com/manavshrivastavagit
- Newsletter en LinkedIn: https://www.linkedin.com/newsletters/ai-at-scale-7434854339673772032/
- Medium: https://medium.com/@manavshrivastava
- Substack: https://substack.com/@manavshrivastav
- Google Scholar: https://scholar.google.com/citations?user=pnl6W3MAAAAJ&hl=en
- Libro "AI at Scale" en Amazon India: https://www.amazon.in/dp/B0GR1R17YR
