# hutubros-lab/Qwen4-35B-A3B-XDNA2

## Resumen

Qwen4-35B-A3B-XDNA2 es un checkpoint precompilado en formato `.xdna v2` del modelo Qwen4-35B-A3B, un transformer de tipo mixture of experts (MoE) desarrollado originalmente por el equipo Qwen de Alibaba y adaptado aquí por hutubros-lab para su ejecución nativa sobre las NPU AMD XDNA 2 (arquitectura AIE2P), presentes en los procesadores Ryzen AI 9 HX 370 (Strix Point). El paquete no es un fine-tune de pesos en el sentido habitual, sino una conversión de formato y cuantización orientada a hardware específico, forjada en un solo paso directamente desde un GGUF `Q8_0` para evitar la doble cuantización.

El modelo resuelve un problema muy concreto: ejecutar un MoE de aproximadamente 35 000 millones de parámetros totales con activación dispersa sobre una NPU integrada de PC de consumo, sin ocupar la GPU integrada Radeon. Para ello combina cuantización Dual8 en capas densas, router en F32, expertos enrutados con transformada WHT-128, un cabezal de predicción multi-token (MTP) integrado y un drafter especulativo DFlash2 de 411 MB que acelera la decodificación.

La relevancia actual del paquete es doble: por un lado demuestra la viabilidad de servir modelos MoE grandes en NPUs de consumo; por otro, introduce la librería TriHelix v1.0.0 como runtime propio. La información disponible es escasa en cuanto a datos de entrenamiento del modelo base y composición del dataset, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con MTP integrado y drafter especulativo DFlash2; formato `.xdna v2` para NPU AMD XDNA 2 (AIE2P) |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Dual8 (Hi4+Lo4) en capas densas QKV/Out; router en F32 exacto; Q8 planar en shared expert y LM head (248K); WHT-128 en expertos enrutados; MTP Dual8 de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xdna` (v2), derivado de GGUF `Q8_0`; incluye `SHA256SUMS.txt` |
| Tamano del repo | 23.1 GB (21.07 GB checkpoint principal + 411 MB drafter + checksums) |
| Capas | 40 |
| Hardware objetivo | AMD Ryzen AI 9 HX 370 (Strix Point), 64+ GB DDR5-5600 |
| Libreria / runtime | TriHelix v1.0.0 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con aproximadamente 35 000 millones de parámetros totales y unos 3000 millones activos por token. La model card del paquete no detalla la composición del dataset de entrenamiento, el número de tokens vistos, ni si se aplicaron etapas de RLHF o DPO; todos esos datos deben consultarse en la model card oficial del modelo base, no incluida en la información proporcionada.

La innovación técnica de este checkpoint no reside en el entrenamiento sino en el pipeline de conversión y despliegue. El autor indica que el forjado se realiza en un solo paso desde el GGUF `Q8_0` (fichero `Qwen4-35B-A3B-Q8_0-00001-of-00002.gguf`), lo que evita la doble cuantización y, según sus mediciones, reduce la divergencia KL un 23 % frente a builds derivados de `Q4_K_M`. Las capas densas se almacenan en Dual8 (`Hi4+Lo4`, 8 bits efectivos), los routers se mantienen en F32 para preservar la fidelidad del enrutamiento, el shared expert y el LM head de 248K usan Q8 planar, y los expertos enrutados emplean una transformada WHT-128. El paquete incorpora además un MTP de 8 bits en `blk.40` y un drafter especulativo DFlash2 (B=8, 411 MB) que propone hasta 8 tokens por paso en la propia NPU, con una tasa de aceptación declarada del 69–84,2 % y paridad greedy bit-exacta del 100 %.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Generación de código y matemáticas, presumiblemente a partir de las capacidades del modelo base (no verificadas en la información disponible).
- Decodificación especulativa integrada mediante DFlash2 B=8 con verificación en un solo paso.
- Predicción multi-token (MTP) integrada en el propio checkpoint.
- Ejecución concurrente en 4 slots mediante `BATCH-MTP`.
- Inferencia con 0 % de uso de GPU: toda la decodificación ocurre en la NPU XDNA 2.
- Soporte de tool calling, function calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en portátil con Ryzen AI: el paquete permite ejecutar un MoE de 35B en un portátil Strix Point con 64 GB de DDR5, liberando la iGPU Radeon para tareas gráficas o de pantalla, gracias a que la decodificación corre íntegramente en la NPU.
- Servicio de inferencia en segundo plano sin competir por GPU: al mantener el 0 % de uso de GPU durante la generación, encaja en flujos donde la iGPU se reserva para vídeo, juegos ligeros o aplicaciones de escritorio.
- Prototipado de agentes de código en local: con el MTP y el drafter DFlash2, el modelo puede sostener generación de código interactiva (28,35 tok/s en solitario) sin depender de la nube.
- Atención al cliente y chat multi-turno en estaciones de trabajo sin GPU dedicada: el checkpoint permite servir conversaciones concurrentes (hasta 4 slots con 38,47 tok/s de mediana) en hardware de consumo.
- Evaluación de técnicas de cuantización: investigadores pueden comparar la fidelidad del pipeline Dual8 + WHT-128 frente a alternativas Q4_K_M usando las métricas KL y top-1/top-5 publicadas.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente sobre NPU, los datos no salen del equipo, lo que resulta adecuado para documentos sensibles.
- Investigación sobre decodificación especulativa en NPU: el drafter DFlash2 permite estudiar la aceptación especulativa y la paridad greedy en aceleradores integrados.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| KL media vs Q8_0 FP32 exacto (524 × 248 320 logits) | 0,027559 nats (-23,0 %) |
| KL mediana | 0,004553 |
| Top-1 | 500/524 (95,42 %) |
| Top-5 | 90,04 % |
| `eval_quality.py` | 100 % PASS |
| `hard_quality_eval.py` | 17/21 |
| Throughput en solitario (DFlash2-B8 + Engram) | 28,35 tok/s mediana (31,92 bench / 44,74 pico) |
| Throughput concurrente 4 slots (BATCH-MTP) | 38,47 tok/s mediana de decodificación (63,20 pico) |
| Uso de GPU durante decodificación | 0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- NPU AMD XDNA 2 (AIE2P) obligatoria; el paquete está forjado específicamente para Ryzen AI 9 HX 370 (Strix Point).
- Memoria del sistema: 64+ GB DDR5-5600 recomendados según el autor; el repo ocupa 23,1 GB y el GGUF externo de referencia pesa 20,27 GB.
- GPU dedicada: no necesaria; el diseño busca el 0 % de uso de GPU. La iGPU Radeon queda libre.
- Despliegue: runtime TriHelix v1.0.0, con scripts `start.ps1` (Windows) y `start.sh` (WSL2) del repositorio del autor. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en esta información.
- Latencia y throughput: 28,35 tok/s en solitario y 38,47 tok/s con 4 slots concurrentes sobre Ryzen AI 9 HX 370 con 64 GB DDR5-5600.
- Almacenamiento: prever al menos ~45 GB entre el repo y el GGUF externo que descargan los scripts.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros checkpoints para NPU AMD ni con variantes del propio Qwen4-35B-A3B (por ejemplo, builds GGUF de unsloth o el drafter RadixArk original), más allá de la referencia a `unsloth/Qwen4-35B-A3B-GGUF` como fuente del GGUF externo.

## Limitaciones y advertencias

- Dependencia total de hardware AMD XDNA 2: el checkpoint no es portable a GPU NVIDIA, AMD Radeon (ROCm) ni CPU sin reconversión.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto recién publicado, sin validación comunitaria independiente.
- Las métricas de calidad y velocidad las publica el propio autor, sin verificación externa.
- El `hard_quality_eval.py` arroja 17/21, es decir, hay un subconjunto de pruebas que no pasa.
- La información sobre idiomas soportados, contexto máximo, sesgos y alucinación del modelo base no está disponible en esta ficha; debe consultarse en la model card de Qwen/Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del drafter RadixArk por si imponen restricciones adicionales.
- El pipeline de ejecución depende de TriHelix v1.0.0 y de scripts del repositorio del autor; cambios de versión pueden romper la compatibilidad del formato `.xdna v2`.
- La descarga automática del GGUF externo (20,27 GB) desde `unsloth/Qwen4-35B-A3B-GGUF` añade una dependencia de red y de integridad que debe verificarse con el SHA-256 indicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hutubros-lab/Qwen4-35B-A3B-XDNA2
- Repositorio de despliegue: https://github.com/Mikehutu/Qwen4-35B-A3B-XDNA2-Ryzen-AI-HX370
- Runtime TriHelix: https://github.com/Mikehutu/trihelix
- GGUF de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base del drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
