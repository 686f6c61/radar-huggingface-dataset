# LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored-PHOTON

## Resumen

Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored-PHOTON es un checkpoint de investigación publicado por LTM-Lab que combina tres elementos: el backbone MoE Qwen4-35B-A3B en FP8 de Qwen, una capa de memoria paramétrica de largo plazo denominada V20 y un sidecar de generación jerárquica PHOTON que comprime el contexto archivado 16× sin modificar un solo peso del modelo base. El resultado es un modelo multimodal imagen-texto con arquitectura propia registrada como `qwen4_moe_v20_photon` y clase `Qwen4MoeV20PhotonForConditionalGeneration`, que puede servirse tanto en modo autorregresivo estándar como en modo jerárquico.

El interés técnico está en el enfoque de "backbone congelado": el adaptador PHOTON (56,90 MB, 14,23 M de parámetros en FP32) aprende a comprimir contexto en dos niveles de chunkers con pesos de saliencia (4×4 = 16×) y a proyectarlo en 16 embeddings de prefijo suave que condicionan una ventana de decodificación local acotada de 144 tokens. Esto permite un coste de atención O(1) respecto a la longitud del historial, manteniendo el identificador de memoria V20 invariante para que los almacenes SQLite existentes sigan siendo compatibles.

El modelo es además "abliterated": las direcciones de rechazo de las capas 8 a 33 del checkpoint base han sido suprimidas, por lo que las negativas de seguridad integradas están sustancialmente reducidas. Se distribuye con licencia Apache 2.0 y está pensado exclusivamente para investigación académica, red teaming y experimentación local controlada, no para producción pública sin una capa de moderación externa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer con sidecar PHOTON de generación jerárquica (`qwen4_moe_v20_photon`) |
| Parámetros totales | 57.405.914.202 (safetensors); backbone nominal 35B-A3B + memoria V20 + sidecar PHOTON de 14,23 M |
| Parámetros activos | no disponible (el nombre indica A3B, aproximadamente 3B activos, sin desglose oficial) |
| Longitud de contexto | ventana local PHOTON de 144 tokens (16 de prefijo suave + 128 de cola sin comprimir); contexto efectivo archivado comprimido 16×; límite nativo del backbone no disponible |
| Tipos de cuantización | FP8 (e4m3) en el backbone; sidecar PHOTON en FP32; shards FP8/BF16 |
| Idiomas soportados | en, zh, ja, ko (la model card menciona además diálogos bilingües en entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 62,6 GB) con código remoto propio de Hugging Face |

## Arquitectura y entrenamiento

El backbone es un transformer MoE del linaje Qwen4 con 33 capas en FP8/BF16, sobre el que se injertan dos componentes independientes. El primero es la memoria V20 (`model-v20-memory.safetensors`, 16,0 MiB), una memoria paramétrica de largo plazo cuyo `v20_stem_id` (`88b14d349dcd49f4...`) permanece invariante, de modo que los estados portables y las bases SQLite existentes se transfieren sin cambios. El segundo es PHOTON, un sidecar que implementa compresión jerárquica en dos niveles: chunkers de 8 cabezas con pesos de saliencia aprendidos (C₁ = 4 y C₂ = 4, compresión total 16×) más una puerta `fine_skip` que preserva detalle de frontera, y un conversor de contexto (P = 16, rank = 256) que proyecta el estado oculto grueso y el residual fino en 16 embeddings de prefijo suave. La decodificación opera sobre una ventana local acotada de 144 tokens, lo que da coste O(1) en la longitud del historial.

El entrenamiento del sidecar consistió en 800 pasos sobre 2,40 M de tokens de contexto largo (FineWeb-Edu, rollouts on-policy de Qwen4 y diálogos bilingües de contexto largo), con destilación del profesor mediante KL sobre el vocabulario completo (V = 248.320) más entropía cruzada, manteniendo todos los pesos del backbone congelados. El checkpoint exportado es el paso 500. PHOTON se apila además con la decodificación especulativa nativa `NEXTN` (`mtp.layers.0`) y con las CUDA Graphs de V20 Verify, y el autor reporta compatibilidad con SGLang (`--speculative-algorithm NEXTN`, configuraciones Triton afinadas para SM120 en el MoE FP8 Block-[128,128]).

## Capacidades

- Generación de texto multimodal imagen-texto (pipeline `image-text-to-text`).
- Generación jerárquica con compresión de contexto 16× mediante PHOTON, activable con `photon.enabled = true`.
- Modo autorregresivo estándar con `photon.enabled = false`, sin degradación respecto al checkpoint base.
- Memoria de largo plazo paramétrica V20 con almacenes SQLite y estados `.safetensors` portables.
- Decodificación especulativa `NEXTN` integrada y compatible con PHOTON.
- Extracción de características (`feature-extraction`) y embeddings de contexto comprimido.
- Soporte multilingüe en inglés, chino, japonés y coreano.
- Modo sin censura (abliterated): las negativas de seguridad de las capas 8 a 33 están suprimidas.
- Tool calling y razonamiento multi-paso: no disponible en la información proporcionada (no se documenta explícitamente).

## Casos de uso

- Investigación en compresión de contexto: medir la degradación de perplejidad al servir con `photon.enabled = true` frente al modo estándar sobre el mismo servidor SGLang, usando la ventana de 144 tokens y el archivo comprimido 16×.
- Evaluación de alineamiento y red teaming: al tener suprimidas las negativas de las capas 8 a 33, sirve para estudiar cómo se comportan los mecanismos de rechazo y para calibrar clasificadores de moderación externos.
- Benchmarking de eficiencia de inferencia: comparar throughput y latencia entre decodificación autorregresiva estándar, PHOTON jerárquico y la combinación con `NEXTN` sobre GPUs SM120 con MoE FP8 afinado.
- Agentes con memoria persistente: la capa V20 permite conservar estado entre sesiones en SQLite sin reentrenar, útil para prototipos de asistentes que acumulan historial largo y lo comprimen 16×.
- Creación de ficción y narrativa larga: la ventana local acotada más la memoria comprimida facilitan mantener coherencia en textos extensos dentro de un entorno local controlado.
- Investigación multimodal: al ser un modelo imagen-texto, permite experimentar con descripción de imágenes y diálogo visual en inglés, chino, japonés y coreano.
- Estudio de transferencia de checkpoints: verificar que `v20_stem_id` se mantiene invariante al cambiar de cuantización o de checkpoint base, validando la portabilidad de estados.

## Benchmarks y rendimiento

Validación de destilación del sidecar PHOTON (16× de compresión frente al 35B sin comprimir):

| Checkpoint de validación | PPL 35B vanilla sin comprimir | PPL PHOTON 16× | Ratio |
|---|---:|---:|---:|
| Paso 0 (init zero-shot, n=24) | 5,182 | 6,159 | 1,1885× |
| Mejor paso 500 (n=24, exportado) | 5,182 | 5,831 | 1,1254× |
| Validación final held-out (n=30) | 5,535 | 6,238 | 1,1270× |

El autor reporta además una comparativa A/B de servicio en vivo sobre RTX PRO 6000 (SGLang nativo con PHOTON, `NEXTN` y MoE FP8 SM120 afinado, caché KV `fp8_e4m3`, `max_tokens=128`, `temperature=0.0`), pero la tabla de latencias y throughput por longitud de contexto quedó truncada en la información disponible. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 62,6 GB en FP8; el backbone de 57,4 B de parámetros en FP8 requiere del orden de 58 GB solo para pesos, más caché KV y activaciones. El sidecar PHOTON añade únicamente 56,90 MB.
- GPU recomendadas: RTX PRO 6000 (usada por el autor para las pruebas), A100 80 GB, H100 80 GB; se necesitan al menos 80 GB para servir el modelo completo en FP8 en una sola GPU.
- Consumer GPU: no cabe en GPUs de consumo de 24 GB ni 48 GB en FP8; requeriría cuantizaciones adicionales no publicadas.
- Opciones de despliegue: SGLang (soporte nativo de PHOTON, `NEXTN` y CUDA Graphs según el autor), transformers con código remoto (`trust_remote_code`), y presumiblemente vLLM; llama.cpp y Ollama no están documentados para esta arquitectura.
- Latencia y throughput: no disponible (la tabla A/B del autor está truncada).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored-PHOTON | 57,4 B totales (A3B activos) | 144 tokens locales + archivo 16× | Apache 2.0 | Sidecar PHOTON, abliterated, multimodal |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B-A3B | no disponible | Apache 2.0 | Sin memoria V20 ni PHOTON, con negativas intactas |
| LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored | 35B-A3B + V20 | no disponible | Apache 2.0 | Mismo backbone y memoria, sin sidecar PHOTON |
| LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5 | 35B-A3B + V20 | no disponible | Apache 2.0 | Variante con negativas intactas |

No se dispone de datos de benchmarks comparativos frente a otras familias de modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: las negativas de seguridad de las capas 8 a 33 están suprimidas, por lo que puede generar contenido sensible, controvertido o explícito. No debe desplegarse en entornos públicos o no confiables sin una capa de moderación independiente.
- La compresión 16× introduce una degradación medible: la perplejidad sube entre un 12,5 % y un 12,7 % frente al modelo sin comprimir, lo que puede afectar a tareas que dependen de detalle fino en el historial largo.
- La ventana local de 144 tokens es muy reducida; cualquier dependencia de contexto inmediato más allá de ese margen debe resolverse a través del archivo comprimido.
- Idiomas limitados a inglés, chino, japonés y coreano; el castellano no está declarado como soportado.
- Riesgo de alucinación no cuantificado en la información disponible; la supresión de negativas puede aumentar la confianza en afirmaciones incorrectas.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara el checkpoint "AS IS" y sin garantías, y no respalda su uso en producción sin moderación.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-07; se trata de un artefacto de investigación muy reciente y sin validación comunitaria.
- Requiere código remoto de Hugging Face (`trust_remote_code`) y una arquitectura personalizada, lo que limita la compatibilidad con herramientas de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored-PHOTON
- Checkpoint base sin PHOTON: https://huggingface.co/LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored
- Checkpoint base con negativas intactas: https://huggingface.co/LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Paper PHOTON: https://arxiv.org/abs/2512.20687
