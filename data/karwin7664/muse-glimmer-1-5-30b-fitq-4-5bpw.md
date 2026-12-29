# karwin7664/Muse-Glimmer-1.5-30B-FITQ-4.5bpw

## Resumen

Muse-Glimmer-1.5-30B-FITQ-4.5bpw es una cuantización de punto flotante en formato FITQ 1.0 del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario karwin7664 el 20 de diciembre de 2026. El repositorio ofrece un checkpoint de 18,81 GB con una tasa efectiva de 4,50 bits por peso (bpw), pensado para ejecutarse en tarjetas gráficas con 24 GiB de VRAM, como la NVIDIA GeForce RTX 3090 (sm_86), manteniendo una ventana de contexto de 128k con KV cache cuantizada a q8.

El modelo base pertenece a la familia Muse-Glimmer 1.5, con pipeline image-text-to-text y, por tanto, capacidad de procesar imágenes y texto de entrada para generar texto. El checkpoint emplea la técnica "trellis quantization" de FITQ 1.0 (Fewest-Instruction Trellis Quantization), descrita por su autor como un formato portable a nivel de hardware compatible con CUDA sm_70+, sm_80+ y Apple Metal, mediante el ecosistema de motores CUDAXceed (AmpereXceed, HopperXceed, BlackwellXceed, VoltaXceed, etc.).

Su relevancia radica en el objetivo de validación: mostrar que un modelo de aproximadamente 30B puede caber cómodamente en un presupuesto de 24 GiB con 4,50 bpw y 128k de contexto, algo que normalmente exige cuantizaciones GGUF agresivas o reducir el contexto. Es un caso de estudio sobre formatos de cuantización de nueva generación frente a GGUF estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; se infiere transformer con módulo de visión, no confirmado en la información) |
| Parámetros totales | 2.772.159.744 según metadatos del Hub; la denominación del modelo indica ~30B. Dato no consistente entre ambas fuentes |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128k (objetivo declarado de la conversión) |
| Tipos de cuantización | FITQ 1.0 trellis quantization, 4,50 bpw; KV cache q8 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | FITQ 1.0 (`.fitq`); etiquetado como gguf en tags pero con librería `fitq` |

## Arquitectura y entrenamiento

El checkpoint es una conversión automática del modelo base meta-models/Muse-Glimmer-1.5-30B mediante la "EPYC2 FITQ Model Factory". No se detallan la arquitectura interna del modelo base, su número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO, por lo que estos datos figuran como no disponibles.

La innovación técnica destacable es FITQ 1.0 (Fewest-Instruction Trellis Quantization), un formato de cuantización "hardware-portable" que, según el autor, es determinista y funciona sin cambios entre CUDA sm_70+ (Volta), sm_80+ (Ampere, Ada, Hopper, Blackwell) y Metal (Apple). El repositorio incluye verificación de integridad (`fitq verify PASS`, hash SHA-256 en SHA256SUMS.txt) y una tasa efectiva de 4,50 bpw con un tamaño de 18,81 GB. El formato se ejecuta con los motores CUDAXceed y sus forks por arquitectura (AmpereXceed-Dense, HopperXceed-Dense, etc.), en lugar de con los runners GGUF convencionales.

## Capacidades

- Procesamiento multimodal de entrada imagen + texto y generación de texto (pipeline `image-text-to-text`).
- Conversación multi-turno con ventana de contexto de hasta 128k según el objetivo de la conversión.
- Razonamiento general y comprensión de texto (capacidades heredadas del modelo base, no detalladas específicamente).
- Tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y multi-step reasoning: no confirmado.
- Capacidades multilingües: no disponibles (no se listan idiomas).
- Capacidad especial: cuantización FITQ 1.0 portable entre generaciones de GPU (Volta, Ampere, Ada, Hopper, Blackwell y Metal).
- Modos especiales (thinking, vision estructurada, audio): no disponibles salvo el pipeline image-text-to-text.

## Casos de uso

