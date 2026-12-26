# karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.25bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FITQ-3.25bpw es un checkpoint cuantizado del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario karwin7664 mediante el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization) y la librería fitq. El modelo base es un MoE de aproximadamente 95B de parámetros totales con unos 7B activos, orientado a tareas de imagen-texto-a-texto (pipeline image-text-to-text), y esta versión lo comprime a 3,25 bits por peso (41,6 GB en disco) para ejecutarlo con un presupuesto objetivo de 8 GiB de VRAM en GPUs consumer como una RTX 3070 (sm_86).

La relevancia de esta ficha radica en que representa una cuantización agresiva de un modelo grande que, sin compresión, requeriría decenas de GiB de VRAM. El autor declara compatibilidad con GPUs CUDA desde sm_70 en adelante y Metal, y una ventana de contexto objetivo de 256k con KV cache en q8. La licencia heredada del modelo base es mistral-5-ecosystem-open-weight-license, que impone condiciones específicas de uso que deben revisarse antes de cualquier despliegue comercial.

El modelo tiene 78 descargas y 0 likes en el momento de redactar esta ficha, y su publicación es reciente (19 de diciembre de 2026, con actualización el 26 de diciembre de 2026). El autor advierte explícitamente de que el checkpoint no cabe completo en 8 GiB de VRAM, por lo que está cuantizado para ejecución híbrida con offload a CPU/RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura A7B del modelo base); detalles internos no disponibles |
| Parametros totales | 95B (base del modelo; aproximadamente 96,86B según el plan de cuantización del autor) |
| Parametros activos | A7B (aproximadamente 7B, según nomenclatura del modelo base) |
| Longitud de contexto | 256k (objetivo declarado) |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization), 3,25 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | .fitq (FITQ 1.0), con verificación de integridad SHA-256 |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un MoE, según la nomenclatura "Nano-95B-A7B" del identificador, que indica 95B de parámetros totales y aproximadamente 7B activos por token. No se dispone de información detallada en la documentación proporcionada sobre la composición de los expertos, el número de capas, la dimensión de atención ni el esquema de enrutamiento.

El checkpoint aquí descrito no es un entrenamiento nuevo, sino una cuantización del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview. La cuantización employa FITQ 1.0 (Fewest-Instruction Trellis Quantization), un formato declarado por el autor como determinista y hardware-neutral, ejecutable sobre CUDA sm_70+, sm_80+, sm_86, sm_89, sm_90, sm_100, sm_120 y Apple Metal sin reconversión específica por arquitectura. El proceso de conversión y verificación se realizó en "EPYC2 FITQ Model Factory" con verificación de integridad `fitq verify PASS` (SHA-256 registrado en SHA256SUMS.txt).

Según la nota de portabilidad, el presupuesto de 8 GiB de VRAM no permite mantener todos los pesos y la KV cache en GPU simultáneamente: el plan de cuantización indica que ni siquiera 2 bits cabrían en 29,62 GiB/card, por lo que el checkpoint está cuantizado para ejecución híbrida GPU+CPU/RAM offload. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y respuestas multimodales (pipeline image-text-to-text), lo que implica procesamiento de imagen y texto de entrada con salida textual.
- Razonamiento y generación de código: capacidades no verificadas independientemente en la documentación, pero esperables en un modelo de base MoE de 95B; no hay benchmarks disponibles.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible; capacidad no confirmada.
- Capacidades multilingües: no disponible (los idiomas no están listados).
- Capacidad de contexto largo: hasta 256k tokens según el objetivo declarado del checkpoint.
- Capacidad de ejecución con presupuesto reducido de VRAM: 8 GiB objetivo, mediante offload híbrido a CPU/RAM.
- Compatibilidad con formatos y motores de cuantización FITQ 1.0 (CUDAXceed, AmpereXceed, VoltaXceed, TuringXceed, AdaXceed, BlackwellXceed y fitq-Volta).

## Casos de uso

- Razonamiento multimodal con hardware consumer: el checkpoint permite ejecutar un modelo de 95B totales (7B activos) en una RTX 3070 de 8 GiB con offload a CPU/RAM, lo que habilita prototipado de asistencia visual en escritorios de desarrolladores sin GPUs de centro de datos.
- Atención al cliente con contexto largo: el objetivo de 256k tokens permite gestionar conversaciones multi-turno con historiales extensos y documentos de referencia largos, aunque la latencia se verá penalizada por el offload a CPU.
- Análisis de documentos e imágenes en pipelines batch: el pipeline image-text-to-text permite procesar capturas, diagramas o formularios adjuntos a texto, integrándose en flujos de extracción de información sin depender de un único modelo denso de gran tamaño.
- Generación de código asistida en entornos locales: un MoE con 7B activos y 95B totales ofrece una relación capacidad/coste computacional favorable para autocompletado y revisión de código en local, siempre que se verifique empíricamente su rendimiento en esta cuantización de 3,25 bpw.
- Investigación sobre cuantización trellis: el checkpoint sirve como referencia reproducible para estudiar la degradación de calidad de FITQ 1.0 a 3,25 bpw sobre un modelo MoE grande, con verificación SHA-256 incluida para garantizar reproducibilidad.
- Despliegue en infraestructura con GPUs heterogéneas: si el modelo debe servirse en un cluster con A100, V100, RTX 30/40/50, el formato .fitq hardware-neutral evita reconversiones específicas por arquitectura y permite reutilizar el mismo artefacto.
- Asistentes de visión en entornos con restricciones de memoria: el esquema híbrido GPU+CPU posibilita despliegues con menos de 16 GiB de VRAM, útil en portátiles o estaciones de trabajo de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

