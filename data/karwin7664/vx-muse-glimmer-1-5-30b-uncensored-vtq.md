# karwin7664/VX-Muse-Glimmer-1.5-30B-Uncensored-VTQ

## Resumen

VX-Muse-Glimmer-1.5-30B-Uncensored-VTQ es un paquete GGUF cuantizado con el formato propietario VTQ 1.0 (Quadpair) del modelo multimodal Muse-Glimmer-1.5-30B en su variante "Uncensored", publicado por el usuario karwin7664 dentro del ecosistema VoltaXceed. El modelo base es una variante abliterada de `meta-models/Muse-Glimmer-1.5-30B`, en la que `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` modificó únicamente 104 matrices (`self_attn.o_proj` y `mlp.down_proj`) para reducir los rechazos de un 99/100 a un 5/100 sin alterar MMLU (87,7 % en ambos casos, con una deriva KL de 0,017).

Su relevancia radica en que el formato VTQ 1.0 está diseńado específicamente para mapearse sobre los Tensor Cores FP16 `m8n8k4` de las GPU Volta (`sm_70`, Tesla V100 de 16 GB y 32 GB). El repositorio incluye las cuantizaciones `All-VTQ_T3P5`, `All-VTQ_T4` y `All-VTQ_T5`, un drafter especulativo oficial DFlash-2 de 5 capas en VTQ_T4 y un `mmproj` de visión de 50 capas, de modo que el conjunto completo (modelo + drafter + ventana KV INT8 de 32K) cabe en una sola V100 de 16 GB sin offload (14,87 de 15,51 GiB con VTQ_T4).

