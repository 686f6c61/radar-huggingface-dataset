# Jpluethe/Femto-Mini-1.0-26B-Snapdragon-X2-GGUF

## Resumen

Femto-Mini-1.0-26B-Snapdragon-X2-GGUF es un repositorio de cuantizaciones GGUF del modelo Femto Mini 1.0 26B, publicado por el usuario Jpluethe con fecha 24 de diciembre de 2026. No se trata de un modelo entrenado desde cero, sino de un reempaquetado y cuantizacion especifica orientado a ejecutar el modelo base de femtoAI sobre hardware ARM64 con NPU Qualcomm Hexagon v81, concretamente en un ASUS Zenbook A16 con Snapdragon X2 Elite Extreme y 48 GB de memoria compartida.

El repositorio incluye cuatro variantes GGUF (6,19 GB a 8,01 GB) que comparten los mismos 26.070.385.152 parametros del modelo base: un espejo fiel del GGUF original, una variante con proyeccion de salida en Q8_0, una variante con los 48 tensores expertos ternarios en Q2_0 y una variante completa para Hexagon. El interes practico radica en su especializacion: demuestra que un modelo de arquitectura MoE de 26B puede ejecutarse en un portatil Windows-on-ARM con Linux, alcanzando 32,09 tokens/s en CPU con la variante de expertos y 6,32 tokens/s mediante el grafo completo en la NPU.

La relevancia ahora mismo es experimental: es una de las pocas publicaciones que documenta mediciones reales de inferencia de un LLM de 26B en Snapdragon X2 con cuantizacion ternaria, aunque el contexto probado se limita a 512 tokens y la calidad del modelo no ha sido validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con tensores expertos ternarios; inferida del repack de 48 tensores routed |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens (contexto probado; capacidad nativa no disponible) |
| Tipos de cuantizacion | Q3_K, Q8_0, Q2_0, PTQ1_0 (upstream), cuantizacion ternaria en expertos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Femto Mini 1.0 26B de femtoAI, con 26.070.385.152 parametros organizados en una arquitectura MoE que incluye 48 tensores de expertos enrutados (routed experts) codificados en formato ternario. El autor del repo no aporta detalles sobre capas, numero de expertos activos por token, cabezas de atencion ni configuracion del transformer; la informacion disponible unicamente confirma el uso de transformadas de Hadamard en el modelo, ya que el runtime estandar de llama.cpp no las soporta y requiere un fork personalizado de femtoAI.

No se realizo entrenamiento adicional en este repositorio: todas las variantes derivan del GGUF upstream `femtoAI/femto-mini-1.0_26B_GGUF` mediante conversion de cuantizaciones. Los 48 tensores expertos ternarios se convirtieron de PTQ1_0 a Q2_0 con pesos decodificados exactos. En la variante `x2-full.gguf`, la tabla de embeddings se recuantizo de Q3_K a Q8_0 para habilitar la operacion GET_ROWS en Hexagon, introduciendo error de redondeo. Las proyecciones de atencion y de salida permanecen en Q3_K. En la variante `x2-head.gguf`, la proyeccion de salida se reencodea a Q8_0 y el resto de 703 tensores queda intacto. No hay informacion sobre dataset de entrenamiento, tokens vistos, RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional (el modelo esta etiquetado como `conversational` y expone API de chat en 127.0.0.1:8093).
- Inferencia sobre ARM64 Linux con backend NPU Hexagon v81 y fallback en CPU.
- Cuantizacion ternaria de expertos, que reduce la huella de memoria a 6,19-8,01 GB segun variante.
- Ejecucion en modo servidor (`./run full --serve`) y en modo completado de texto crudo (`./run full -p`) para benchmarks.
- Compatibilidad con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- Capacidades de razonamiento, codigo, matematicas y tool calling: no documentadas en la informacion disponible.

## Casos de uso

- Inferencia local en portatiles ARM64: ejecutar un modelo de 26B en un ASUS Zenbook A16 con 48 GB de memoria compartida, donde variantes de 6-8 GB permiten cargar el modelo en RAM/NPU sin depender de la nube.
- Prototipado de IA de borde (edge AI) en dispositivos Snapdragon: usar `x2-full.gguf` con el runtime custom para validar el rendimiento de un LLM sobre Hexagon v81 antes de portar una aplicacion a produccion.
- Investigacion sobre cuantizacion ternaria: comparar el comportamiento de Q2_0, Q3_K y Q8_0 en expertos y proyecciones midiendo tokens/s y calidad de completado con los scripts de benchmark incluidos.
- Desarrollo de runtimes de inferencia: el backend de Hexagon, con FastRPC y scheduler estricto en HTP0, sirve de referencia para implementar decodificacion LLM en NPUs Qualcomm.
- Generacion de texto corta en tareas de preguntas y respuestas: con 512 tokens de contexto probado, el modelo es adecuado para consultas aisladas del tipo "What is the capital of France?" con respuesta cerrada.
- Chat local experimental: levantar el servidor `./run full --serve` y conectar clientes contra 127.0.0.1:8093 para evaluar conversaciones multirramas cortas en un entorno aislado.

