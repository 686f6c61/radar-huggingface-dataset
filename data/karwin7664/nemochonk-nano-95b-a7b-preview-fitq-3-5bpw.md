# karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.5bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FITQ-3.5bpw es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario karwin7664 en Hugging Face el 18 de diciembre de 2026. La cuantización reduce el peso a 3,50 bits por parámetro (bpw) con un tamaño de repo de 44,5 GB, pensada para encajar en un presupuesto de 48 GiB de VRAM manteniendo un contexto de 128k con KV en bf16.

El modelo base es una arquitectura MoE (Mixture of Experts) de Mistral AI, según se deduce del sufijo A7B (7B parámetros activos) y de las etiquetas "MoE + Dense" de los motores compatibles. La relevancia de esta versión radica en que permite ejecutar un modelo de 95B parámetros totales en GPUs de gama alta consumer o profesional (RTX 4090, RTX 6000 Ada, A100, H100) sin reconversión por arquitectura, gracias a la naturaleza hardware-neutral del formato .fitq.

El repositorio está orientado a text-generation y se apoya en la toolchain CUDAXceed y sus forks por arquitectura (Ampere, Ada, Hopper, Blackwell, Volta, Turing). La licencia heredada del modelo base es mistral-5-ecosystem-open-weight-license. No se dispone de información sobre idiomas soportados ni benchmarks publicados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), derivada del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Parametros totales | ~95B (segun nomenclatura del modelo base) |
| Parametros activos | ~7B (segun sufijo A7B del modelo base) |
| Longitud de contexto | 128k |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization) a 3,50 bpw |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other", heredada del modelo base) |
| Formato de pesos | .fitq (FITQ 1.0), 44,52 GB |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, que por su nomenclatura y por la referencia a "MoE + Dense" en los motores compatibles corresponde a una arquitectura Mixture of Experts con aproximadamente 95B parámetros totales y 7B activos por token. La cuantización emplea FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de trellis quantization a 3,50 bits por parámetro que produce pesos de 44,52 GB.

Según la model card, la conversión se realizó en "EPYC2 FITQ Model Factory" con verificación de integridad (`fitq verify PASS`, SHA-256 disponible en SHA256SUMS.txt) y modo `--quality fast`. El formato .fitq es determinista y hardware-neutral: el mismo fichero se ejecuta en CUDA sm_70+, sm_80+, sm_86, sm_89, sm_90, sm_100 y sm_120, además de Apple Metal, sin reconversión específica por arquitectura. La asignación de cuantización depende únicamente del presupuesto de VRAM (48 GiB), el contexto (128k) y el dtype del KV (bf16). No se dispone de información sobre datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) ni innovaciones de entrenamiento.

## Capacidades

- Generación de texto autoregresiva (pipeline text-generation).
- Razonamiento y conversación multi-turno con ventana de contexto de hasta 128k tokens.
- Ejecución en modo MoE con ~7B parámetros activos por token, lo que reduce el coste computacional por paso frente a un denso de 95B.
- Compatibilidad con motores de inferencia CUDAXceed y forks por arquitectura (Ampere, Ada, Hopper, Blackwell, Volta, Turing), además de Apple Metal.
- Capacidades concretas de tool calling, function calling, agentes, capacidades multilingües, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de un modelo de 95B en una única GPU de 48 GiB: el checkpoint ocupa 44,52 GB, por lo que cabe en A100 80GB, L40S 48GB, RTX 6000 Ada 48GB o dos RTX 4090 de 24GB, permitiendo servir un modelo de gran tamaño sin infraestructura multi-nodo.
- Procesamiento de documentos largos: con contexto de 128k tokens, el modelo puede analizar contratos, informes técnicos o bases de código extensas en una sola pasada, manteniendo el KV en bf16.
- Despliegue portable entre arquitecturas: al ser un formato hardware-neutral, el mismo fichero .fitq puede ejecutarse en un clúster con mezcla de A100 (Ampere), H100 (Hopper) y RTX 4090 (Ada) sin reconvertir el checkpoint para cada GPU.
- Evaluación rápida de cuantizaciones: el modo `--quality fast` y la verificación de integridad SHA-256 permiten comparar la pérdida de calidad frente al modelo base en pipelines de investigación.
- Prototipado en estaciones de trabajo: al caber en GPUs consumer de gama alta (dos RTX 4090) o profesionales de 48GB, se puede iterar en local sin alquilar instancias en la nube.
- Integración en pipelines de generación de texto con API compatible: el checkpoint se expone como modelo de text-generation y puede servirse mediante los motores CUDAXceed listados en la model card.
- Escenarios de agentes y tool calling: no confirmable, ya que la información proporcionada no detalla estas capacidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 48 GiB con KV en bf16, según la model card; el peso del checkpoint es de 44,52 GB.
- GPU recomendadas: A100 80GB, H100/H200, L40S 48GB, RTX 6000 Ada 48GB, B200; también compatible con RTX 30 (Ampere), RTX 40 (Ada), RTX 50 (Blackwell), V100 (Volta), T4/2080 Ti (Turing) y Apple Metal mediante los forks correspondientes.
- Cabe en consumer GPU: no en una sola RTX 4090 (24GB); sí en configuraciones de dos RTX 4090 (48GB combinados) o en GPUs de 48GB como RTX 6000 Ada o L40S.
- Opciones de despliegue: CUDAXceed (hub unificado) y forks AmpereXceed, VoltaXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed; toolchain de cuantización fitq-Volta. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FITQ-3.5bpw (este) | ~95B totales, ~7B activos | 128k | .fitq (3,50 bpw, 44,52 GB) | mistral-5-ecosystem-open-weight-license | Hugging Face, 441 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | ~95B totales, ~7B activos | 128k (según este checkpoint) | pesos originales del modelo base | mistral-5-ecosystem-open-weight-license | Hugging Face (referenciado) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3,50 bpw introduce pérdida de calidad respecto al modelo base; la model card indica modo `--quality fast`, lo que sugiere un compromiso calidad/tamaño.
- No se han publicado benchmarks que cuantifiquen la degradación respecto al modelo base.
- El formato .fitq requiere motores compatibles (CUDAXceed y forks); no se confirma soporte en runtimes estándar como llama.cpp, vLLM, Ollama o TGI.
- Licencia heredada mistral-5-ecosystem-open-weight-license: es necesario revisar los términos de uso comercial en LICENSE.md del repositorio.
- Idiomas soportados no disponibles: no se puede verificar el rendimiento multilingüe.
- El modelo base es una versión "Preview", por lo que su estabilidad y soporte a largo plazo no están garantizados.
- Riesgo de alucinación y sesgos: no se dispone de información específica; aplican las limitaciones habituales de los modelos generativos de texto.
- El repositorio tiene un número reducido de descargas (441) y ningún "like", lo que limita la validación comunitaria del checkpoint.
- El contexto de 128k se indica en la model card para la conversión FITQ; no se detalla si el modelo base soporta esa longitud completa con la misma calidad.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.5bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Simulador y setup de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Sponsor: https://github.com/sponsors/wjsghk7664
- Forks: https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/VoltaXceed, https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/HopperXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/BlackwellXceed
- Toolchain de cuantización fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Especificación FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
