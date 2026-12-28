# manavshrivastava/qwen2.5-7b-ticket-triage-qlora

## Resumen

`qwen2.5-7b-ticket-triage-qlora` es un adaptador LoRA (entrenado con QLoRA) publicado por el usuario `manavshrivastava` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Su propósito es clasificar tickets de soporte empresarial en cuatro colas —`billing`, `technical`, `account` y `feature_request`— y devolver la clasificación como JSON estricto. El adaptador se ha entrenado con SFT supervisado sobre 576 filas sintéticas del dataset `manavshrivastava/enterprise-ticket-triage`.

El repositorio ocupa 0,2 GB y se distribuye como pesos PEFT en `safetensors`, no como un modelo completo: requiere cargar el modelo base de 7.000 millones de parámetros en precisión de 4 bits (NF4 con doble cuantización) y aplicar el adaptador encima. La relevancia es metodológica: sirve como ejemplo reproducible de ajuste eficiente en una GPU T4 gratuita de Colab, no como un sistema validado para producción.

La evaluación del autor se limita a 8 tickets sintéticos retenidos con decodificación greedy: tanto el modelo base como el adaptador obtienen validez JSON 8/8, y el adaptador mejora la precisión de cola de 7/8 a 8/8. El propio autor lo describe como una comprobación de aprendizaje de formato, no como una afirmación de rendimiento en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen2.5-7B-Instruct, con adaptador LoRA acoplado (rango r=16, alpha=32, dropout 0.05) sobre proyecciones q/k/v/o y gate/up/down |
| Parametros totales | No disponible para el adaptador (el repositorio ocupa 0,2 GB); el modelo base Qwen2.5-7B-Instruct tiene 7.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no se especifica en la model card) |
| Tipos de cuantizacion | Entrenamiento en 4 bits NF4 con doble cuantizacion y computo en bf16; pesos del adaptador en safetensors |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `Qwen/Qwen2.5-7B-Instruct` congelado en 4 bits NF4 con doble cuantización, con cómputo en bf16. Los módulos LoRA se aplican a las proyecciones de atención (q, k, v, o) y a las proyecciones del MLP (gate, up, down), con rango 16, alpha 32 y dropout 0,05. El entrenamiento es SFT con pérdida restringida a los tokens completados (completion-only), sobre 576 filas sintéticas del dataset `manavshrivastava/enterprise-ticket-triage`, con batch efectivo de 16, tasa de aprendizaje 1e-4, optimizador `paged_adamw_8bit` y 2 épocas en una T4 de Colab gratuita.

No se documenta ningún proceso de RLHF, DPO ni decodificación especulativa. La única innovación relevante del experimento es la combinación de cuantización NF4 en el modelo base con LoRA para permitir el ajuste en aproximadamente 16 GB de VRAM. La model card no detalla la composición del dataset sintético más allá de las cuatro colas y de motivos plantillados (*templated reasons*).

## Capacidades

- Clasificación de tickets de soporte en cuatro colas: `billing`, `technical`, `account` y `feature_request`.
- Generación de salida en JSON estricto, validada 8/8 en el conjunto de evaluación sintético.
- Codificación de un motivo de clasificación, aunque la model card indica que los motivos son plantillados.
- Generación de texto conversacional, heredada del modelo base Qwen2.5-7B-Instruct.
- Herramientas de tool calling y agentes: no validadas para el adaptador; no disponible información sobre su integración en pipelines de function calling.
- Capacidades multilingües: el adaptador está entrenado y etiquetado únicamente para inglés.
- Visión o audio: no soportados (modelo de texto).
- Razonamiento multi-paso: no evaluado en la model card.

## Casos de uso

- Enrutamiento inicial de tickets en una bandeja de correo: el adaptador clasifica el asunto y el cuerpo del ticket en una de las cuatro colas y devuelve JSON consumible por una cola de mensajes (por ejemplo, SQS o RabbitMQ) para asignar el ticket al equipo correspondiente.
- Etiquetado previo en un CRM: integrar el adaptador en un servicio que recibe tickets desde una API REST y escribe la cola como etiqueta antes de pasar a un agente humano, reduciendo la cola de triaje manual.
- Prototipo de clasificación de incidencias internas: en un entorno de desarrollo, usar el modelo como primera capa de enrutado entre equipos de facturación, infraestructura y cuentas, con revisión humana antes de aplicar acciones.
- Ejemplo docente de QLoRA y PEFT: servir como material de laboratorio para reproducir un flujo de entrenamiento y despliegue de un adaptador de clasificación en una GPU T4, con el dataset sintético incluido.
- Generación de datos de pseudo-etiquetas: usar la salida JSON del adaptador para pre-anotar un lote de tickets reales y después revisar manualmente las etiquetas antes de reentrenar.
- Evaluación de pipelines de serving de adaptadores PEFT: cargar el modelo base en vLLM o en `transformers` con `PeftModel` y medir el sobrecoste de servir un adaptador LoRA junto al modelo base.

