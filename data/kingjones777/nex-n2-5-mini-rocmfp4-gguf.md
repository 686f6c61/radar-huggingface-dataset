# kingjones777/Nex-N2.5-mini-ROCmFP4-GGUF

## Resumen

Nex-N2.5-mini-ROCmFP4-GGUF es una cuantización en formato GGUF del modelo multimodal nex-agi/Nex-N2.5-mini, publicada por el usuario kingjones777 y optimizada específicamente para GPUs AMD Strix Halo (arquitectura gfx1151, presente en el Ryzen AI Max+ 395 y la Radeon 8060S). El modelo base es un transformer MoE de 40 capas basado en Qwen3.5, con 30 capas de atención lineal Gated DeltaNet y 10 capas de atención completa, 256 expertos enrutados con 8 activos, una ventana de contexto de 262.144 tokens y soporte de texto e imagen.

La relevancia de esta ficha radica en que el autor upstream (nex-agi) no publica versiones GGUF, por lo que esta cuantización cubre un hueco para despliegue local en hardware AMD. El repositorio incluye el proyector de visión y ofrece tres niveles de cuantización de 4 bits (STRIX_LEAN, COHERENT y FAST) con el tensor `output.weight` mantenido en Q6_K, además de builds separados con matriz de importancia (imatrix).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE basado en Qwen3.5: 40 capas (30 Gated DeltaNet de atención lineal + 10 de atención completa) |
| Parametros totales | 34.660.610.688 (metadatos Hub); 35.107.181.936 en BF16 según la model card |
| Parametros activos | 8 de 256 expertos enrutados activos (cifra exacta de parámetros activos no disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | ROCmFP4 (Q4_0_ROCMFP4_FAST, Q4_0_ROCMFP4_STRIX_LEAN, Q4_0_ROCMFP4_COHERENT); `output.weight` en Q6_K; proyector de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Super Roc) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas que combina 30 capas de atención lineal Gated DeltaNet con 10 capas de atención completa, una configuración híbrida típica de la familia Qwen3.5 que reduce el coste computacional en contextos largos. Dispone de 256 expertos enrutados con 8 activos por token, lo que permite un modelo de ~35.000 millones de parámetros con un coste de inferencia mucho menor. La ventana de contexto alcanza 262.144 tokens y el modelo es multimodal texto-imagen.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El `config.json` declara `mtp_num_hidden_layers: 1`, pero el checkpoint no incluye pesos `mtp.*` (el GGUF convertido a BF16 lee 0 tensores `nextn`), por lo que no hay decodificación especulativa disponible en estos archivos. La cuantización ROCmFP4 es un trabajo de terceros (kingjones777) sobre el modelo original, con tres variantes de 4 bits y builds adicionales con matriz de importancia en un repositorio separado.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento (thinking) activable por petición mediante `chat_template_kwargs.enable_thinking`.
- Capacidades multimodales de imagen a texto: el repositorio incluye el proyector de visión (`mmproj-Nex-N2.5-mini-BF16.gguf`).
- Soporte de tool calling / function calling: la model card reporta 7/8 en tool calls requeridos y 7/8 en automáticos.
- Generación de código: se midieron 73,3 tok/s en prompts de código.
- Razonamiento multi-paso y uso en agentes, gracias a la ventana de 262.144 tokens y al modo thinking.
- Capacidades multilingües: no disponible (los idiomas no están declarados en el Hub).
- Caché de prompt: la model card reporta 6.962 tokens cacheados de 6.986 en el segundo turno.

## Casos de uso

- Asistente de código local en estación de trabajo AMD: con 73,3 tok/s de generación de código y soporte de tool calling, el modelo puede integrarse en flujos de autocompletado y refactorización ejecutados íntegramente en una Ryzen AI Max+ 395 sin depender de la nube.
- Análisis de documentos largos: la ventana de 262.144 tokens permite procesar contratos, informes o bases de código completas en una sola pasada, con prefill de ~1.800 tok/s en Strix Halo.
- Atención al cliente multimodal: el proyector de visión incluido permite recibir capturas o imágenes junto con texto en conversaciones multi-turno, con caché de prompt para reducir latencia entre turnos.
- Agentes autónomos con tool calling: el modelo reporta 7/8 en llamadas a herramientas requeridas y automáticas, adecuado para pipelines de agentes que consultan APIs o bases de datos.
- Razonamiento con modo thinking para tareas de análisis: activable por petición, útil para depuración de código, matemáticas o planificación multi-paso donde se prioriza precisión sobre latencia.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con licencia Apache 2.0, encaja en escenarios donde los datos no pueden salir de la infraestructura propia.
- Prototipado de visión por computador con LLM: el pipeline image-text-to-text permite describir imágenes, extraer información de capturas o generar resúmenes visuales sin modelos adicionales.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye métricas de calidad de cuantización y de rendimiento de inferencia medidas en Ryzen AI Max+ 395 (128 GB, ROCm 7.2.4, llama-server):

