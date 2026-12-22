# ahrazzle/SmolLM2-360M-Siliquant-A16-BlockH4-AdaptZeroCal-4.5bpw

## Resumen

SmolLM2-360M-Siliquant-A16-BlockH4-AdaptZeroCal-4.5bpw es un checkpoint cuantizado de SmolLM2-360M, un modelo de generacion de texto en ingles de 360 millones de parametros desarrollado originalmente por Hugging Face. La version aqui descrita ha sido producida por Moissanite Labs (bajo el alias ahrazzle) mediante una tecnica propia de cuantizacion en red (lattice quantization) sobre una red entera de 16 dimensiones denominada A_16, protegida con un codigo corrector de errores Extended Hamming [16,11,4].

El checkpoint comprime 224 capas lineales a una media efectiva de 5,4037 bits por peso (etiquetado comercialmente como 4.5 bpw), reduciendo el almacenamiento a 292,9 MiB con una compresion total de 2,3561x. Su rasgo mas distintivo es la calibracion "zero-text": el enrutado adaptativo por capa (97 capas a A_16 Block-H4 y 127 capas a A_16 axis-wise) se decide usando unicamente IDs de token aleatorios uniformes, sin corpus de calibracion en lenguaje natural.

Es relevante como iteracion de investigacion reproducible sobre formatos de cuantizacion extrema para modelos pequenos, con perdida de calidad medida y acotada (perplejidad WikiText-2 de 17,178503 frente a 16,394834 en BF16, con 86,4971% de acuerdo top-1). No esta pensado para chat en produccion, sino para evaluacion de tecnicas de cuantizacion e inferencia comprimida con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M), con 224 capas lineales cuantizadas en red A_16 |
| Parametros totales | 246.605.340 (metadatos del Hub); checkpoint de 307.134.746 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de SmolLM2-360M) |
| Tipos de cuantizacion | Lattice A_16 = 2Z^16 + C_[16,11,4]; Extended Hamming [16,11,4] (qham11, 0,6875 bpw); cocientes empaquetados en 2, 3 o 4 bits; escalas en IEEE-754 exacto; media efectiva 5,4037 bpw sobre 224 capas |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | Apache 2.0 (heredada de SmolLM2-360M) |
| Formato de pesos | safetensors, con codigo personalizado (`custom_code`) para transformers |
| Tamano del repositorio | 0,3 GB |
| Enrutado adaptativo | 1 bit por capa: 97 capas A_16 Block-H4, 127 capas A_16 axis-wise (g=32, use_colscale=False) |
| Calibracion | Zero-text: solo IDs de token aleatorios uniformes |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-360M, un transformer decoder-only de 360 millones de parametros entrenado por Hugging Face. Sobre esa base, Moissanite Labs aplica una cuantizacion post-entrenamiento en red: cada vector de pesos de grupo se aproxima a un punto de la red entera A_16, definida como 2Z^16 mas el codigo C_[16,11,4]. Los 11 bits libres de cada bloque se almacenan con un codigo Extended Hamming [16,11,4] sistematico (qham11), de modo que las cinco coordenadas de paridad {0, 1, 2, 4, 8} se reconstruyen en lectura.

La innovacion principal es el enrutado adaptativo de un bit por capa, que elige entre dos esquemas de empaquetado: A_16 con rotacion Hadamard por bloques (Block-H4) o A_16 por ejes. Esa decision se toma sin texto de calibracion real, solo con IDs de token aleatorios uniformes, lo que elimina la dependencia de un corpus de calibracion. El empaquetado de cocientes usa el ancho de byte minimo (2, 3 o 4 bits), los valores atipicos se guardan en listas dispersas CSR (qov_rowptr, qov_col, qov_val) y las escalas de bloque se conservan como patrones de bits IEEE-754 exactos para no truncar mantisas. El autor reporta kernels PTX de referencia para Ampere sm_86 (GEMV de 20 a 40 registros, 0 bytes de spill, 324,1 a 325,8 GB/s, 90,6 a 91,1% de STREAM Triad, 24,09 a 36,75 W NVML sobre down_proj 2048x11008) y kernels AVX-512 para CPU Intel.

## Capacidades

- Generacion de texto autoregresiva en ingles, con las capacidades propias del modelo base SmolLM2-360M.
- Inferencia cuantizada mediante transformers con codigo personalizado incluido en el repositorio.
- Ejecucion en CPU y CUDA sin necesidad de compilar CUDA personalizado; los kernels PTX y AVX-512 incluidos son implementaciones de referencia.
- Compresion de pesos con escalas exactas y reconstruccion de paridad en lectura, sin perdida de mantisa en las escalas.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Soporte multilingue limitado al ingles segun los metadatos de la model card.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion en red: el checkpoint sirve como referencia reproducible para comparar A_16 Block-H4 frente a A_16 axis-wise y E_8 + H_8 midiendo KL y perplejidad sobre WikiText-2 y CPython.
- Investigacion sobre calibracion sin texto: permite estudiar el impacto de enrutar capas con IDs de token aleatorios frente a calibracion con corpus real, sin necesidad de recopilar ni gestionar datos de calibracion.
- Inferencia en entornos con memoria muy limitada: con 292,9 MiB de checkpoint, el modelo cabe en dispositivos de borde, contenedores pequenos o CPU sin GPU dedicada, usando transformers estandar.
- Pruebas de rendimiento de kernels GEMV: los kernels PTX de referencia para Ampere sm_86 y AVX-512 permiten validar implementaciones propias de decodificacion de pesos en red y medir ancho de banda efectivo.
- Validacion de formatos de empaquetado: los cocientes en 2, 3 o 4 bits, las listas CSR de atipicos y las escalas IEEE-754 exactas sirven para probar herramientas de serializacion y verificacion del repositorio Moissanite-Labs/quant.
- Docencia y prototipado de modelos pequenos: util para demostrar el compromiso entre tamano, perplejidad y acuerdo top-1 en un modelo de 360M ejecutable en portatil.
- Generacion de texto en ingles para tareas auxiliares de bajo coste (etiquetado, completado corto) donde la perdida de calidad del 13,5% en perplejidad WikiText-2 sea aceptable.