No hay datos de MMLU, HumanEval, GSM8K, MMMU ni la tarea image-text-to-text evaluada en la documentation proporcionada. El autor incluye verificación de integridad (`fitq verify PASS`) y los parámetros de conversión (3,25 bpw, 8 GiB VRAM objetivo, 256k contexto, KV q8), pero no cifras de calidad tras cuantización.

## Requisitos de hardware

- VRAM estimada: presupuesto objetivo de 8 GiB de VRAM por tarjeta, con KV cache en q8 (1,33 GiB/tarjeta a 262.144 tokens y 1 usuario). El plan de cuantización indica que el modelo completo + KV no cabe en 8 GiB: se requiere offload a CPU/RAM (modo "Auto CPU/RAM offload").
- GPU recomendadas: NVIDIA RTX 3070 8GB (sm_86) es la referencia declarada. Compatible con Ampere (A100/CMP 170HX/RTX 30), Ada (RTX 40/L40S/RTX 6000 Ada), Hopper (H100), Blackwell (B200/RTX PRO 6000/RTX 50/DGX Spark), Volta (V100/Titan V), Turing (Quadro RTX 6000/8000/2080 Ti/T4) y Apple Metal.
- ¿Cabe en consumer GPU?: sí, según el autor con un presupuesto de 8 GiB y offload. El propio autor advierte que "ni siquiera 2 bits necesita >= 29,62 GiB/card" para mantener todo en GPU a 256k de contexto, por lo que en una RTX 3070 de 8 GB se ejecutará parte en GPU y parte en RAM.
- Opciones de despliegue: motores de la familia CUDAXceed (CUDAXceed como hub unificado, AmpereXceed, VoltaXceed, TuringXceed, AdaXceed, BlackwellXceed) y el cuantizador/verificador fitq-Volta. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se espera un rendimiento inferior al de una inferencia 100% en GPU por el offload a CPU/RAM; no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FITQ-3.25bpw (este) | 95B totales, 7B activos | 256k | 3,25 bpw FITQ 1.0 | .fitq | mistral-5-ecosystem-open-weight-license | 41,6 GB, 8 GiB VRAM con offload |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales, 7B activos | no disponible en esta ficha | sin cuantizar | pesos originales del repo base | mistral-5-ecosystem-open-weight-license | Modelo fuente; requiere más VRAM |
| Modelos comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks ni de otros MoE similares en la información proporcionada |

No hay datos de rendimiento cuantitativo para comparar esta cuantización frente a alternativas. La única comparación objetiva disponible es frente al modelo base sin cuantizar (tamaño y huella de VRAM).

## Limitaciones y advertencias

- La cuantización a 3,25 bpw es agresiva; la degradación de calidad frente al modelo base no está cuantificada en la documentación y debe validarse empíricamente en tareas concretas antes de producción.
- El modelo no cabe completo en 8 GiB de VRAM a 256k de contexto: depende de offload a CPU/RAM, con la consiguiente penalización de latencia y throughput que no ha sido medida.
- No se han publicado benchmarks; no hay evidencia de la calidad de la cuantización en tareas image-text-to-text, razonamiento, código o matemáticas.
- Los idiomas soportados no están declarados; no se puede asumir multilingüismo.
- La licencia mistral-5-ecosystem-open-weight-license es "other" y puede imponer restricciones de uso comercial, redistribución o atribución que deben consultarse en LICENSE.md antes de cualquier despliegue.
- Riesgo de alucinación: no cuantificado en la documentación; los modelos cuantizados a bits muy bajos son habitualmente más propensos a errores en dominios sensibles.
- El modelo base es una "Preview": la estabilidad y el soporte a largo plazo del checkpoint dependen del autor original y del autor de la cuantización.
- La cuantización está pensada para el ecosistema CUDAXceed y la lib fitq; no hay garantía de compatibilidad con motores estándar (vLLM, llama.cpp, TGI).
- Sesgos conocidos: no disponibles en la documentación.
- El repositorio tiene un tamaño de 41,6 GB; descargar y verificar (SHA-256) requiere espacio y tiempo considerables.
- El modelo no ha sido evaluado de forma independiente en el momento de esta ficha (78 descargas, 0 likes).

## Enlaces

- Hugging Face (checkpoint): https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.25bpw
- Hugging Face (modelo base): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (CudaXceed): https://x.com/CudaXceed
- Sponsorship: https://github.com/sponsors/wjsghk7664
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- fitq-Volta (cuantizador/verificador): https://github.com/wjsghk7664/fitq-Volta
- Especificación FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Licencia (LICENSE.md en el repositorio del checkpoint): https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.25bpw/blob/main/LICENSE.md
- Sumas SHA-256: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.25bpw/blob/main/SHA256SUMS.txt
