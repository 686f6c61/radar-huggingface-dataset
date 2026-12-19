# ahrazzle/SmolLM2-360M-Siliquant-A16-BlockH4-AdaptZeroCal-4.5bpw

## Resumen

SmolLM2-360M-Siliquant-A16-BlockH4-AdaptZeroCal-4.5bpw es una copia cuantizada del modelo SmolLM2-360M de HuggingFaceTB, publicada por el usuario ahrazzle (Moissanite Labs / Foundation-0). Se trata de un checkpoint de generacion de texto en ingles que comprime 224 capas lineales del modelo base mediante cuantizacion en retícula entera de 16 dimensiones (A_16) protegida con un codigo corrector de errores Extended Hamming [16,11,4], con un presupuesto efectivo de 5,4037 bits por peso y un tamano de checkpoint de 292,9 MiB (307.134.746 bytes).

El elemento diferenciador es su esquema de enrutado adaptativo por capa con cero texto de calibracion: cada una de las 224 capas recibe un bit que decide entre dos esquemas de empaquetado, A_16 con rotacion Hadamard por bloques (97 capas) o A_16 por ejes (127 capas), y esa decision se toma usando unicamente identificadores de token aleatorios uniformes. El resultado es una compresion de 2,9609x sobre los pesos cuantizados (2,3561x total) con una perdida de calidad medida y acotada: perplejidad de 17,178503 en WikiText-2 frente a 16,394834 del modelo en BF16, con un 86,4971 % de acuerdo top-1.

Es relevante ahora porque demuestra que se puede cuantizar a ~4,5 bpw sin corpus de calibracion natural, con kernels PTX de referencia para Ampere sm_86 sin derrame de registros (0 B de spill, 324,1-325,8 GB/s) y con el formato abierto y verificable del proyecto SiliQuant. El modelo esta pensado para evaluacion e investigacion en inferencia cuantizada con transformers, no para chat en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-360M); pesos lineales cuantizados en retícula A_16 con codigo Extended Hamming [16,11,4] |
| Parametros totales | 246.605.340 (metadatos del Hub); 360M nominales del modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Retícula entera A_16 (16 dimensiones), 4,5 bpw nominales, 5,4037 bpw efectivos sobre 224 capas; cocientes empaquetados en 2, 3 o 4 bits; codigo qham11 a 0,6875 bpw; escalas en patrones de bits IEEE-754 exactos; embeddings, lm_head, RMSNorm y sesgos sin cuantizar (BF16) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 (heredada de SmolLM2-360M) |
| Formato de pesos | safetensors con codigo personalizado (custom_code), libreria transformers, 8-bit en tags del Hub |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-360M, un transformer decoder-only de 360M de parametros. Sobre ese checkpoint no se ha realizado un entrenamiento nuevo: se ha aplicado una cuantizacion post-entrenamiento de 224 capas lineales. Cada vector de pesos cuantizado se hace corresponder con un punto de la retícula A_16 = 2Z^16 + C_[16,11,4], de modo que los 11 bits libres de cada grupo de 16 pesos se almacenan con un codigo sistematico Extended Hamming [16,11,4] (qham11, 0,6875 bpw) y las 5 coordenadas de paridad se reconstruyen en lectura. Los cocientes se empaquetan con el ancho de byte minimo que cabe (2, 3 o 4 bits), los valores atipicos poco frecuentes se guardan en listas dispersas CSR (qov_rowptr, qov_col, qov_val) y las escalas de bloque se conservan como patrones de bits IEEE-754 exactos (scales_fp16_bits, colscale_fp32_bits) para evitar truncamientos de mantisa en BF16.

