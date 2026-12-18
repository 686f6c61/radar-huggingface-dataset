# Drop-by-Drop/gemma-2b-DbyD-35W-3to5

## Resumen

`gemma-2b-DbyD-35W-3to5` es un checkpoint cuantizado del modelo base `google/gemma-2b` (1.765.510.144 parámetros) publicado por el grupo Drop-by-Drop. Su particularidad es que implementa cuantización "any-precision" mediante codebooks aditivos: un único fichero de pesos permite ejecutar el modelo a 3, 4 o 5 bits por peso sin recuantizar, ya que las precisiones bajas son prefijos de las altas. El modelo está pensado para escenarios donde se necesita ajustar el compromiso entre memoria y calidad en tiempo de ejecución.

La relevancia de esta ficha radica en que acompaña al artículo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks" (ICLR 2027, arXiv:2606.12876), que propone un método de cuantización multi-bitwidth. El checkpoint ocupa 2,3 GB en el Hub y se distribuye en formato safetensors con soporte para `transformers` y text-generation-inference.

Al tratarse de una cuantización de un modelo base de 2B parámetros, hereda las capacidades lingüísticas de Gemma 2B (generación de texto en inglés principalmente), pero con la ventaja operativa de poder cambiar de precisión en caliente mediante `model.set_bits()`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: google/gemma-2b) |
| Parametros totales | 1.765.510.144 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (según evaluación del autor) |
| Tipos de cuantizacion | 3, 4 y 5 bits por peso (any-precision, codebooks aditivos, códigos de 8 bits, grupos de 8 pesos) |
| Idiomas soportados | No disponible (heredados de Gemma 2B; la model card no lo detalla) |
| Licencia | Gemma Terms of Use (ai.google.dev/gemma/terms) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-2b`, un transformer decoder-only de 1.765.510.144 parámetros. Sobre él se aplica el método Drop-by-Drop (DbyD): cuantización aditiva con 5 codebooks, códigos de 8 bits y agrupación de 8 pesos. Antes de cuantizar se aplica una rotación Block-Hadamard (bloque 256 con signos aleatorios), técnica habitual para reducir valores atípicos y mejorar la cuantización.

La calibración se realizó únicamente a nivel de capa (layer-wise), sin fine-tuning end-to-end, usando el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens). No se reporta en la información disponible el número de tokens de entrenamiento del modelo base ni detalles de RLHF/DPO, ya que corresponden a Gemma 2B original y no se reproducen en esta model card.

La innovación clave es la propiedad "any-precision": las representaciones de 3 y 4 bits son prefijos de la de 5 bits, de modo que un mismo checkpoint puede operar a distintas precisiones cambiando únicamente la configuración de carga (`bits`/`max_bits`) o llamando a `set_bits()` sin recargar pesos.

## Capacidades

- Generación de texto autoregresiva en el idioma principal de Gemma 2B (inglés), con contexto de hasta 4096 tokens.
- Cambio de precisión en tiempo de ejecución entre 3, 4 y 5 bits por peso sin recuantizar.
- Inferencia con `transformers` mediante el módulo `dbyd_hf` incluido en el repositorio.
- Compatibilidad con text-generation-inference y endpoints compatibles (según tags del Hub).
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo "thinking".
- Capacidades multilingües: no disponibles explícitamente; deben asumirse las del modelo base Gemma 2B.

## Casos de uso

- Despliegue en GPU con VRAM limitada: cargar el checkpoint a 3 bits (≈3,01 bits/peso medidos) reduce el espacio de pesos a aproximadamente 0,66 GB, permitiendo ejecutar Gemma 2B en GPUs consumer de gama media sin recuantizar.
- Servicios con presupuesto de memoria variable: un mismo artefacto puede servirse a 5 bits en horas valle y bajar a 3 bits en picos de carga mediante `set_bits()`, sin mantener varios checkpoints.
- Evaluación de compromiso calidad/memoria: útil en investigación para medir la curva perplejidad vs. bits por peso de forma reproducible con un solo fichero.
- Prototipado de pipelines de generación de texto con `transformers`: la API `load_dbyd(path, bits=..., max_bits=...)` permite integrar el modelo en scripts existentes con cambios mínimos.
- Benchmarking de métodos de cuantización: sirve como referencia reproducible para comparar DbyD frente a GPTQ, AWQ u otras técnicas en el mismo modelo base.
- Inferencia en entornos edge o contenedores con límite de imagen: el tamaño de 2,3 GB del repo (y menos en memoria a 3 bits) facilita empaquetar el modelo en imágenes Docker pequeñas.
- Experimentación académica con el método DbyD: permite reproducir los resultados del paper (perplejidad en WikiText-2 y C4) sin reentrenar ni recalibrar.

## Benchmarks y rendimiento

Perplejidad reportada por el autor (contexto 4096, ejecución única):

| Bits | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 8.34 | 11.57 |
| 5 | 5.02 | 8.50 | 11.80 |
| 4 | 4.01 | 9.87 | 13.43 |
| 3 | 3.01 | 12.23 | 16.18 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para pesos: a 5 bits ≈1,1 GB; a 4 bits ≈0,88 GB; a 3 bits ≈0,66 GB (más overhead de activaciones y KV cache para contexto 4096).
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM para contexto corto; para contexto completo de 4096 tokens se recomienda ≥8 GB.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; también en GPUs integradas con suficiente memoria compartida a 3 bits.
- Opciones de despliegue: `transformers` con el módulo `dbyd_hf` (documentado), text-generation-inference (según tags del Hub). No se documenta soporte para llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-2b-DbyD-35W-3to5 | 1,77B | 4096 | 3/4/5 bits any-precision | Gemma Terms | Hugging Face |
| google/gemma-2b (FP16) | 1,77B | 8192 (según modelo base) | FP16/BF16 | Gemma Terms | Hugging Face |
| Gemma 2B cuantizado con GPTQ/AWQ (4 bits) | 1,77B | 8192 | 4 bits fijo | Gemma Terms | Hugging Face |

La ventaja diferencial de DbyD frente a cuantizaciones de precisión fija (GPTQ, AWQ) es la capacidad de operar a varias precisiones con un único checkpoint; la desventaja es que no se reportan comparativas numéricas frente a esos métodos en la información disponible.

## Limitaciones y advertencias

- Sesgos: hereda los sesgos del modelo base `google/gemma-2b`; no se documentan análisis específicos tras la cuantización.
- Riesgo de alucinación: presente como en cualquier LLM de 2B parámetros; la cuantización a 3 bits agrava la degradación de calidad (perplejidad WikiText-2 sube de 8,34 a 12,23).
- Limitaciones de contexto: la evaluación se hizo a 4096 tokens; no se garantiza el comportamiento a contextos mayores.
- Idiomas: no se documenta soporte multilingüe explícito; asumir el del modelo base.
- Licencia: Gemma Terms of Use, con restricciones de uso comercial y de redistribución; los pesos están modificados por cuantización, lo que debe reflejarse en la redistribución.
- Caveat de producción: el método requiere cargar el módulo `dbyd_hf` incluido en el repositorio, lo que añade una dependencia no estándar frente a checkpoints cuantizados con `transformers`/bitsandbytes.
- Los resultados de perplejidad provienen de una única ejecución; el propio autor remite al paper para la varianza entre ejecuciones.
- El repositorio tiene 1 descarga y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Drop-by-Drop/gemma-2b-DbyD-35W-3to5
- Modelo base: https://huggingface.co/google/gemma-2b
- Paper (arXiv): https://arxiv.org/abs/2606.12876
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
