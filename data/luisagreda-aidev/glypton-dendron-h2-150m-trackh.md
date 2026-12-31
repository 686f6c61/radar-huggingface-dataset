# luisagreda-aidev/glypton-dendron-h2-150m-trackh

## Resumen

Glypton-Dendron-H2-150M es un modelo de lenguaje de 154 M de parámetros desarrollado por Luis Eduardo Agreda González (usuario `luisagreda-aidev`) como parte de un estudio de escalado emparejado («Track H») frente a un Transformer de tamaño equivalente. El modelo combina una arquitectura híbrida de tipo SSM (State Space Model) denominada Dendron, basada en Gated DeltaNet con eigenvalues de Householder negativos, con capas de atención global RoPE intercaladas, y se ha entrenado desde cero sobre 250 M tokens de datos en español con una ventana de contexto nativa de 2048 tokens.

Su relevancia reside en que propone una alternativa al Transformer estándar con una caché de estado 0,25× respecto a la del Transformer de control, implementada con kernels Triton fusionados en tres etapas, y en que demuestra un mecanismo de aprendizaje continuo sin retropropagación («zero-backprop») mediante compartimentos «Phase2BankV3». El paquete publicado incluye checkpoints auditados con SHA-256, tokenizador BPE-2048 de nivel de byte, logs de entrenamiento completos y un registro de evaluación exhaustivo con pruebas exactas de McNemar y ablaciones causales.

Se trata de un artefacto de investigación reproducible y de escala pequeña (entrenado en una única RTX 4090), no de un modelo de producción generalista.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida SSM + Atención: 9 capas DendronM2+SwiGLU (Gated DeltaNet con kernels Triton) + 3 capas Global RoPE en las posiciones L3/L7/L11 (total 12 capas) |
| Parametros totales | 154.022.248 (el control Transformer-150M tiene 153.644.032) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | 2048 tokens nativos; inferencia CUDA validada hasta L = 8192 |
| Tipos de cuantizacion | no disponible (checkpoints publicados en BF16; no se documentan versiones cuantizadas) |
| Idiomas soportados | Español (`es`) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoints en BF16); tokenizador BPE en JSON (`bpe_2048.json`) |

## Arquitectura y entrenamiento

La arquitectura Dendron-H2 consta de 12 capas, de las cuales 9 son bloques DendronM2+SwiGLU implementados como Gated DeltaNet con un kernel WY fusionado en tres etapas escrito en Triton (precisión TF32) y eigenvalues de Householder negativos con beta en el intervalo (0, 2). Las 3 capas restantes son capas de atención global con RoPE situadas en las posiciones 3, 7 y 11. Esta disposición reduce la caché de estado a 0,25× la del Transformer emparejado: 100,5 MB frente a 384,0 MB a L = 8192, con una tasa de 106.033 tok/s frente a 61,3 ms del control.

El entrenamiento se realizó desde cero con 250 M tokens de datos en español y contexto nativo de 2048, en una única NVIDIA GeForce RTX 4090, en una comparativa emparejada de parámetros contra un Transformer-150M de 12 capas Global RoPE+SwiGLU entrenado con los mismos datos. La model card no detalla la composición exacta del dataset ni fases de RLHF o DPO; sí documenta un mecanismo adicional de aprendizaje continuo sin retropropagación (Phase2BankV3) con compartimentos D0_exp, D1_aero, D2_clinico y D3_corp, que reduce el BPB de forma secuencial (por ejemplo, D1_aero de 3,205 a 0,791) con un desplazamiento («wiki_drift») de +0,00150 BPB y verificación de inmutabilidad del modelo base por SHA-256.

## Capacidades

- Generación de texto en español con modelos de lenguaje de escala 150 M.
- Modelado de secuencias largas con estado de tamaño constante O(1) por capa Dendron, lo que reduce el coste de memoria frente a la atención completa.
- Razonamiento léxico y de relación de corto alcance: 96 % en `identidad_y_roles`, 64 % en `composicion_y_negacion` y 97 % en `d16`.
- Recuperación de distractores en contexto largo: 98 % en `d256`, 84 % en `d1024` y 86 % en `d1800` (pares de Wikipedia en español).
- Formato conversacional de pregunta-respuesta: 58,4 % en `MN_qa` sobre 800 pares.
- Aprendizaje continuo sin retropropagación mediante compartimentos Phase2BankV3, sin degradación del dominio base.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito («etiquetas think» no mencionadas).