La innovacion principal es el enrutado adaptativo de un bit por capa: 97 capas usan A_16 con rotacion Hadamard por bloques (Block-H4) y 127 capas usan A_16 por ejes con g=32 y use_colscale=False. La seleccion se realiza sin texto natural de calibracion, solo con identificadores de token aleatorios uniformes ("zero-text calibration"), lo que elimina la necesidad de reunir, filtrar o emparejar un corpus de calibracion. El proyecto incluye kernels PTX de referencia para GEMV en Ampere sm_86 que operan en 20-40 registros sin spill a memoria local, alcanzando 324,1-325,8 GB/s (90,6-91,1 % de STREAM Triad) con un consumo de 24,09-36,75 W medido por NVML sobre down_proj de 2048x11008. No se mencionan etapas de RLHF, DPO ni SFT adicionales en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en ingles, con la calidad propia del modelo base de 360M.
- Razonamiento y conocimiento general limitados al tamano del modelo base (no se documentan mejoras sobre SmolLM2-360M).
- Inferencia cuantizada ejecutable con transformers estandar en CPU o CUDA, sin compilacion CUDA personalizada obligatoria.
- Kernels de referencia PTX para GPU Ampere sm_86 y kernels AVX-512 para CPU Intel.
- Calibracion sin texto: no requiere corpus de calibracion para reproducir el checkpoint.
- Verificacion de formato y herramientas de empaquetado disponibles en el repositorio del proyecto.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento explicito, vision ni audio.

## Casos de uso

- Evaluacion de metodos de cuantizacion: el checkpoint sirve como referencia reproducible para comparar retículas A_16, enrutado adaptativo por capa y codigos correctores frente a esquemas como E_8 + H_8, usando las metricas publicadas de KL y perplejidad.
- Investigacion sobre calibracion sin texto: permite estudiar si el enrutado con identificadores de token aleatorios uniformes generaliza frente a calibracion con texto natural, sin necesidad de gestionar un corpus.
- Prototipado de inferencia en CPU: con 292,9 MiB de checkpoint y kernels AVX-512 de referencia, se puede desplegar generacion de texto en equipos sin GPU para pruebas de integracion.
- Despliegue en GPU de gama media o consumer con Ampere sm_86: los kernels GEMV sin spill permiten medir throughput y consumo reales (324-326 GB/s, 24-37 W) en tarjetas como la RTX 3060 o la A10.
- Validacion de pipelines de cuantizacion en CI: el repositorio SiliQuant incluye herramientas de verificacion del formato, utiles para comprobar integridad de pesos, escalas y codigos de paridad en cada build.
- Docencia y experimentacion con codigos correctores aplicados a pesos: el esquema qham11 permite ilustrar la reconstruccion de coordenadas de paridad en lectura sobre un modelo real.
- Analisis de compromiso calidad-compresion: comparar la perplejidad en WikiText-2 (17,178503) y CPython (5,316584) frente al modelo BF16 para decidir presupuestos de bits en proyectos propios.

## Benchmarks y rendimiento

