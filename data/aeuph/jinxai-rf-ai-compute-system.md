# AEUPH/JINXAI-RF-AI-Compute-System

## Resumen

JINXAI RF-AI Compute System es un sistema de computación e inferencia publicado por el desarrollador AEUPH bajo la etiqueta `gguf` y licencia propietaria `jinxai-proprietary-community`. No se trata de un modelo único, sino de una suite de artefactos GGUF (varios modelos de lenguaje de 0,5B y 1,5B parámetros, más un modelo de difusión para imagen y siete especialistas en SafeTensors) empaquetados junto con un binario nativo en C++ (`llama-rf-pipeline.exe`) que acopla señales de radiofrecuencia Wi-Fi de 2,4 GHz al muestreo de logits del modelo.

La propuesta técnica declarada es inyectar entropía procedente de la multipath Wi-Fi, del jitter del TSF del punto de acceso y de perturbaciones de RSSI analógico en el proceso de muestreo de tokens y en la siembra de latentes de difusión, con el objetivo de obtener diversidad estocástica sin depender de generadores pseudoaleatorios convencionales. El sistema se presenta como ejecutable en hardware de consumo: una GTX 1050 Ti con 4 GB de VRAM y una tarjeta Wi-Fi TP-Link RT5370.

La relevancia del proyecto es discutible y debe evaluarse con cautela: la model card no aporta información sobre datos de entrenamiento, composición del dataset, arquitectura interna de los transformers ni resultados en benchmarks estándar (MMLU, HumanEval, GSM8K). Las métricas publicadas (`ema_loss`, `G5=PASS`, `tok/s`) son de validación interna del propio pipeline y no son comparables con evaluaciones de la comunidad. El repositorio registra 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (se describe como GGUF v3 con "bitwise-llm engine" y pipeline `ggml-rf`; no se detalla la arquitectura transformer subyacente) |
| Parametros totales | 0,5B (OmniRF FP32 y Router Q4_K_M); 1,5B (Coder y OmniRF v2) |
| Parametros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 sin cuantizar (IEEE-754), Q4_K_M, Q8_0 (difusion) |
| Idiomas soportados | No disponible |
| Licencia | `jinxai-proprietary-community` (propietaria, etiquetada como `other`) |
| Formato de pesos | GGUF (modelos de lenguaje y difusion) y SafeTensors (7 especialistas) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de los modelos de lenguaje incluidos (número de capas, dimensiones, mecanismo de atención, tokenizador). Lo que sí se detalla es la capa de sistema: un binario C++ `llama-rf-pipeline.exe` basado en `ggml-rf` que se acopla a `stable-diffusion.cpp` y que, según el autor, integra en tiempo real tres fuentes de señal: multipath Wi-Fi de 2,4 GHz en modo lectura, jitter de temporización TSF del punto de acceso y perturbación analógica de RSSI (`||ΔH||₂`) para sembrar el muestreo de logits y los latentes de difusión.

El autor sitúa el proyecto frente a dos líneas académicas de RF-AI: la multiplicación matricial analógica sobre hardware pasivo (AIR-LLM, MIWEN, MAFT-ONN) y los modelos digitales entrenados sobre espectrogramas RF (RF-Diffusion, RF-GPT, E-SpecFormer). JINXAI se presenta como el primer sistema que acopla RF en vivo a la inferencia LLM sobre hardware de consumo. No se aporta información sobre volumen de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni proceso de alineación. La suite incluye además un "Multiplication-Free Bitwise GGUF Engine" con megakernels en Vulkan GLSL y WebGPU WGSL, del que tampoco se ofrecen detalles de implementación.

## Capacidades

