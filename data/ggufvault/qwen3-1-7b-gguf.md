# ggufvault/Qwen3-1.7B-GGUF

## Resumen

Qwen3-1.7B-GGUF es la version cuantizada en formato GGUF del modelo Qwen/Qwen3-1.7B, publicada por el usuario ggufvault el 22 de diciembre de 2026. El paquete incluye conversiones estaticas K-Quant (Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, pensadas para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPU de datacenter. El modelo base pertenece a la familia Qwen3 y esta construido sobre la arquitectura Qwen3ForCausalLM con 2,03 mil millones de parametros totales y una ventana de contexto maxima de 40.960 tokens.

Su relevancia practica radica en que comprime un modelo conversacional con soporte de razonamiento y tool calling hasta unos pocos gigabytes, permitiendo inferencia en portatiles y equipos de sobremesa con CPU o GPU consumer. La licencia Apache 2.0 del modelo base facilita el uso comercial sin restricciones de atribucion especiales. El repositorio acumula 2.582 descargas desde su publicacion y ocupa 5,0 GB en disco.

La model card documenta el formato de prompt ChatML compatible con etiquetas de razonamiento ("thinking-ready"), la plantilla Jinja2 embebida en el tokenizador y la compatibilidad con function calling mediante tags `<tool_call>`. No se publican datos de idiomas soportados ni resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 2.031.739.904 (~2,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M disponibles en repo separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers-compatible, llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de la familia Qwen3 con clase `Qwen3ForCausalLM`, 2,03B de parametros y ventada de contexto de 40.960 tokens. El autor de la cuantizacion no aporta detalles adicionales sobre la arquitectura interna (numero de capas, dimension oculta, atencion GQA) porque esa informacion reside en la model card del modelo base Qwen/Qwen3-1.7B. La plantilla de chat es ChatML, lista para modo thinking con etiquetas think y compatible con `--jinja` en llama.cpp.

La cuantizacion se realizo mediante conversiones estaticas K-Quant con llama.cpp. El corpus de calibracion empleado fue GGUFVault v6 Hybrid (Chat + Tool + Code + CoT), compuesto por Bartowski `calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada busca preservar precision en conversaciones multi-turno, function calling, razonamiento matematico de cadena de pensamiento y fragmentos de codigo. Los valores por defecto de muestreo del generador estan configurados en temperatura 0,6, top_p 0,95 y top_k 20. No se documentan detalles sobre datos de entrenamiento originales, RLHF, DPO ni innovaciones tecnicas de inferencia especulativa.

## Capacidades

- Generacion de texto conversacional con formato ChatML y soporte de system prompt.
- Modo de razonamiento con etiquetas think, heredado del modelo base Qwen3.
- Tool calling / function calling mediado por tags XML `<tool_call>` con nombre y argumentos en JSON.
- Razonamiento multi-paso y agentes, con soporte de respuesta de herramientas mediante `<tool_response>`.
- Sistema de plantilla Jinja2 embebida que gestiona historiales `reasoning_content` y multi-step tool.
- Generacion de codigo y resolucion de problemas matematicos, reforzada por la mezcla de calibracion.
- Capacidades multilingues: no documentadas en esta ficha (depende del modelo base).
- No se documentan capacidades de vision, audio ni multimodalidad.
- Compatible con endpoints Hugging Face (tag `endpoints_compatible`) y con el runtime GGUF de llama.cpp/Ollama/LM Studio.

## Casos de uso

- Asistentes conversacionales locales en portatil: con 2,03B de parametros y una cuantizacion Q4_K_M, el modelo se ejecuta en equipos con 8-16 GB de RAM y mantiene conversaciones multi-turno dentro de 40K tokens de contexto.
- Automatizacion de agentes con function calling: la plantilla embebida y los tags `<tool_call>` permiten orquestar llamadas a herramientas (consulta de APIs, ejecucion controlada) en flujos multi-paso desde Ollama o llama.cpp.
- Generacion de codigo asistida en IDE local: la calibracion incluye python_code_instructions y el modelo puede utilisarse como backend de autocompletado o explicacion de codigo sin salida a la nube.
- Educacion y tutoria con razonamiento: el modo thinking de Qwen3 permite mostrar cadenas de razonamiento antes de la respuesta final, adecuado para explicaciones paso a paso.
- Prototipado de chatbots sobre Open WebUI o Jan: el GGUF se carga directamente como backend local, reduciendo el coste frente a APIs comerciales en pruebas de concepto.
- Pipelines de extraccion y resumen documental con contexto largo: hasta 40.960 tokens permiten procesar informes extensos en CPU con ventanas amplias.
- Base para ajuste fino ligero o evaluacion de cuantizaciones: la disponibilidad de Q8_0 a Q4_K_M permite medir el impacto de la cuantizacion en calidad con el mismo tokenizador y plantilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 5-6 GB para Q8_0, ~4,5 GB para Q6_K, ~3,5-4 GB para Q5_K_M y ~3 GB para Q4_K_M (valores orientativos segun tamano de parametros y cuantizacion; no publicados en la model card).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o mas (RTX 3060 6GB/12GB, RTX 4060, RTX 4070, RTX 4090) para cuantizaciones altas; H100/A100 no son necesarias.
- Cabe en GPU consumer: si, en todas las cuantizaciones desde RTX 3060 12GB hasta modelos con 8 GB; en CPU, funciona con 8-16 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; soporte en transformers via `Qwen3ForCausalLM` (weight-compatible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-1.7B-GGUF (ggufvault) | 2,03B | 40.960 | Apache 2.0 | HF GGUF, Ollama, llama.cpp |
| Qwen/Qwen3-1.7B (original) | 2,03B | 40.960 | Apache 2.0 | HF safetensors |
| ggufvault/Qwen3-1.7B-i1-GGUF | 2,03B | 40.960 | Apache 2.0 | HF GGUF (iQuants) |
| Qwen/Qwen3-1.7B-Base | 2,03B | 40.960 | Apache 2.0 | HF safetensors |

Las alternativas de la misma clase (Llama 3.2 1B/3B, Gemma 2 2B) no se incluyen porque no hay datos de comparacion en la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la informacion disponible; el modelo hereda los del Qwen3-1.7B base.
- Riesgo de alucinacion propio de un modelo de 2B: menor fidelidad factual que variantes mayores, especialmente en tareas abiertas.
- Idiomas soportados no declarados en esta ficha; conviene verificar cobertura del modelo base antes de desplegar en idiomas distintos del ingles/chino.
- La cuantizacion K-Quant puede introducir degradacion de calidad, especialmente en Q4_K_M; no hay metricas de calidad comparativa publicadas.
- Licencia Apache 2.0 del modelo base permite uso comercial, pero el paquete GGUF es una cuantizacion de terceros (ggufvault) sin garantias explicitas.
- El repositorio no incluye resultados de evaluacion; no asumir calidad sin validar en el caso de uso objetivo.
- La ventana de contexto de 40.960 tokens es maxima teonica; el rendimiento con prompts muy largos empeora con cuantizaciones bajas.
- Compatible con llama.cpp y Ollama, pero la plantilla Jinja2 requiere `--jinja` o un runtime que la respete para que el reasoning y el tool calling funcionen correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-1.7B-GGUF
- Modelo base Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base lineage Qwen/Qwen3-1.7B-Base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Repo de iQuants relacionado: https://huggingface.co/ggufvault/Qwen3-1.7B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp (proyecto de conversiones): https://github.com/ggml-org/llama.cpp
