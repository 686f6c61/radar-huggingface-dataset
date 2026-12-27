# lavendercomputing/Holo4-35B-A3B-Heretic-GSQ-RCO-GGUF

## Resumen

Holo4-35B-A3B es un modelo de vision-lenguaje de tipo mezcla de expertos (MoE) desarrollado por Hcompany, orientado a Computer Use: recibe capturas de pantalla y emite clics, escritura y llamadas a herramientas dentro de un arnes de agente. Esta ficha corresponde a la variante publicada por lavendercomputing, una cuantizacion GGUF de precision mixta por tensor construida sobre una version "abliterated" (sin censura) del modelo original, generada con la herramienta Heretic.

La relevancia de esta publicacion concreta reside en su metodo de cuantizacion: en lugar de una escalera heuristico fija (Q4_K_M estandar, IQ4_XS, etc.), el archivo Q4_K_M principal asigna un tipo GGML distinto a cada uno de los 432 tensores cuantizables del modelo, elegido mediante una busqueda de perdida de tarea (GSQ-RCO) bajo un presupuesto exacto de 4,8 bits por peso. El resultado es un GGUF de 19,32 GiB (4,78 bpw) ejecutable en llama.cpp.

Segun los metadatos del Hub, el modelo cuenta con 34.660.610.688 parametros de pesos completos, una longitud de contexto declarada de 262.144 tokens y un vocabulario de 248.320 tokens. La licencia es Apache-2.0 tanto para esta variante como para la base Qwen subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida: 40 bloques (30 de atencion lineal y 10 de atencion completa), 256 expertos enrutados por bloque, 8 activos por token, mas expertos compartidos |
| Parametros totales | 34.660.610.688 |
| Parametros activos | A3B (aproximadamente 3.000 millones activos por token, segun la nomenclatura del autor) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF: Q4_K_M (GSQ-RCO, 4,78 bpw), IQ4_XS (4,00 bpw), IQ3_S (3,51 bpw), IQ3_XXS (3,01 bpw), IQ2_S (2,50 bpw), IQ2_XXS (2,34 bpw); cabezal MTP en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el proyector de vision se distribuye por separado como mmproj.f16.gguf |

## Arquitectura y entrenamiento

El modelo base es Hcompany/Holo4-35B-A3B, que sigue la arquitectura Qwen3.6 MoE: 40 bloques con una proporcion 30:10 de atencion lineal (estilo SSM/hibrida) frente a atencion completa. Cada bloque dispone de 256 expertos enrutados de los que se activan 8 por token, ademas de expertos compartidos. El vocabulario alcanza los 248.320 tokens y la ventana de contexto declarada es de 262.144 tokens. Incluye un cabezal MTP (multi-token prediction) destinado a decodificacion especulativa.

La variante aqui publicada ha sido sometida a una ablacion de la direccion de rechazo mediante Heretic, un procedimiento de abliteracion sin entrenamiento que estima la direccion de rechazo y la proyecta fuera de determinadas matrices de pesos bajo una cota de divergencia KL. Segun la model card, no interviene ningun afinado adicional y la ablacion la realizo jduraes, que solo publico un GGUF en Q6_K; no existe un maestro BF16 publico de la version Heretic.

La cuantizacion GSQ-RCO parte de ese Q6_K y queda, por tanto, a una generacion de cuantizacion del BF16 original (BF16 -> Q6_K -> Q4_K_M). El proceso evalua 20 tipos GGML entre Q1_0 y Q6_K para cada tensor, refinados con 10 pasos de optimizacion de error cuadratico medio de los pesos almacenados, y selecciona una configuracion categorica por tensor optimizando la entropia cruzada de siguiente token a traves de una pasada real del modelo con estimador Gumbel straight-through. La calibracion uso 128 secuencias de 2048 tokens de un corpus mixto de agente, chat y codigo. El presupuesto fue de 4,8 bpw sobre los pesos de texto. No se empleo matriz de importancia (imatrix) en el build Q4_K_M principal.

## Capacidades

