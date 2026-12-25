# 1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF es la conversion a formato GGUF del checkpoint Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1, un modelo denso de 0,8B parametros derivado de Qwen/Qwen3.5-0.8B mediante la fusion de dieciséis checkpoints comunitarios Apache-2.0 (10 generales y 6 verticales, tanto LLM como MLLM) con la tecnica ModuleFit de ajuste jerarquico de activaciones en FP64. El modelo original lo publica inclusionAI y la conversion y cuantizacion las realiza 1bit-MONSTER.

La relevancia de esta ficha reside en que el autor documenta de forma inusualmente rigurosa la calidad de cada cuantizacion: el archivo Q8_0 alcanza un 98,382 % de coincidencia top-1 frente a la referencia F32 (supera el umbral del 95 %), mientras que el Q4_K_M solo llega al 87,402 % y se marca explicitamente como por debajo del umbral de calidad. Es un ejemplo de trazabilidad en cuantizacion que resulta util para quien necesite desplegar modelos pequenos en entornos con recursos limitados.

El modelo conserva la arquitectura hibrida de Qwen3.5-0.8B (atencion lineal gated delta-net combinada con atencion completa) y una ventana de contexto declarada de 262.144 tokens, lo que lo hace adecuado para tareas de generacion de texto y conversacion en local con hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (hibrida: 18 capas gated delta-net de atencion lineal + 6 capas de atencion completa; 24 capas totales, hidden 1024, 8 cabezas de atencion / 2 KV, 16 cabezas key/value de atencion lineal) |
| Parametros totales | 772.845.888 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0 (cuantizacion pico anunciada) y Q4_K_M (con advertencia de calidad inferior al 95 %) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (convertido desde safetensors BF16 del checkpoint fuente) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-0.8B, un transformer hibrido de 24 capas que combina 18 capas de atencion lineal gated delta-net con 6 capas de atencion completa. El vocabulario es de 248.320 tokens y la plantilla, configuracion y tokenizador son identicos a los del modelo base de Qwen en la revision fuente. El checkpoint Uni-Merge se construye fusionando dieciseis checkpoints comunitarios Apache-2.0 (10 generales y 6 verticales, entre LLM y MLLM) mediante ModuleFit, un metodo de ajuste jerarquico de activaciones en FP64.

La conversion a GGUF se realizo con el script `convert_hf_to_gguf.py` de llama.cpp en el commit `ba8cc9a5a2155a051af9c2b2cec977bc6ffd44df`, generando primero referencias BF16 y F32 y aplicando despues `llama-quantize` para producir Q8_0 y Q4_K_M. El GGUF es solo de texto: se excluye la torre de vision multimodal y el bloque MTP base permanece incluido en el archivo (sin mmproj ni archivo MTP separado). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y matematiicas basicas propias de un modelo de 0,8B, con la ventana de contexto larga de 262.144 tokens heredada de Qwen3.5.
- Capacidad multimodal descartada en esta conversion: el GGUF es solo de texto y no incluye la torre de vision.
- Soporte de tool calling verificado en una prueba local (llamada `get_weather` correcta) segun la model card.
- Compatible con endpoints (tag `endpoints_compatible`) y con cargadores llama.cpp estandar.
- Modo thinking: la model card menciona pruebas con thinking desactivado, pero no se documentan detalles adicionales sobre el modo.
- Capacidades multilingues: no disponibles (los idiomas no estan declarados en los metadatos).

## Casos de uso

- Asistente conversacional en local: con 0,8B parametros y cuantizacion Q8_0 (795 MiB) puede ejecutarse en CPU o GPU de gama baja para chatbots de proposito general con contexto largo, gracias a la ventana de 262.144 tokens.
- Generacion de texto en dispositivos con recursos limitados: el archivo Q4_K_M (522 MiB) permite desplegar en Raspberry Pi o portatiles sin GPU, aceptando la perdida de calidad documentada (87,4 % same top-1).
- Prototipado rapido de pipelines de tool calling: la llamada a funciones verificada en la model card permite integrar el modelo en flujos de agentes simples con llama.cpp o servidores compatibles con OpenAI.
- Evaluacion de tecnicas de cuantizacion: el repositorio documenta con precisión las metricas de fidelidad de cada cuantizacion, lo que lo convierte en un caso de estudio para investigar el impacto de Q8_0 frente a Q4_K_M en modelos pequenos.
- Fine-tuning y experimentacion academica: al ser Apache-2.0 y estar basado en Qwen3.5-0.8B, sirve como punto de partida para investigacion sobre fusion de modelos y ajuste de activaciones.
- Despliegue en entornos air-gapped: al ser un unico archivo GGUF sin dependencias de vision ni archivos auxiliares, simplifica la distribucion en sistemas aislados con llama-server.
- Pruebas de inferencia con atencion lineal: la arquitectura hibrida gated delta-net permite experimentar con eficiencia de atencion en secuencias largas sin necesidad de GPU de gran memoria.

## Benchmarks y rendimiento

La model card no publica benchmarks clasicos (MMLU, HumanEval, GSM8K). Si documenta metricas de fidelidad de cuantizacion frente a la referencia F32 del mismo checkpoint, medidas con `llama-perplexity --kl-divergence` sobre wikitext-2 (8 fragmentos de 512 tokens, 2.040 tokens evaluados, CPU, 4 hilos):

| Archivo | Tamano (B) | Same top-1 vs F32 | Peor fragmento | Veredicto |
|---|---:|---|---:|---|
| Q8_0 | 833.594.240 | 98,382 ± 0,279 % | 98,039 % | PASS, cuantizacion pico anunciada |
| Q4_K_M | 547.312.512 | 87,402 ± 0,735 % | 87,059 % | FAIL, por debajo del umbral del 95 % |
| Conversion BF16 (referencia) | 1.557.664.640 | 99,412 ± 0,169 % | 99,328 % | Referencia interna |

Ademas, una prueba de ruta local Loom sobre Q4_K_M (24 prompts x 24 tokens, greedy, thinking off) obtuvo un 87,990 % (359/408) de coincidencia top-1 por posicion, tambien por debajo del umbral del 95 %, y no se anuncia como ruta valida.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB para Q8_0 y 0,55 GB para Q4_K_M, mas overhead de contexto KV segun la longitud de secuencia utilizada.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (por ejemplo, GTX 1050 Ti, RTX 3050, RTX 4090) es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, y tambien en CPU con 4 hilos (las mediciones del autor se realizaron en CPU).
- Opciones de despliegue: llama.cpp (`llama-server -m ... -c 4096`), `1bit serve` con dispositivo `hrx`, y cualquier cargador compatible con GGUF (Ollama, LM Studio, etc., aunque no se documentan explicitamente).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF | 0,77B | 262.144 | Apache-2.0 | GGUF (Q8_0, Q4_K_M) | Fusion de 16 checkpoints comunitarios; solo texto |
| Qwen/Qwen3.5-0.8B | 0,8B | 262.144 | Apache-2.0 | Safetensors (y GGUF comunitarios) | Modelo base original de Qwen, multimodal completo |
| inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 | 0,77B | 262.144 | Apache-2.0 | Safetensors BF16 | Checkpoint fuente sin cuantizar; incluye torre de vision |

No se dispone de datos de benchmarks de rendimiento que permitan comparar la calidad de estos modelos entre si; la unica comparativa disponible es la fidelidad de cuantizacion frente a la referencia F32 del propio checkpoint.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M esta explicitamente por debajo del umbral de calidad del 95 % (87,402 % same top-1); no debe usarse como cuantizacion principal en produccion.
- El modelo es solo de texto: la torre de vision multimodal del checkpoint fuente ha sido excluida, por lo que no puede procesar imagenes.
- No se declaran los idiomas soportados; la cobertura multilingue es desconocida.
- No hay benchmarks de tareas (MMLU, HumanEval, GSM8K) publicados, por lo que el rendimiento real en tareas especificas no esta verificado.
- Al ser un modelo de 0,8B, cabe esperar mayor riesgo de alucinacion y menor capacidad de razonamiento que modelos de mayor tamano; no se documentan sesgos conocidos.
- La fusion de dieciseis checkpoints comunitarios puede introducir comportamientos impredecibles no evaluados en la model card.
- La licencia Apache-2.0 aplica al modelo, pero esta sujeta a las licencias upstream de los checkpoints comunitarios fusionados; se recomienda revisar la atribucion al redistribuir.
- La ruta Loom local no esta anunciada para este checkpoint por quedar por debajo del umbral de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF
- Checkpoint fuente: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Perfil del autor de la conversion: https://github.com/1bit-MONSTER
- Repositorio llama.cpp (commit de conversion `ba8cc9a5a2155a051af9c2b2cec977bc6ffd44df`): https://github.com/ggml-org/llama.cpp
