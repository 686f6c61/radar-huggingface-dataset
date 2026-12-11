# karwin7664/gemma-4-26B-A4B-FITQ-3.25bpw

## Resumen

gemma-4-26B-A4B-FITQ-3.25bpw es un checkpoint cuantizado del modelo google/gemma-4-26B-A4B, publicado por el usuario karwin7664. Se trata de una conversión automática al formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de cuantización de tipo trellis que genera archivos `.fitq` deterministas y neutros respecto al hardware. El objetivo declarado es permitir ejecutar un modelo de 26.540 millones de parámetros con un presupuesto de 8 GiB de VRAM y contexto de 64k, algo imposible en precisión completa en una GPU de consumo.

El checkpoint tiene un tamaño efectivo de 12,12 GB a 3,25 bits por peso (bpw) y se ha verificado con `fitq verify PASS`. Al no caber pesos y caché KV simultáneamente en 8 GiB, el autor indica que está cuantizado para un modo híbrido de offload GPU+CPU/RAM. La conversión se realizó en una máquina EPYC2 con 3 tarjetas Tesla V100 (sm_70) usando un fork público de Volta del runtime FITQ.

Es relevante porque ejemplifica la tendencia a empaquetar modelos grandes en formatos portables que corren en hardware de consumo (RTX 3070, 8 GB), aunque con limitaciones importantes de rendimiento derivadas del offload. El modelo base es multimodal (image-text-to-text) y de arquitectura presumiblemente MoE según el sufijo A4B (parámetros activos de 4B), aunque la model card no detalla la arquitectura interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles. Sufijo A4B sugiere MoE con ~4B parámetros activos |
| Parametros totales | 26,54B (26.540 millones) |
| Parametros activos | ~4B (inferido del nombre A4B; no confirmado en la model card) |
| Longitud de contexto | 64k tokens (objetivo de conversión) |
| Tipos de cuantizacion | FITQ 1.0 trellis quantization a 3,25 bpw; KV en q8; modo híbrido GPU+CPU/RAM offload |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | `.fitq` (formato propietario FITQ 1.0, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card del checkpoint cuantizado no describe la arquitectura interna del modelo base google/gemma-4-26B-A4B más allá de su naturaleza multimodal (pipeline `image-text-to-text`) y del tamaño de 26,54B parámetros. El sufijo A4B del nombre sugiere una arquitectura Mixture of Experts con aproximadamente 4B parámetros activos por token, pero esta información no se confirma explícitamente en la documentación proporcionada. Tampoco se detallan los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica de este checkpoint es el propio esquema FITQ 1.0: una cuantización trellis determinista y neutra respecto al hardware que genera el mismo archivo `.fitq` ejecutable en CUDA sm_70, sm_80, sm_86, sm_89, sm_90, sm_100, sm_120 y Apple Metal sin reconversión por arquitectura. El presupuesto de cuantización se define únicamente por VRAM objetivo (8 GiB), contexto (64k) y dtype de KV (q8). La conversión se realizó con el fork Volta `wjsghk7664/fitq-Volta`, derivado del runtime original `Morrowmake/fitq` bajo licencia Apache-2.0.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), lo que permite tareas de visión-lenguaje.
- Contexto largo de hasta 64k tokens, adecuado para documentos extensos o conversaciones prolongadas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.
- Capacidades de código y matemáticas: no disponibles en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos con imagen: el contexto de 64k permite ingerir informes escaneados o PDFs con figuras y mantener el hilo de razonamiento sobre el contenido visual y textual en una sola pasada.
- Asistente multimodal en estación de trabajo con RTX 3070: el checkpoint está dimensionado para 8 GiB de VRAM, por lo que puede desplegarse en equipos de consumo con offload a RAM para tareas de análisis de capturas, diagramas o documentos.
- Análisis de imágenes técnicas en local: al ser un formato portable y ejecutable en CUDA sm_86, permite prototipar pipelines de visión-lenguaje sin depender de servicios en la nube.
- Evaluación de cuantizaciones trellis: sirve como referencia práctica para investigadores que quieran medir la degradación de calidad de FITQ 3,25 bpw frente al modelo base en tareas multimodales.
- Despliegue en entornos con VRAM limitada y contexto largo: útil para casos donde prima caber en 8 GiB con 64k de contexto sobre la latencia, aceptando el coste del offload híbrido.
- Pruebas de portabilidad de hardware: al ser un archivo `.fitq` neutro, permite validar el mismo checkpoint en Ampere, Ada, Hopper, Blackwell, Volta y Apple Metal sin reconvertir.
- Investigación sobre formatos de cuantización alternativos a GGUF/AWQ: útil para comparar esquemas trellis frente a cuantizaciones lineales en modelos multimodales de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM objetivo de conversión: 8 GiB (referencia RTX 3070, sm_86), con KV en q8.
- El autor advierte que 8 GiB no bastan para mantener pesos y KV simultáneamente: el plan FITQ indica que 26,54B + 65.536 de contexto + 1 usuario requieren 1,48 GiB/card solo de KV, y que incluso a 2 bits harían falta ≥13,26 GiB/card. Por tanto, el checkpoint está pensado para offload híbrido GPU+CPU/RAM.
- GPU compatibles por especificación: CUDA sm_70 (V100), sm_80 (A100), sm_86 (RTX 30), sm_89 (RTX 40), sm_90 (H100), sm_100/sm_120 (Blackwell) y Apple Metal.
- Cabe en GPU de consumo (RTX 3070 8 GB) solo con offload a RAM; el rendimiento dependerá del ancho de banda PCIe y de la RAM del sistema.
- Opciones de despliegue: runtime FITQ (`fitq`), incluido el fork Volta `wjsghk7664/fitq-Volta`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.fitq` no es compatible con ellos de forma nativa.
- Latencia y throughput estimados: no disponibles. El offload híbrido implica penalización de rendimiento no cuantificada en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| karwin7664/gemma-4-26B-A4B-FITQ-3.25bpw | 26,54B (~4B activos) | 64k | `.fitq` 3,25 bpw | apache-2.0 | Cuantización trellis portable, offload GPU+CPU |
| google/gemma-4-26B-A4B (base) | 26,54B (~4B activos) | no disponible | safetensors (presumible) | apache-2.0 | Modelo original sin cuantizar; requiere mucha más VRAM |
| Alternativas GGUF/AWQ de tamaño similar | no disponible | no disponible | GGUF / safetensors | variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre benchmarks ni de otros checkpoints comparables en la documentación facilitada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- El checkpoint no cabe completo en 8 GiB de VRAM: requiere offload a CPU/RAM, lo que reduce throughput y aumenta la latencia de forma no cuantificada.
- La cuantización a 3,25 bpw introduce degradación de calidad respecto al modelo base; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- El formato `.fitq` es propietario y solo se ejecuta con el runtime FITQ; no es compatible con ecosistemas estándar como llama.cpp, vLLM u Ollama.
- No se detallan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas del modelo base en la información disponible.
- La licencia apache-2.0 se hereda del modelo base, pero conviene verificar los términos completos en la model card de google/gemma-4-26B-A4B antes de uso comercial.
- El checkpoint tiene 0 descargas y 0 likes, y fue publicado y actualizado el mismo día (2026-12-11), por lo que no cuenta con validación comunitaria.
- La información sobre arquitectura interna, parámetros activos y capacidades (tool calling, agentes, thinking) no está confirmada en la model card.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/karwin7664/gemma-4-26B-A4B-FITQ-3.25bpw
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Especificación del formato FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Runtime FITQ original: https://github.com/Morrowmake/fitq
- Fork Volta del runtime FITQ: https://github.com/wjsghk7664/fitq-Volta