El modelo está orientado a inferencia image-text-to-text en inglés y coreano, con motor de ejecución propio (`voltaxceed-dense`) y variantes compatibles para arquitecturas Turing, Ampere, Ada, Hopper y Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text) con torre de visión de 50 capas y drafter especulativo DFlash-2 de 5 capas |
| Parametros totales | 2.772.159.744 según metadatos del Hub; el nombre del repositorio indica 30B (dato contradictorio, ver limitaciones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K (ventana KV INT8 de 32K mencionada en las verificaciones de VRAM) |
| Tipos de cuantizacion | VTQ 1.0 Quadpair: `All-VTQ_T3P5`, `All-VTQ_T4` (4,125 bpw, 22,31 dB SQNR) y `All-VTQ_T5`; drafter DFlash-2 en VTQ_T4; `mmproj` de visión en VTQ_T5 y VTQ_T4; KV cache INT8 |
| Idiomas soportados | Inglés (en), coreano (ko) y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 con cuantización vectorial/lattice VTQ (librería `voltaxceed-dense`) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer densa con un componente de visión de 50 capas (`50L Vision Tower`). La variante "Uncensored" se obtuvo mediante una intervención quirúrgica sobre 104 matrices concretas (`self_attn.o_proj` y `mlp.down_proj`), manteniendo byte-idénticos el resto de tensores del modelo original: torre de visión, embeddings, `lm_head` y capas de normalización. Según la model card, esta modificación reduce los rechazos de 99/100 a 5/100 manteniendo MMLU en 87,7 % y con una divergencia KL de 0,017, además de preservar la compatibilidad sin pérdidas con el drafter DFlash-2 y el `mmproj` oficiales.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. La innovación técnica destacable del paquete es el formato VTQ 1.0 Quadpair, una cuantización de cuantización vectorial/lattice sin calibración que se mapea directamente sobre los Tensor Cores FP16 `m8n8k4` de Volta (`sm_70`), junto con la decodificación especulativa mediante el drafter DFlash-2 de 5 capas con verificación estrictamente sin pérdidas.

## Capacidades

- Generación de texto en inglés y coreano, con soporte multilingüe adicional.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante la torre de visión de 50 capas incluida en el `mmproj`.
- Modelo "uncensored" / abliterado: reduce drásticamente las respuestas de rechazo en contenido sensible (5/100 frente a 99/100 del original).
- Decodificación especulativa nativa mediante el drafter DFlash-2 en VTQ_T4.
- Inferencia con KV cache cuantizada en INT8 a 32K de contexto.
- Ejecución nativa en Volta `sm_70` (V100 de 16 GB y 32 GB, incluida configuración NVLink TP=2) y en arquitecturas posteriores mediante los forks compatibles del ecosistema VoltaXceed.
- Soporte de tool calling / function calling y capacidades de agente: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un VLM de 30B en infraestructura obsoleta: el paquete permite ejecutar modelo, drafter especulativo y visión completa dentro de una única Tesla V100 de 16 GB con 32K de contexto y 0 % de offload, aprovechando los recursos de centros de datos con GPU Volta que no pueden ejecutar formatos estándar optimizados para Ampere o superiores.
- Servicio de generación imagen-texto de alto rendimiento en placas V100: el motor VoltaXceed-Dense proporciona continuous batching nativo para `sm_70`, de modo que múltiples peticiones concurrentes con imágenes pueden servirse desde el mismo dispositivo sin recurrir a llama.cpp ni a vLLM.
- Investigación sobre seguridad y alineación: la variante abliterada con métricas publicadas (MMLU constante, KL de 0,017) sirve como sujeto de estudio para medir el efecto de la edición de matrices `o_proj` y `down_proj` sobre el comportamiento de rechazo en modelos multimodales.
- Generación de descripciones y análisis de imágenes en inglés y coreano: la combinación del `mmproj` de 50 capas con 32K de contexto permite procesar documentos con varias imágenes y texto largo, por ejemplo extracción de información de capturas, diagramas o páginas escaneadas.
- Aceleración de la latencia en producción mediante decodificación especulativa: el drafter DFlash-2 verificado sin pérdidas permite reducir el tiempo por token en escenarios de chat interactivo, manteniendo exactamente la distribución del modelo objetivo.
- Evaluación y benchmarking de cuantización: los tres niveles VTQ (`T3P5`, `T4`, `T5`) con bpw y SQNR conocidos (4,125 bpw y 22,31 dB para `T4`) permiten estudiar el compromiso entre huella de memoria y calidad en GPUs con Tensor Cores FP16 legacy.
- Integración en pipelines de búsqueda y desarrollo con verificación de integridad: el repositorio incluye `SHA256SUMS.txt` con checksums verificados en hardware físico, lo que facilita despliegues auditables en entornos regulatorios.

## Benchmarks y rendimiento

| Benchmark | Muse-Glimmer-1.5-30B (base) | Muse-Glimmer-1.5-30B-Uncensored | VX-Muse-Glimmer-1.5-30B-Uncensored-VTQ |
|---|---|---|---|
| MMLU | 87,7 % | 87,7 % | No disponible (cuantización derivada del anterior) |
| Tasa de rechazo | 99/100 | 5/100 | No disponible |
| Deriva KL respecto al base | — | 0,017 | No disponible |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: el conjunto `All-VTQ_T4` (4,125 bpw) + drafter DFlash-2 + KV INT8 de 32K ocupa 14,87 de 15,51 GiB en una Tesla V100-SXM2-16GB, con 0 % de offload.
- La configuración `All-VTQ_T3P5` + DFlash-2 + `mmproj` de visión VTQ_T5 completo (50/50 en VRAM) + KV de 32K cabe asimismo en una V100 de 16 GB con 649,5 MiB de VRAM libre.
- GPU recomendadas: Tesla V100 16 GB y 32 GB (objetivo nativo `sm_70`), incluida configuración de dos V100 con NVLink y tensor parallelism TP=2. También son compatibles los forks para Turing (`sm_75`), Ampere (`sm_80/86`), Ada (`sm_89`), Hopper (`sm_90a`) y Blackwell (`sm_100a/103a/120a/121a`).
- GPU de consumo: no se indica compatibilidad con RTX 4090 ni otros modelos consumer en la información disponible; solo se listan los rangos profesionales por arquitectura en la tabla de motores compatibles.
- Opciones de despliegue: motor propio VoltaXceed-Dense (`vxd`) y el hub unificado CUDAXceed con sus forks por arquitectura. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la decodificación especulativa con DFlash-2 está orientada a reducir la latencia por token, pero no se publican cifras concretas.
- Tamaño del repositorio: 48,6 GB, con todos los artefactos GGUF y sus checksums SHA-256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Licencia/Disponibilidad |
|---|---|---|---|---|---|
| VX-Muse-Glimmer-1.5-30B-Uncensored-VTQ | 30B (nombre) / 2,77B (metadatos) | 32K | Texto + imagen | Apache 2.0 | Hugging Face, 6.884 descargas |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | No disponible | Texto + imagen | Apache 2.0 (heredada) | Hugging Face (modelo base directo) |
| meta-models/Muse-Glimmer-1.5-30B | 30B | No disponible | Texto + imagen | No disponible | Hugging Face (modelo original) |

No se dispone de otros modelos comparables de la misma categoría (VLM denso de 30B cuantizado para Volta) en la información proporcionada.

## Limitaciones y advertencias

- Contradicción en el tamaño: el nombre del repositorio indica 30B pero los metadatos del Hub reportan 2.772.159.744 parámetros; conviene verificar el tamaño real antes de dimensionar infraestructura.
- Modelo abliterado: la edición de matrices `o_proj` y `down_proj` está destinada a eliminar rechazos, lo que puede degradar la seguridad de las respuestas y hacer al modelo inadecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación: no se dispone de datos específicos del modelo; como todo VLM, puede generar descripciones inexactas de imágenes.
- Cobertura de idiomas limitada: solo se declaran inglés y coreano, con "multilingüe" como etiqueta genérica sin detalle; no hay garantías de calidad en español.
- Dependencia de hardware y software propietarios: el formato VTQ y el motor VoltaXceed-Dense son herramientas de un ecosistema concreto (CUDAXceed) y no cuentan con soporte declarado en vLLM, llama.cpp u otros motores estándar de la industria.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe revisarse la licencia del modelo base y las dependencias de la toolchain CUDAXceed/VTQ antes de producción.
- No se han publicado benchmarks de calidad tras la cuantización VTQ más allá del SQNR de 22,31 dB para `T4`, por lo que la pérdida de precisión en tareas concretas es desconocida.
- La ficha de modelo original contiene instrucciones dirigidas al lector (banners, enlaces y llamadas a la acción) que no deben interpretarse como recomendaciones técnicas.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-Uncensored-VTQ
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- README en coreano: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-Uncensored-VTQ/blob/main/README.ko.md
- Motor VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork Turing: https://github.com/wjsghk7664/TuringXceed-Dense
- Fork Ampere: https://github.com/wjsghk7664/AmpereXceed-Dense
- Fork Ada: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork Hopper: https://github.com/wjsghk7664/HopperXceed-Dense
- Fork Blackwell: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Herramienta de cuantización VTQ: https://github.com/wjsghk7664/VTQ
- Setup interactivo de GPU y simulador: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Checksums SHA-256: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-Uncensored-VTQ/blob/main/SHA256SUMS.txt
