# karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.0bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FITQ-3.0bpw es un checkpoint cuantizado del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario karwin7664. Se trata de una conversión automática al formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de cuantización portable a nivel de hardware que reduce el modelo a una tasa efectiva de 3,00 bits por peso (bpw), ocupando 38,68 GB en disco.

El modelo base es un modelo Mixture-of-Experts (MoE) de 95B parámetros totales con 7B parámetros activos por token, orientado a generación de texto. La versión cuantizada está diseñada para caber en un presupuesto de 48 GiB de VRAM con KV cache en bf16 y una ventana de contexto objetivo de 128k tokens.

Su relevancia radica en que demuestra la viabilidad de ejecutar modelos MoE de gran escala en GPUs de consumo o estaciones de trabajo con 48 GB (por ejemplo, RTX 4090 con 48 GB modificada, A6000 Ada o similares), manteniendo el formato portable entre arquitecturas CUDA (sm_70 a sm_120) y Apple Metal sin reconversión. No obstante, el repositorio tiene un uso muy limitado (5 descargas, 0 likes) y no se han publicado evaluaciones de calidad de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; detalles de capas no disponibles |
| Parametros totales | 95B (según nombre del modelo base) |
| Parametros activos | 7B (A7B en el nombre del modelo base) |
| Longitud de contexto | 128k (objetivo de conversión) |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization), 3,00 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | .fitq (formato propietario FITQ 1.0) |

## Arquitectura y entrenamiento

El modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview es un modelo MoE con 95B parámetros totales y 7B activos, lo que implica que por cada token solo se activa una fracción de los expertos, reduciendo el coste computacional de inferencia respecto a un modelo denso de 95B. No se dispone de información detallada sobre el número de capas, número de expertos, dimensión oculta ni datos de entrenamiento (tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada.

La versión FITQ-3.0bpw aplica cuantización trellis (FITQ 1.0) que comprime los pesos a una tasa efectiva de 3,00 bits por peso, logrando un tamaño de 38,68 GB. El formato .fitq es determinista y neutral respecto al hardware: el mismo archivo funciona en CUDA sm_80 (Ampere), sm_86, sm_89 (Ada), sm_90 (Hopper), sm_100 (Blackwell), sm_120 y Apple Metal, sin reconversión específica por arquitectura. La conversión se realizó en "Main Server" con hasta 6× Tesla V100-SXM2 sm_70 en modo autoescalado elástico, usando el fork público wjsghk7664/fitq-Volta derivado de Morrowmake/fitq (Apache-2.0). Se verificó con `fitq verify PASS` (SHA-256 parcialmente visible: 7e0db43eb1545febbc11db1e...).

## Capacidades

- Generación de texto (pipeline: text-generation).
- Razonamiento y matemáticas: presumible por el tipo de modelo de lenguaje, pero no documentado en la información disponible.
- Generación de código: no documentado.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, visión, audio): no documentado.
- Ventana de contexto larga: 128k tokens objetivo, según la conversión.

## Casos de uso

- Despliegue en estación de trabajo con 48 GiB de VRAM: el checkpoint está dimensionado para caber en 48 GiB con KV cache en bf16 y contexto de 128k, lo que permite ejecutar un MoE de 95B/7B activos en GPUs como A6000 Ada o RTX 4090 modificada, sin necesidad de multi-GPU.
- Investigación sobre cuantización trellis: el modelo sirve como caso de estudio para evaluar la degradación de calidad de FITQ 1.0 a 3,00 bpw frente al modelo base en tareas de generación de texto y razonamiento.
- Inferencia portable entre arquitecturas: al ser un formato hardware-neutral, permite distribuir el mismo archivo .fitq a clústeres heterogéneos (Ampere, Ada, Hopper, Blackwell, Apple Metal) sin reconversión, útil en entornos de investigación con hardware mixto.
- Prototipado de aplicaciones de contexto largo: con 128k tokens de ventana, puede usarse para resumen de documentos extensos, análisis de contratos o bases de código, siempre que se valide la calidad tras la cuantización.
- Evaluación de coste/calidad en producción: al reducir el modelo a 38,68 GB, permite comparar el coste de servir un MoE de 95B en una sola GPU frente a alternativas densas de menor tamaño, midiendo throughput y latencia reales.
- Base para fine-tuning ligero o adaptación con LoRA: aunque no está documentado, el tamaño reducido facilita experimentar con adaptadores sobre el checkpoint cuantizado en entornos de investigación con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 48 GiB según el presupuesto de conversión (KV cache en bf16, contexto 128k). El archivo de pesos ocupa 38,68 GB, por lo que se requiere margen adicional para KV cache y activaciones.
- GPU recomendadas: A6000 Ada (48 GB), RTX 4090 con modificación a 48 GB, A100 80 GB, H100, L40S 48 GB; también compatible con V100 (sm_70) mediante el fork fitq-Volta.
- Cabe en GPU de consumo: sí, en RTX 4090 de 48 GB modificada; en RTX 4090 estándar de 24 GB no cabe a 3,00 bpw con contexto 128k.
- Opciones de despliegue: runtime FITQ (librería `fitq`), con soporte CUDA sm_70+ y Apple Metal. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FITQ-3.0bpw | 95B totales / 7B activos | 128k | FITQ 1.0, 3,00 bpw | mistral-5-ecosystem-open-weight-license | Hugging Face (5 descargas) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | no disponible | pesos originales (bf16/fp16 presumible) | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3,00 bpw puede degradar la calidad respecto al modelo base; no se han publicado evaluaciones que cuantifiquen esta pérdida.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay datos específicos para este checkpoint.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- Licencia: mistral-5-ecosystem-open-weight-license, con restricciones que deben revisarse en LICENSE.md antes de uso comercial.
- El repositorio tiene un uso muy limitado (5 descargas, 0 likes) y fue creado en 2026-12-18; no hay evidencia de validación comunitaria ni de mantenimiento.
- El formato .fitq requiere un runtime específico (librería `fitq`); no es compatible con ecosistemas estándar como llama.cpp, vLLM u Ollama según la información disponible.
- La verificación de integridad solo muestra un SHA-256 parcial; conviene comprobar SHA256SUMS.txt antes de usar el checkpoint en producción.
- El modelo base es una versión "Preview", lo que implica que puede no ser una versión final estable.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.0bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Especificación FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Fork Volta de FITQ: https://github.com/wjsghk7664/fitq-Volta
- Licencia (LICENSE.md): https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.0bpw/blob/main/LICENSE.md
- Verificación SHA-256 (SHA256SUMS.txt): https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.0bpw/blob/main/SHA256SUMS.txt
