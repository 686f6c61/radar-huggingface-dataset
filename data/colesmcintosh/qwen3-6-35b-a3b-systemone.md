# colesmcintosh/Qwen3.6-35B-A3B-SystemOne

## Resumen

Qwen3.6-35B-A3B-SystemOne es un ajuste fino LoRA del modelo multimodal `unsloth/Qwen3.6-35B-A3B`, publicado por el usuario colesmcintosh. A diferencia de un chat model convencional, este adaptador convierte el modelo base en una primitiva de decisión calibrada: en lugar de generar prosa con cadena de pensamiento, ejecuta un único forward pass y devuelve una opción discreta (`A`–`H`), una probabilidad binaria (`Y`/`N`) o una caja delimitadora normalizada. El modelo base es un MoE híbrido Gated DeltaNet con 35B parámetros totales y 3B activos, con 256 expertos y Multi-Token Prediction.

El objetivo del ajuste es que el código de aplicación pueda invocar el modelo como un `if/else` de bajo coste: cuando la confianza de la decisión local supera un umbral (por ejemplo 0,75), se resuelve en local (~183 ms de latencia mediana); cuando no, la llamada se escala a un modelo frontier. Esto lo hace relevante para pipelines agénticos y de automatización visual donde el coste por decisión y la calibración de la confianza importan más que la generación de texto libre.

