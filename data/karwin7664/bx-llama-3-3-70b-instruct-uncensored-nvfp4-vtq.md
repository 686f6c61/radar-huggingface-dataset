# karwin7664/BX-Llama-3.3-70B-Instruct-Uncensored-NVFP4-VTQ

## Resumen

BX-Llama-3.3-70B-Instruct-Uncensored-NVFP4-VTQ es una cuantización nativa en formato GGUF del modelo huihui-ai/Llama-3.3-70B-Instruct-abliterated, una variante "abliterated" (sin los mecanismos de rechazo habituales) de Llama-3.3-70B-Instruct de Meta. Lo publica el usuario karwin7664 dentro del ecosistema CUDAXceed / BlackwellXceed-Dense, un conjunto de motores de inferencia CUDA orientados a GPUs NVIDIA Blackwell (sm_100a/103a/120a/121a) con soporte para cuantización NVFP4 (FP4 E2M1) y decodificación especulativa.

El modelo está pensado para ejecutarse a velocidad nativa de Tensor Cores en hardware Blackwell, incluyendo una variante híbrida "Win32G" que combina atención/cabeza en NVFP4 con FFN en VTQ_T3 para caber íntegramente en una RTX 5090 de 32 GB. Incluye además un drafter compañero Llama-3.2-1B-Instruct en NVFP4 para decodificación especulativa.

Es relevante ahora porque demuestra una ruta de cuantización extremadamente agresiva (4 bits nativos) sobre un modelo denso de 70B, con verificación de integridad mediante checksums y benchmarks en silicio real publicados por el autor. El repositorio ocupa 70,4 GB y acumula 2107 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama-3.3-70B-Instruct), motor BlackwellXceed-Dense |
| Parametros totales | 70B (según el nombre del modelo base; recuento no verificado en la información disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1) nativo; híbrido Win32G (NVFP4 en atención/cabeza + VTQ_T3 en FFN); VTQ 1.0 GGUF v3 vector/lattice sin calibración |
| Idiomas soportados | No disponibles (la model card menciona generación coherente en inglés y coreano durante la verificación) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantización de Llama-3.3-70B-Instruct-abliterated, un transformer denso de 70B parámetros. La variante "abliterated" se obtiene mediante técnicas de abliteración que eliminan direcciones de activación asociadas al rechazo, reduciendo las negativas del modelo a peticiones. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO adicionales.

La innovación técnica principal reside en la cadena de cuantización: VTQ 1.0, un cuantizador vectorial/lattice GGUF v3 sin calibración, y NVFP4 nativo para Tensor Cores Blackwell. Se incluye un drafter Llama-3.2-1B-Instruct en NVFP4 para decodificación especulativa, con verificación sin pérdida según el autor. El ecosistema CUDAXceed ofrece forks específicos para Ada (sm_89, con puente NVFP4 a FP8 QMMA), Hopper (sm_90a, W4A8-FP8 WGMMA) y Blackwell (sm_100a/103a/120a/121a).

## Capacidades

- Generación de texto y razonamiento general heredados de Llama-3.3-70B-Instruct.
- Generación de código y matemáticas (capacidades estándar de la familia Llama 3.3).
- Modo "uncensored": respuestas sin rechazos gracias a la abliteración del modelo base.
- Decodificación especulativa con drafter Llama-3.2-1B-Instruct en NVFP4.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles en detalle; la verificación menciona inglés y coreano.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de modelos abliterated frente a los originales, comparando tasas de rechazo y calidad de respuesta en tareas controladas.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o narrativa donde los filtros estándar resultan limitantes, aprovechando la ventana de contexto de Llama 3.3 (no confirmada en la ficha).
- Despliegue en GPU Blackwell de consumo: la variante Win32G (27,95 GiB) permite ejecutar un 70B íntegramente en VRAM en una RTX 5090 de 32 GB, útil para prototipado local de alta capacidad.
- Inferencia de baja latencia con decodificación especulativa: el drafter Llama-3.2-1B incluido acelera la generación en entornos donde el throughput es crítico, como demos interactivas o agentes.
- Evaluación de cuantización NVFP4: como referencia práctica para medir la degradación de calidad de FP4 nativo frente a FP16/BF16 en un modelo denso de 70B.
- Pipelines de generación de código en entornos controlados: el modelo base Llama 3.3 es competente en código; la variante sin censura evita bloqueos en dominios técnicos sensibles (seguridad ofensiva, análisis de malware) en entornos de investigación autorizados.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks en silicio real (suite `sparkDash` EN + `sparkDash-KO`, best-of-3) con columnas de configuración, temperatura, throughput (tok/s) y E[tau]. Sin embargo, la información proporcionada se corta tras la primera fila ("Blackwell sm_120a (Win32G"), por lo que no hay cifras completas disponibles.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 36,97 GiB para el GGUF NVFP4 nativo; 27,95 GiB para la variante híbrida Win32G; 671 MiB para el drafter Llama-3.2-1B NVFP4.
- GPUs recomendadas: RTX PRO 6000 96GB, B200, o configuración híbrida PCIe de 32GB para el NVFP4 nativo; 1× RTX 5090 32GB para la variante Win32G.
- Compatibilidad con consumer GPU: sí, la variante Win32G cabe en una RTX 5090 de 32GB al 100% en VRAM.
- Forks de despliegue: BlackwellXceed-Dense (Blackwell nativo), AdaXceed-Dense (RTX 40/L40S/RTX 6000 Ada, puente NVFP4 a FP8), HopperXceed-Dense (H100/H200/GH200, W4A8-FP8), y el hub unificado CUDAXceed para sm_61..sm_121a.
- Otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles en la información proporcionada; el formato es GGUF pero el motor previsto es el ecosistema CUDAXceed.
- Latencia y throughput: datos parciales en la model card (sección de benchmarks truncada); no disponibles cifras completas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Llama-3.3-70B-Uncensored-NVFP4-VTQ | 70B denso | No disponible | GGUF (NVFP4/VTQ) | llama3.3 | Hugging Face, 2107 descargas |
| huihui-ai/Llama-3.3-70B-Instruct-abliterated | 70B denso | No disponible | safetensors | llama3.3 | Hugging Face (modelo base) |
| Llama-3.3-70B-Instruct (Meta) | 70B denso | 128K (estándar de la familia) | safetensors | llama3.3 | Hugging Face / Meta |
| unsloth/Llama-3.2-1B-Instruct | 1B denso | No disponible | safetensors/GGUF | llama3.2 | Hugging Face (drafter incluido) |

No se dispone de comparativas de rendimiento cuantitativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base Llama-3.3-70B-Instruct; la abliteración puede amplificar respuestas sesgadas o inapropiadas al eliminar los mecanismos de rechazo.
- Riesgo de alucinación: estándar en modelos de 70B; la cuantización a 4 bits puede incrementar la degradación en tareas de razonamiento complejo.
- Restricciones de licencia: licencia llama3.3, con las condiciones de uso de la Licencia Comunitaria de Llama 3.3 de Meta; revisar los términos antes de uso comercial.
- Modelo "uncensored": no apto para despliegues de cara al público sin filtros adicionales; el contenido generado puede ser inapropiado.
- Dependencia de hardware: el NVFP4 nativo requiere GPUs Blackwell; en Ada u Hopper se ejecuta mediante puentes (FP8 QMMA / WGMMA) con posible pérdida de precisión o rendimiento.
- Recuento de parámetros no verificado en la información proporcionada; no inferir VRAM a partir del nombre.
- Idiomas soportados no declarados oficialmente; el rendimiento multilingüe fuera de inglés y coreano no está verificado.
- El ecosistema CUDAXceed es de un único autor (wjsghk7664); evaluar madurez y soporte comunitario antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-Llama-3.3-70B-Instruct-Uncensored-NVFP4-VTQ
- Modelo base: https://huggingface.co/huihui-ai/Llama-3.3-70B-Instruct-abliterated
- Drafter: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- CUDAXceed (hub): https://github.com/wjsghk7664/CUDAXceed
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- Setup interactivo GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Plantilla cloud: https://github.com/wjsghk7664/cudaxceed-cloud