## Casos de uso

- Estudio comparativo de arquitecturas SSM frente a Transformer: el paquete incluye el checkpoint de control Transformer-150M, el tokenizador y el registro de evaluación, de modo que un investigador puede reproducir las pruebas de McNemar exactas y las ablaciones causales descritas en la model card.
- Investigación en modelos de contexto largo con presupuesto de memoria restringido: a L = 8192 el modelo ocupa 100,5 MB de estado frente a 384,0 MB del Transformer, lo que permite experimentar con secuencias largas en GPUs de consumo.
- Modelado de lenguaje en español de bajo coste: con 154 M de parámetros y BF16, es adecuado como línea base para tareas de completado y evaluación de perplejidad en corpus en español (BPB de 1,1611 en Wikipedia de validación).
- Aprendizaje continuo en dominio sin reentrenamiento completo: los compartimentos Phase2BankV3 permiten adaptar el modelo a dominios nuevos (experimental, aeronáutico, clínico, corporativo) mediante aprendizaje sin retropropagación manteniendo la inmutabilidad del base.
- Validación de kernels Triton: el código incluye el kernel WY Gated DeltaNet fusionado en tres etapas, útil como referencia para implementar operadores SSM eficientes en Triton.
- Reproducibilidad y auditoría de experimentos: los logs sin editar, el manifiesto `REMOTE_SHA256SUMS.txt` y los resúmenes JSON por brazo sirven como plantilla para prácticas de trazabilidad en investigación abierta.
- Generación de texto exploratoria con comprensión de identidades y relaciones: el rendimiento del 96 % en `identidad_y_roles` y del 97 % en `d16` permite probarlo en tareas de asociación de entidades dentro de una ventana de 2048 tokens.

## Benchmarks y rendimiento

Evaluación emparejada a 250 M tokens y contexto 2048 en RTX 4090 (BF16). La paridad de parámetros es del +0,246 % (154,02 M frente a 153,64 M).

| Métrica | Dendron-H2-150M (0,25× KV) | Transformer-150M (1,00× KV) | Delta / McNemar |
|---|---:|---:|---|
| `wiki_val` BPB | 1,1611 | 1,1691 | Dendron −0,0080 BPB |
| `relatos_val` BPB | 1,4743 | 1,4298 | Transformer −0,0445 BPB |
| `Heldout d1800` (50 pares) | 86,0 % | 60,0 % | Dendron +26,0 pp (p = 0,00235) |
| `Heldout d256` | 98,0 % | 96,0 % | Empate (p = 1,0) |
| `Heldout d1024` | 84,0 % | 86,0 % | Empate (p = 1,0) |
| `MN_qa` (800 pares) | 58,4 % | 53,6 % | Dendron +4,8 pp (p = 0,0101) |
| `identidad_y_roles` | 96 % | 93 % | Dendron +3 pp |
| `composicion_y_negacion` | 64 % | 58 % | Dendron +6 pp |
| `d16` | 97 % | 93 % | Dendron +4 pp |
| `MN_sum` global / `upd` / `ICL` | 60,0 % / 50 % / 20 % | 65,9 % / 73 % / 40 % | Transformer +5,9 pp (p = 0,0016) |

Ablaciones causales sobre Dendron-H2-150M:

| Condición | `wiki_val` BPB | `MN_sum` | `d16` | `d256` | `d1024` | `d1800` |
|---|---:|---:|---:|---:|---:|---:|
| Modelo completo (9 Dendron + 3 Global) | 1,1611 | 60,0 % | 97 % | 63 % | 36 % | 86 % |
| Ablación 2: 0 atención (3/3 Global silenciadas) | 1,1989 | 57,1 % (−2,9 pp) | 98 % | 96 % | 80 % | 58 % |
| Ablación 1: 9/9 Dendron silenciados (solo 3 Global) | 2,5859 (+1,425) | 1,2 % (−58,8 pp) | 2 % | 0 % | 0 % | 0 % |

