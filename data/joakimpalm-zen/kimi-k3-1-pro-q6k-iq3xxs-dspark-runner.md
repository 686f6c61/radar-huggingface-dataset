# Joakimpalm-Zen/Kimi-K3.1-Pro-Q6K-IQ3XXS-DSpark-Runner

## Resumen

Kimi K3.1-Pro Q6K-IQ3XXS-DSpark-Runner es un artefacto GGUF multimodal de precisión mixta selectiva derivado de `moonshotai/Kimi-K3.1-Pro`, creado por Joakimpalm-Zen para su propio motor de inferencia, Xyntetik Runner. No es un GGUF convencional: emplea un contenedor propietario de dos zonas que no puede cargarse con `llama.cpp`, Ollama ni LM Studio, y requiere compilar Xyntetik Runner desde el repositorio del autor.

El modelo conserva íntegro el MoE de 93 capas y 82.432 expertos enrutados del modelo base (unos 2,78 billones de parámetros totales, 104.000 millones activos), junto con el borrador especulativo de 5 capas Kimi-K3.1-Pro-DSpark de Inferact y el proyector de visión BF16 MoonViT-V2 de 27 capas. La receta combina una espina dorsal protegida en Q6_K, Q8_0 y BF16 con cápsulas frías de expertos en IQ3_XXS, reduciendo el checkpoint original de 1,56 TB a 1.094,34 GB en 25 shards más un archivo `mmproj`.

Su relevancia es de nicho: demuestra que es viable ejecutar un modelo multimodal de casi 2,8 billones de parámetros sin podar en un equipo de escritorio con 16 GB de VRAM, 64 GB de DDR5 y un único SSD NVMe de 2 TB, a cambio de velocidades de 0,67 a 0,82 tokens por segundo. La fidelidad se ha verificado con una puerta de referencia de 3 capas (KL media de 0,018880) y con paridad de visión a coseno 1,000000, pero no con logits de referencia de las 93 capas completas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido multimodal: 69 bloques de Kimi Delta Attention (KDA), 24 bloques de Gated DeepSeek Sparse Attention (DSA) con top-2048 y MLA absorbido NoPE, mixers AttnRes, expertos compartidos SiTU(4.0, 25.0) y proyectores Stable LatentMoE 7168 <-> 3584; más borrador especulativo DSpark de 5 capas y proyector de visión MoonViT-V2 de 27 capas con PatchMergerMLPV2 |
| Parametros totales | 2.782,1B (2,78T) reales; los metadatos del Hub informan de 319.976.954.593 por el empaquetado de las cápsulas frías en tensores portadores F32 |
| Parametros activos | 104B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta selectiva: Q6_K, Q8_0 y BF16 en la espina dorsal (zona 1); IQ3_XXS en las cápsulas frías de expertos (zona 2); BF16 en el proyector de visión |
| Idiomas soportados | No disponible |
| Licencia | `other`, con nombre `kimi-k3.1-pro` (LICENSE.md); copyright de Moonshot AI, derivada de `moonshotai/Kimi-K3.1-Pro` |
| Formato de pesos | GGUF en contenedor nativo `kimi` (ARCH_KIMI) de Xyntetik Runner: 25 shards de texto más DSpark (<= 45,99 GB por archivo) y 1 GGUF `mmproj`, 1.094.339.139.616 bytes en total |

## Arquitectura y entrenamiento

El modelo base combina atención lineal por delta (KDA) en la mayoría de capas con atención dispersa de DeepSeek (DSA) con selección top-2048 en 24 capas, todo dentro de un MoE de 93 capas con 896 expertos enrutados por capa (82.432 expertos, top-16 por token) y expertos compartidos con activación SiTU. Los proyectores Stable LatentMoE mapean entre las dimensiones 7168 y 3584. El vocabulario de salida tiene 163.840 entradas. El módulo de visión es MoonViT-V2, con padding NaViT a la derecha y abajo.

Esta conversión no es un entrenamiento: es una recuantización selectiva sobre los pesos publicados del modelo base (commit `c51ef0766d2c`) y del borrador DSpark (commit `50f5a10c9385`). La zona 1 del contenedor agrupa de forma contigua todas las capas no enrutadas más el borrador, un conjunto caliente de 47,63 GiB que permanece en memoria y evita lecturas de SSD durante la decodificación. La zona 2 empaqueta cada triplete `{w1, w3, w2}` de cada experto en una cápsula atómica de 12.644.352 bytes alineada a sectores de 4.096 bytes, leída con `O_DIRECT` e `io_uring`. El borrador DSpark de 5 capas actúa como decodificador especulativo paralelo con cabecera de confianza, verificando en barridos de anchura W = 5. No se dispone de información sobre datos de entrenamiento, número de tokens ni métodos de alineación como RLHF o DPO.

## Capacidades

