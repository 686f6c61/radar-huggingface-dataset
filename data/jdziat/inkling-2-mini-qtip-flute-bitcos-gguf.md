# jdziat/Inkling-2-Mini-QTIP-FLUTE-BITCOS-GGUF

## Resumen

Inkling-2-Mini es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Thinking Machines, con 26.400 millones de parametros totales y una arquitectura de 24 capas que incorpora un nucleo recurrente de tres pasadas sobre las capas L6–L17 y 128 expertos con enrutamiento top-8. Esta ficha cubre la version cuantizada en GGUF publicada por el usuario jdziat, que ofrece multiples formatos de cuantizacion (Q8_0, Q6_K, Q4_K_XL, Q4_K_M, PolarQuant AllPQ4_1, FLUTE 4-bit, QTIP 2-bit y BITCOS) junto con cabezales de decodificacion especulativa DFlash y EAGLE-3 emparejados.

El modelo base ha sido post-entrenado con SFT y dos oleadas de RLVR (DAPO) verificado por ejecucion, alcanzando segun el autor un 26/26 (100 %) en el master BF16 fusionado. La relevancia actual de estas builds GGUF radica en que permiten ejecutar un MoE de 26,4B en GPU de consumo (desde 12 GB hasta 48 GB segun la variante) con aceleracion por decodificacion especulativa, algo que las builds estandar de llama.cpp no soportan, ya que requieren la arquitectura nativa `inkling2_loop` y kernels especificos implementados en el runtime Newt.

El repositorio ocupa 152,5 GB e incluye todas las variantes de cuantizacion y los cabezales draft. La licencia es Apache 2.0 y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con nucleo recurrente de 3 pasadas (capas L6–L17), 24 capas, 128 expertos top-8 |
| Parametros totales | 26.070.385.152 (~26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor referencia pruebas a 16K de contexto) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_XL, Q4_K_M, PolarQuant AllPQ4_1 (4,125 bpw), FLUTE 4-bit, QTIP 2-bit, BITCOS (~1,48 bpw) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 24 capas con un mecanismo recurrente de tres pasadas sobre el bloque central de capas (L6–L17), 128 expertos con seleccion top-8 y un vocabulario de 32K tokens (segun los cabezales EAGLE-3 emparejados). El post-entrenamiento combina SFT con una componente KL y dos oleadas de RLVR on-policy con verificacion de ejecucion mediante DAPO, lo que el autor reporta como 26/26 (100 %) en el master BF16 fusionado.

Las builds GGUF introducen varias innovaciones tecnicas propias del ecosistema Newt: cuantizacion FLUTE 4-bit para los expertos MoE con Super-Experts top-4, QTIP 2-bit con 4 expertos de alta precision, BITCOS ternario de densidad cero (~1,48 bpw, equivalente bit-exacto a TQ1_58) y PolarQuant AllPQ4_1 con kernels Hadamard de escala unica. Ademas, se emparejan cabezales de decodificacion especulativa DFlash (4 capas y 2 capas, 5 taps) y EAGLE-3 (3 taps) en F16 y Q8_0, con tasas de aceptacion reportadas de ~40 % para DFlash y ~37 % para EAGLE-3.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y resolucion de problemas, con modo de razonamiento segun las etiquetas think mencionadas en la model card.
- Generacion de codigo: el autor reporta 60,91 % en LiveCodeBench v5 (variante FLUTE4) y 55,00 % (variante QTIP2).
- Soporte de tool calling / function calling: 20/20 en la evaluacion de herramientas reportada por el autor.
- Capacidades de agente y razonamiento multi-paso, reforzadas mediante RLVR con verificacion de ejecucion.
- Capacidades multilingues: limitadas al ingles (idioma declarado: en).
- Decodificacion especulativa integrada mediante cabezales DFlash y EAGLE-3 emparejados.
- Nota: estas builds son solo texto; el codificador de vision del modelo base queda excluido.

## Casos de uso

- Generacion de codigo en produccion: con 60,91 % en LiveCodeBench v5 y 94,5 % en HumanEval, el modelo puede integrarse en pipelines de CI/CD para autocompletado, revision de parches y generacion de tests, con tool calling para invocar linters o ejecutar comandos.
- Asistentes de programacion en estaciones de trabajo con GPU de 16–24 GB: las variantes QTIP2 (12,35 GiB de VRAM a 16K) y FLUTE4 (16,59 GiB) caben en RTX 4090 o GPUs de 16 GB, con velocidades de 64,7 y 75,7 t/s respectivamente y hasta 106,8 t/s con DFlash2L en codigo Python.
- Agentes autonomos multi-paso: el entrenamiento con RLVR verificado por ejecucion y el soporte de tool calling (20/20) permiten construir agentes que planifican, ejecutan herramientas y verifican resultados en tareas de codigo y matematicas.
- Atencion al cliente automatizada en ingles: el modelo gestiona conversaciones multi-turno con contexto de al menos 16K tokens y despliegue en servidores con GPUs de 24–48 GB usando Q6_K o Q8_0.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio ofrece variantes del mismo modelo en ocho esquemas de cuantizacion, lo que permite a investigadores medir el impacto de FLUTE, QTIP, BITCOS y PolarQuant sobre el rendimiento en codigo y herramientas.
- Despliegue en hardware de gama media: la variante BITCOS (9,00 GiB, ~11,3 GiB de VRAM) permite ejecutar el modelo en GPUs de 12 GB para tareas de generacion de texto y codigo con menor exigencia de precision.
- Aceleracion de inferencia en entornos con ancho de banda limitado: los cabezales DFlash2L y EAGLE-3 reducen el coste por token en GPUs limitadas por memoria, con incrementos reportados de +20,8 % a +49 % en Python.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card para las variantes cuantizadas (no se dispone de resultados del modelo base BF16 en la informacion proporcionada):

