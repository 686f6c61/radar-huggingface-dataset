# ahrazzle/SiliGemma-3.0

## Resumen

SiliGemma-3.0 es una distribucion cuantizada de inferencia bare-metal del modelo google/gemma-4-E4B-it, un modelo de lenguaje instruction-tuned con 8.000 millones de parametros totales y 4.500 millones efectivos, 42 capas, vocabulario de 262.144 tokens y hasta 128K de contexto. Lo publica el usuario ahrazzle y utiliza el formato propietario .slgb v4, pensado para ejecutarse en GPUs NVIDIA Ampere (sm_86) mediante un motor propio alojado en el repositorio Moissanite-Labs/siligemma.

El modelo aplica una cuantizacion de dos niveles: 226 capas lineales a 4,5 bits por peso y 118 capas sensibles a 8,5 bits por peso, con bits de paridad SECDED(72,64) en el 100% de las palabras de peso y una rotacion ortogonal Had.16.3 previa al redondeo para controlar valores atipicos. Opcionalmente incorpora compresion de cache KV a 3 bits (3,0625 bpw, 5,22x frente a BF16).

Su relevancia radica en que demuestra una via alternativa de despliegue de modelos grandes en GPUs de consumo con 8 GiB de VRAM, manteniendo una calidad muy cercana al ancla BF16 (WikiText-2 NLL 4,8166 frente a 4,8152; GSM8K 2,3686 frente a 2,3646). No es un modelo compatible con transformers de forma directa: requiere el motor bare-metal del repositorio asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de google/gemma-4-E4B-it, 42 capas (24 generadoras de KV + 18 con KV compartida) |
| Parametros totales | 8.000 millones (8B) |
| Parametros activos | 4.500 millones (4,5B efectivos; modelo MoE) |
| Longitud de contexto | Hasta 128K tokens |
| Tipos de cuantizacion | .slgb v4 de dos niveles: 4,5 bpw (226 lineales) y 8,5 bpw (118 lineales); cache KV opcional a 3 bits (3,0625 bpw) |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | .slgb v4 (archivo gemma4_e4b_farkas_v4.slgb, 3.042.551.676 B / 3,04 GB) |

## Arquitectura y entrenamiento

SiliGemma-3.0 no es un modelo entrenado desde cero, sino una release post-entrenamiento cuantizada de google/gemma-4-E4B-it. La arquitectura subyacente es un transformer con mezcla de expertos (8B totales, 4,5B efectivos) de 42 capas, de las cuales 24 producen cache KV y 18 comparten la cache KV, con un vocabulario de 262.144 tokens y soporte de contexto de hasta 128K tokens.

La innovacion tecnica principal reside en el formato .slgb v4 y su runtime: cuantizacion de dos niveles (4,5 bpw base y 8,5 bpw para capas sensibles, incluidas proyecciones de la ruta de embedding, todas las proyecciones value y output y algunas otras), pre-rotacion ortogonal Had.16.3 por bloque de 16 pesos para dispersar valores atipicos antes del redondeo, y correccion de errores SECDED(72,64) en linea sobre cada palabra de 64 bits de peso (un bit volteado se corrige en registro; dos bits se detectan y se revierte el paso). Ademas, la cache KV puede rotarse con H_16 o H_32 multiplicado por Had.16.3 y almacenarse en 3 bits con una escala pequena, reduciendo el arena de 128K de 4.994,31 MiB (KV BF16) a 3.322,14 MiB. La ejecucion es estatica y sin asignacion dinamica: el arena se dimensiona antes del primer token y existen guardas que rechazan posiciones fuera de rango (pos >= T_ctx_cap) o tokens de inicio incorrectos. Los kernels SASS para sm_86 usan como maximo 48 registros, con 0 B de stack frame, 0 B de memoria local y 0 B de spill.

## Capacidades

- Generacion de texto conversacional en ingles y multilingue.
- Razonamiento y matematicas: el modelo base es instruction-tuned; en GSM8K el ancla BF16 obtiene NLL 2,3646 y la version cuantizada 2,3686.
- Codigo: no se detallan resultados especificos de benchmarks de codigo en la informacion disponible.
- Recuperacion de informacion en contexto largo: 100,00% de Passkey con el modelo cuantizado, gracias a la ventana de 128K tokens.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente evaluado; la model card menciona que la cache KV de 3 bits reduce la paridad multi-paso frente a PyTorch.
- Capacidades multilingues: etiquetado como multilingue, sin lista detallada de idiomas.
- Modo de pensamiento (thinking), vision o audio: no disponible en la informacion proporcionada.
- Ejecucion con cache KV BF16 o comprimida a 3 bits, seleccionable en tiempo de ejecucion.

## Casos de uso

- Evaluacion de esquemas de cuantizacion extrema: investigadores que quieran medir el impacto de 4,5/8,5 bpw con rotacion Hadamard y ECC en la calidad del modelo frente al ancla BF16, usando los resultados de WikiText-2, GSM8K, ARC-Easy y Passkey como referencia.
- Despliegue en GPUs de consumo con 8 GiB: ejecutar un modelo de 8B totales y 128K de contexto en una RTX 3080 Laptop u otra GPU sm_86 con 8 GiB, gracias al arena estatico de 3.322,14 MiB con cache KV de 3 bits.
- Procesamiento de documentos largos: analisis de contratos, informes o codebases completos de hasta 128K tokens con Passkey del 100%, donde la ventana extendida evita trocear el contexto.
- Investigacion en tolerancia a fallos en hardware: el esquema SECDED(72,64) en el 100% de las palabras de peso permite estudiar la deteccion y correccion de bit flips en inferencia, relevante para entornos con radiacion o memoria no ECC.
- Servicio de chat de baja latencia en lote: con B=16 y cache BF16 el motor reporta 458,89 tok/s (72,38 tok/s con B=1), adecuado para prototipos de atencion al cliente o asistentes internos en un unico servidor.
- Banco de pruebas de runtimes alternativos: comparar el motor bare-metal siligemma frente a PyTorch o vLLM en terminos de memoria, throughput y paridad numerica, como paso previo a integrar el formato .slgb en pipelines propios.
- Razonamiento matematico de nivel escolar: la degradacion en GSM8K es de solo 0,0040 de NLL frente al ancla, por lo que sigue siendo valido para tareas de aritmetica y problemas de varios pasos con verificacion humana.