- Entrada de imagen a texto (pipeline `image-text-to-text`) con proyector de vision separado para capturas de pantalla.
- Computer Use: generacion de clics, escritura y llamadas a herramientas a partir de capturas, pensado para ejecutarse bajo un arnes de agente.
- Razonamiento de multiples pasos y soporte de tool calling / function calling.
- Generacion de texto conversacional en formato chat.
- Atencion lineal hibrida con ventana de contexto de 262.144 tokens, adecuada para historiales largos de interaccion.
- Cabezal MTP incluido como GGUF aparte para decodificacion especulativa en llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de escritorio como agente: el modelo recibe capturas y emite acciones de raton y teclado; su ventana de 262.144 tokens permite mantener el historial completo de una sesion larga de navegacion o edicion.
- Rellenado de formularios web: encaja como componente de un agente que interpreta el estado visual de la pagina y genera las escrituras y clics necesarios, con llamadas a herramientas para validar el resultado.
- Asistentes de soporte tecnico con contexto de pantalla: el usuario comparte su pantalla y el modelo identifica el paso siguiente, gracias a la entrada multimodal y al contexto extendido.
- Pruebas automatizadas de interfaz: integrado en un arnes de QA que ejecuta flujos sobre aplicaciones reales sin selectores, generando acciones visuales en lugar de scripts de localizadores.
- Tareas de codigo asistido por agente: la variante de 35B con 3B activos ofrece latencia de un modelo pequeno y soporta tool calling, lo que permite usarla en bucles de edicion y ejecucion dentro de pipelines de CI/CD.
- Despliegue en equipos con VRAM limitada: el GGUF Q4_K_M de 19,32 GiB y las variantes IQ3/IQ2 (entre 14,18 y 9,43 GiB) permiten ejecutar el modelo en GPUs de consumo de 24 GB o en configuraciones con offload parcial a CPU.
- Investigacion sobre alineacion y censura: la variante abliterated permite estudiar el efecto de la eliminacion de la direccion de rechazo sobre comportamiento y calidad, comparando con el modelo base sin modificar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el Q4_K_M (19,32 GiB): entorno a 21-22 GB incluyendo cache KV, segun la longitud de contexto. Con ventanas largas la cache KV crece de forma proporcional.
- Variantes menores: IQ4_XS 16,14 GiB, IQ3_S 14,18 GiB, IQ3_XXS 12,16 GiB, IQ2_S 10,09 GiB, IQ2_XXS 9,43 GiB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para contexto completo; RTX 4090 (24 GB) para el Q4_K_M con contexto moderado; RTX 3090 (24 GB) equivalente.
- Cabe en GPU de consumo: si, con el Q4_K_M en 24 GB (RTX 3090/4090) y con las variantes IQ3/IQ2 en GPUs de 12-16 GB. Para el proyector de vision hay que anadir la memoria de mmproj.f16.gguf.
- Opciones de despliegue: llama.cpp (probado con el commit 2277e75 en CPU solo, segun la model card), cualquier interfaz compatible con GGUF como Ollama o LM Studio, y servidores GGUF compatible con endpoints.
- Latencia y throughput: no disponibles. Al ser MoE con unos 3.000 millones de parametros activos, se espera un throughput elevado para su tamano, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Holo4-35B-A3B Heretic GSQ-RCO (este) | 34,66 B totales, ~3 B activos | 262.144 | Apache-2.0 | GGUF | Vision-lenguaje, Computer Use, abliterated, cuantizacion por tensor |
| Hcompany/Holo4-35B-A3B | 34,66 B totales, ~3 B activos | 262.144 | Apache-2.0 | BF16 / GGUF oficial | Modelo base sin ablacion; referencia de calidad |
| jduraes/Holo4-35B-A3B-heretic-Q6_K | 34,66 B totales, ~3 B activos | 262.144 | Apache-2.0 | GGUF Q6_K + mmproj | Fuente de esta cuantizacion; mayor huella (Q6_K) |
| Qwen/Qwen3.6-35B-A3B | 35 B totales, ~3 B activos | No disponible | Apache-2.0 | No disponible | Base arquitectonica de Qwen3.6 MoE, sin adaptacion a Computer Use |

## Limitaciones y advertencias

- La ablacion de rechazo elimina la direccion de negativa aprendida; puede degradar la adherencia a politicas de seguridad y no debe desplegarse en produccion orientada al publico sin filtros adicionales.
- La cuantizacion GSQ-RCO parte de un Q6_K, no de BF16: hay una generacion de cuantizacion previa sobre la cual se acumula el error de este build.
- Algunos tensores quedaron por debajo de la confianza 0,9 del buscador (por ejemplo `blk.38.ffn_gate_exps` con IQ1_S), lo que puede introducir degradacion localizada.
- Los IQ3/IQ2 (3,51 bpw o menos) son escaleras heuristicas antiguas con imatrix, no el metodo GSQ-RCO; su calidad esperada es inferior a la del Q4_K_M.
- No existe maestro BF16 de la version Heretic, de modo que no es posible verificar la fidelidad respecto al modelo original mas alla del Q6_K publicado.
- Uso comercial permitido por la licencia Apache-2.0, pero la ausencia de datos sobre idiomas y sesgos impide garantizar un comportamiento multilingue consistente.
- El proyector de vision no esta incluido en este repositorio; sin el, el modelo solo funciona como modelo de texto.
- El repositorio ocupa 88,2 GB: descargar solo el archivo cuantizado deseado y el mmproj.f16.gguf del repositorio de jduraes.

## Enlaces

- https://huggingface.co/lavendercomputing/Holo4-35B-A3B-Heretic-GSQ-RCO-GGUF
- https://huggingface.co/Hcompany/Holo4-35B-A3B-GGUF
- https://huggingface.co/Hcompany/Holo4-35B-A3B
- https://huggingface.co/jduraes/Holo4-35B-A3B-heretic-Q6_K
- https://huggingface.co/jduraes/Holo4-35B-A3B-heretic-Q6_K/blob/main/mmproj.f16.gguf
- https://github.com/p-e-w/heretic
- https://arxiv.org/abs/2604.18556
- https://arxiv.org/abs/2605.00649
