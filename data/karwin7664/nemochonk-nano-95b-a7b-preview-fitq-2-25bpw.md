# karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-2.25bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FITQ-2.25bpw es un checkpoint cuantizado del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario karwin7664 en Hugging Face. Se trata de una conversión derivada que aplica el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), una técnica de cuantización con trellis que reduce el peso del modelo a 2,25 bits por parámetro (bpw) y un tamaño en disco de 29,93 GB.

El objetivo declarado es hacer que un modelo de 95.000 millones de parámetros con arquitectura MoE (7.000 millones activos, según la nomenclatura A7B) quepa en un presupuesto de 32 GiB de VRAM con una ventana de contexto de 128.000 tokens y KV cache cuantizada a q8. El formato `.fitq` es hardware-neutral: el mismo archivo funciona en CUDA (sm_70 en adelante) y en Apple Metal sin reconversión por arquitectura.

Su relevancia radica en que permite ejecutar un modelo de gran escala en hardware de gama alta de consumo o en GPUs con 32 GB (como una RTX 5090 o una A6000), algo que con pesos en bf16 sería inviable. El autor indica que la conversión se verificó con `fitq verify PASS` y se generó en una granja de modelos con GPUs Tesla V100-SXM2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según nomenclatura A7B del modelo base); detalles internos no disponibles |
| Parametros totales | 95B (según nombre del modelo base) |
| Parametros activos | 7B (según nomenclatura A7B) |
| Longitud de contexto | 128k tokens (objetivo de conversión) |
| Tipos de cuantizacion | FITQ 1.0 con trellis quantization, 2,25 bpw; KV cache en q8 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (heredada del modelo base) |
| Formato de pesos | `.fitq` (FITQ 1.0), hardware-neutral para CUDA sm_70+ y Apple Metal |

## Arquitectura y entrenamiento

El checkpoint es una derivación cuantizada del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. La arquitectura del modelo base no se detalla en la información disponible, aunque la nomenclatura "95B-A7B" indica un modelo Mixture of Experts con 95.000 millones de parámetros totales y 7.000 millones activos por token. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

La innovación técnica destacable de esta ficha es el propio proceso de cuantización FITQ 1.0, que emplea trellis quantization para comprimir los pesos a 2,25 bpw. Según el autor, el formato `.fitq` es determinista y hardware-neutral: el mismo archivo se ejecuta en runtimes CUDA (sm_80, sm_86, sm_89, sm_90, sm_100, sm_120) y Apple Metal sin reconversión específica por arquitectura. La asignación de cuantización se determina únicamente por el presupuesto de VRAM (32 GiB), el contexto (128k) y el tipo de KV (q8). La conversión se realizó con un fork público de FITQ para Volta (wjsghk7664/fitq-Volta), derivado de Morrowmake/fitq (Apache-2.0), usando hasta seis Tesla V100-SXM2 en modo de autoescalado elástico. Se verificó la integridad con `fitq verify PASS` y un hash SHA-256.

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation`).
- Razonamiento y generación de código: capacidades esperables en un modelo de 95B MoE, aunque no se documentan en la ficha.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; los idiomas no están listados.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de visión o audio: no disponibles; el pipeline es solo de texto.

## Casos de uso

- Inferencia local en GPU de 32 GB: el modelo está dimensionado para ejecutarse en 32 GiB de VRAM con KV en q8, lo que permite desplegar un MoE de 95B en una RTX 5090, una A6000 o una RTX 4090 con offloading parcial, algo inviable con pesos en bf16.
- Procesamiento de documentos largos: la ventana de 128k tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o bases de código extensas en una sola pasada.
- Despliegue portable entre arquitecturas: al ser un formato hardware-neutral, el mismo checkpoint puede moverse entre un servidor con V100, una estación con RTX 40 y un Mac con Metal sin reconvertir, útil en entornos heterogéneos.
- Prototipado de agentes con contexto largo: los 128k tokens y los 7B parámetros activos reducen el coste por token frente a un modelo denso de 95B, adecuado para bucles de razonamiento multi-paso.
- Evaluación de técnicas de cuantización: el checkpoint sirve como referencia para comparar la calidad de FITQ a 2,25 bpw frente a otras cuantizaciones (GGUF, AWQ, GPTQ) del mismo modelo base.
- Generación de código asistida en local: si el modelo base mantiene capacidades de programación, puede integrarse en editores o pipelines de CI/CD sin depender de APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 32 GiB con KV cache en q8 y contexto de 128k, según el presupuesto declarado por el autor. El archivo de pesos ocupa 29,93 GB.
- GPU recomendadas: RTX 5090 (32 GB), RTX 4090 (24 GB, requeriría offloading o reducir contexto), A6000 (48 GB), A100 (40/80 GB), H100 (80 GB), V100 (32 GB, usada en la conversión).
- Cabe en GPU de consumo: sí, en tarjetas de 32 GB como la RTX 5090; en 24 GB solo con contexto reducido u offloading.
- Opciones de despliegue: runtime FITQ (librería `fitq`), con soporte CUDA sm_70+ y Apple Metal. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FITQ-2.25bpw | 95B totales / 7B activos | 128k | FITQ 1.0, 2,25 bpw | mistral-5-ecosystem-open-weight-license | Hugging Face (0 descargas) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | No disponible | Pesos originales | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 95B totales / 7B activos | Variable | 4-8 bpw típicos | Heredada | No disponible en la información |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,25 bpw es agresiva y puede degradar la calidad respecto al modelo base; no se publican evaluaciones que cuantifiquen la pérdida.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria.
- La arquitectura, los datos de entrenamiento y las capacidades del modelo base no están documentados en la ficha.
- Los idiomas soportados no están disponibles; no se puede garantizar el rendimiento en castellano.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones que deben revisarse en LICENSE.md antes de uso comercial.
- El formato `.fitq` requiere un runtime específico (librería `fitq`); no hay confirmación de soporte en herramientas estándar como llama.cpp o vLLM.
- El autor no detalla sesgos conocidos ni tasas de alucinación.
- El checkpoint se generó en un fork no oficial de FITQ (wjsghk7664/fitq-Volta), lo que añade una capa de procedencia a verificar.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-2.25bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Especificación FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Fork FITQ para Volta: https://github.com/wjsghk7664/fitq-Volta
