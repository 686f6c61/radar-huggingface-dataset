# Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model

## Resumen

Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model es un paquete de despliegue comunitario publicado por Lottolabs que adapta el modelo Qwen/Qwen3.6-35B-A3B (Qwen team, Alibaba Cloud) para ejecutarse en una sola tarjeta Tenstorrent Blackhole P150. No es un modelo nuevo: es una conversión y empaquetado del modelo base con cuantización mixta GPTQ BFP4 para expertos y BFP8 para proyecciones densas y LM head, junto con un runtime tt-metal personalizado que expone una API compatible con OpenAI a través de vLLM. El paquete ocupa 5,7 GB en el repositorio de Hugging Face y se distribuye bajo licencia Apache-2.0.

El modelo base es un MoE híbrido de 35.000 millones de parámetros totales con 3.000 millones activos: 40 capas que combinan Gated DeltaNet (atención lineal) y atención completa con compuertas, 256 expertos más un experto compartido, contexto nativo de 262.144 tokens y una cabeza MTP para decodificación especulativa. El paquete de Lottolabs está orientado a un único usuario con perfiles de servicio `single` y `single-no-mtp`; la modalidad batcheada (2-16 usuarios) se publica como paquete separado.

Su relevancia actual es doble. Por un lado, demuestra inferencia de un MoE de 35B con contexto de 262K sobre hardware no-GPU (accelerador Blackhole P150) mediante kernels trazados, fusión de operaciones y muestreo exacto en dispositivo. Por otro, la model card documenta dos correcciones numéricas relevantes: una corrección de estabilidad en el arranque (`SIGABRT` intermitente en el warmup) y una corrección profunda de decodificación larga en Gated DeltaNet, donde el estado recurrente se acumulaba en BF16 y explotaba las normas de cabeza más allá de 4K-8K tokens generados; la nueva versión calcula el decaimiento en FP32 IEEE y hace una sola conversión a BF16, reduciendo la divergencia decode/prefill a 32K de KL 5,383 a 0,01517.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido: 40 capas con Gated DeltaNet (atención lineal) y atención completa con compuertas; 256 expertos + experto compartido; 1 cabeza MTP |
| Parametros totales | 35B (modelo base Qwen3.6-35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Mixta GPTQ: BFP4 en expertos enrutados y compartido, BFP8 en proyecciones densas y LM head |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Pesos convertidos para Tenstorrent Blackhole (tt-model); release de pesos en Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150, commit 1654e54e |
| Hardware objetivo | Tenstorrent Blackhole p150 |
| Tamaño del repositorio | 5,7 GB |
| Perfiles de servicio | `single` (por defecto) y `single-no-mtp`, max_num_seqs=1, max_model_len=262144 |
| Fecha de publicacion | 2026-11-24 (actualizado 2026-12-19) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es híbrida. Cada bloque alterna Gated DeltaNet, una forma de atención lineal con estado recurrente, con atención completa con compuertas; el modelo tiene 40 capas en total. Las capas MoE usan 256 expertos enrutados más un experto compartido, con 3.000 millones de parámetros activos sobre un total de 35.000 millones. Incorpora una cabeza MTP (multi-token prediction) que el runtime aprovecha para decodificación especulativa MTP-1. El contexto nativo es de 262.144 tokens.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; estos datos pertenecen al modelo base Qwen3.6-35B-A3B y no se reproducen en este paquete. Lo que sí documenta esta release es la ingeniería de inferencia: kernels de decodificación fusionados, decodificación trazada, muestreo exacto en dispositivo y caché de prefijos exacta para una secuencia. También describe dos correcciones: (1) estabilidad de arranque, eliminando referencias `reference_internal` obsoletas en `fused_residual_norm.py` que colisionaban en el mapa `inst_c2p` de nanobind durante la asignación de `KernelDescriptor`; (2) precisión en decodificación larga, calculando el decaimiento por paso en FP32 IEEE y acumulando `decay_f32 * S + outer` en SFPU de 32 bits con una sola conversión round-to-nearest-even a BF16. Con la corrección, a 32K tokens decodificados la KL(decode||prefill) baja de 5,383 a 0,01517 (97,66% top-1) y la repetición degenerada en la prueba AIME25 de 16 ejecuciones pasa de 13/16 a 1/16.

## Capacidades

- Generación de texto en chat de un solo usuario sobre una sola P150, con API compatible con OpenAI servida por vLLM.
- Razonamiento y modo thinking: la model card menciona ejecuciones "thinking" en la prueba AIME25, lo que indica soporte de etiquetas think.
- Razonamiento matemático evaluado con AIME25 en la documentación de la corrección numérica.
- Tool calling y function calling: listado explícitamente en el uso previsto ("reasoning, tool calling and long-context work").
- Contexto largo de hasta 262.144 tokens con caché de prefijos exacta.
- Decodificación especulativa MTP-1 (perfil por defecto) con perfil alternativo `single-no-mtp`.
- Muestreo exacto en dispositivo.
- Capacidades multilingües: no disponible en la información del paquete (dependen del modelo base).
- Modalidad texto únicamente ("served text-only").

## Casos de uso

- Chat de razonamiento de usuario único sobre hardware Tenstorrent: el perfil `single` con max_num_seqs=1 está diseñado exactamente para esto, con contexto de 262.144 tokens y API OpenAI en el puerto 20000.
- Análisis de documentos muy largos: con 262K de contexto y caché de prefijos exacta, se pueden cargar contratos, informes o repositorios completos y hacer preguntas sucesivas reutilizando el prefijo.
- Agentes con tool calling de un solo hilo: el modelo soporta function calling y el runtime expone la API OpenAI, lo que permite conectar un orquestador de agentes sin adaptadores propietarios.
- Evaluación de hardware no-GPU para inferencia LLM: útil para equipos que quieren medir latencia y comportamiento de un MoE de 35B en Blackhole P150 frente a GPUs.
- Razonamiento matemático con modo thinking: la model card lo evalúa con AIME25, de modo que sirve para prototipos de resolución de problemas paso a paso con decodificación larga, ahora numéricamente estable.
- Generación de código asistida en entornos de desarrollo locales: el modelo base Qwen3.6 es de propósito general y el paquete expone una API estándar, por lo que se puede integrar en un IDE o servidor local sin GPU.
- Experimentación con cuantización mixta BFP4/BFP8: este paquete sirve como referencia reproducible de cómo cuantizar expertos a 4 bits y proyecciones densas a 8 bits manteniendo calidad utilizable en decodificación larga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí documenta métricas internas de la corrección numérica:

| Metrica | Version anterior | Version actual |
|---|---|---|
| KL(decode || prefill) a 32K tokens | 5,383 | 0,01517 (reduccion de 355x) |
| Top-1 de acuerdo a 32K | 40,2% | 97,66% |
| Norma de cabeza L18_h07 (prefill vs decode) | 540,5 (45,8x prefill) | plana respecto a prefill |
| Norma de cabeza L36_h26 a 32K | 438,2 (182x prefill) | plana respecto a prefill |
| Repeticion degenerada AIME25 (16 ejecuciones) | 13/16 (mean rep8 = 0,775) | 1/16 (mean rep8 = 0,090) |
| Velocidad de decodificacion | referencia | -1,4% greedy, -5,0% no-thinking, -4,6% thinking (muestra de 4 prompts) |

## Requisitos de hardware

- Hardware obligatorio: una Tenstorrent Blackhole p150. No es un paquete para GPU convencional (NVIDIA/AMD) ni para CPU.
- Almacenamiento: unos 22 GB en caché de Hugging Face para `checkpoint/` y unos 25 GB adicionales para cachés de pesos convertidos y kernels escritas en el primer arranque.
- RAM de host: 64 GB recomendados; el pico de carga del modelo ronda los 50 GB.
- Primer arranque: aproximadamente 15 minutos para compilar kernels; los arranques posteriores reutilizan la caché (la release actual arranca correctamente con una caché de kernels persistente compartida).
- Software: CLI de Tenstorrent (`uv tool install tenstorrent`) y Docker; alternativa sin CLI con tt-model. Empaquetado con tt-model-manager 0.1.0.
- Despliegue: `tt serve Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model` levanta un servidor compatible con OpenAI en el puerto 20000 o el siguiente libre. Perfiles `single` (por defecto, con MTP-1) y `single-no-mtp`.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; solo variaciones relativas de la corrección (-1,4% a -5,0% en decodificación).
- Escalado: el modo batcheado de 2 a 16 usuarios está en un paquete separado (Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-batched-tt-model).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model | 35B totales, 3B activos (MoE) | 262.144 | Tenstorrent Blackhole p150 | apache-2.0 | HF, 0 descargas, 2 likes |
| Qwen/Qwen3.6-35B-A3B (modelo base) | 35B totales, 3B activos (MoE) | 262.144 | GPU convencional | apache-2.0 | HF (repositorio base) |
| Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-batched-tt-model | 35B totales, 3B activos (MoE) | 262.144 (perfil batcheado) | Tenstorrent Blackhole p150 | apache-2.0 | HF (paquete hermano) |
| Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150 (pesos) | 35B totales, 3B activos (MoE) | no disponible (pesos) | Tenstorrent Blackhole p150 | apache-2.0 | HF (release de pesos, commit 1654e54e) |

La comparación de rendimiento frente a otros modelos de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un paquete comunitario de Lottolabs, no una release oficial de Qwen ni de Tenstorrent.
- Solo funciona en hardware Tenstorrent Blackhole p150; no hay soporte para GPU, CPU ni otros aceleradores en esta información.
- Modalidad exclusivamente texto: sin visión ni audio.
- Perfil `single` con max_num_seqs=1: no sirve para servir a varios usuarios concurrentes; para 2-16 usuarios hay que usar el paquete batcheado.
- Primera ejecución lenta (unos 15 minutos de compilación de kernels) y consumo de RAM de hasta unos 50 GB.
- La cuantización mixta BFP4/BFP8 introduce pérdida de precisión frente a los pesos originales; no se publican evaluaciones de calidad estándar que cuantifiquen esta pérdida.
- Las versiones anteriores tenían un fallo numérico grave en decodificación larga (colapso en repetición degenerada más allá de 4K-8K tokens); hay que usar la versión actual y no imágenes previas.
- El cambio numérico modifica el texto generado respecto a imágenes anteriores, incluido el muestreo greedy (la salida greed y de 2.048 tokens es bit-exacta dentro de la misma versión, pero no entre versiones).
- Riesgo de alucinación y sesgos: no disponible en la información del paquete; aplican los del modelo base.
- Idiomas soportados no declarados en el repositorio; hay que verificar con el modelo base.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar los términos del modelo base y de las dependencias (tt-metal, vLLM, plugins de Lottolabs).
- Repositorio con 0 descargas y 2 likes en el momento de redactar: poca validación de la comunidad, empaquetado muy reciente (creado 2026-11-24).

## Enlaces

- Hugging Face del paquete: https://huggingface.co/Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model
- Pesos: https://huggingface.co/Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150
- Paquete batcheado: https://huggingface.co/Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-batched-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Manifest de bundles: https://github.com/LottoLottoLotto/tt-model-bundles
- Fork de tt-metal: https://github.com/LottoLottoLotto/tt-metal/tree/lottolabs/qwen3.6-35b-a3b-p150
- Fork de vLLM: https://github.com/LottoLottoLotto/vllm/tree/lottolabs/qwen3.6-35b-a3b-p150
- Plugins: https://github.com/LottoLottoLotto/tt-model-plugins/tree/lottolabs/qwen3.6-35b-a3b-p150
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de la CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