## Benchmarks y rendimiento

| Metrica | `x2-experts.gguf` + `./run fast` (CPU) | `x2-full.gguf` (Hexagon v81) | `x2-full.gguf` (CPU) |
|---|---|---|---|
| Prompt tokens/s | no disponible | 54,32 | 38,34 |
| Generacion tokens/s | 32,09 (mediana) | 6,32 | 24,30 |
| Contexto probado | no disponible | 512 tokens | 512 tokens |

| GGUF | CPU decode | CPU + Hexagon decode |
|---|---|---|
| Original Q3_K output | 22,53 tok/s | 22,67 tok/s |
| Experimental Q8_0 output | 21,93 tok/s | 21,16 tok/s |

Las mediciones de `x2-full.gguf` se realizaron sobre un prompt de 45 tokens; el modo Hexagon consume aproximadamente 112 ms por token generado en mapeo y liberacion FastRPC repetidos en una ejecucion instrumentada. Las pruebas con Q3_K y Q8_0 se hicieron con tres completados greedy cortos de hasta 32 tokens generados. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: 6,19 GB para `femto.gguf`; 6,48 GB para `x2-head.gguf`; 7,72 GB para `x2-experts.gguf`; 8,01 GB para `x2-full.gguf`. El repo completo ocupa 28,4 GB.
- Hardware de referencia: ASUS Zenbook A16 con Snapdragon X2 Elite Extreme, 48 GB de memoria compartida y Linux ARM64.
- GPU/NPU: backend NPU Hexagon v81 probado en Snapdragon X2. No hay datos de GPUs NVIDIA o AMD.
- Consumer GPU (RTX 4090, 3090, etc.): no disponible; no se han publicado pruebas con `llama.cpp` estandar porque este carece de Q2_0 y de las transformadas de Hadamard del modelo.
- Opciones de despliegue: runtime custom desde el repo `JLuethe/snapdragon-x2-femto-mini` (requiere fork de llama.cpp de femtoAI, SDK de Qualcomm, toolchain, FastRPC y libdrm). Los runtimes GGUF estandar pueden fallar.
- Throughput medido: 32,09 tok/s (CPU + `x2-experts.gguf`), 24,30 tok/s CPU y 6,32 tok/s Hexagon con `x2-full.gguf`. Prompt processing: 54,32 tok/s en Hexagon y 38,34 tok/s en CPU.
- Latencia adicional: unos 112 ms por token en la ruta Hexagon por el mapeo/liberacion FastRPC.

## Comparativa con modelos similares

No disponible. No se documentan modelos comparables de 26B en formato GGUF para Snapdragon X2 en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto verificado de solo 512 tokens: el comportamiento con contexto largo no esta validado y el modelo puede degradarse fuera de ese rango.
- Calidad del modelo sin evaluar: el autor indica explicitamente que la calidad, la estabilidad sostenida y el comportamiento en contexto largo permanecen sin verificar.
- Requiere runtime custom: el GGUF no funciona en runtimes estandar de llama.cpp que carezcan de Q2_0 o de transformadas de Hadamard.
- Dependencias fragiles: SDK de Qualcomm, toolchain, firmware y acceso al nodo de render MSM; el setup es de desarrollo, no de produccion.
- Precision degradada por cuantizacion: los expertos en Q2_0 y la tabla de embeddings en Q8_0 con recuantizacion de Q3_K introducen error de redondeo que no puede recuperarse.
- Repack sin entrenamiento: el autor aclara que no se hizo ningun ajuste fino adicional y que las cuatro variantes proceden del mismo modelo base.
- Riesgo de alucinacion: no hay evaluaciones publicadas de factibilidad o hallucination rate; en completado crudo el modelo puede repetir texto o convertir el prompt en un cuestionario.
- Idiomas: no se especifican capacidades multilingues.
- Sesgos: no hay informacion sobre sesgos del modelo base ni del repack.
- Licencia Apache 2.0: permite uso comercial, pero las dependencias del runtime (SDK de Qualcomm, firmware) pueden tener sus propias condiciones.
- Proyecto independiente sin afiliacion a femtoAI, ASUS ni Qualcomm; el mantenimiento no esta garantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jpluethe/Femto-Mini-1.0-26B-Snapdragon-X2-GGUF
- Modelo base: https://huggingface.co/femtoAI/femto-mini-1.0_26B_GGUF
- Repositorio GitHub del runtime: https://github.com/JLuethe/snapdragon-x2-femto-mini
- Notas de mediciones Hexagon: https://github.com/JLuethe/snapdragon-x2-femto-mini/blob/main/X2-EXPERTS.md
- Resultados CPU: https://github.com/JLuethe/snapdragon-x2-femto-mini/blob/main/results/cpu-fast.csv
- Resultados comparativos Q3_K/Q8_0: https://github.com/JLuethe/snapdragon-x2-femto-mini/blob/main/results/clean.csv
- Checksums: https://huggingface.co/Jpluethe/Femto-Mini-1.0-26B-Snapdragon-X2-GGUF/resolve/main/SHA256SUMS