| Archivo | Tamaño | BPW | KLD vs BF16 | Same top-1 | PPL (× BF16) | TG ROCm | TG Vulkan | PP ROCm |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q4_0-ROCmFP4-STRIX_LEAN | 17,46 GiB | 4,32 | 0,1044 ± 0,0014 | 86,66 % | 6,4740 (×1,0393) | 63,94 | 68,16 | 1158 |
| Q4_0-ROCmFP4-COHERENT | 18,48 GiB | 4,58 | 0,0971 ± 0,0013 | 87,29 % | 6,5617 (×1,0534) | 61,74 | 68,00 | 1187 |
| Q4_0-ROCmFP4-FAST | 17,37 GiB | 4,30 | 0,1088 ± 0,0014 | 86,41 % | 6,5498 (×1,0515) | 63,31 | 68,62 | 1157 |
| BF16 referencia | 64,61 GiB | 16,01 | 0 | 100 % | 6,2290 ± 0,0753 | — | — | — |

Mediciones adicionales en Super Roc 0.20.0 (Ryzen AI Max+ 395, 128 GB, contexto 131.072): carga en 20 s, prompt 1.801,9 tok/s (p1k) y 1.883,0 tok/s (p8k), generación 73,98 tok/s (p1k) y 67,45 tok/s (p8k), visión superada (pass). No hay resultados de benchmarks académicos publicados.

## Requisitos de hardware

- VRAM estimada: 17,37–18,48 GiB para los GGUF de 4 bits (más el proyector de visión BF16); 64,61 GiB para la referencia BF16.
- GPU recomendadas: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, Strix Halo) es el objetivo principal y donde se midieron los rendimientos. Builds de vista previa funcionan en RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- Cabe en GPU de consumo: sí, en GPUs con al menos ~18 GiB de VRAM o en sistemas con memoria unificada como Strix Halo (128 GB). Si la memoria es insuficiente, Super Roc puede mantener capas en memoria del sistema a menor velocidad.
- Opciones de despliegue: Super Roc (motor local para Strix Halo), llama.cpp / llama-server (los archivos son GGUF estándar), Lemonade (configuración documentada en el repositorio).
- Latencia y throughput: ~64–74 tok/s de generación y ~1.158–1.887 tok/s de prefill en Ryzen AI Max+ 395 según archivo y contexto; caché de prompt reduce latencia en turnos sucesivos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nex-N2.5-mini-ROCmFP4-GGUF (esta ficha) | ~34,7–35,1 B (MoE, 8/256 activos) | 262.144 | Apache 2.0 | GGUF en Hugging Face |
| nex-agi/Nex-N2.5-mini (base) | ~35,1 B BF16 | 262.144 | Apache 2.0 | Pesos originales; sin GGUF upstream |
| julianmb/Nex-N2.5-mini-ROCmFP4-GGUF | ~35 B | 262.144 | Apache 2.0 | GGUF alternativo; `output.weight` en Q4_0_ROCMFP4_FAST y sin imatrix |
| kingjones777/Nex-N2.5-mini-ROCmFP4-imatrix-GGUF | ~35 B | 262.144 | Apache 2.0 | GGUF con matriz de importancia (builds separados) |

No se dispone de comparativa con modelos de otros desarrolladores (mismo tamaño o misma tarea) en la información proporcionada.

## Limitaciones y advertencias

- Sin decodificación especulativa: el checkpoint no incluye pesos MTP, aunque el `config.json` declare `mtp_num_hidden_layers: 1`.
- Calidad de cuantización: la pérdida frente a BF16 es medible (KLD ~0,097–0,109; same top-1 ~86–87 %; PPL ×1,04–1,05). Para tareas sensibles a precisión conviene evaluar el tier COHERENT o usar BF16.
- Hardware objetivo restringido: los rendimientos publicados son exclusivos de Strix Halo; en otras GPUs AMD solo hay builds de vista previa sin métricas.
- Sesgos conocidos y riesgo de alucinación: no disponible en la información proporcionada.
- Idiomas soportados: no declarados; no se puede garantizar cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución del modelo base y de los componentes de terceros (ROCmFPX, llama.cpp/ggml).
- Dependencia de un motor específico (Super Roc) para los rendimientos anunciados; con llama-server estándar las cifras pueden variar.
- El repositorio ocupa 58,1 GB porque incluye varias cuantizaciones; descargar solo el archivo GGUF deseado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Nex-N2.5-mini-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/nex-agi/Nex-N2.5-mini
- Build alternativo de terceros: https://huggingface.co/julianmb/Nex-N2.5-mini-ROCmFP4-GGUF
- Builds con imatrix: https://huggingface.co/kingjones777/Nex-N2.5-mini-ROCmFP4-imatrix-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build de vista previa para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
