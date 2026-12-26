# karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-4.0bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FITQ-4.0bpw es un checkpoint cuantizado en formato FITQ 1.0 del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario karwin7664 el 18 de diciembre de 2026. Se trata de una conversión derivada: el autor del repositorio no entrena el modelo, sino que aplica una cuantización trellis de 4,00 bits por peso (bpw) para reducir el peso del checkpoint a 50,49 GB y hacerlo ejecutable dentro de un presupuesto de 64 GiB de VRAM con una ventana de contexto objetivo de 128k y KV en bf16.

La relevancia de esta publicación radica en el formato, no en el modelo en sí: FITQ 1.0 (Fewest-Instruction Trellis Quantization) es un formato determinista y hardware-neutral que, según la model card, no requiere reconversión por arquitectura y se ejecuta sobre CUDA sm_70 en adelante (Volta, Turing, Ampere, Ada, Hopper, Blackwell) y Apple Metal. El sufijo A7B del nombre del modelo base indica una arquitectura de mezcla de expertos con 7B de parámetros activos sobre 95B totales, por lo que la cuantización a 4,00 bpw busca preservar el rendimiento del modelo completo en un presupuesto de memoria mucho más ajustado.

El repo acumula 133 descargas y 0 likes en el momento de la consulta, con licencia derivada de la licencia open weight del ecosistema Mistral 5.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), inferida del sufijo A7B y del modelo base; detalles de bloques no disponibles |
| Parámetros totales | 95B (según el nombre del modelo base) |
| Parámetros activos | 7B (según el sufijo A7B del nombre) |
| Longitud de contexto | 128k (contexto objetivo usada durante la cuantización) |
| Tipos de cuantización | FITQ 1.0 trellis, 4,00 bits por peso (4.0bpw) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (hereda el modelo base) |
| Formato de pesos | FITQ 1.0 (`.fitq`), hardware-neutral |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de 95B parámetros totales con 7B activos, según el nombre del checkpoint (NemoChonk-Nano-95B-A7B-Preview). El repositorio publicado no contiene información sobre el número de tokens de entrenamiento, la composición del dataset ni la política de ajuste (RLHF, DPO u otras), por lo que esos datos deben consultarse en la model card del modelo original de Mistral.

La contribución del repo es la cuantización: se aplica FITQ 1.0 con cuantización trellis y una tasa efectiva de 4,00 bpw, optimizando la asignación para un presupuesto concreto de 64 GiB de VRAM, contexto de 128k y KV en bf16. El proceso se realizó en la "EPYC2 FITQ Model Factory" (3× Tesla V100 sm_70) con el fork fitq-Volta. La conversión se verifica con `fitq verify PASS` y se acompaña de un fichero SHA256SUMS.txt; la model card indica que el formato es determinista y hardware-neutral, sin necesidad de reconvertir por arquitectura.

## Capacidades

- Generación de texto autorregresiva (pipeline_tag: text-generation).
- Razonamiento y codificación como capacidades esperadas de un modelo MoE de este tamaño; la model card no documenta benchmarks ni capacidades específicas.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas (idiomas "no disponibles").
- No se reportan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en la documentación disponible.

## Casos de uso