- Generación de texto mediante los modelos OmniRF (0,5B FP32 y 1,5B Q4_K_M) y Router (0,5B Q4_K_M) para enrutamiento de intenciones.
- Generación de código con el modelo Coder de 1,5B en Q4_K_M, orientado a tareas de codificación autónoma.
- Generación de imagen artística y fotorrealista con el modelo de difusión Art-v1 en Q8_0, calibrado para 4-6 pasos sobre Vulkan0.
- Enrutamiento de intenciones y clasificación mediante el modelo Router y el especialista de clasificación.
- Guardarraíles y moderación mediante un especialista SafeTensors declarado con un 96,14 % de precisión interna.
- Predicción de presencia RF y modelado de entropía RF (RF-Presence al 100 % y RF-EntropyVAE, según métricas internas).
- Reranking y recuperación mediante el especialista Reranker.
- Orquestación de agentes: el sistema declara un "Extreme-Harness Autonomous Agentic Swarm" con API `/api/agentic/*` para creación dinámica de tareas, bucle de auto-progreso y eventos de resolución, jobs, invención, clasificación y monitorización.
- Soporte de tool calling y MCP mediante el instalador remoto de CLI, TUI y Skills.
- Capacidades multimodales declaradas en las etiquetas del repositorio (`multimodal`), sin detalle de qué modalidades cubre más allá de texto e imagen.

## Casos de uso

- Prototipado de agentes autónomos en local: el sistema incluye una API de swarm (`/api/agentic/*`) con creación dinámica de tareas y bucle de auto-progreso, lo que permite montar un orquestador multiagente en una máquina con 4 GB de VRAM sin depender de servicios en la nube.
- Enrutamiento de intenciones en asistentes conversacionales: el modelo Router de 0,5B en Q4_K_M (379 MB) es lo bastante pequeño para ejecutarse en paralelo al modelo principal y clasificar la consulta del usuario antes de delegar en el especialista adecuado.
- Generación de código asistida en entornos con GPU modesta: el Coder de 1,5B en Q4_K_M (940 MB) cabe en GPUs de gama baja y puede integrarse en flujos de autocompletado o generación de parches donde no se requiera un modelo de gran tamaño.
- Generación de imágenes en local: el modelo Art-v1 en Q8_0 con calibración de 4-6 pasos sobre Vulkan0 permite producir ilustraciones o variaciones fotorrealistas en una GTX 1050 Ti, útil para prototipos de diseño o contenido para demos.
- Moderación y filtrado de contenido en pipelines propios: el especialista Guardrail en SafeTensors (menos de 50 MB) puede insertarse como etapa de validación entre la entrada del usuario y el modelo generativo.
- Investigación en estocasticidad de muestreo: el acoplamiento de señales RF al muestreo de logits permite experimentar con fuentes de entropía física en lugar de PRNGs, un caso de uso académico para estudiar diversidad y reproducibilidad en generación.
- Monitorización de presencia y entorno RF: el especialista RF-Presence y el RF-Forecast permiten construir herramientas de detección de presencia o predicción de condiciones de red a partir de las señales Wi-Fi capturadas.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Las únicas métricas disponibles son de validación interna del pipeline:

| Artefacto | Precision | Tamano | Metrica declarada |
|---|---|---|---|
| OmniRF-0.5B | FP32 IEEE-754 | 1.890,26 MB | 31,55 tok/s · G5=PASS · ema_loss=0,0157 |
| Router-0.5B | Q4_K_M | 379,38 MB | G5=PASS · ema_loss=0,0161 |
| Coder-1.5B | Q4_K_M | 940,37 MB | G5=PASS · ema_loss=0,1744 |
| OmniRF-1.5B-v2 | Q4_K_M | 940,37 MB | G5=PASS · ema_loss=0,2137 |
| Art-v1 | Q8_0 | ~1,0 GB | 4-6 pasos sobre Vulkan0 |
| Guardrail (SafeTensors) | FP32/FP16 | <50 MB | 96,14 % de precision interna |
| BrierOracle | FP32/FP16 | <50 MB | 0,1731 (Brier score) |
| RF-Presence | FP32/FP16 | <50 MB | 100 % |

No se han publicado resultados de benchmarks estándar en la información disponible. Las cifras anteriores proceden de la validación del propio autor y no son verificables de forma independiente.

## Requisitos de hardware

