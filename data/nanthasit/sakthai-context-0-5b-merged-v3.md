# Nanthasit/sakthai-context-0.5b-merged-v3

## Resumen

SakThai Context 0.5B Merged (v3) es un ajuste fino del modelo Qwen2.5-0.5B-Instruct desarrollado por Nanthasit (Beer) dentro de la familia SakThai. El modelo se especializa en tool calling y function calling multi-turno en tailandés e inglés, partiendo de un conjunto de 7.437 diálogos de llamada a funciones. Su relevancia radica en ofrecer capacidades de agente estructurado en un tamaño de 494 millones de parámetros, lo que permite desplegarlo en entornos con recursos muy limitados.

Arquitectura transformer decoder-only de tipo Qwen2.5, con 24 capas, 14 cabezas de atención y dimensión oculta de 896. El modelo se distribuye como pesos fusionados en precisión completa (safetensors), sin necesidad de adaptadores PEFT en tiempo de inferencia, y declara una ventana de contexto de hasta 32k tokens, aunque el entrenamiento se realizó sobre secuencias densas de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), 24 capas, 14 cabezas de atencion, 896 de dimension oculta |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 32k (entrenado con secuencias densas multi-turno de 512 tokens) |
| Tipos de cuantizacion | No especificados por el autor; compatible con GGUF, ONNX y cuantizacion 4-bit/8-bit via ecosistema |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, ~988 MB); compatible con GGUF y ONNX |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct y se ajusta mediante QLoRA de 4 bits en formato NF4 con rsLoRA (r=16, alpha=32) aplicado a todas las capas lineales, tras lo cual el adaptador se fusiona en los pesos base. El conjunto de datos de entrenamiento es Nanthasit/sakthai-combined-v12, compuesto por 7.437 diálogos multi-turno de function calling. El autor reporta una pérdida de validación de 0,0930 y una precisión media de token del 97,53%.

El ajuste se orienta a la generación de llamadas a herramientas en formato estructurado (etiquetas tool_call con JSON), con definiciones de herramientas complejas, múltiples declaraciones de funciones y prompts de sistema bilingües tailandés/inglés. No se documentan fases de RLHF o DPO, ni innovaciones arquitectónicas adicionales más allá del ajuste supervisado.

## Capacidades

- Generación de texto conversacional en tailandés e inglés.
- Tool calling y function calling con salida estructurada en JSON dentro de etiquetas tool_call.
- Soporte de definiciones de herramientas complejas con parámetros tipados y campos requeridos.
- Razonamiento multi-paso en conversaciones multi-turno con contexto de herramientas.
- Manejo de prompts de sistema bilingües (tailandés/inglés).
- Compatible con plantilla de chat ChatML de Qwen2.5.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Agentes de atención al cliente en tailandés: el modelo puede interpretar la consulta del usuario y emitir llamadas a funciones como búsqueda de productos o consulta de pedidos, con salida JSON lista para ejecutar.
- Microservicios de enrutamiento de intenciones: con menos de 1 GB de pesos, se puede desplegar como servicio serverless que clasifica la intención y genera la llamada a herramienta correspondiente con baja latencia.
- Automatización de comercio electrónico: integración en flujos de búsqueda de productos con filtros (por ejemplo, precio máximo y consulta textual), como muestra el ejemplo de la model card.
- Asistentes locales en dispositivos edge: su tamaño permite ejecución en CPU o GPU de gama baja, útil para robots de bajo consumo o aplicaciones de escritorio.
- Pipelines de agentes con múltiples herramientas: soporta varias declaraciones de funciones en el prompt y conversaciones multi-turno donde el modelo encadena llamadas.
- Prototipado rápido de asistentes bilingües tailandés/inglés: sirve como base para validar flujos de function calling antes de escalar a modelos mayores.
- Evaluación de sistemas de tool calling: útil como baseline ligero en pruebas de robustez de parsing de llamadas a funciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta métricas de entrenamiento: pérdida de validación de 0,0930 y precisión media de token del 97,53%.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en fp16 para los pesos (~988 MB); en cuantización 4-bit se reduce aproximadamente a 250-300 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 2 GB o más de VRAM, e incluso en CPU.
- Opciones de despliegue: vLLM, TGI (Text Generation Inference), Ollama, llama.cpp (GGUF), ONNX y runtimes móviles/edge.
- Latencia y throughput: no disponibles de forma oficial; el autor destaca idoneidad para microservicios de latencia ultrabaja y bucles de agente locales, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 0.5B Merged v3 | 494 M | Hasta 32k (entrenado en 512) | Tool calling th/en | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | ~494 M | 32k | Instruccion general multilingue | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | ~1.5 B | 32k | Instruccion general multilingue | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | ~3 B | 32k | Instruccion general multilingue | Apache 2.0 | Hugging Face |

La comparación con modelos de mayor tamaño se justifica por la categoría de despliegue ligero; no se dispone de benchmarks comparativos publicados para este ajuste concreto.

## Limitaciones y advertencias

- Modelo de 0,5B parámetros: capacidad de razonamiento y conocimiento factual limitada frente a modelos mayores; riesgo elevado de alucinación en consultas abiertas.
- El ajuste se centra en tool calling; el rendimiento en generación libre puede degradarse respecto al modelo base.
- Ventana de contexto declarada de 32k, pero entrenado con secuencias de 512 tokens: el rendimiento más allá de esa longitud no está validado.
- Soporte limitado a tailandés e inglés; otros idiomas no están cubiertos.
- El conjunto de datos de entrenamiento (7.437 ejemplos) es reducido, lo que puede limitar la generalización a esquemas de herramientas no vistos.
- No se documentan evaluaciones de sesgo ni de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Las fechas de creación y actualización del repositorio (2026) deben verificarse antes de citar el modelo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Adaptador LoRA: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v3
- Dataset: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v12
- Notebook de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-kaggle-notebooks/blob/main/SakThai_Context_0_5B_SFT_v3.ipynb
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