- Inferencia local en hardware de 64 GiB: el checkpoint está dimensionado para un presupuesto de 64 GiB de VRAM con KV en bf16 y contexto de 128k, lo que permite servir el modelo en GPUs de gama profesional o workstation (p. ej. RTX 6000 Ada, A100 80 GB) con espacio residual si se ajusta el contexto.
- Despliegue portátil entre arquitecturas: al ser un `.fitq` hardware-neutral, el mismo fichero puede ejecutarse en Volta, Turing, Ampere, Ada, Hopper y Blackwell sin reconversión, simplificando la distribución a clústeres heterogéneos.
- Servicios de texto de contexto largo: la ventana objetivo de 128k permite casos de resumen de documentos extensos, análisis de contratos o registros técnicos, siempre que el hardware sostenga el KV en bf16.
- Evaluación comparativa de cuantización: el checkpoint sirve como referencia para medir el impacto de 4,00 bpw trellis frente al modelo base sin cuantizar en tareas de generación de texto.
- Integración en pipelines de servidor model-serving: puede servirse mediante los motores CUDAXceed (hub o forks por arquitectura) para APIs de generación en producción dentro del presupuesto de memoria indicado.
- Experimentación en entornos con memoria limitada: para equipos con GPUs de 80 GB o menos, este formato reduce el pie de memoria frente al peso completo del modelo de 95B, facilitando prototipado de MoE de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 64 GiB configurados como presupuesto de conversión (checkpoint de 50,49 GB en disco, 4,00 bpw, KV en bf16, contexto objetivo 128k).
- GPU recomendadas: GPUs con al menos 64 GiB de memoria; el ecosistema CUDAXceed soporta NVIDIA sm_61 a sm_121a, con ramas nativas para Volta (V100, Titan V), Turing (T4, Quadro RTX 6000/8000, 2080 Ti), Ampere (A100, CMP 170HX, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada) y Blackwell (B200, RTX PRO 6000, RTX 50, DGX Spark).
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni RTX 5090 (32 GB) con este presupuesto de 64 GiB; solo es viable en configuraciones de consumer si se reduce drásticamente el contexto o se reparten pesos entre varias GPUs, aunque la model card no detalla esa variante.
- Opciones de despliegue: motores CUDAXceed (hub unificado o forks AmpereXceed, VoltaXceed, TuringXceed, AdaXceed, BlackwellXceed) y el runtime Apple Metal citado en la documentación. No se mencionan llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FITQ-4.0bpw (este) | 95B totales / 7B activos | 128k (objetivo de conversión) | FITQ 1.0, 4,00 bpw, hardware-neutral | mistral-5-ecosystem-open-weight-license | 133 descargas, repo de 50,5 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | no disponible en la información suministrada | pesos sin cuantizar del autor original | mistral-5-ecosystem-open-weight-license | modelo upstream en Hugging Face |
| Otros checkpoints cuantizados del mismo base | no disponible | no disponible | no disponible | licencia heredada | no disponible |

No se dispone de datos de modelos comparables alternativos (mismo tamaño o misma tarea) en la información proporcionada, ni de resultados de benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; deben consultarse en la model card del modelo base de Mistral.
- Riesgo de alucinación: inherente a los modelos de generación de texto de esta familia; no se han publicado evaluaciones específicas para este checkpoint cuantizado.
- Impacto de la cuantización: al ser una derivación a 4,00 bpw, puede degradar la precisión frente al modelo base; la información no incluye evaluación de la pérdida de calidad.
- Idiomas no especificados: el repositorio declara idiomas "no disponibles", por lo que no hay garantía documentada de cobertura multilingüe.
- Dependencia de runtime propietario: el formato `.fitq` requiere motores CUDAXceed/fitq, no soportados por runtimes estándar como llama.cpp, Ollama, vLLM o TGI según la documentación disponible; el ecosistema de herramientas es mantenido por un único autor, lo que añade riesgo de continuidad.
- Licencia: el checkpoint hereda la licencia mistral-5-ecosystem-open-weight-license, con restricciones específicas del ecosistema Mistral 5; cualquier uso comercial debe revisar los términos recogidos en LICENSE.md.
- Presupuesto de memoria alto: 64 GiB de VRAM no es factible en consumer GPUs convencionales, y el formato requiere conversión/verificación previa de integridad (SHA256).
- Falta de documentación: el repo no detalla composición de entrenamiento, benchmarks ni latencia, por lo que no se puede validar el rendimiento en producción a partir de la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-4.0bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta de X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Proyecto FITQ original: https://github.com/Morrowmake/fitq
- Especificación del formato FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
