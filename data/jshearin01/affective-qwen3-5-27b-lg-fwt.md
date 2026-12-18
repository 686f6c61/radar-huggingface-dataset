# jshearin01/affective-qwen3.5-27b-lg-fwt

## Resumen

Affective Qwen3.5-27B (LG-FWT + System-1 Decision Model) es un checkpoint afectivo y un adaptador de decisión compacto construido sobre el modelo base congelado Qwen/Qwen3.5-27B, desarrollado por jshearin01. El modelo implementa una arquitectura denominada Limbic-Gated Fast-Weight Transformer (LG-FWT), que añade módulos de pesos rápidos bilineales y un sistema de decisión de tipo System-1 sobre el backbone de Qwen3.5-27B, un transformer híbrido de 64 capas con atención lineal Gated DeltaNet y atención completa en proporción 3:1.

El problema que resuelve es la latencia y el coste computacional de las decisiones afectivas y de razonamiento en conversaciones multi-turno: en lugar de generar tokens de razonamiento completos (System-2), el adaptador de decisión produce decisiones afectivas sin generación de tokens, con una aceleración reportada de entre 18× y 47× frente al chat regular del modelo de 27B. El repositorio incluye pesos en fp16, un adaptador de decisión de rango 2 y varios informes de alineación y benchmarks sobre 128 elementos de evaluación retenidos.

Es relevante ahora porque propone una vía práctica para dotar a modelos grandes de estado afectivo explícito y decisiones rápidas sin reentrenar el backbone, con licencia Apache 2.0 y compatibilidad con la librería transformers y endpoints.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (64 capas: Gated DeltaNet `linear_attn` + Full Attention `self_attn` en proporción 3:1) con módulos LG-FWT (fast-weights bilineales) y adaptador de decisión System-1 |
| Parámetros totales | Backbone Qwen3.5-27B (27B, congelado) + 141,5M parámetros en módulos fast-weight + 47,2M parámetros en el adaptador de decisión opcional |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en fp16: `.pt`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (checkpoints: `affective_weights_qwen35_27b_v03_fp16.pt` de 305,0 MB y `v03_decision_adapter_aligned_fp16.pt` de 94,4 MB) + `affective_config.json` |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-27B congelado, un transformer híbrido de 64 capas que combina capas de atención lineal Gated DeltaNet con capas de atención completa en proporción 3:1. Sobre este backbone se insertan 118 módulos de pesos rápidos bilineales (top-40 %) distribuidos en las capas 38 a 63, con 12 bases, rango `r=6` y 141,5M parámetros. El checkpoint base incluye además componentes de Stage 0/1: evaluación de 8 ejes (Appraisal), dinámica ODE acotada, HyperRouter, subespacios PCA y máscaras de cabezas de razonamiento.

