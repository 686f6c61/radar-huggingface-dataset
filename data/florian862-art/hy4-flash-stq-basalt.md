# florian862-art/Hy4-flash-STQ-Basalt

## Resumen

Hy4-flash-STQ-Basalt es un pack de cuantización comunitaria y experimental del modelo multimodal `tencent/Hy4-flash`, publicado por el usuario florian862-art. No se trata de un modelo entrenado desde cero, sino de una repackaging del modelo base de Tencent en formato `.basalt` con cuantización STQ-Trellis `PAIR1` (`n=64`, `4.000 bpw`), aplicada específicamente a las 41 capas MoE con 512 expertos enrutados cada una. El pack conserva bit a bit el resto de componentes: tronco denso, tokenizer, encoder de visión SigLIP2, drafter especulativo DFly2 y la tabla Engram de 4 capas en `F8_E4M3_RAW`.

El objetivo del pack es reducir el peso de los expertos MoE (de BF16 a 4.000 bits por peso) manteniendo una fidelidad razonable respecto al modelo original, medida mediante KLD-100 sobre WikiText-2 (0.1741 de mediana) y Top-1 del 87.05%. El pack completo ocupa 138.59 GiB, de los cuales 69.55 GiB corresponden a los expertos cuantizados, 59.01 GiB a la tabla Engram y unos 10.03 GiB al tronco denso, encoder de visión y drafter.

