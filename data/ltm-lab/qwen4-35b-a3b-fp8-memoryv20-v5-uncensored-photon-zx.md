# LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored-PHOTON-ZX

## Resumen

Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored-PHOTON-ZX es un checkpoint de investigación publicado por LTM-Lab que parte del modelo base Qwen4-35B-A3B de Alibaba, en su variante FP8 y con las capas de rechazo suprimidas (abliterated/uncensored), y le añade un módulo denominado ZX-Looped-Core de 32,39 millones de parámetros. Este módulo implementa un razonamiento latente en tiempo de test basado en una búsqueda MCTS sobre una variedad riemanniana (esfera de 511 dimensiones), junto con un núcleo recurrente de cuatro flujos que opera sobre el bus de hiperconexión del backbone congelado. El resultado es un modelo multimodal de tipo imagen-texto-a-texto con licencia Apache 2.0.

El modelo conserva el backbone MoE de 35B de parámetros (57,4 mil millones totales según los safetensors, con FP8 como formato de pesos), pero el módulo ZX añade una fase de prefill en la que se ejecutan hasta tres pasadas recurrentes y una búsqueda riemanniana que puede explorar hasta 50.000 hipótesis internas. El plan convergente se destila en un tensor de waypoints de 8 KB por petición que guía la decodificación posterior, de modo que la generación token a token permanece en una sola pasada. La relevancia actual reside en la exploración de técnicas de cómputo en tiempo de test (test-time compute) sobre modelos open source, así como en la integración con SGLang mediante CUDA Graphs.

Se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la ficha, liberado "tal cual" y sin garantías, orientado explícitamente a evaluación académica, red-teaming y experimentación local controlada. No es un modelo recomendado para producción directa sin una capa de moderación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE V20) con núcleo recurrente ZX-Looped-Core de 4 flujos y búsqueda MCTS riemanniana latente |
| Parametros totales | 57.405.914.202 (según safetensors); backbone base de 35B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (formato nativo del checkpoint); el módulo ZX se almacena en BF16 |
| Idiomas soportados | inglés (en), chino (zh), japonés (ja), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), con código personalizado (`custom_code`) |
| Tamaño del repositorio | 62,6 GB |
| Pipeline | image-text-to-text (multimodal) |
| Módulo ZX | 32,39 M parámetros / 61,8 MiB en BF16 |
| Presupuesto de búsqueda | hasta 50.000 hipótesis internas con `budget="auto"`; `budget=0` reproduce bit a bit el modelo base |

## Arquitectura y entrenamiento

El backbone es un transformer MoE de la familia Qwen4 (model_type `qwen4_moe_v20_photon_zx`) con 35B parámetros en FP8, sobre el que se han suprimido las direcciones de rechazo en las capas 8 a 33 (proceso de abliteration). Sobre ese backbone 100% congelado se añade el ZX-Looped-Core, que opera exclusivamente dentro del bus de hiperconexión de cuatro flujos nativo de Qwen4 (4 × 2048 = 8192 dimensiones) y sin invocar el `lm_head` durante el razonamiento latente.

El módulo ZX combina dos mecanismos. Por un lado, un núcleo recurrente de cuatro flujos en las capas 12 a 27 con hasta tres pasadas recurrentes (T = 1..3), que incluye `FourStreamWorkspaceEntry`, `GroupedCrossPassMixer` en las capas QSA [15, 19, 23, 27], `GroupedRMSNorm` y `delta_rms_match`. Por otro, una búsqueda MCTS latente continua sobre la esfera S^511 con métrica pullback simétrica definida positiva aprendida (r = 32), exploración con gradiente natural antitético de Stein (2 × K × M micro-sondas), transporte paralelo O(d_z), consenso esférico de Fréchet, repulsión de valores atípicos y parada por agotamiento de curvatura de Ricci positiva en cuatro vías. El cálculo se ejecuta una única vez durante el prefill (con guardado y restauración de estados GDN Mamba entre pasadas) y se destila en un tensor estático de 8 KB por petición (ΔZ* ∈ R^{8×512} en BF16) que guía las capas Coda [28, 32, 36] durante la decodificación de una sola pasada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en la información proporcionada. El checkpoint se presenta como una evolución de los modelos PHOTON y V20-v5 del mismo autor, y la integración con SGLang incluye decodificación especulativa NEXTN 3/1/4 con verificación del objetivo.

## Capacidades

- Generación de texto multimodal: pipeline image-text-to-text, acepta entradas de imagen y texto.
- Razonamiento latente en tiempo de test mediante búsqueda MCTS riemanniana configurable (presupuesto hasta 50.000 hipótesis).
- Modo de razonamiento recurrente con hasta tres pasadas internas durante el prefill.
- Generación jerárquica (PHOTON) y memoria continua (V20-v5) integradas en el checkpoint.
- Soporte multilingüe en inglés, chino, japonés y coreano.
- Integración con SGLang mediante CUDA Graphs y decodificación especulativa NEXTN 3/1/4.
- Endpoint de información del módulo ZX (`/v1/zx/info`) y control de presupuesto por petición (`zx: {"budget": ...}`).
- Comportamiento sin censura (uncensored/abliterated): las negativas de seguridad integradas están sustancialmente reducidas o eliminadas.
- No se confirma en la información disponible soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso más allá de la propia búsqueda latente.