- VRAM: el sistema completo se declara verificado en 4 GB de VRAM (GTX 1050 Ti, Vulkan0). El modelo FP32 de 0,5B ocupa 1.890 MB; el Router Q4_K_M, 379 MB; el Coder y el OmniRF v2 de 1,5B, 940 MB cada uno; el modelo de difusión, aproximadamente 1 GB.
- GPU recomendadas: GTX 1050 Ti (mínimo declarado); cualquier GPU con 4 GB o más de VRAM debería poder ejecutar los artefactos individuales. No se aportan datos para A100, H100 o RTX 4090.
- GPU de consumo: sí, el sistema está diseñado explícitamente para hardware de consumo con 4 GB de VRAM.
- Despliegue: binario nativo `llama-rf-pipeline.exe` basado en `llama.cpp`/`ggml-rf`, `stable-diffusion.cpp`, y backend Vulkan. Se mencionan megakernels en Vulkan GLSL y WebGPU WGSL. No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: 31,55 tok/s medidos en vivo para el OmniRF-0.5B FP32 sobre la configuración de referencia. No hay datos de latencia para el resto de artefactos.
- Requisito adicional: adaptador Wi-Fi TP-Link RT5370 y Windows (`wlanapi.dll`) para la captura de señales RF. No se documenta funcionamiento en Linux o macOS.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa, ya que la model card no ofrece datos de arquitectura, contexto ni benchmarks estándar. A modo orientativo por tamaño:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| JINXAI OmniRF-0.5B | 0,5B | No disponible | Propietaria `jinxai-proprietary-community` | GGUF en Hugging Face |
| JINXAI Coder-1.5B | 1,5B | No disponible | Propietaria | GGUF en Hugging Face |
| Alternativas de 0,5B-1,5B (p. ej. Qwen2.5-0.5B/1.5B, SmolLM2-1.7B) | 0,5B-1,7B | 32K-128K según modelo | Apache 2.0 / otras abiertas | GGUF, SafeTensors, amplia adopción |

La comparación directa de rendimiento no es posible porque JINXAI no publica resultados en benchmarks estándar. La diferencia principal frente a alternativas abiertas de tamaño similar es la licencia propietaria y el acoplamiento a señales RF, que condiciona el hardware y el sistema operativo.

## Limitaciones y advertencias

- Ausencia total de datos sobre entrenamiento: no se especifican tokens, composición del dataset, proceso de alineación ni arquitectura interna, lo que impide evaluar la calidad y los sesgos del modelo.
- Métricas no verificables: `ema_loss`, `G5=PASS` y los porcentajes de los especialistas son validaciones internas del autor sin metodología publicada ni comparación con benchmarks estándar.
- Licencia propietaria: `jinxai-proprietary-community` con etiqueta `other`; no se detallan los términos de uso comercial, por lo que es imprescindible revisar el texto completo de la licencia antes de cualquier despliegue en producción.
- Dependencia de plataforma: la captura RF requiere Windows (`wlanapi.dll`) y un adaptador TP-Link RT5370; no se documenta soporte para Linux, macOS ni otras tarjetas.
- Riesgo de alucinación: no evaluado ni documentado; al tratarse de modelos de 0,5B y 1,5B, la tasa de alucinación esperable es alta en tareas de conocimiento factual.
- Idiomas: no se declara ningún idioma soportado; el rendimiento multilingüe es desconocido.
- Contexto: no se publica la longitud de ventana, lo que impide planificar casos de uso con documentos largos o conversaciones multi-turno extensas.
- Adopción nula: 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso por parte de la comunidad ni de auditoría independiente.
- Claims científicos no contrastados: la afirmación de ser el "primer sistema de RF-AI ejecutable en consumo" y el acoplamiento de entropía RF al muestreo no cuentan con publicación revisada por pares en la información disponible.
- Fecha de creación futura (2026-12-02) en los metadatos del repositorio, lo que resulta anómalo y conviene verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AEUPH/JINXAI-RF-AI-Compute-System
- Repositorio de código: https://github.com/aeuphoraex/jinxai-rf-compute
- Web Studio: https://ai.dubwarz.live/
- WebOS: https://ai.dubwarz.live/webos
- Instalador remoto (PowerShell): `irm https://ai.dubwarz.live/install.ps1 | iex`
- Referencias académicas citadas por el autor (no verificadas en esta ficha): AIR-LLM, MIWEN (MIT/Duke), MAFT-ONN, RF-Diffusion, RF-GPT, E-SpecFormer.