## Benchmarks y rendimiento

| Benchmark | SiliGemma-3.0 (4,5/8,5 bpw) | Ancla BF16 | Delta |
|---|---|---|---|
| WikiText-2 (NLL) | 4,8166 | 4,8152 | +0,0014 |
| GSM8K (NLL) | 2,3686 | 2,3646 | +0,0040 |
| ARC-Easy (accuracy) | 95,31% | 96,88% | -1,57 pp |
| Passkey | 100,00% | no disponible | no disponible |
| WikiText-2 con KV 3 bits (NLL) | 4,8459 (delta +0,0293 sobre BF16 KV) | 4,8152 | +0,0307 |
| GSM8K con KV 3 bits (NLL) | 2,4160 (delta +0,0474 sobre BF16 KV) | 2,3646 | +0,0514 |

Rendimiento medido en RTX 3080 Laptop (sm_86, 8 GiB):

| Configuracion | B=1 | B=16 |
|---|---|---|
| KV BF16 | 72,38 tok/s | 458,89 tok/s |
| KV 3 bits | 68,31 tok/s | 400,10 tok/s |

## Requisitos de hardware

- GPU NVIDIA con arquitectura Ampere y capacidad de computo sm_86 (por ejemplo, RTX 3080 Laptop, RTX 3090, A10, A100 en modo compatible sm_86).
- VRAM minima: 8 GiB. Arena estatico de 4.994,31 MiB para 128K de contexto con cache KV BF16, o 3.322,14 MiB con cache KV de 3 bits.
- Almacenamiento: 3,1 GB para el repositorio completo (pesos .slgb de 3,04 GB mas configuracion, tokenizer y sumas SHA-256).
- No cabe en GPUs consumer anteriores a Ampere (sm_75 o inferior) ni en GPUs AMD, porque el runtime es bare-metal SASS para sm_86.
- Opciones de despliegue: motor bare-metal Moissanite-Labs/siligemma (comando siligemma_v3_bench_sm86 con verificacion de integridad); los pesos pueden descomprimirse para comprobaciones en PyTorch, pero no es un modelo drop-in de transformers.
- Throughput: 72,38 tok/s con B=1 y 458,89 tok/s con B=16 usando KV BF16; 68,31 y 400,10 tok/s con KV de 3 bits.
- Latencia por token no publicada de forma explicita; se puede derivar del throughput (aproximadamente 13,8 ms/token con B=1 y KV BF16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGemma-3.0 | 8B totales / 4,5B efectivos | 128K | .slgb v4 4,5/8,5 bpw + KV 3 bits | Apache 2.0 | Hugging Face + runtime siligemma |
| google/gemma-4-E4B-it | 8B totales / 4,5B efectivos | 128K | BF16 nativo | Apache 2.0 | Hugging Face, transformers |
| Alternativas de 7-8B con cuantizacion GGUF (p. ej. Q4_K_M) | 7-8B | variable | 4-5 bpw | variable segun familia | llama.cpp, Ollama, vLLM |

Frente al modelo base google/gemma-4-E4B-it, SiliGemma-3.0 reduce el peso en disco a 3,04 GB y la VRAM a 3,3-5,0 GiB a cambio de una perdida de calidad pequena (hasta 1,57 puntos en ARC-Easy) y de requerir un runtime especifico sm_86. Frente a cuantizaciones GGUF equivalentes en bits por peso, el punto diferencial es el ECC en linea y la compresion de cache KV a 3 bits, que no suelen ofrecer los formatos GGUF estandar. No se dispone de comparativas publicadas con modelos concretos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo drop-in de transformers: requiere compilar y ejecutar el motor bare-metal de Moissanite-Labs/siligemma.
- Solo funciona en GPUs NVIDIA sm_86 (Ampere); no hay soporte para otras arquitecturas ni para CPU.
- La cuantizacion degrada ARC-Easy de 96,88% a 95,31% y empeora ligeramente WikiText-2 y GSM8K frente al ancla BF16.
- La cache KV de 3 bits anade coste de calidad (WikiText-2 +0,0293, GSM8K +0,0474) y reduce la paridad multi-paso frente a PyTorch.
- Riesgo de alucinacion inherente al modelo base instruction-tuned; no se han publicado evaluaciones de sesgo ni de seguridad en la informacion disponible.
- La lista de idiomas soportados no esta detallada; solo se indica ingles y multilingue.
- El autor del repositorio es un usuario individual (ahrazzle) y el proyecto tiene 223 descargas y 0 likes, por lo que el soporte y la comunidad son limitados.
- La licencia Apache 2.0 del repositorio remite a la licencia de Gemma 4 de Google; conviene revisar NOTICE_UPSTREAM_LICENSE.txt y los terminos de uso del modelo base antes de un despliegue comercial.
- El proyecto se creo y actualizo en 2026; no hay historial publico de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SiliGemma-3.0
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio del runtime: https://github.com/Moissanite-Labs/siligemma
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