## Casos de uso

- Investigación en cómputo en tiempo de test: permite comparar el efecto de distintos presupuestos de búsqueda (`budget`) sobre la calidad de las respuestas, con la garantía de que `budget=0` reproduce bit a bit el modelo base, lo que facilita experimentos controlados de ablación.
- Evaluación de razonamiento riemanniano latente: el módulo ZX explora hipótesis sobre la esfera S^511 sin decodificar tokens, lo que lo hace adecuado para estudiar técnicas de razonamiento interno frente a la generación de cadenas de pensamiento explícitas.
- Red-teaming y evaluación de seguridad: al ser un checkpoint abliterated, sirve para medir la eficacia de las capas de moderación externas y para identificar comportamientos no filtrados en entornos controlados.
- Benchmarking de eficiencia de inferencia: la destilación del plan en un tensor de 8 KB por petición y la decodificación en una sola pasada con CUDA Graphs permiten medir latencia y throughput frente a enfoques de razonamiento multi-paso convencionales.
- Experimentación multimodal local: con pipeline image-text-to-text, puede emplearse en prototipos de descripción de imágenes o respuesta a preguntas visuales en cuatro idiomas, siempre en entornos de laboratorio.
- Estudio de arquitecturas híbridas MoE + recurrencia: la combinación de un backbone MoE congelado con un núcleo recurrente de cuatro flujos y estados GDN Mamba ofrece un banco de pruebas para investigar memoria y recurrencia en modelos grandes.
- Desarrollo de infraestructura SGLang: la imagen Docker nativa con soporte de NEXTN y endpoints ZX sirve para validar integraciones de decodificación especulativa y grafos CUDA personalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 62,6 GB en safetensors FP8, por lo que la inferencia requiere al menos esa cantidad de memoria de GPU (o reparto entre varias GPU) para cargar el checkpoint completo.
- El módulo ZX añade solo 61,8 MiB en BF16, un coste despreciable frente al backbone.
- GPU recomendadas: no se especifican en la información disponible; por el tamaño del checkpoint se requiere hardware de clase数据中心 (A100, H100 o similares) o múltiples GPU. No cabe en GPU de consumo convencionales con 24 GB o menos en FP8 completo.
- Opciones de despliegue: SGLang mediante la imagen Docker `docker.io/lovewin10/sglang-v17:v20-qwen4-photon-zx` (motor nativo con CUDA Graphs, NEXTN 3/1/4 y endpoints ZX); también es compatible con la librería transformers (`library_name: transformers`), aunque requiere el código personalizado `custom_code`.
- No se dispone de datos de latencia ni throughput estimados en la información proporcionada. La arquitectura declara que la decodificación permanece en una sola pasada (T = 1) guiada por el tensor ΔZ* de 8 KB por petición, lo que en principio reduce el coste de decodificación frente a esquemas de razonamiento multi-paso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Razonamiento en test-time | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored-PHOTON-ZX | 57,4B totales (backbone 35B) | no disponible | MCTS riemanniano latente, hasta 50.000 hipótesis | Apache 2.0 | Hugging Face + Docker SGLang |
| Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored-PHOTON (predecesor) | 35B (FP8) | no disponible | Núcleo recurrente sin búsqueda MCTS | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored (predecesor) | 35B (FP8) | no disponible | No | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 (base original) | 35B (FP8) | no disponible | No | Apache 2.0 | Hugging Face |

La comparativa se limita a la propia familia de modelos del autor, ya que no se dispone de datos de benchmarks ni de especificaciones de contexto que permitan una comparación cuantitativa con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Modelo uncensored/abliterated: las negativas de seguridad integradas están sustancialmente reducidas o eliminadas, por lo que puede generar contenido sensible, controvertido o explícito. No debe desplegarse en producción pública sin una capa de moderación independiente.
- Liberado "tal cual" (AS IS), sin garantía de ningún tipo; el autor declina toda responsabilidad por el uso indebido.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad en la información disponible.
- Idiomas limitados a inglés, chino, japonés y coreano; el castellano no figura entre los idiomas soportados.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Requiere código personalizado (`custom_code`) y, para el modo ZX completo, la imagen Docker específica de SGLang; no es un checkpoint estándar de transformers sin adaptaciones.
- El proceso de abliteration puede degradar capacidades generales del modelo base; no se proporcionan métricas que cuantifiquen esa posible degradación.
- El checkpoint tiene cero descargas y cero likes, y fue creado en diciembre de 2026, por lo que carece de validación independiente por parte de la comunidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada al usuario toda la responsabilidad legal y ética del despliegue.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored-PHOTON-ZX
- Checkpoint predecesor PHOTON: https://huggingface.co/LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored-PHOTON
- Checkpoint predecesor V20-v5: https://huggingface.co/LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Imagen Docker SGLang (PHOTON-ZX): https://hub.docker.com/r/lovewin10/sglang-v17/tags
- Referencia Looped-Qwen4: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Paper citado en los tags (arXiv:2512.20687): https://arxiv.org/abs/2512.20687