## Benchmarks y rendimiento

| Conjunto | Metrica | Modelo base | Adaptador QLoRA |
|---|---|---|---|
| 8 tickets sinteticos retenidos, greedy | Validez de JSON | 8/8 | 8/8 |
| 8 tickets sinteticos retenidos, greedy | Precision de cola | 7/8 | 8/8 |

La model card advierte de que este conjunto de 8 ejemplos sintéticos es una comprobación de aprendizaje de formato y no una afirmación de rendimiento en producción. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo base de 7.000 millones en 4 bits NF4 requiere aproximadamente 5,5-6,5 GB de VRAM para los pesos, más overhead de activaciones y KV cache según contexto; el adaptador añade decenas de megabytes.
- GPU recomendadas: T4 (usada en el entrenamiento), RTX 3090/4090 (24 GB) para inferencia cómoda con contexto medio, A10G, L4, A100 y H100 para producción o contextos largos.
- Cabe en consumer GPU: sí, en RTX 3090, RTX 4090 y GPUs de 16-24 GB con cuantización NF4; en 12 GB (RTX 3060/4070) solo con contexto corto y cuidado con el overhead del runtime.
- Opciones de despliegue: `transformers` con `PeftModel` y `bitsandbytes` para 4 bits, vLLM con soporte de adaptadores LoRA, y exportación a GGUF mediante fusión del adaptador si el formato resultante lo permite; llama.cpp y Ollama no se mencionan en la model card, pero permitirían el despliegue si se fusiona el adaptador.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `manavshrivastava/qwen2.5-7b-ticket-triage-qlora` | Base 7.000 millones + adaptador LoRA | No disponible | 8/8 JSON y 8/8 cola en 8 tickets sintéticos | Apache-2.0 | Hugging Face, 0 descargas |
| `Qwen/Qwen2.5-7B-Instruct` | 7.000 millones | No disponible en esta ficha | 8/8 JSON y 7/8 cola en el mismo conjunto | Apache-2.0 | Hugging Face |
| Clasificador de tickets dedicado (fuera de alcance) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con modelos de la misma categoría no está disponible en la información proporcionada. El único punto de comparación documentado es el modelo base sin adaptador, que ya produce JSON válido y falla en una de los ocho casos de cola.

## Limitaciones y advertencias

- Los datos son sintéticos y en inglés: 576 filas de entrenamiento y 8 filas de evaluación, lo que no permite extrapolar a tickets reales.
- La evaluación se realizó sobre tickets generados por plantilla y con motivos plantillados; el rendimiento puede degradarse en texto real, con ruido, abreviaturas, errores tipográficos o formatos no vistos.
- El autor recomienda sustituir el dataset sintético por tickets reales etiquetados y un conjunto retenido más grande antes de cualquier uso real.
- Riesgo de sesgo heredado del modelo base Qwen2.5-7B-Instruct y del proceso de generación del dataset sintético; no se documenta ninguna mitigación.
- Riesgo de alucinación en la explicación del ticket (campo de motivo) y en la asignación de cola cuando el texto es ambiguo.
- Limitación de idioma: únicamente inglés; se espera degradación en castellano u otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las obligaciones correspondientes deben respetarse también en los pesos derivados y en los avisos de atribución.
- El adaptador no se ha validado en pipelines con tool calling ni en entornos de agentes; no asumir capacidades de function calling.
- El modelo base debe cargarse en 4 bits con `bitsandbytes` o convertirse a otro formato para servir fuera de `transformers`; no hay instrucciones de despliegue en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/manavshrivastava/qwen2.5-7b-ticket-triage-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/manavshrivastava/enterprise-ticket-triage
- Documentación de PEFT: https://huggingface.co/docs/peft
- Documentación de QLoRA (artículo): https://arxiv.org/abs/2305.14314