Es relevante ahora porque permite ejecutar un modelo MoE de gran tamaño en configuraciones de consumo multi-GPU (el autor reporta pruebas en 2× RTX 5070 Ti de 16 GB con 192 GB de RAM), aunque con la advertencia explícita de que el soporte upstream de Basalt para esta combinación (STQ-Trellis `PAIR1` / `# experts v8`) todavía no existe y requiere una rama de motor experimental no fusionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con Latent-MoE de 1536×1536, 41 capas MoE, 512 expertos enrutados (Top-16), residual mHC de 4 streams; encoder de visión SigLIP2; drafter especulativo DFly2; tabla Engram de 4 capas |
| Parámetros totales | No disponible (el pack reporta 148.5B de pesos MoE activos/totales, sin cifra global de parámetros) |
| Parámetros activos | 148.5B en pesos MoE (dato del autor, no desglosado por capa) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Expertos MoE en STQ-Trellis `PAIR1` (`n=64`, `4.000 bpw`); tronco denso en `Q8_0`/`BF16`; tabla Engram en `F8_E4M3_RAW`; KV cache en `fp8` |
| Idiomas soportados | en, zh, de, multilingual |
| Licencia | Tencent Hy License, Version 1.0 (con términos comerciales adicionales en la Sección 10 para negocios MaaS a gran escala) |
| Formato de pesos | `.basalt` (contenedor Basalt); no se distribuyen safetensors ni GGUF en este pack |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4-flash` emplea una arquitectura MoE con 41 capas de mezcla de expertos, cada una con 512 expertos enrutados y un bottleneck Latent-MoE de 1536×1536, con enrutamiento Top-16 y acoplamiento residual mHC de 4 streams. El pack incluye además un encoder de visión SigLIP2 con su proyector, un drafter especulativo DFly2 para decodificación especulativa y una tabla Engram de 4 capas en `F8_E4M3_RAW` de 59.01 GiB.

La cuantización se realizó directamente desde BF16 puro mediante una combinación de Full-LDLQ, compensación `cw` con SwiGLU secuencial Ridge-centered-at-`W` (`clamp=10.0`) y shrinkage bayesiano de expertos fríos (`τ=2048`). La calibración usó un corpus multilingüe de 65K tokens de licencias permisivas (CC0-1.0, MIT, BSD-3), sin texto CC-BY-SA ni GPL. El autor justifica el uso de 4.000 bpw (en lugar de bitrates menores) por la sensibilidad del bottleneck Latent-MoE compacto de Hy4-flash: por debajo de 3.25 bpw se observó degradación rápida del KLD.

## Capacidades

- Generación de texto multilingüe en inglés, chino, alemán y otros idiomas (etiqueta `multilingual`).
- Procesamiento de imagen y texto (`image-text-to-text`) gracias al encoder SigLIP2 preservado.
- Razonamiento y generación de código, con verificaciones en vivo reportadas por el autor en Python.
- Matemáticas, con comprobaciones en vivo reportadas por el autor.
- Decodificación especulativa mediante DFly2 (aceptación reportada de 69.9% en conversación, 98.7% en estructuras, 60.6% en prosa).
- Capacidad MoE con enrutamiento Top-16 sobre 512 expertos por capa.
- No se documenta explícitamente soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Evaluación experimental de cuantización MoE: el pack sirve para estudiar el impacto de STQ-Trellis `PAIR1` a 4.000 bpw sobre un MoE de 512 expertos, comparando KLD y Top-1 frente al BF16 original.
- Investigación en decodificación especulativa: el drafter DFly2 incluido permite medir tasas de aceptación por tipo de contenido (conversación, estructuras, prosa) y su efecto en throughput.
- Despliegue en hardware de consumo multi-GPU: con 2× RTX 5070 Ti de 16 GB y 192 GB de RAM se puede ejecutar el pack en modo `split` con KV en `fp8`, útil para laboratorios con presupuesto limitado.
- Procesamiento imagen-texto en prototipos: el encoder SigLIP2 intacto permite tareas de descripción de imágenes y VQA en entornos de prueba.
- Generación de código asistida en pipelines internos: las verificaciones en vivo reportadas en Python sugieren viabilidad para autocompletado y generación de scripts, siempre en fase de test.
- Experimentación multilingüe (en/zh/de): útil para validar la preservación de capacidades lingüísticas tras la cuantización.
- Benchmarking de motores de inferencia: al requerir una rama experimental de Basalt, sirve para probar el motor y reportar incidencias antes de su fusión upstream.

## Benchmarks y rendimiento

| Métrica | Valor reportado por el autor |
|---|---|
| BF16 KLD-100 (mediana) | 0.1741 (con 0.0241 entre paréntesis, sin aclarar en el texto) |
| BF16 Top-1 | 87.05% |
| WikiText-2 PPL (BF16 referencia: 18.42) | 19.66 |
| Prefill `pp8192` | 1,265.5 tok/s |
| Decode conv (DFly2) | 58.4 tok/s |
| Decode struct (DFly2) | 102.5 tok/s |
| Decode prose (DFly2) | 61.9 tok/s |
| Aceptación DFly2 conv | 69.9% (2.05 tok/pass) |
| Aceptación DFly2 struct | 98.7% (6.25 tok/pass) |
| Aceptación DFly2 prose | 60.6% (1.76 tok/pass) |
| Tamaño total del pack | 138.59 GiB |
| Expertos cuantizados | 69.55 GiB |
| Tabla Engram | 59.01 GiB |
| Tronco denso + visión + drafter | ~10.03 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor reporta ejecución en 2× RTX 5070 Ti de 16 GB (32 GB totales) con modo `split` y KV en `fp8`, con 5,945 de 20,992 slots de expertos residentes en VRAM (28.3%) y 71.2 GiB de arena de expertos en RAM del host.
- RAM del sistema: 192 GB reportados en la configuración de prueba, con `--engram-io direct` para streaming desde SSD.
- GPU recomendadas: no hay recomendaciones oficiales; la configuración validada es 2× RTX 5070 Ti 16 GB. Para evitar el streaming de Engram desde disco probablemente se necesiten GPUs con mucha más VRAM (A100/H100 80 GB), aunque no se documenta.
- ¿Cabe en GPU de consumo? Sí, en configuración multi-GPU de consumo con suficiente RAM del sistema y SSD rápido, según el autor.
- Opciones de despliegue: motor Basalt (rama experimental no fusionada para STQ-Trellis `PAIR1` / `# experts v8`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill `pp8192` de 1,265.5 tok/s y decode entre 58.4 y 102.5 tok/s según tipo de contenido, medidos en la configuración anterior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-STQ-Basalt (este pack) | 148.5B MoE (dato del autor) | No disponible | STQ-Trellis `PAIR1` 4.000 bpw | Tencent Hy License 1.0 | Hugging Face, 0 descargas |
| tencent/Hy4-flash (base) | 148.5B MoE (dato del autor) | No disponible | BF16 | Tencent Hy License 1.0 | Hugging Face |
| Otras cuantizaciones comunitarias de Hy4-flash | No disponible | No disponible | No disponible | Tencent Hy License 1.0 | No disponible en la información |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Estado experimental: el autor indica explícitamente "NOT YET FULLY VALIDATED / TESTING PURPOSES ONLY".
- No soportado por el repositorio upstream de Basalt: requiere una rama de motor experimental no fusionada.
- Validación limitada: solo se ha pasado la puerta automática BF16 WikiText-2 KLD-100 y pruebas de humo en EN/DE/Python; no hay validación multi-dominio, de contexto largo, de visión ni de benchmarks de producción.
- Riesgo de alucinación: no cuantificado en la información disponible; la cuantización a 4.000 bpw introduce una degradación medible (PPL 19.66 frente a 18.42 en BF16).
- Idiomas: solo se declaran en, zh, de y multilingüe; no hay evaluación de otros idiomas.
- Licencia: Tencent Hy License 1.0 con términos comerciales adicionales en la Sección 10 para negocios MaaS a gran escala; revisar antes de uso comercial.
- No afiliado a Tencent, Basalt ni beamivalice/Sushi.
- El pack no incluye safetensors ni GGUF, lo que limita su uso a motores compatibles con `.basalt`.
- La tabla Engram de 59.01 GiB requiere streaming desde SSD, lo que puede introducir latencia adicional según el hardware.

## Enlaces

- Hugging Face del pack: https://huggingface.co/florian862-art/Hy4-flash-STQ-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Licencia en el pack: https://huggingface.co/florian862-art/Hy4-flash-STQ-Basalt/blob/main/LICENSE
- NOTICE del pack: https://huggingface.co/florian862-art/Hy4-flash-STQ-Basalt/blob/main/NOTICE
- Motor Basalt: https://github.com/jesdga95/basalt
- Formato STQ `PAIR1` y codebook trellis (beamivalice/sushi): https://huggingface.co/beamster
- Framework EXL3 Hadamard-128 block-16 LDLQ: https://github.com/turboderp-org/exllamav3