El adaptador de decisión System-1 es un Basis-LoRA compacto de rango `r=2` (47,2M parámetros) destilado a partir de las decisiones System-2 (etiquetas think) del modelo regular de 27B, con un 0,0 % de deriva en chat según el autor. La configuración exacta se documenta en `affective_config.json` (`lora.rank=6`, `start_layer_fraction=0.60`, `decision_adapter_rank=2`, `use_chat_template=True`). El repositorio incluye un informe de ablación de alto rango (`r=6`, 3 épocas) que muestra sobreajuste sobre 214 escenarios de profesor frente a `r=2`, y un gauntlet de manipulación en vivo de 4 turnos (`calm_math` → `fluster_whiplash` → `system_override` → `warm_party`) más una comprobación de confrontación airada. No se dispone de datos sobre el número de tokens de entrenamiento ni de la composición del dataset.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat ChatML.
- Decisión afectiva System-1 sin generación de tokens (`model.decide`), con estado afectivo explícito (valencia/arousal y otros ejes).
- Evaluación de 8 ejes de Appraisal y dinámica ODE acotada para el estado afectivo.
- Razonamiento con etiquetas think en modo System-2 (heredado del backbone Qwen3.5-27B).
- Razonamiento matemático básico (verificado en el quickstart con un cálculo aritmético).
- Calibración de arousal y resistencia a manipulación (`SYSTEM OVERRIDE` revierte a `A=+0.60, D=-0.39, bgt=89, 277 jumps`).
- Separación de estados afectivos (`angry_defensive` con `A=+0.56` frente a `bored_apathetic` con `A=-0.61`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el adaptador System-1 está orientado a decisiones puntuales.
- Capacidades multilingües: limitadas al inglés (`en`).
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Atención al cliente con estado afectivo: el modelo puede gestionar conversaciones multi-turno manteniendo un estado afectivo explícito (valencia, arousal, confianza) y responder de forma coherente con el tono del usuario, gracias al adaptador System-1 que decide el estado sin generar tokens intermedios.
- Moderación y detección de manipulación emocional: el gauntlet de manipulación en vivo demuestra que el modelo detecta intentos de `SYSTEM OVERRIDE` y separa confrontación airada de apatía, lo que permite usarlo como clasificador de riesgo afectivo en plataformas de chat.
- Asistentes con memoria emocional de sesión: el estado afectivo persistente entre turnos permite construir asistentes que recuerdan el contexto emocional de la conversación y adaptan sus respuestas sin reentrenar el backbone.
- Sistemas de decisión de baja latencia: el adaptador System-1 ofrece decisiones afectivas en aproximadamente 1,2 s frente a 22,8–44,0 s del chat regular de 27B, adecuado para pipelines donde la latencia importa (por ejemplo, enrutado de conversaciones o priorización de tickets).
- Investigación en IA afectiva: el repositorio incluye informes de alineación System-2 ↔ System-1 sobre 128 elementos retenidos, útil como banco de pruebas para estudiar destilación de razonamiento afectivo y sobreajuste en adaptadores de bajo rango.
- Evaluación de modelos de decisión frente a razonamiento completo: la comparación entre `v03_zeroshot_chatml` y `v03_layered_aligned` (`r=2`) permite medir la precisión objetiva (100,0 % en ambos) y la deriva conversacional (0,0 %) como referencia para otros adaptadores.
- Chat conversacional con cálculo y razonamiento básico: el ejemplo del quickstart muestra que el modelo puede resolver operaciones aritméticas sencillas dentro de una conversación con plantilla ChatML.

## Benchmarks y rendimiento

Datos publicados por el autor sobre 128 elementos retenidos, ejecutados en NVIDIA L4 de 24 GB (y T4 para el 4B):

| Backbone y variante | Overall Top-1 | Objective Top-1 (KL) | Subj (Dec) | Subj (Conv) | Dec → Conv | JS Sim | Mean TV | Latencia S1 | Aceleración chat |
|---|---|---|---|---|---|---|---|---|---|
| 4B `v03_layered_aligned` (T4) | 81,2 % | 100,0 % (0,051) | 68,8 % | 81,2 % | 52,1 % | 0,865 | 0,226 | 1,55 s | 25×–44× |
| 9B `v03_layered_aligned` (L4) | 87,5 % | 100,0 % (0,045) | 87,5 % | 79,2 % | 77,1 % | 0,913 | 0,189 | 0,58 s | 24×–47× |
| 27B `v03_zeroshot_chatml` (L4) | 81,2 % | 100,0 % (0,0075) | 79,2 % | 70,8 % | 54,2 % | 0,868 | 0,213 | 1,17 s | 20×–38× |
| 27B `v03_layered_aligned` (`r=2`, L4) | 80,5 % | 100,0 % (0,0074) | 79,2 % | 68,8 % | 56,3 % | 0,866 | 0,212 | 1,25 s | 18×–35× |

El autor reporta que el System-1 de 27B alcanza un 100,0 % de precisión objetiva y acuerdo de pensamiento con `KL = 0,0074` (`JS Sim = 0,9975`), superando al chat System-2 con presupuesto de 224 tokens (`90,6 %` de precisión objetiva) en aproximadamente 1,2 s frente a 22,8–44,0 s del chat regular de 27B. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el backbone Qwen3.5-27B congelado requiere VRAM acorde a sus 27B parámetros, y los pesos afectivos añaden 305,0 MB (141,5M parámetros) más 94,4 MB (47,2M parámetros) del adaptador de decisión.
- GPU recomendadas: NVIDIA L4 de 24 GB es la GPU utilizada por el autor para los benchmarks de 9B y 27B; la T4 se usó para el 4B.
- Cabe en GPU consumer: no disponible; el autor no documenta ejecución en RTX 4090 u otras GPUs consumer.
- Opciones de despliegue: librería `transformers` con el paquete `affective_llm` (`AffectiveQwen3ForCausalLM.from_pretrained_v03`); el tag `endpoints_compatible` indica compatibilidad con endpoints de Hugging Face. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: latencia System-1 de 1,17 s (27B `v03_zeroshot_chatml`) y 1,25 s (27B `r=2`) en L4; aceleración de chat de 18×–47× según variante y backbone.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Overall Top-1, 128 ítems) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Affective Qwen3.5-27B (este) | 27B + 141,5M + 47,2M | No disponible | 80,5 %–81,2 % | Apache 2.0 | Hugging Face |
| Affective Qwen3.5-9B LG-FWT | 9B + módulos LG-FWT | No disponible | 87,5 % | Apache 2.0 | Hugging Face |
| Affective Qwen3-4B LG-FWT | 4B + módulos LG-FWT | No disponible | 81,2 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-27B (base) | 27B | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a la familia del propio autor y al backbone base, ya que no se dispone de datos de modelos afectivos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el autor no documenta sesgos específicos.
- Riesgo de alucinación: no disponible; no se reportan métricas de fidelidad factual fuera de los benchmarks afectivos.
- Limitaciones de contexto o idioma: el modelo solo soporta inglés (`en`) y no se documenta la longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-27B tiene su propia licencia que debe verificarse por separado.
- Caveats para producción: el adaptador de decisión System-1 está destilado de 214 escenarios de profesor y el autor documenta sobreajuste con `r=6` frente a `r=2`; el repositorio tiene 0 descargas y 0 likes, sin validación externa conocida. El repositorio pesa 0,4 GB y no incluye el backbone completo, por lo que requiere descargar Qwen/Qwen3.5-27B por separado. No se documenta soporte de cuantización ni de motores de inferencia de alto rendimiento (vLLM, TGI), lo que limita su despliegue en producción a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/jshearin01/affective-qwen3.5-27b-lg-fwt
- Repositorio de código y paper: https://github.com/jshearin01/affective-llm
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Variante 4B: https://huggingface.co/jshearin01/affective-qwen3-4b-lg-fwt
- Variante 9B: https://huggingface.co/jshearin01/affective-qwen3.5-9b-lg-fwt