- Generación de texto conversacional en modalidad `image-text-to-text`.
- Comprensión de imágenes mediante el proyector MoonViT-V2 en BF16, con paridad verificada frente a la referencia en PyTorch float32.
- Razonamiento de múltiples pasos y uso en modo agente, con rendimiento superior en tareas de código y agentes (0,82 tok/s) que en prosa (0,67 tok/s).
- Decodificación especulativa integrada mediante el borrador DSpark de 5 capas y su cabecera de confianza.
- Capacidad de razonamiento extenso con ventanas de contexto largas, aunque la longitud exacta de contexto no está publicada en la ficha.
- Soporte multilingüe y de tool calling: no disponible en la información proporcionada (los idiomas figuran como no disponibles).

## Casos de uso

- Verificación de alta fidelidad en local por lotes: el paquete mantiene los 82.432 expertos sin podar y un compresor de precisión mixta validado con KL media de 0,018880, por lo que resulta adecuado para ejecuciones nocturnas de comprobación de respuestas o evaluación de datos, no para chat interactivo.
- Evaluación de cuantizaciones híbridas en investigación: permite comparar la receta Q6_K/Q8_0/BF16 + IQ3_XXS frente a alternativas como Q4_K + IQ3_XXS, que falló el umbral de margen (93,97% frente a 98,32%) en la puerta de referencia de 3 capas.
- Experimentación con decodificación especulativa fuera de línea: el borrador DSpark embebido y los barridos de W = 5 con cabecera de confianza son un banco de pruebas para estudiar la aceptación de borradores en modelos MoE de gran escala.
- Procesamiento de documentos con imagen y texto de forma privada: al caber en un SSD de 2 TB y ejecutarse sin conexión en un equipo con 16 GB de VRAM y 64 GB de RAM, sirve para tareas de visión documento a documento donde la privacidad impide el envío a la nube.
- Investigación sobre atención dispersa y memoria latente: la combinación de 69 capas KDA y 24 capas DSA top-2048 con LatentMoE 7168 <-> 3584 se puede instrumentar a lo largo de las 93 capas para estudiar el enrutamiento de expertos real.
- Validación de motor de inferencia: el contenedor `kimi` de Xyntetik Runner (PR #1296, #1297, #1298) constituye un caso de prueba completo de E/S con `io_uring` y `O_DIRECT`, de reproducción de igualdad numérica en CPU y CUDA y de reparto de zonas entre VRAM y RAM.

## Benchmarks y rendimiento

| Prueba | Metrica | Resultado | Alcance |
|---|---|---|---|
| Puerta de referencia en PyTorch float32 | KL media (vocabulario completo, f64) | 0,018880 (objetivo <= 0,05) | Rebanada real de 3 capas, 2.000 posiciones con paso 2 (4.009 tokens de gold-corpus-2k.txt) |
| Puerta de referencia en PyTorch float32 | Coincidencia top-1 con margen > 0,50 nats | 98,32% (587/597), objetivo >= 97,0% | Misma rebanada de 3 capas |
| Puerta de referencia en PyTorch float32 | Coincidencia top-1 sin margen | 76,75% | Misma rebanada de 3 capas |
| Referencia a Q4_K + IQ3_XXS | Coincidencia top-1 con margen | 93,97% (561/597), falla | Misma rebanada de 3 capas |
| Paridad de visión MoonViT-V2 | Coseno / error absoluto medio / máximo | 1,000000 / 2,01e-7 / 2,52e-5 en CPU; 2,40e-7 / 9,45e-5 en RTX 5060 Ti sm_120 | Imagen kimi-logo.png de 1097x400, 4.300.800 flotantes proyectados |
| Despliegue de 93 capas en un SSD | Velocidad | 0,67 tok/s en prosa; 0,82 tok/s en código y agentes | RTX 5060 Ti 16 GB + Ryzen 9 9900X + 64 GB DDR5 + 1x SSD PCIe 4.0 de 2 TB (~7,3 GB/s O_DIRECT); ~5,9 GB leídos por token aceptado |
| Despliegue con RAM residente | Velocidad | 1,44 a 2,16+ tok/s | Mismas condiciones sin lecturas de SSD |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. No se calcularon los logits de referencia float32 de las 93 capas completas en el equipo del autor, por lo que la puerta de 3 capas y la reproducción en vivo de 93 capas deben interpretarse en su alcance exacto.

## Requisitos de hardware

- Almacenamiento: un SSD NVMe de 2 TB con unos 1.094,34 GB libres para los 25 shards de texto más DSpark y el `mmproj` de 853,40 MiB; la referencia del autor usa un PCIe 4.0 a ~7,3 GB/s en modo `O_DIRECT`.
- VRAM: la configuración validada emplea 16 GB de VRAM (GeForce RTX 5060 Ti, sm_120) más 64 GB de DDR5, con el conjunto caliente de la zona 1 (47,63 GiB) residente para evitar lecturas de SSD durante la decodificación.
- GPU recomendadas: no se han publicado pruebas con A100, H100 ni RTX 4090; la única GPU verificada es la RTX 5060 Ti de 16 GB. Con memoria suficiente, el conjunto caliente podría mantener los expertos fríos en RAM, pero no hay datos medidos.
- Compatibilidad consumer: el paquete está pensado para caber en un equipo de escritorio consumer de gama media-alta de 2026 con 16 GB de VRAM y 64 GB de RAM, siempre que opere sobre un SSD NVMe rápido.
- Opciones de despliegue: exclusivamente Xyntetik Runner compilado desde el commit `b798c2530133` o posterior de `main`. No es compatible con `llama.cpp`, Ollama, LM Studio, vLLM ni TGI.
- Latencia y rendimiento: 0,67 tok/s en prosa y 0,82 tok/s en código/agentes con el modelo en streaming desde SSD; 1,44 a 2,16+ tok/s con el modelo en RAM. Cada token aceptado lee ~5,9 GB de cápsulas `IQ3_XXS` frías y se enrutan alrededor de 2.038 fallos de expertos fríos por barrido de verificación W = 5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3.1-Pro Q6K-IQ3XXS-DSpark-Runner (esta ficha) | 2,78T totales / 104B activos | No disponible | 0,67-0,82 tok/s (SSD); KL 0,018880 (puerta de 3 capas) | `other`, `kimi-k3.1-pro` | Hugging Face: 0 descargas, 0 likes, creado el 30/12/2026 |
| moonshotai/Kimi-K3.1-Pro (modelo base) | 1,56 TB de checkpoint (2,78T por la arquitectura) | No disponible | No disponible | `other` | Hugging Face, commit `c51ef0766d2c` |
| Inferact/Kimi-K3.1-Pro-DSpark | Solo borrador especulativo de 5 capas | No disponible | No disponible | No disponible | Hugging Face, commit `50f5a10c9385` |
| Receta Q4_K + IQ3_XXS sobre el mismo base | 2,78T totales | No disponible | 93,97% de coincidencia top-1 con margen (falla el umbral) | No disponible | No disponible en esta ficha |

No se dispone de datos sobre otras alternativas de cuantización o despliegue del mismo modelo en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el formato `ARCH_KIMI` solo lo carga Xyntetik Runner; cualquier intento con `llama.cpp`, Ollama o LM Studio fallará. Además, el README indica que el paquete no es compatible con `llama.cpp` y que la carga la implementan las PR #1296, #1297 y #1298 del repositorio del motor.
- Velocidad no interactiva: entre 0,67 y 0,82 tok/s en streaming desde SSD lo descarta para chat en tiempo real; está pensado para verificación por lotes o nocturna de alta fidelidad.
- Validación parcial: no se han calculado logits de referencia float32 de las 93 capas completas, solo de una rebanada real de 3 capas. La calidad en el modelo completo está medida por una puerta parcial y una reproducción T1 en vivo, no por una referencia exhaustiva.
- Discrepancia de metadatos: el Hub informa de 319.976.954.593 parámetros frente a los 2.782,1B reales, debido a que las cápsulas frías se almacenan como tensores portadores F32; no deben usarse los metadatos del Hub para dimensionar hardware.
- Riesgo de alucinación y sesgos: no hay evaluación publicada de sesgos ni de tasas de alucinación para esta recuantización. La KL media de 0,018880 es una métrica de desviación frente al modelo base en la rebanada medida, no una garantía de veracidad.
- Restricciones de licencia: la licencia es `other` con nombre `kimi-k3.1-pro` y copyright de Moonshot AI (2026). Las condiciones de uso comercial no se detallan en la información proporcionada y deben consultarse en el LICENSE.md del repositorio del modelo base antes de cualquier despliegue en producción.
- Idiomas y contexto: ambos campos figuran como no disponibles, por lo que no puede darse por hecha la cobertura multilingüe ni un tamaño de ventana concreto.
- Empaquetado de expertos: la zona 2 reside en SSD y depende de `O_DIRECT` e `io_uring`; sobre sistemas de archivos o controladoras que no respeten la alineación a 4.096 bytes o degraden la E/S directa, el rendimiento y la integridad de lectura pueden empeorar sin aviso previo.
- Advertencia general: esta ficha describe un artefacto concreto del que no se ha publicado información sobre el proceso de entrenamiento del modelo base, los datos utilizados ni evaluaciones independientes; todos los datos de rendimiento provienen del autor del empaquetado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Joakimpalm-Zen/Kimi-K3.1-Pro-Q6K-IQ3XXS-DSpark-Runner
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/tree/c51ef0766d2cef8b78c972f97710245f9866c939
- Borrador DSpark: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark/tree/50f5a10c9385fb9a225c534dda8f7a1f5ae87110
- Motor Xyntetik Runner: https://github.com/Joakimpalm-Zen/xyntetik-runner
- Commit del motor: https://github.com/Joakimpalm-Zen/xyntetik-runner/commit/b798c253013359d54354ff8387b449461f56402e
- PR #1296: https://github.com/Joakimpalm-Zen/xyntetik-runner/pull/1296
- PR #1297: https://github.com/Joakimpalm-Zen/xyntetik-runner/pull/1297
- PR #1298: https://github.com/Joakimpalm-Zen/xyntetik-runner/pull/1298