| Metrica | SiliQuant 4,5 bpw | SmolLM2-360M BF16 | Diferencia |
|---|---|---|---|
| WikiText-2 PPL | 17,178503 | 16,394834 | +0,783669 |
| WikiText-2 acuerdo top-1 | 86,4971 % | 100 % (referencia) | -13,5029 pp |
| WikiText-2 KL vs A_16 axis | 0,061608 | 0,065173 (A_16 axis) | -5,47 % |
| WikiText-2 KL vs E_8 + H_8 | 0,061608 | 0,071621 (E_8 + H_8) | -13,98 % |
| CPython PPL | 5,316584 | 5,044993 | +0,271591 |
| CPython acuerdo top-1 | 90,0685 % | 100 % (referencia) | -9,9315 pp |
| CPython KL vs A_16 axis | 0,052364 | 0,056725 (A_16 axis) | -7,69 % |
| Tamano de checkpoint | 292,9 MiB (307.134.746 bytes) | No disponible | Compresion 2,3561x total |
| Bits por peso efectivos | 5,4037 bpw (224 capas) | 16 bpw (BF16) | Compresion 2,9609x en pesos cuantizados |
| Rendimiento GEMV Ampere sm_86 | 324,1-325,8 GB/s (90,6-91,1 % STREAM Triad) | No disponible | 24,09-36,75 W NVML |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 292,9 MiB (0,3 GB de repositorio); con activaciones y buffers de inferencia en BF16 para un modelo de 360M, el consumo cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: el proyecto aporta kernels PTX de referencia para Ampere sm_86 (por ejemplo, RTX 3060, RTX 3090, A10, A100); en CUDA generico funciona mediante transformers sin esos kernels.
- Cabe en GPU consumer: si, en cualquier GPU consumer con al menos ~2 GB de VRAM utilizable; tambien en CPU con kernels AVX-512 de referencia.
- Opciones de despliegue: transformers con custom_code (via Hugging Face), y los kernels PTX/AVX-512 del repositorio Moissanite-Labs/siliquant. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles a nivel de tokens/s; solo se publican cifras de ancho de banda de memoria para los kernels GEMV (324,1-325,8 GB/s) y consumo (24,09-36,75 W) sobre down_proj de 2048x11008.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Calidad documentada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SmolLM2-360M-Siliquant-A16-BlockH4-AdaptZeroCal-4.5bpw | 246.605.340 (360M nominales) | No disponible | safetensors, A_16 + Hamming, 5,4037 bpw efectivos | WikiText-2 PPL 17,178503; CPython PPL 5,316584 | Apache 2.0 | Hugging Face (694 descargas) |
| HuggingFaceTB/SmolLM2-360M (BF16) | 360M | No disponible | safetensors, BF16 | WikiText-2 PPL 16,394834; CPython PPL 5,044993 | Apache 2.0 | Hugging Face |
| Variante A_16 axis-wise (mencionada en la model card) | 360M | No disponible | A_16 axis | WikiText-2 KL 0,065173; CPython KL 0,056725 | Apache 2.0 | Referencia interna del proyecto |
| Variante E_8 + H_8 (mencionada en la model card) | 360M | No disponible | E_8 + H_8 | WikiText-2 KL 0,071621 | Apache 2.0 | Referencia interna del proyecto |

Frente a las dos variantes de cuantizacion citadas en la propia model card, el enrutado adaptativo reduce la KL un 5,47 % respecto a A_16 axis y un 13,98 % respecto a E_8 + H_8 en WikiText-2, y un 7,69 % en CPython frente a A_16 axis. No se dispone de comparativas con otras familias de modelos de 360M en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible: 86,4971 % de acuerdo top-1 en WikiText-2 y 90,0685 % en CPython respecto al modelo BF16; no es una cuantizacion sin perdida.
- Modelo base pequeno: las capacidades generales son las de SmolLM2-360M, con conocimiento y razonamiento limitados; no es adecuado para tareas complejas ni para chat en produccion.
- Solo ingles: la model card declara unicamente el idioma ingles; no hay datos sobre otros idiomas.
- Longitud de contexto no documentada en la informacion proporcionada; debe consultarse la model card de SmolLM2-360M antes de usarlo con entradas largas.
- Riesgo de alucinacion propio de un modelo de 360M, agravado por la cuantizacion.
- Requiere codigo personalizado (custom_code) en transformers; no se documenta compatibilidad con runtimes de inferencia habituales como vLLM, llama.cpp u Ollama.
- Los kernels PTX incluidos son implementaciones de referencia para Ampere sm_86 y AVX-512; en otras arquitecturas se ejecutara la ruta generica de transformers sin esas optimizaciones.
- Licencia Apache 2.0 heredada del modelo base; se deben respetar los terminos de la licencia de SmolLM2-360M enlazada en la model card.
- Orientado a evaluacion e investigacion, no a produccion: la propia model card lo indica explicitamente.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SmolLM2-360M-Siliquant-A16-BlockH4-AdaptZeroCal-4.5bpw
- Coleccion SiliQuant: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub del proyecto: https://github.com/Moissanite-Labs/siliquant
- Modelo base SmolLM2-360M: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Licencia del modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle
