# ggufvault/granite-4.1-8b-base-GGUF

## Resumen

`ggufvault/granite-4.1-8b-base-GGUF` es repositorio de cuantizaciones estáticas en formato GGUF del modelo base `ibm-granite/granite-4.1-8b-base` de IBM, generadas por la comunidad GGUFVault mediante `llama.cpp`. Incluye los niveles Q8_0, Q6_K, Q5_K_M y Q4_K_M, orientados a despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Es un repackaging, no un modelo nuevo: el autor declara `base_model_relation: quantized`.

El modelo subyacente tiene 8,38 mil millones de parámetros, arquitectura `GraniteForCausalLM` y una ventana de contexto máxima de 131 072 tokens. Es relevante ahora porque permite ejecutar un modelo de 8B con contexto largo en GPU de consumo con cuantizaciones Q4_K_M (5,28 GB) o Q6_K (7,02 GB), sin depender de API externas ni de infraestructura en la nube.

La licencia es Apache 2.0 y el repositorio está pensado para inferencia de texto puro; al ser la variante *base* (no instruida), su uso principal es el ajuste fino y la evaluación, no el chat directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer denso, variante de la familia Granite de IBM) |
| Parametros totales | 8 380 551 168 (8,38B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131 072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estáticos); IQ4_NL, IQ4_XS, IQ3_M disponibles en el repo i1-GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (inferencia con llama.cpp/Ollama/LM Studio); el modelo base en transformers usa safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es `ibm-granite/granite-4.1-8b-base`, un transformer causal denso de 8,38B parámetros con ventana de contexto de 131 072 tokens. El nombre de arquitectura que reporta la model card es `GraniteForCausalLM`. No se han publicado en esta información detalles sobre número de capas, dimensión del estado oculto, tipos de atención, datos de entrenamiento, tokens de preentrenamiento, composición del dataset, ni si hubo RLHF o DPO.

Este repositorio concreto es una cuantización estática mediante el convertidor de `llama.cpp`, no un entrenamiento. La calibración para los k-quants utiliza el corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool calling, código y razonamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este calibrado estratificado busca preservar precisión en conversación multi-turno, llamadas a funciones, matemáticas de cadena de razonamiento y fragmentos de código, en vez de calibrar únicamente con texto genérico.

## Capacidades

- Generación de texto autoregresiva como modelo base, sin ajuste instructivo: responde a continuación de prompts, no a instrucciones conversacionales.
- Razonamiento de cadena de pensamiento y matemáticas en la medida en que el modelo base lo haya aprendido; el corpus de calibración incluye GSM8K, pero no se aportan métricas.
- Generación de código: el corpus de calibración incluye instrucciones de código en Python, orientado a mantener calidad de síntesis en la cuantización.
- Contexto largo: ventana de 131 072 tokens, útil para documentos extensos y tareas de recuperación en contexto.
- Soporte de tool calling: no es una capacidad garantizada de la variante base; el corpus de calibración lo cubre para no degradar los pesos, pero no se documenta un protocolo oficial de function calling.
- Agentes y razonamiento multi-paso: no documentado explícitamente para esta variante base.
- Multilingüe: no disponible (los idiomas no están detallados en la información).
- Capacidades especiales: ninguna declarada (no hay visión, audio ni modo de thinking documentado).

## Casos de uso

- Ajuste fino supervisado (SFT): partir del modelo base cuantizado o del original para entrenar tareas específicas de dominio; la cuantización Q8_0 permite iterar en local antes de pasar a GPU dedicada, aunque lo recomendable para entrenar es el formato safetensors original.
- Evaluación rápida de la familia Granite: cargar Q4_K_M en un portátil para comparar con otros modelos de 7-8B en tareas de generación de texto antes de comprometer presupuesto de entrenamiento.
- Generación continuada de texto: escribir artículos, documentación técnica o guiones con prompts de continuación larga, aprovechando el contexto de 131K tokens.
- Búsqueda y recuperación sobre documentos largos: alimentar al modelo con contratos, informes o documentación de más de 100K tokens y pedir resúmenes o extracciones, con inferencia local para mantener privacidad de datos sensibles.
- Escaneo de código en local: usar las cuantizaciones para generar sugerencias de completado en entornos de desarrollo sin enviar código a servicios externos, dado el entrenamiento sobre instrucciones de Python en la calibración.
- Prototipado en LM Studio o Ollama: servir el modelo como endpoint compatible con OpenAI mediante `llama-server` en un equipo de desarrollo para pruebas de integración de pipelines y demos internas.
- Base para ajuste con LoRA: usar la versión original en transformers como punto de partida y luego convertir el adaptador fusionado a GGUF para desplegar la variante ajustada en ejecución local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tabla de evaluación del modelo base ni de las cuantizaciones; solo describe la metodología de calibración. No hay datos de MMLU, HumanEval, GSM8K ni perplejidad en el repositorio.

## Requisitos de hardware

- VRAM mínima para inferencia (según la propia model card): Q4_K_M ~6,5 GB, Q5_K_M ~7,4 GB, Q6_K ~8,5 GB, Q8_0 ~10,9 GB. El contexto largo añade memoria para la KV cache.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 4070/4080 o RTX 3090 (12-24 GB) para Q6_K y Q5_K_M; cualquier GPU con 8-12 GB para Q4_K_M.
- GPU de consumo: sí cabe en RTX 3060 12 GB, RTX 4070 12 GB y RTX 4060 Ti 16 GB con Q4_K_M o Q6_K; en GPU con 8 GB solo Q4_K_M con contexto moderado.
- Despliegue: llama.cpp (`llama-server`, `llama-cli`, `llama serve`), Ollama (`ollama run hf.co/ggufvault/...`), LM Studio, Jan, KoboldCpp y Open WebUI. Se recomienda `-ngl 99` (offload total) y Flash Attention (`-fa auto`).
- Latencia y throughput: no disponibles en la información proporcionada.
- Alternativas del mismo autor para cuantizaciones IQ (pendientes de tener más precisión con menos bytes): `ggufvault/granite-4.1-8b-base-i1-GGUF`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato principal | Notas |
|---|---|---|---|---|---|
| `ggufvault/granite-4.1-8b-base-GGUF` | 8,38B | 131 072 | Apache 2.0 | GGUF (Q8_0/Q6_K/Q5_K_M/Q4_K_M) | Repackaging comunitario del base de Granite 4.1 |
| `ibm-granite/granite-4.1-8b-base` | 8,38B | 131 072 | Apache 2.0 | safetensors (transformers) | Modelo original; pesos sin cuantizar |
| `ggufvault/granite-4.1-8b-base-i1-GGUF` | 8,38B | 131 072 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M…) | Cuantizaciones iMatrix del mismo base |

Otras alternativas de la misma categoría (p. ej. otros 7B-8B de licencia permisiva) no están documentadas en la información disponible; no se comparan por falta de datos verificables.

## Limitaciones y advertencias

- Es una variante *base*: no está ajustada para seguir instrucciones ni para conversación. Si se usa como chatbot, el resultado será continuación de texto, no respuestas a preguntas.
- Riesgo de alucinación: inherente a un modelo base sin alineamiento; no debe usarse en contextos de alta responsabilidad sin validación.
- Sesgos: el modelo subyacente puede arrastrar sesgos de su corpus de preentrenamiento; no se documentan análisis de sesgo.
- Idiomas: no se especifica la lista de idiomas soportados; no se asume cobertura multilingüe más allá del inglés.
- Contexto: los 131 072 tokens son el máximo teórico; con cuantizaciones y en GPU de consumo convendrá limitar el contexto real por la memoria de KV cache.
- Licencia Apache 2.0: permite uso comercial sin restricciones de redistribución, siempre que se preserve el aviso de copyright y licencia.
- Calidad de las cuantizaciones: la model card no reporta perplejidad ni evaluación diferenciada por nivel; las afirmaciones de "calidad prácticamente indistinguible" son declarativas.
- Es un repositorio de comunidad: conviene verificar integridad de los shards al descargar archivos GGUF pesados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/granite-4.1-8b-base-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b-base
- Repositorio i1-GGUF del mismo autor: https://huggingface.co/ggufvault/granite-4.1-8b-base-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
