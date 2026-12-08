# florian862-art/Qwen4-35B-A3B-STQ-Basalt

## Resumen

Qwen4-35B-A3B-STQ-Basalt es un empaquetado cuantizado de tipo comunitario del modelo Qwen4-35B-A3B, publicado por el usuario florian862-art en Hugging Face. El modelo base es un transformer de mezcla de expertos (MoE) desarrollado por Alibaba Cloud, con 40 capas, 256 expertos, top-8, aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, y una ventana de contexto nativa de 1.000.000 de tokens. Esta variante aplica una cuantizacion STQ-Trellis PAIR1 (mixed-rate por experto, en pasos de 0,125 bpw) directamente desde los pesos BF16 originales y los injerta sobre el tronco oficial de Basalt, con el objetivo de hacerlo 100 % residente en VRAM en tarjetas de 16 GB y 12 GB sin offload a RAM.

La relevancia de esta ficha radica en que demuestra una via practica para ejecutar un MoE de 35B en GPU de consumo: los 10.240 expertos caben en 8,10 GiB en la variante de 16 GB, con un total de unos 11,61 GiB de VRAM sin cache KV y unos 14,55 GiB con KV int8 y el drafter especulativo DFlash 2 a 256K de contexto. Es, por tanto, un experimento de cuantizacion agresiva orientado a despliegue local, no un modelo nuevo entrenado desde cero.

