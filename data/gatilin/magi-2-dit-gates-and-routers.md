# gatilin/magi-2-dit-gates-and-routers

## Resumen

`gatilin/magi-2-dit-gates-and-routers` es un subconjunto de investigación extraído del modelo de difusión MAGI-2, desarrollado originalmente por Sand AI (SANDAI PTE. LIMITED). No es un modelo generativo completo, sino un componente interno: reúne las puertas de atención (attention gates), las proyecciones mHC (multi-stream) y los routers MoE de las 40 capas del transformer de difusión, junto con sondas de PyTorch para inspeccionarlos.

El componente se distribuye en FP32 y contiene 152.191.360 parámetros escalares repartidos en 472 tensores (0,6 GB). Su utilidad práctica es acotada pero específica: permite estudiar y depurar el enrutado de expertos (8 de 256 por cabeza, en 16 cabezas para las capas 2 a 37) y las puertas sigmoideas de atención sin cargar el checkpoint completo de MAGI-2.

Es relevante como ejemplo de publicación de componentes internos de un modelo de difusión multimodal (imagen, vídeo y voz), con trazabilidad de procedencia mediante digests SHA-256 y lectura por rangos HTTP del checkpoint original. La licencia es la MAGI Model Community License, restringida a uso no comercial sin autorización escrita previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Subconjunto de componente de transformer de difusión (MAGI-2) con puertas de atención, proyecciones mHC de cuatro flujos y routers MoE |
| Parametros totales | 152.191.360 (472 tensores en `torch.float32`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el componente no procesa secuencias completas; las sondas operan sobre estados de entrada de capa) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en FP32; los caminos BF16 quedan excluidos) |
| Idiomas soportados | no disponibles |
| Licencia | `magi-model-community-license` (uso no comercial; el uso comercial requiere autorización escrita) |
| Formato de pesos | safetensors (`torch.float32`); índice e inventario en JSON dentro del repo |

## Arquitectura y entrenamiento

El subconjunto cubre las 40 capas (`block.layers.*`) del bloque de difusión de MAGI-2. En las capas 0 a 39 se incluyen la normalización de entrada y de Q/K de atención, las proyecciones de puerta sigmoidea de salida, los *learned sinks*, la normalización de entrada del MLP y las proyecciones y sesgos mHC de cuatro flujos. Las capas 2 a 37 añaden las matrices de router MoE de 16 cabezas, con selección de 8 expertos de 256 por cabeza; el sesgo influye solo en la selección y las probabilidades se normalizan sobre las puntuaciones seleccionadas y se escalan por 5,16. Las capas 0, 1, 38 y 39 usan pesos separados de atención y mHC por modalidad.

No se redistribuyen los caminos en BF16 (QKV, proyecciones de salida, *split/merge*, feed-forward denso y expertos) ni los adaptadores de nivel superior. Las sondas incluidas no propagan residuos entre capas: la sonda de enrutado exige características *post-split* de la ruta MoE y no acepta directamente residuos normalizados de anchura 6.144. Los datos de entrenamiento originales de MAGI-2 no se detallan en la información disponible; el proceso de extracción (lectura por rangos HTTP del checkpoint fijado en el commit `b2622a9d`) está documentado en `source/ranges.json`, `extraction.json` y `manifest.json`.

## Capacidades

- Inspección de las puertas de atención sigmoideas y *learned sinks* de las 40 capas del bloque de difusión.
- Ejecución de las proyecciones mHC de cuatro flujos (pesos y sesgos) por capa y por modalidad.
- Enrutado MoE determinista: selección de 8 de 256 expertos por cabeza con 16 cabezas, con sesgo solo para selección y escalado de 5,16.
- Validación determinista de tensores y avance mediante `verify.py`, con resultados en `validation.json` y `real_input_validation.json`.
- Comprobación de la capa 0 con 90 tokens de latentes reales de imagen y voz frente a la implementación densa completa del bloque 0.
- No es un modelo de generación: no realiza muestreo de difusión ni produce calidad generativa evaluable de extremo a extremo.

## Casos de uso