Inferencia CUDA real (154 M, BF16, RTX 4090) a L = 8192: 106.033 tok/s (77,3 ms) con 100,5 MB de estado total, frente a 384,0 MB de caché KV del Transformer (61,3 ms); la brecha de latencia se reduce de 2,67× a 1K hasta 1,26× a 8K.

## Requisitos de hardware

- Inferencia en BF16: el checkpoint pesa 293,86 MB; el checkpoint dual con compartimentos Phase2BankV3 pesa 470,67 MB, por lo que cabe holgadamente en cualquier GPU de consumo con más de 1 GB de VRAM libre.
- GPU recomendada por el propio autor: NVIDIA GeForce RTX 4090, donde se entrenó y se validó la inferencia CUDA a 8192 tokens.
- Cabe en GPUs de consumo de gama media y baja (RTX 3060, RTX 4060, etc.); no se documentan requisitos mínimos explícitos.
- Estado en memoria a L = 8192: 100,5 MB para Dendron frente a 384,0 MB para el control Transformer, lo que reduce la presión de VRAM en secuencias largas.
- Opciones de despliegue: checkpoints PyTorch BF16 cargados directamente con `torch`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni versiones GGUF.
- Rendimiento medido: 106.033 tok/s (77,3 ms) a L = 8192 en RTX 4090 para Dendron; el Transformer de control alcanza 61,3 ms en la misma configuración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | `wiki_val` BPB | Licencia | Disponibilidad |
|---|---:|---|---|---:|---|---|
| Glypton-Dendron-H2-150M | 154,02 M | 2048 nativo (8192 probado) | Híbrida SSM (Gated DeltaNet) + 3 capas Global RoPE | 1,1611 | MIT | HF + repo GitHub + preprint |
| Transformer-150M (control emparejado) | 153,64 M | 2048 nativo | Transformer, 12 capas Global RoPE+SwiGLU | 1,1691 | no especificada aparte (paquete MIT) | Incluido en el mismo repositorio HF |
| Alternativas públicas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable documentado con métricas es el Transformer-150M de control del propio estudio: Dendron gana en BPB de Wikipedia y en recuperación de distractores a d1800 (+26 pp) y en `MN_qa`, mientras que el Transformer supera en BPB de `relatos_val` y en `MN_sum`, especialmente en actualización (`upd`, 73 % frente a 50 %) y en aprendizaje en contexto (`ICL`, 40 % frente a 20 %). No se identifican modelos externos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Escala muy reducida: 154 M de parámetros y 250 M tokens de entrenamiento; no es apto para tareas generativas complejas de producción de propósito general.
- Contexto nativo de 2048 tokens; los resultados a 8192 son de validación empírica sin garantía de calidad comparable.
- Solo español: no se documenta cobertura multilingüe.
- Aprendizaje en contexto débil: 20 % en `ICL` y 50 % en `upd` en `MN_sum`, frente al 40 % y 73 % del Transformer de control.
- Riesgo de alucinación no cuantificado y sesgos no evaluados; la model card no incluye análisis de sesgo ni tasas de error en generación abierta.
- Rendimiento desigual según dominio: el Transformer emparejado obtiene mejor BPB en `relatos_val` (1,4298 frente a 1,4743).
- Uso comercial: la licencia MIT lo permite, pero el artefacto es un experimento de investigación sin garantías de calidad ni soporte.
- No se publican versiones cuantizadas ni integraciones con frameworks de servido estándar (vLLM, llama.cpp, Ollama, TGI), lo que obliga a una integración manual con PyTorch y kernels Triton.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luisagreda-aidev/glypton-dendron-h2-150m-trackh
- Preprint (Paper II): https://zenodo.org/records/25738856
- Código y kernels Triton (rama `triton-phase2v3-runpod`): https://github.com/luisagreda-aidev/glypton-dendron-h2/tree/triton-phase2v3-runpod
- Repositorio principal: https://github.com/luisagreda-aidev/glypton-dendron-h2