El autor advierte que se trata de un lanzamiento temprano: el soporte upstream de Basalt para el formato STQ-Trellis de qwen4exp aun no esta fusionado en la rama principal (requiere el PR #1793 y un PR posterior), por lo que el pack se publica para pruebas y verificacion de la comunidad. No esta afiliado ni respaldado por Alibaba Cloud, Qwen, RadixArk ni Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion densa, GDN, QSA y experto compartido; incluye drafter especulativo DFlash 2, MTP y Vision |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | ~3B (top-8 de 256 expertos, 40 capas) |
| Longitud de contexto | 1M nativo en el modelo base; en este pack, 256K en la variante de 16 GB y 32K en la de 12 GB con DFlash 2 (hasta 384K en 16 GB para la variante de 12 GB) |
| Tipos de cuantizacion | STQ-Trellis PAIR1 mixed-rate por experto (2,1215 bpw medio en la variante de 16 GB; 2,0000 bpw en la de 12 GB); tronco dense_i8, head_i8, hc_fp8, PLE IQ4_NL, token embedding Q8_0 |
| Idiomas soportados | Ingles, aleman, chino y multilingue |
| Licencia | Apache-2.0 (cadena Apache-2.0 ininterrumpida desde los pesos base, el tronco Basalt, el drafter DFlash 2 de RadixArk y la clausula de patentes de la seccion 3) |
| Formato de pesos | .basalt (formato propio del motor Basalt); pesos cuantizados STQ-Trellis; tabla PLE IQ4_NL en NVMe o RAM; embedding Q8_0 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y 256 expertos, enrutamiento top-8 y un experto compartido, con unos 35B de parametros totales y unos 3B activos. Incorpora modulos de atencion densa junto con GDN y QSA, y en el ecosistema Basalt se le anaden componentes de vision, MTP (multi-token prediction) y un drafter especulativo DFlash 2. La ventana de contexto nativa es de 1M de tokens.

Esta variante concreta no entrena el modelo: parte de los pesos BF16 puros de Qwen/Qwen4-35B-A3B y aplica una cuantizacion STQ-Trellis PAIR1 con compensacion de error Full-LDLQ y compensacion secuencial por experto del error SwiGLU (parametro cw). La cuantizacion asigna tasas distintas por experto en pasos de 0,125 bpw: los 870 expertos mas calientes y sensibles (mas capas tempranas y tardias) reciben 3,00 bpw (n=48), 2.309 expertos intermedios reciben 2,375/2,50 bpw (n=38/40) y 7.061 expertos frios reciben 1,875/2,00 bpw (n=30/32). El resultado se injerta sobre el tronco oficial jesdga/Qwen4-35B-A3B-Basalt, preservando dense_i8, head_i8, hc_fp8, PLE IQ4_NL, DFlash 2, MTP, Vision y el tokenizador qwen4 nativo de forma bit a bit. No se dispone de informacion sobre el dataset de entrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multilingue en ingles, aleman y chino, con soporte multilingue adicional.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con el modulo Vision preservado del tronco Basalt.
- Razonamiento multi-paso y modo de pensamiento (thinking mode) heredado del modelo base, con etiquetas think.
- Decodificacion especulativa mediante el drafter DFlash 2 y MTP, con tasas de aceptacion reportadas del 71,0 % en conversacion, 92,6 % en estructura y 57,4 % en prosa.
- Razonamiento de multiples saltos sobre contextos largos: se reporta needle-in-a-haystack multi-hop con 153K tokens.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo de 16 GB: el pack de 2,125 bpw permite ejecutar los 10.240 expertos en VRAM con unos 3.430 MiB libres antes del crecimiento de la cache KV, lo que lo hace adecuado para estaciones de trabajo con RTX 5060 Ti o 5070 Ti de 16 GB sin offload a RAM.
- Analisis de documentos largos: la variante de 16 GB mantiene 256K de contexto con KV int8 sin desalojo de expertos, util para resumir o consultar manuales, expedientes o bases de codigo extensas en una sola pasada.
- Razonamiento multi-hop sobre corpus grandes: el modelo completa needle-in-a-haystack multi-hop con 153K tokens a 10.168 tok/s de prefill y 495 tok/s de decode, apropiado para busqueda semantica y preguntas encadenadas sobre repositorios documentales.
- Asistentes conversacionales de baja latencia: con DFlash 2 alcanza 361,4 tok/s en conversacion y 768,7 tok/s en salida estructurada en una GPU de 16 GB, lo que permite interacciones por turnos con respuesta casi instantanea.
- Generacion de salida estructurada: la alta tasa de aceptacion especulativa en modo estructura (92,6 %) y los 768,7 tok/s lo hacen util para generar JSON, SQL o configuraciones en pipelines automatizados.
- Procesamiento multimodal imagen-texto: al conservar el modulo Vision, puede emplearse para descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados y respuesta a preguntas visuales.
- Despliegue en tarjetas de 12 GB: la variante de 2,000 bpw mantiene 32K de contexto con DFlash 2 sin spill en RTX 5070 o 4070 de 12 GB, adecuada para prototipos y entornos de desarrollo con hardware limitado.

## Benchmarks y rendimiento

Los datos disponibles corresponden a mediciones del autor sobre el pack, no a benchmarks academicos estandar. Se presentan tal cual, con la referencia NVFP4 oficial como comparacion.

| Metrica | STQ 2,125 bpw (16 GB) | NVFP4 oficial (referencia) |
|---|---|---|
| Wiki KLD-100 (menor es mejor) | 0,3187 (mediana 0,1442) | 0,0000 (referencia; 0,0721 QS vs BF16) |
| PPL (ln_ratio) | 10,24 (+0,0657) | 9,59 |
| Top-1 | 76,86 % | no disponible |
| Prefill pp16384 (tok/s) | 8.191 | 15.702 |
| Prefill pp65536 (tok/s) | 9.403 | 15.460 |
| Decode conversacion (tok/s) | 361,4 | 335,4 |
| Decode estructura (tok/s) | 768,7 | 725,6 |
| Decode prosa (tok/s) | 257,5 | 262,5 |
| VRAM total con KV int8 y DFlash 2 | ~14,55 GiB a 256K | ~23,33 GiB a 256K |
| Expertos residentes en VRAM | 100 % (10.240/10.240) | 65 % (6,0 GiB de spill a RAM) |

Ademas, el autor reporta identidad bit a bit en decodificacion greedy (64/64 tokens identicos entre --spec 0, mtp y dflash2) y needle-in-a-haystack multi-hop a 153K tokens con 0 desalojos de expertos. No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~11,61 GiB sin cache KV y ~14,55 GiB con KV int8 y DFlash 2 a 256K en la variante de 16 GB; ~11,16 GiB sin KV y ~11,53 GiB con KV int8 a 32K en la variante de 12 GB.
- GPU recomendadas: RTX 5060 Ti 16 GB y RTX 5070 Ti 16 GB para la variante de 16 GB; RTX 5070 12 GB y RTX 4070 12 GB para la de 12 GB. Para la variante NVFP4 de referencia se requieren 24-32 GB.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB y 12 GB con 0 % de spill segun las mediciones del autor.
- Opciones de despliegue: motor Basalt (libreria basalt), con soporte para --kv int8, --max-context, --ple-io ram, --vision dynamic y --spec (mtp, dflash2). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: prefill de 8.191 tok/s a pp16384 y 9.403 tok/s a pp65536 en GPU de 16 GB; decode de 361,4 tok/s en conversacion, 768,7 tok/s en estructura y 257,5 tok/s en prosa.
- Almacenamiento: la tabla PLE IQ4_NL de 10,7 GiB y el embedding Q8_0 de 0,51 GiB permanecen en NVMe o RAM host (0 GiB de VRAM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM minima | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-STQ 2,125 bpw (este pack) | 35B totales / ~3B activos | 256K (16 GB) | ~14,55 GiB con KV int8 | Apache-2.0 | Hugging Face, comunidad |
| Qwen4-35B-A3B-NVFP4 (oficial) | 35B totales / ~3B activos | 256K | ~23,33 GiB con KV int8 | Apache-2.0 | Hugging Face, oficial |
| Qwen4-35B-A3B-STQ 2,000 bpw | 35B totales / ~3B activos | 32K (12 GB) | ~11,53 GiB con KV int8 | Apache-2.0 | Hugging Face, comunidad (en publicacion) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / ~3B activos | 1M | no disponible | Apache-2.0 | Hugging Face, oficial |

No se dispone de datos de benchmarks academicos comparables entre estas variantes en la informacion proporcionada; la comparacion se limita a VRAM, contexto y licencia.

## Limitaciones y advertencias

- Lanzamiento temprano: el soporte upstream de Basalt para STQ-Trellis PAIR1 con qwen4exp aun no esta fusionado en la rama principal (requiere el PR #1793 y un PR posterior), por lo que el pack puede no cargar en versiones estables del motor.
- Cuantizacion agresiva: 2,1215 bpw medio implica perdida de calidad medible (KLD-100 de 0,3187 frente a la referencia NVFP4, PPL de 10,24 frente a 9,59), con mayor riesgo de degradacion en tareas sensibles.
- Riesgo de alucinacion: inherente al modelo base; no se han publicado evaluaciones de factualidad especificas para este pack.
- Sesgos: no disponibles en la informacion proporcionada; se heredan los del modelo base Qwen4-35B-A3B.
- Limitaciones de contexto: la variante de 12 GB queda limitada a 32K con DFlash 2 para mantener 0 % de spill; la de 16 GB llega a 256K, muy por debajo del 1M nativo del modelo base.
- Idiomas: solo se declaran ingles, aleman y chino, con soporte multilingue generico; el rendimiento en castellano no esta verificado.
- Licencia: Apache-2.0 permite uso comercial, pero el autor advierte que el pack es no oficial y no esta respaldado por Alibaba Cloud, Qwen, RadixArk ni Basalt; la cadena de licencias se declara intacta.
- Dependencia de hardware especifico: las metricas de rendimiento se han medido en RTX 5070 Ti 16 GB; el comportamiento en otras GPU puede diferir.
- Formato propietario: los pesos en .basalt no son compatibles con ecosistemas estandar como GGUF o safetensors, lo que limita la portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tronco Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio del motor Basalt (referencia en la model card): jesdga95/basalt, PR #1793 (no se proporciona URL directa en la informacion disponible)