| Variante | LiveCodeBench v5 | HumanEval / HE+ | MBPP / MBPP+ | Coding-26 | Tool | Velocidad RTX 4090 |
|---|---|---|---|---|---|---|
| FLUTE4-SE4-RLVR | 60,91 % | 94,5 % / 88,4 % | 91,5 % / 77,8 % | 25/26 | 20/20 | 75,7 t/s |
| QTIP2-4HP-SE4-RLVR | 55,00 % | 95,1 % / 87,8 % | 90,7 % / 78,0 % | 24/26 | 20/20 | 64,7 t/s |

Rendimiento con decodificacion especulativa en codigo Python (RTX 4090):

| Configuracion | Velocidad | Notas |
|---|---|---|
| FLUTE4 + DFlash2L F16 (`--draft-max 3`) | 106,8 t/s | +49 % sobre base |
| FLUTE4 + DFlash2L Q8_0 (`--draft-max 3`) | 106,4 t/s | mitad de VRAM del draft |
| FLUTE4 + EAGLE-3 Q8_0 (`--draft-max 2`) | 82,8 t/s | 36,8 % de aceptacion |
| QTIP2 + DFlash2L Q8_0 (`--draft-max 3`) | 80,1 t/s | +21 % sobre 66,3 t/s base |
| QTIP2 + EAGLE-3 Q8_0 (`--draft-max 2`) | 73,4 t/s | 37,7 % de aceptacion |

## Requisitos de hardware

- VRAM estimada a 16K de contexto segun variante: Q8_0 ~28,1 GiB; Q6_K ~24,0 GiB; Q4_K_XL ~21,0 GiB; Q4_K_M ~18,4 GiB; AllPQ4_1 ~14,8 GiB; FLUTE4 ~16,59 GiB; QTIP2 ~12,35 GiB; BITCOS ~11,3 GiB.
- GPUs recomendadas: Q8_0/Q6_K para GPUs de 32–48 GB (A100 40/80 GB, H100) o hosts con memoria unificada; FLUTE4 y Q4_K_XL para RTX 4090 (24 GB); QTIP2 y AllPQ4_1 para GPUs de 16 GB; BITCOS para GPUs de 12 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con FLUTE4, Q4_K_XL o Q4_K_M; en GPUs de 16 GB con QTIP2 o AllPQ4_1; en GPUs de 12 GB con BITCOS.
- Opciones de despliegue: exclusivamente el runtime Newt (github.com/jdziat/newt, ultima release), que implementa la arquitectura `inkling2_loop` y los kernels FLUTE 4-bit, QTIP 2-bit, BITCOS, Super-Expert y DFlash. llama.cpp upstream no soporta estos formatos.
- Latencia y throughput: 75,7 t/s (FLUTE4) y 64,7 t/s (QTIP2) en RTX 4090 sin draft; hasta 106,8 t/s con DFlash2L F16 en codigo Python. Los cabezales DFlash2L Q8_0 ocupan 120 MiB y los F16 226 MiB; los EAGLE-3 Q8_0 148 MiB y F16 279 MiB.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (MoE de ~26B con cuantizacion GGUF y decodificacion especulativa). La comparativa interna entre variantes del propio modelo se detalla en las secciones de benchmarks y requisitos de hardware.

## Limitaciones y advertencias

- Solo texto: el codificador de vision del modelo base esta excluido de estas builds GGUF.
- Idioma: unicamente ingles declarado; no hay soporte multilingue verificado.
- Dependencia de runtime: requiere Newt; no funciona con llama.cpp upstream ni con vLLM, Ollama o TGI en sus formatos estandar, lo que limita la portabilidad en produccion.
- Contexto: no se especifica la longitud maxima de contexto del modelo; las cifras de VRAM corresponden a 16K.
- Riesgo de alucinacion: inherente a modelos de lenguaje; el RLVR verificado por ejecucion reduce errores en codigo pero no elimina alucinaciones en texto libre.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; el entrenamiento en ingles puede introducir sesgos culturales anglosajones.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base pertenece a Thinking Machines y las builds son un finetune/cuantizacion de terceros (jdziat); conviene verificar los terminos del modelo base antes de uso comercial.
- Los benchmarks reportados son del autor de las cuantizaciones y no han sido verificados de forma independiente.
- Las cuantizaciones agresivas (QTIP 2-bit, BITCOS) muestran perdidas medibles frente a FLUTE4 (55,00 % vs 60,91 % en LiveCodeBench v5), por lo que la eleccion de variante afecta al rendimiento en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jdziat/Inkling-2-Mini-QTIP-FLUTE-BITCOS-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime Newt (repositorio): https://github.com/jdziat/newt
- Releases de Newt: https://github.com/jdziat/newt/releases
