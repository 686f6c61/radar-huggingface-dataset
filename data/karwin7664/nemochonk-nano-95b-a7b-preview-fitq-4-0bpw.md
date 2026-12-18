# karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-4.0bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FITQ-4.0bpw es un checkpoint cuantizado del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario karwin7664. Se trata de una conversión automática al formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), un formato de cuantización con trellis diseñaado para ser portable entre distintas arquitecturas de hardware sin reconversión por plataforma. El resultado es un archivo de 50,49 GB con una tasa efectiva de 4,00 bits por peso (bpw), pensado para ejecutarse en un presupuesto de 64 GiB de VRAM con KV en bf16 y una ventana de contexto de 128k.

El modelo base, NemoChonk-Nano-95B-A7B-Preview, es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de Mistral AI, con 95B parámetros totales y aproximadamente 7B parámetros activos por token (según la nomenclatura A7B). La cuantización a 4,00 bpw reduce drásticamente el espacio en disco y la VRAM necesaria frente a los pesos en bf16, manteniendo la ventana de 128k y una calidad declarada como "fast" en el proceso de conversión.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 95B en GPUs de gama alta de consumo o profesionales con 64 GiB de VRAM, gracias a la portabilidad del formato FITQ entre CUDA (sm_70/sm_80/sm_86/sm_89/sm_90/sm_100/sm_120) y Apple Metal. Es un checkpoint derivado, con 0 descargas y 0 likes en el momento de la consulta, por lo que debe tratarse como una publicación reciente y poco validada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, según nomenclatura del modelo base (no se detalla en la model card) |
| Parametros totales | 95B (según nombre del modelo base) |
| Parametros activos | ~7B (según nomenclatura A7B del modelo base) |
| Longitud de contexto | 128k |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization), 4,00 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | .fitq (FITQ 1.0), 50,49 GB |

## Arquitectura y entrenamiento

La model card del checkpoint cuantizado no describe la arquitectura interna del modelo base más allá de la nomenclatura MoE (95B totales, ~7B activos). No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se detallan innovaciones técnicas específicas del modelo base.

La innovación destacable de este checkpoint es el formato FITQ 1.0: una cuantización con trellis (Fewest-Instruction Trellis Quantization) que produce checkpoints deterministas y neutrales respecto al hardware. Según la model card, el mismo archivo `.fitq` se ejecuta en runtimes CUDA (sm_80, sm_86, sm_89, sm_90, sm_100, sm_120) y Apple Metal sin reconversión específica por arquitectura; solo el presupuesto de VRAM (64 GiB), el contexto (128k) y el dtype del KV (bf16) determinan la asignación de cuantización. La conversión se realizó en EPYC2 (3× Tesla V100 sm_70) usando el fork público Volta de FITQ, derivado de Morrowmake/fitq (Apache-2.0). La integridad se verificó con `fitq verify PASS` y un SHA-256 publicado en `SHA256SUMS.txt`.

## Capacidades

- Generación de texto en modo texto-a-texto (pipeline `text-generation`).
- Razonamiento y generación de código: capacidades esperables de un modelo MoE de 95B, aunque no se documentan explícitamente en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ventana de contexto de 128k tokens, útil para documentos largos y conversaciones multi-turno extensas.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 128k tokens, manteniendo el historial completo de la interacción sin truncar.
- Generación de código en producción: al ser un MoE de 95B con ~7B activos, ofrece capacidad de generación de código con un coste de cómputo por token reducido, adecuado para integrarse en pipelines de CI/CD o asistentes de código.
- Procesamiento de documentos extensos: la ventana de 128k permite resumir, extraer información y responder preguntas sobre contratos, informes o bases de conocimiento completas en una sola pasada.
- Despliegue en infraestructura con 64 GiB de VRAM: el formato FITQ permite ejecutar el modelo en una única GPU con 64 GiB (por ejemplo, A100 80GB, H100, o configuraciones de consumo con 2× RTX 4090 de 24 GB si el runtime lo soporta), reduciendo costes frente a pesos bf16.
- Investigación y evaluación de cuantización: el checkpoint sirve como caso de estudio para medir el impacto de FITQ 4,00 bpw en la calidad de un MoE de 95B frente al modelo base.
- Portabilidad entre plataformas: al ser un formato hardware-neutral, el mismo archivo puede usarse en entornos CUDA y Apple Metal, útil para equipos que desarrollan en macOS y despliegan en Linux con GPU.
- Agentes conversacionales con memoria larga: la combinación de contexto 128k y bajo coste por token activo facilita agentes que mantienen estado a lo largo de sesiones extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas con el modelo base u otros modelos.

## Requisitos de hardware

- VRAM estimada: 64 GiB según la model card (presupuesto objetivo con KV en bf16 y contexto 128k).
- GPU recomendadas: A100 80GB, H100, o GPUs con al menos 64 GiB de VRAM. El formato es portable entre CUDA sm_70/sm_80/sm_86/sm_89/sm_90/sm_100/sm_120 y Apple Metal.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) de forma individual; requeriría múltiples GPUs o reducir el contexto/presupuesto de VRAM, lo cual no está documentado.
- Opciones de despliegue: runtime FITQ (librería `fitq`), con soporte CUDA y Apple Metal. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FITQ-4.0bpw | 95B totales / ~7B activos | 128k | mistral-5-ecosystem-open-weight-license | Hugging Face (0 descargas) |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Otros MoE de ~95B (p. ej. Mixtral 8x7B, 46,7B totales) | 46,7B totales / ~12,9B activos | 32k | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos en la información proporcionada. La comparativa se limita a parámetros, contexto y licencia; el modelo base y este checkpoint comparten licencia y arquitectura, diferenciándose únicamente en la cuantización.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; al ser un derivado del modelo base, hereda los sesgos de este, que no se documentan.
- Riesgo de alucinación: no cuantificado; la cuantización a 4,00 bpw puede introducir degradación adicional frente a los pesos originales, no evaluada en benchmarks.
- Limitaciones de contexto o idioma: el contexto es de 128k, pero los idiomas soportados no están especificados.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other"; deben revisarse los términos completos en `LICENSE.md` antes de uso comercial. El checkpoint hereda la licencia del modelo base.
- Caveats para producción: el checkpoint tiene 0 descargas y 0 likes, sin validación comunitaria; la calidad de la cuantización "fast" no está verificada con benchmarks; el runtime FITQ es menos maduro que vLLM o llama.cpp; el presupuesto de 64 GiB de VRAM limita el despliegue a GPUs de gama alta o configuraciones multi-GPU no documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-4.0bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Especificación FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ (Morrowmake): https://github.com/Morrowmake/fitq
- Fork Volta de FITQ: https://github.com/wjsghk7664/fitq-Volta
- Licencia (LICENSE.md): https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-4.0bpw/blob/main/LICENSE.md
- Sumas SHA-256: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-4.0bpw/blob/main/SHA256SUMS.txt