- Auditoría de enrutado MoE: analizar la distribución de selección de expertos (8 de 256 por cabeza) en las capas 2 a 37 usando `model.route()` con características *post-split* y comparar con el checkpoint de referencia.
- Depuración de implementaciones propias de MAGI-2: contrastar puertas de atención, *learned sinks* y sesgos de router frente a los pesos extraídos para localizar discrepancias numéricas.
- Docencia e investigación sobre transformers de difusión multimodales: estudiar la arquitectura interna de un DiT con MoE y flujos mHC sin cargar el modelo completo.
- Investigación de puertas sensibles a apnea y ponderación por modalidad: las capas 0, 1, 38 y 39 permiten comparar pesos separados de atención y mHC para imagen, vídeo y voz.
- Validación de procedencia y reproducibilidad: verificar digests SHA-256 y rangos de bytes frente al checkpoint upstream fijado, útil en pipelines de auditoría de artefactos.
- Pruebas unitarias de componentes: integrar `load_model()` y las sondas en tests de regresión que comprueben que las modificaciones de una implementación no alteran el enrutado ni las puertas.
- Prototipado de análisis de sesgos de router: estudiar cómo el sesgo de experto (solo selección) afecta a la carga entre expertos en entradas sintéticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Solo existen pruebas deterministas de tensores y avance (`verify.py`) y diagnósticos de entrada real para la capa 0; no se ha realizado evaluación de calidad generativa ni muestreo de difusión completo.

## Requisitos de hardware

- VRAM estimada para inferencia: el componente pesa 0,6 GB en FP32 (152.191.360 parámetros) y las sondas operan sobre estados de capa de anchura 6.144, por lo que cabe en CPU y en cualquier GPU con más de 1 GB libre.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060 en adelante) es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: sí, incluidas GPUs de gama media y baja; también en CPU, como muestra el ejemplo `load_model(device="cpu")`.
- Opciones de despliegue: PyTorch standalone con `component.load_model()`; no hay soporte declarado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gatilin/magi-2-dit-gates-and-routers` | Subconjunto de componente DiT + MoE | 152.191.360 (FP32) | no disponible | MAGI Model Community License (no comercial) | HF |
| `sand-ai/MAGI-2` | Transformer de difusión completo | no disponible en la información | no disponible | MAGI Model Community License | HF |
| `gatilin/magi-2-dit-block-00` | Bloque denso completo de la capa 0 | no disponible | no disponible | no disponible | HF |
| `sand-ai/MAGI-2-TurboVAED` | Decodificador de vídeo | no disponible | no disponible | no disponible | HF |

No se dispone de comparativas con benchmarks frente a otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: la MAGI Model Community License prohíbe el uso comercial, incluido el uso interno en organizaciones comerciales, sin autorización escrita previa; también restringe usar los materiales o sus salidas para entrenar o mejorar otros modelos de IA, salvo la excepción de derivados no comerciales de la sección V.2.
- Modificación no oficial: no está respaldada por Sand AI; la licencia indica que no implica aval alguno.
- No es un modelo completo: excluye los caminos BF16 (QKV, salidas, *split/merge*, feed-forward denso y expertos) y los adaptadores de nivel superior; no genera muestras ni permite evaluación generativa de extremo a extremo.
- Las sondas no propagan residuos entre capas; la sonda de enrutado solo acepta características *post-split* y rechaza residuos normalizados de anchura 6.144.
- Validación parcial: solo la capa 0 se verificó con latentes reales de imagen y voz (90 tokens) y con hash local completo; las demás capas se leyeron por rangos HTTP y se probaron con entradas sintéticas, sin estados ocultos reales a esas profundidades.
- Sesgos y riesgo de alucinación: no aplican de forma directa por ser un componente, pero los sesgos de router pueden inducir desequilibrios de carga entre expertos si se usan con entradas fuera de distribución.
- Idiomas y contexto: no disponibles; el componente no expone interfaz de texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gatilin/magi-2-dit-gates-and-routers
- Modelo base MAGI-2: https://huggingface.co/sand-ai/MAGI-2
- Checkpoint fijado (índice de safetensors): https://huggingface.co/sand-ai/MAGI-2/blob/b2622a9d6c127c66ca73d28a73fdd7050f9e171c/model.safetensors.index.json
- Árbol del release upstream: https://huggingface.co/sand-ai/MAGI-2/tree/b2622a9d6c127c66ca73d28a73fdd7050f9e171c
- Implementación de referencia fijada (`magi2.py`): https://github.com/SandAI-org/MAGI-2/blob/7d76568cc97cae2c9788b4173a9a31cbf7e2f91c/inference/model/magi2.py
- Bloque denso completo de la capa 0: https://huggingface.co/gatilin/magi-2-dit-block-00
- Decodificador de vídeo TurboVAED: https://huggingface.co/sand-ai/MAGI-2-TurboVAED
- VAE Wan2.2 verificado: https://huggingface.co/gatilin/lance_wan22_vae
- Códec de audio EAR: https://huggingface.co/earlab/EAR_VAE
- Torre de visión Qwen3.5-27B: https://huggingface.co/gatilin/qwen3-5-27b-vision-encoder
- Codificador de condicionamiento Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