La licencia es Apache 2.0 y los pesos se distribuyen como adaptador PEFT en safetensors (repo de 3,8 GB). El entrenamiento se realizó con una pérdida de calibración basada en Brier Score en lugar de SFT convencional, con los routers del MoE congelados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido Gated DeltaNet + atención completa, multimodal, con Multi-Token Prediction (base Qwen3.6-35B-A3B) |
| Parametros totales | 35B (modelo base); 475,8M entrenables en el adaptador LoRA (1,34 %) |
| Parametros activos | 3B (modelo base, 256 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se entrenó en BF16 con `load_in_4bit=False`; el modelo base admite las cuantizaciones habituales de la familia Qwen, no detalladas en la informacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer MoE híbrido con bloques Gated DeltaNet (atención lineal) combinados con atención completa, 256 expertos enrutados y un mecanismo de Multi-Token Prediction. El ajuste LoRA tiene rango 8 y alpha 16, con 475,8M parámetros entrenables distribuidos sobre `linear_attn` del Gated DeltaNet, `self_attn`, `shared_expert`, los 256 expertos enrutados y los bloques visuales. Todos los pesos de router (`mlp.gate`, `mlp.shared_expert_gate`) se congelaron estrictamente, con 0 parámetros entrenables en el router.

La innovación principal es la pérdida de calibración: en lugar de SFT convencional, se enmascara el vocabulario a los tokens de opción válidos por ejemplo, se calcula `p = softmax(z_opt)` y se optimiza el Brier Score multiclase estrictamente propio, con objetivos one-hot en ejemplos decidibles y posteriores uniformes analíticos en trampas de calibración (imágenes borrosas, ocluidas o redactadas). Se añade una penalización de masa sobre opciones válidas (`mass_weight=0.05`) que suprime tokens de prosa sin alterar las probabilidades relativas entre opciones, más CE con label smoothing (0,05) sobre las tuplas de cajas. El entrenamiento usó el contrato "zero-thinking" de Qwen 3.6 (`enable_thinking=False`), de modo que el primer token predicho es directamente la decisión. Se ejecutaron 350 pasos de optimizador sobre 5.600 ejemplos barajados (batch 1, grad_accum 16, lr 8e-5 coseno) más una evaluación completa de 1.225 ejemplos en una NVIDIA RTX PRO 6000 Blackwell de 96 GB, con 70,3 GB de VRAM pico, en 66,1 minutos (~3,03 USD) en Hugging Face Jobs. El dataset de entrenamiento es `colesmcintosh/system-one-calibration-16k`.

## Capacidades

- Decisión de opción múltiple calibrada (`choice`): un único forward pass con softmax exacto sobre los logits de los tokens de opción válidos (`A`–`H`).
- Decisión binaria calibrada (`noul`): probabilidad `Y`/`N` en un solo forward pass.
- Grounding visual con cajas (`box`): devuelve una tupla compacta `[x1, y1, x2, y2]` en espacio normalizado 0–1000.
- Estimación de confianza calibrada, apta para escalado selectivo a modelos frontier cuando la confianza cae por debajo de un umbral.
- Compaction agéntica de contexto (KEEP/TRUNCATE/DROP) y enrutado de ficheros agéntico (A–D).
- Comprensión de documentos PDF e interfaz visual (decisiones `noul` sobre capturas y documentos).
- Entrada multimodal imagen-texto (`image-text-to-text`).
- No emite cadena de pensamiento ni prosa: opera como primitiva de decisión invocable desde código.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso más allá del uso como primitiva dentro de un wrapper.

## Casos de uso

- Enrutado de ficheros en agentes de código: el modelo decide entre opciones `A`–`D` con un solo forward pass (99,12 % de acierto en el split de test), integrándose en un pipeline que despacha cada fichero al handler adecuado sin coste de generación de texto.
- Compactación de contexto en agentes de larga duración: clasifica fragmentos como KEEP/TRUNCATE/DROP (87,89 % de acierto) para mantener la ventana de contexto bajo control antes de llamar a un modelo mayor.
- Grounding de elementos de interfaz: dado un prompt y una captura, devuelve la caja del elemento objetivo (IoU@0,5 del 72,8 % en test) para automatización de pruebas de UI o agentes de navegador.
- Verificación documental binaria: responde preguntas `Y`/`N` sobre documentos PDF con confianza calibrada (95,24 % de acierto, Brier 0,095), útil para validación automática de formularios y contratos.
- Escalado selectivo coste-eficiente: el wrapper compara la confianza con un umbral (por ejemplo 0,75) y solo escala a un modelo frontier las decisiones dudosas, logrando un 96,50 % de acierto selectivo con un 88,9 % de cobertura local.
- Detección de casos ambiguos: en las trampas de calibración del benchmark, el modelo escala correctamente el 100 % de los casos (176/176) al detectar baja confianza, lo que permite construir guardarraíles de abstención en producción.
- Automatización de atención al cliente con triaje visual: clasificación rápida de capturas o adjuntos en categorías discretas antes de derivar al agente humano o al modelo generativo.

## Benchmarks y rendimiento

Resultados sobre el split `test` retenido (n = 865) del dataset `colesmcintosh/system-one-calibration-16k`, con `enable_thinking=False` y umbral de escalado 0,75:

| Metrica | Base Qwen3.6-35B-A3B | SystemOne | Delta |
|---|---:|---:|---:|
| Precision en decisiones claras (n=450) | 67,78 % | 93,33 % | +25,55 pp |
| Compaction agentica KEEP/TRUNCATE/DROP (n=223) | 56,50 % | 87,89 % | +31,39 pp |
| Enrutado de ficheros A–D (n=114) | 63,16 % | 99,12 % | +35,96 pp |
| UI visual `noul` (n=71) | 94,37 % | 100,00 % | +5,63 pp |
| PDF `noul` (n=42) | 95,24 % | 95,24 % | 0,00 pp (Brier 0,135 → 0,095) |
| ECE (menor es mejor) | 0,1507 | 0,0221 | -85,3 % |
| Brier de decisiones claras | 0,4926 | 0,1068 | -78,3 % |
| Brier global | 0,4190 | 0,0773 | -81,6 % |
| Precision selectiva @ 0,75 (cobertura local) | 76,83 % (70,0 %) | 96,50 % (88,9 %) | +19,67 pp |
| Confianza media en trampas (n=176) | 72,44 % | 42,02 % | -30,42 pp |
| Escalado correcto en trampas (< 0,75) | 54,55 % | 100,00 % | +45,45 pp |
| IoU medio de cajas (n=239) | 0,5450 | 0,6408 | +0,0958 |
| IoU@0,5 de cajas (n=239) | 59,00 % | 72,80 % | +13,80 pp |
| Point-in-box de cajas (n=239) | 76,99 % | 84,94 % | +7,95 pp |
| Latencia mediana de decision | 199,9 ms | 183,4 ms | -16,4 ms |

Resultados fuera de distribucion sobre `screenspot_ood` (n = 360):

| Metrica | Base | SystemOne | Delta |
|---|---:|---:|---:|
| Precision `noul` visual OOD (n=100) | 90,00 % | 98,00 % | +8,00 pp |
| ECE OOD | 0,0482 | 0,0247 | -48,8 % |
| Brier de decisiones claras OOD | 0,1698 | 0,0317 | -81,3 % |
| Precision selectiva @ 0,75 (cobertura) | 91,86 % (86,0 %) | 98,98 % (98,0 %) | +7,12 pp |
| Escalado correcto en trampas visuales (n=10) | 70,0 % | 80,0 % | +10,0 pp |
| IoU medio de cajas OOD (n=250) | 0,4123 | 0,5091 | +0,0968 |
| IoU@0,5 de cajas OOD (n=250) | 41,20 % | 58,40 % | +17,20 pp |
| Point-in-box OOD (n=250) | 84,40 % | 84,40 % | sin cambio |

## Requisitos de hardware

- El adaptador LoRA ocupa 3,8 GB en safetensors, pero requiere cargar el modelo base completo de 35B parámetros para inferencia.
- El entrenamiento se realizó en una NVIDIA RTX PRO 6000 Blackwell de 96 GB con 70,3 GB de VRAM pico en BF16. Como referencia, la inferencia en BF16 del modelo base completo requiere del orden de esa cifra de VRAM.
- El autor desaconseja explícitamente QLoRA de 4 bits por inestabilidad en MoE de 256 expertos; la carga recomendada es `load_in_4bit=False` con `dtype=torch.bfloat16`.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en BF16; requeriría cuantización agresiva del modelo base, no documentada por el autor.
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX PRO 6000 Blackwell 96 GB para BF16.
- Despliegue mediante `unsloth.FastVisionModel` (`for_inference`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia medida: 183,4 ms de mediana por decisión de un solo paso (frente a 199,9 ms del base) en el hardware de evaluación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-SystemOne | 35B totales / 3B activos | no disponible | Decision primitives calibradas (adaptador LoRA) | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | no disponible | Chat multimodal generalista | Apache 2.0 (segun base) | Hugging Face (unsloth) |
| Modelos frontier propietarios (escalado) | no disponible | no disponible | Generacion general | Propietaria | API |

No se dispone de datos publicados de benchmarks frente a otros adaptadores de calibracion o modelos de decision comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es un chat model: no genera prosa ni cadena de pensamiento, y espera invocarse mediante el contrato de logits descrito (`choice`, `noul`, `box`). Usarlo como generador de texto libre produce salidas degeneradas.
- La calibracion se midio sobre un dataset propio (`system-one-calibration-16k`); el comportamiento calibrado fuera de esa distribucion no esta garantizado, aunque los resultados OOD en `screenspot_ood` son razonables.
- El grounding de cajas tiene IoU@0,5 del 72,8 % en test y del 58,4 % en OOD, insuficiente para tareas de precision alta sin verificación posterior.
- No se documentan idiomas soportados; el modelo base Qwen es multilingue, pero el adaptador no declara evaluacion por idioma.
- No se documenta longitud de contexto; el uso como primitiva de decision con prompts largos no esta validado.
- Riesgo de alucinacion reducido por el formato de decision cerrada, pero la confianza calibrada puede degradarse con entradas fuera de distribucion; se recomienda umbral de escalado conservador.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador deben verificarse por separado.
- Los routers del MoE estan congelados: el adaptador no modifica la asignacion de expertos, lo que limita su capacidad de reorientar el conocimiento del base.
- Solo 33 descargas y 2 likes en el momento de la ficha: ecosistema de validacion muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/colesmcintosh/Qwen3.6-35B-A3B-SystemOne
- Modelo base: https://huggingface.co/unsloth/Qwen3.6-35B-A3B
- Dataset de calibracion: https://huggingface.co/datasets/colesmcintosh/system-one-calibration-16k
