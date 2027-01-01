# karwin7664/AX-Gemma-4-31B-it-Uncensored-FITQ

## Resumen
AX-Gemma-4-31B-it-Uncensored-FITQ es una cuantización nativa en formato GGUF del modelo llmfan46/gemma-4-31B-it-uncensored-heretic-v1, una variante de Gemma 4 de 31B parámetros en modo instrucción con el filtrado de seguridad reducido (uncensored/heretic). Lo publica el usuario karwin7664 dentro del ecosistema AmpereXceed-Dense / CUDAXceed, un conjunto de motores de inferencia CUDA orientados a GPUs NVIDIA desde Volta hasta Blackwell.

El paquete incluye tanto pesos densos cuantizados con el esquema propietario FITQ (FITQ_T3 y FITQ_T1P5_T4) como un drafter DFlash de 5 capas con bloque 16 para decodificación especulativa, verificado extremo a extremo en GPU física con checksums SHA-256. Por su tamaño resultante (entre 12,05 GiB y 13,75 GiB en los ficheros GGUF principales) es relevante porque permite ejecutar un modelo de 31B en GPUs consumer de 12-16 GB y en GPUs de servidor de 24 GB con decodificación especulativa activa.

Su relevancia también vista desde el punto de vista práctico: ofrece una alternativa sin filtros de contenido sobre la base Gemma 4 31B IT, algo relevante para equipos que necesitan estudiar el comportamiento del modelo o construir aplicaciones donde las políticas por defecto de Gemma bloquean respuestas legítimas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Gemma 4 31B) |
| Parametros totales | 30.697.345.340 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ_T3 (LocalFFN T3 + Attn/GlobFFN T3P5) y FITQ_T1P5_T4 (LocalFFN T1P5 + Attn/GlobFFN/Head T4); drafter DFlash FITQ_T4 |
| Idiomas soportados | no disponibles en la ficha (verificación de generación coherente en inglés y coreano) |
| Licencia | gemma |
| Formato de pesos | GGUF (librería amperexceed-dense; también safetensors en el modelo base) |

## Arquitectura y entrenamiento
El modelo base es Gemma 4 31B IT en una versión "heretic/uncensored" derivada por el usuario llmfan46 sobre el modelo instructivo oficial. No se han publicado en la model card detalles sobre número de tokens de entrenamiento, composición del dataset ni si la adaptación uncensored empleó RLHF, DPO o ablación de direcciones de rechazo. La arquitectura del base es un transformer denso de aproximadamente 30,7 mil millones de parámetros.

La innovación técnica principal de este repositorio es el empaquetado FITQ (FITQ 1.0 / FITQ-128 trellis quantizer), un esquema de cuantización tipo trellis con diferentes precisiones asignadas a sub-bloques (LocalFFN, Attn, GlobFFN y Head). Además, se incluye un drafter DFlash de 5 capas con block-size 16 para decodificación especulativa (verificación lossless), pensado para ejecutarse junto a los pesos principales en GPUs Ampere y superiores mediante los motores CUDAXceed.

## Capacidades
- Generación de texto en inglés y coreano verificada explícitamente (coherencia EN + KO reportada por el autor); otros idiomas no detallados.
- Modo instrucción (IT) heredado de Gemma 4 31B IT.
- Comportamiento "uncensored": se han eliminado o reducido los mecanismos de rechazo, lo que amplía el rango de temas respondidos sin filtros.
- Decodificación especulativa acelerada mediante DFlash 5L con bloque 16 (verificación sin pérdida).
- Ejecución nativa en GPUs NVIDIA desde sm_61 hasta sm_121a a través de CUDAXceed y sus forks (Volta, Turing, Ampere, Ada, Hopper, Blackwell).
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión/audio): no disponibles en la información proporcionada.
- Modo "thinking": no disponible en la información proporcionada.

## Casos de uso
- Investigación sobre alineación y seguridad: comparar respuestas de la variante "uncensored" frente a Gemma 4 31B IT estándar para estudiar mecanismos de rechazo, sesgos y utilidad en temas sensibles.
- Despliegue en GPUs de gama consumer: el fichero FITQ_T3 de 12,05 GiB cabe en una RTX 3060 12 GB con esquema 3-Way Hybrid y en GPUs de 16 GB con carga completa en VRAM, permitiendo servir un modelo de 31B sin infraestructura de centro de datos.
- Servidores de inferencia en A100 o RTX 3090: el fichero FITQ_T1P5_T4 de 13,75 GiB se carga completo en VRAM de 24 GB junto con el drafter DFlash, reduciendo latencia por token gracias a la decodificación especulativa.
- Generación de texto creativo y conversacional sin restricciones por política corporativa de contenido, en entornos internos donde el equipo controla la moderación de salida (por ejemplo, redacción editorial o juegos de rol).
- Integración con endpoints compatibles de Hugging Face para pruebas rápidas de inferencia sin build propio de CUDAXceed.
- Ecosistema de tooling CUDAXceed/AmpereXceed: validación de la cadena de cuantización FITQ y del drafter DFlash en pipelines de investigación sobre cuantización trellis.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona verificación lossless de la decodificación especulativa y coherencia EN+KO, pero no aporta métricas de calidad (MMLU, HumanEval, GSM8K) ni cifras de throughput.

## Requisitos de hardware
- VRAM estimada: 12,05 GiB para `gemma4_31b_it_uncensored_fitq_t3.gguf` (RTX 3060 12 GB con 3-Way Hybrid o GPU de 16 GB en VRAM completa) y 13,75 GiB para `gemma4_31b_it_uncensored_fitq_t1p5_t4.gguf` (RTX 3090 24 GB o A100 con VRAM completa + DFlash).
- El drafter `gemma4_31b_it_dflash_fitq_t4.gguf` (5L, B=16) se añade como peso auxiliar para la decodificación especulativa.
- GPUs recomendadas: RTX 3060 12 GB (mínimo), RTX 3090 / A100 para el T1P5_T4, y cualquier GPU NVIDIA soportada por CUDAXceed según la tabla de forks (Volta V100, Turing T4/2080 Ti, Ada L40S/RTX 40, Hopper H100/H200, Blackwell B200/B300/RTX PRO 6000/RTX 50).
- Cabe en GPU consumer en RTX 3060 12 GB (con esquema híbrido), RTX 3090, RTX 4090 y tarjetas de 16 GB o más.
- Opciones de despliegue: motores del ecosistema CUDAXceed (hub principal y forks por arquitectura), endpoint compatible de Hugging Face, y plantillas 1-Click para Vast.ai y RunPod distribuidas por el autor. No se confirma en la información proporcionada la compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor indica aceleración por decodificación especulativa DFlash pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AX-Gemma-4-31B-it-Uncensored-FITQ | 30,7B | no disponible | gemma | GGUF (FITQ) | Cuantización nativa con drafter DFlash y soporte CUDAXceed |
| llmfan46/gemma-4-31B-it-uncensored-heretic-v1 | ~31B | no disponible | gemma | safetensors (base) | Modelo base sin cuantizar, origen de esta adaptación |
| Gemma 4 31B IT (oficial) | ~31B | no disponible | gemma | safetensors / GGUF | Versión oficial con filtros de seguridad; requisitos de VRAM superiores sin cuantizar |
| z-lab/gemma-4-31B-it-DFlash | no disponible | no disponible | no disponible | no disponible | Drafter de decodificación especulativa usado como componente |

Otros comparables del segmento 30B denso con cuantización GGUF (por ejemplo, series Qwen o Llama de tamaño equivalente) no están referenciados en la información proporcionada y no se compara numéricamente.

## Limitaciones y advertencias
- Es una variante "uncensored": los filtros de seguridad de Gemma están reducidos o eliminados, con el consiguiente riesgo de generar contenido sensible, ofensivo o inseguro. No es adecuada para despliegues orientados al público sin moderación adicional.
- Licencia Gemma: incluye restricciones de uso (Gemma Terms of Use y política de uso prohibido de Google); revisar antes de uso comercial o redistribución.
- Riesgo de alucinación estándar de un modelo de 31B sin verificación factual; no se ha publicado evaluación que lo cuantifique.
- La cuantización FITQ es propietaria del ecosistema CUDAXceed; la información sobre degradación respecto a los pesos originales en safetensors no está detallada.
- Dependencia del tooling CUDAXceed para el máximo aprovechamiento (decodificación especulativa, kernels nativos). No se confirma funcionamiento con runtimes estándar tipo llama.cpp u Ollama.
- Idiomas verificados únicamente inglés y coreano en la model card; soporte del resto de idiomas de Gemma 4 (incluido español) no está confirmado.
- Longitud de contexto no especificada.
- Número de descargas elevado (3.635) pero sin likes, integridad publicada solo mediante SHA-256; conviene verificar checksums antes de usar en producción.
- Tags de infraestructura promocional (Vast.ai, RunPod) en la model card; no constituyen aval de calidad del modelo.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/AX-Gemma-4-31B-it-Uncensored-FITQ
- Modelo base: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1
- Drafter DFlash: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Simulador GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Cloud templates: https://github.com/wjsghk7664/cudaxceed-cloud