## Benchmarks y rendimiento

| Metrica | Cuantizado (A16-BlockH4-AdaptZeroCal) | BF16 (SmolLM2-360M) | Diferencia |
|---|---|---|---|
| Perplejidad WikiText-2 | 17,178503 | 16,394834 | +0,783669 |
| Acuerdo top-1 WikiText-2 | 86,4971% | referencia | -13,5029 pp |
| Perplejidad CPython | 5,316584 | 5,044993 | +0,271591 |
| Acuerdo top-1 CPython | 90,0685% | referencia | -9,9315 pp |
| KL WikiText-2 vs A_16 axis | 0,061608 (vs 0,065173) | - | -5,47% |
| KL WikiText-2 vs E_8 + H_8 | 0,061608 (vs 0,071621) | - | -13,98% |
| KL CPython vs A_16 axis | 0,052364 (vs 0,056725) | - | -7,69% |

Rendimiento de kernels reportado por el autor: GEMV PTX para Ampere sm_86 con 20 a 40 registros y 0 bytes de spill, 324,1 a 325,8 GB/s (90,6 a 91,1% de STREAM Triad), consumo de 24,09 a 36,75 W NVML sobre down_proj 2048x11008.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB para los pesos en el formato cuantizado; con activaciones y cache KV, el consumo total es inferior a 1 GB en contextos cortos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor proporciona kernels PTX de referencia para Ampere sm_86 (por ejemplo, RTX 30xx, A10, A100).
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, etc.) y tambien en CPU con AVX-512.
- Opciones de despliegue: transformers con `trust_remote_code=True` (formato nativo del repositorio); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato de cuantizacion es propietario y requiere el codigo personalizado.
- Latencia y throughput: no disponibles de forma agregada; el autor reporta 324,1 a 325,8 GB/s en los kernels GEMV de referencia sobre down_proj, lo que sugiere velocidad limitada por ancho de banda de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SmolLM2-360M-Siliquant-A16-BlockH4-AdaptZeroCal-4.5bpw | 246,6M (307,1 MB en disco) | No disponible | Apache 2.0 | Hugging Face, transformers con custom_code | Cuantizacion en red A_16, calibracion zero-text, 5,4037 bpw |
| SmolLM2-360M (BF16) | 360M | No disponible | Apache 2.0 | Hugging Face, transformers | Modelo base sin cuantizar; PPL WikiText-2 16,394834 |
| SmolLM2-360M-A16-BlockH4-AdaptZeroCal-4.5bpw-mlabs | 360M | No disponible | Apache 2.0 | Hugging Face (enlace en la model card) | Variante de la misma familia; no se detallan diferencias numericas en la informacion disponible |
| SmolLM2-135M | 135M | No disponible | Apache 2.0 | Hugging Face | Alternativa mas pequena de la misma familia; no se comparan metricas en la informacion |

## Limitaciones y advertencias

- Perdida de calidad medible: la perplejidad WikiText-2 sube de 16,394834 a 17,178503 y el acuerdo top-1 baja al 86,4971%; en codigo CPython el acuerdo top-1 es del 90,0685%. No es equivalente al modelo BF16.
- El autor la etiqueta explicitamente como "research iteration": checkpoint conservado para reproducibilidad, no destinado a chat en produccion.
- Solo ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion inherente a un modelo base de 360M sin ajuste instructivo; no se documenta RLHF, DPO ni alineamiento.
- El formato de cuantizacion es propietario y requiere `custom_code` de transformers; no es compatible con ecosistemas estandar como llama.cpp, Ollama o vLLM.
- Los kernels PTX y AVX-512 incluidos son implementaciones de referencia; el autor no garantiza su comportamiento fuera de Ampere sm_86 e Intel con AVX-512.
- La licencia Apache 2.0 se hereda de SmolLM2-360M, pero conviene verificar los terminos del modelo base antes de uso comercial.
- El etiquetado "4.5bpw" del nombre no coincide con la media efectiva reportada de 5,4037 bpw sobre 224 capas; hay que tenerlo en cuenta al comparar tamanos.
- No se documentan sesgos especificos, pero al derivar de un modelo pequeno en ingles es esperable sesgo linguistico y cultural hacia ese idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SmolLM2-360M-Siliquant-A16-BlockH4-AdaptZeroCal-4.5bpw
- Variante relacionada: https://huggingface.co/ahrazzle/SmolLM2-360M-A16-BlockH4-AdaptZeroCal-4.5bpw-mlabs
- Coleccion del autor: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Repositorio de cuantizacion: https://github.com/Moissanite-Labs/quant
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Licencia del modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M/blob/main/LICENSE