- Asistente multimodal de bajo coste en una RTX 3090: ejecutar un modelo conversacional image-text-to-text en una única GPU consumer de 24 GiB, aprovechando la cuantización a 4,50 bpw y el KV q8 para no superar el presupuesto de VRAM.
- Análisis de documentos con imágenes: preguntas y respuestas sobre páginas escaneadas, capturas o diagramas con 128k de contexto, adecuado para flujos de extracción de información en lotes.
- Investigación en cuantización de nueva generación: comparar FITQ 1.0 frente a formatos GGUF con la misma tasa de bits, evaluando degradación de calidad en un modelo de 30B con 128k de contexto.
- Despliegue en entornos con hardware heterogéneo: el formato `.fitq` es portable entre GPU Volta, Ampere, Ada, Hopper, Blackwell y Apple Metal, lo que permite el mismo artefacto en estaciones con distintas generaciones de GPU mediante los forks CUDAXceed.
- Prototipado de aplicaciones de descripción de imágenes y captioning en local: pipeline image-text-to-text con un único checkpoint de 18,81 GB sin necesidad de servicio en la nube.
- Base para agentes visuales en pruebas de concepto: razonamiento multi-turno con contexto largo, siempre que se valide de forma empírica el tool calling, que la información disponible no confirma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye verificación de integridad (`fitq verify PASS`) y datos de tamaño/bitrate, pero no métricas de MMLU, HumanEval, GSM8K ni comparativas de calidad frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: ~18,81 GB de pesos + KV cache q8 para 128k de contexto; presupuesto objetivo de 24 GiB.
- GPU recomendada según la model card: NVIDIA GeForce RTX 3090 24 GB (sm_86, Ampere).
- Motores/compatibilidad: CUDAXceed como hub principal, con forks por arquitectura (AmpereXceed-Dense para sm_80/86, VoltaXceed-Dense sm_70, TuringXceed-Dense sm_75, AdaXceed-Dense sm_89, HopperXceed-Dense sm_90a, BlackwellXceed-Dense sm_100a/103a/120a/121a), y soporte Metal en Apple.
- Cabe en GPU consumer: sí, según el autor, con 24 GiB de VRAM; no se garantiza en tarjetas de 16 GiB o inferiores.
- Herramientas de despliegue: `fitq-Volta` como cuantizador/verificador y los motores CUDAXceed; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (dado que el formato es `.fitq`, no GGUF convencional).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Bitrate/tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ-4.5bpw | ~30B (según nombre); 2.772.159.744 según metadatos del Hub | 128k (objetivo) | 4,50 bpw / 18,81 GB | Apache 2.0 | HF, librería `fitq`, 285 descargas |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~30B | no disponible | pesos completos | Apache 2.0 | Hugging Face |
| GGUF equivalentes (~4,5 bpw) de modelos 30B | ~30B | variable | ~18-19 GB | según modelo | llama.cpp / Ollama |

No se dispone de datos de rendimiento comparativo entre este checkpoint y otros de la misma categoría; la única diferencia confirmada es el formato de cuantización y su portabilidad entre arquitecturas CUDA/Metal.

## Limitaciones y advertencias

- Inconsistencia en paralelización de parámetros: el nombre indica 30B pero los metadatos del Hub registran 2.772.159.744 parámetros; conviene verificar las características reales del modelo base antes de usarlo en producción.
- Al ser una cuantización a 4,50 bpw, puede existir degradación de calidad frente a los pesos completos, especialmente en tareas sensibles (matemáticas, código, contexto largo). No hay benchmarks publicados que cuantifiquen esa degradación.
- Riesgo de alucinación: inherente a los modelos generativos y no evaluado específicamente para este checkpoint.
- Idiomas soportados no disponibles; no hay garantía de cobertura multilingüe.
- Requiere el ecosistema CUDAXceed y el formato `.fitq`, con menor adopción y madurez que GGUF/llama.cpp; no está soportado por vLLM, Ollama ni TGI según la información disponible.
- El repositorio es de un autor individual (karwin7664) con 285 descargas y 0 likes; no es un lanzamiento oficial del equipo de meta-models.
- Licencia Apache 2.0 heredada del modelo base; se recomienda revisar la licencia original de meta-models/Muse-Glimmer-1.5-30B por si hubiera condiciones adicionales no reflejadas.
- El modelo base y sus datos de entrenamiento no están documentados en la información disponible, lo que complica la evaluación de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ-4.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta X del autor: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Fork Ampere (sm_80/86): https://github.com/wjsghk7664/AmpereXceed-Dense
- Fork Volta (sm_70): https://github.com/wjsghk7664/VoltaXceed-Dense
- Fork Turing (sm_75): https://github.com/wjsghk7664/TuringXceed-Dense
- Fork Ada (sm_89): https://github.com/wjsghk7664/AdaXceed-Dense
- Fork Hopper (sm_90a): https://github.com/wjsghk7664/HopperXceed-Dense
- Fork Blackwell (sm_100a/103a/120a/121a): https://github.com/wjsghk7664/BlackwellXceed-Dense
- Cuantizador/verificador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Especificación técnica FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Integridad SHA-256: SHA256SUMS.txt en el repositorio
- Licencia: LICENSE en el repositorio
