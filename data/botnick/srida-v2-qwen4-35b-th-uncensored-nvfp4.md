# botnick/Srida-v2-Qwen4-35B-TH-Uncensored-NVFP4

## Resumen

Srida v2 NVFP4 es una cuantización de 4 bits en formato NVFP4 del modelo Srida v2, un ajuste fino no censurado del Qwen4-35B-A3B orientado al idioma tailandés. Lo desarrolla el usuario independiente botnick bajo el paraguas del proyecto srida.ai, y su propósito principal es corregir la contaminación con caracteres chinos que aparecía en las respuestas en tailandés del modelo base, además de eliminar los mecanismos de rechazo. Esta variante concreta está pensada para ejecutarse en GPUs NVIDIA Blackwell (RTX 50xx, RTX PRO 6000, DGX Spark), donde el formato NVFP4 se computa directamente en hardware.

El modelo parte de Qwen4-35B-A3B, una arquitectura Mixture of Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, con capacidad de entrada de imagen y texto. La cuantización NVFP4 afecta únicamente a los expertos (la parte que más se lee durante la inferencia), mientras que la atención, el router, el shared expert, los embeddings por capa (PLE) y las cabezas se mantienen en BF16 para preservar la calidad. El resultado es un repositorio de 159,6 GB con pesos en safetensors y un artefacto Basalt de 46 GB que ejecuta decodificación especulativa de forma autónoma.

La relevancia actual del modelo reside en su doble vertiente: por un lado, demuestra una receta práctica de cuantización selectiva MoE para hardware Blackwell; por otro, ofrece una alternativa Apache-2.0 sin censura para tailandés con soporte multimodal, algo poco habitual en el ecosistema. El modelo se publicó el 9 de diciembre de 2026 y acumula 184 descargas y 2 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con capacidad image-text-to-text |
| Parametros totales | 56.823.261.843 (según safetensors; la model card declara base Qwen4-35B-A3B con ~35B) |
| Parametros activos | Aproximadamente 3B por token (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos) + BF16 (atención, router, shared expert, PLE, cabezas); la familia incluye FP8 y GGUF Q4_K_M/Q5_K_M/Q6_K/Q8_0 |
| Idiomas soportados | Tailandés (th), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) y artefacto Basalt (.basalt) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 35.000 millones de parámetros totales con unos 3.000 millones activos por token, lo que permite un coste de inferencia relativamente bajo para su tamaño. Incorpora capacidad multimodal de entrada (image-text-to-text) y un mecanismo de embeddings por capa (PLE) que la model card menciona explícitamente entre los componentes que se mantienen en BF16 tras la cuantización. La variante NVFP4 cuantiza solo los expertos a 4 bits usando el formato NVFP4, que Blackwell computa en hardware; el resto de componentes permanece en BF16, de ahí que el archivo resulte mayor que la versión FP8 (67 GB).

El linaje de entrenamiento es acumulativo. Srida v1 se construyó sobre Qwen4-35B-A3B-Uncensored de OpenUncensored (pesos con el rechazo eliminado), con un LoRA propio de botnick y un cabezal de lectura para tailandés procedente de Qwen4-35B-A3B-TH-GGUF v3.3 de centillex-labs, generado con la herramienta Wisp. Srida v2 no añade entrenamiento: reutiliza los pesos BF16 de v1 y solo cambia el formato de despliegue (FP8, NVFP4, GGUF, Basalt). La model card indica que todas las variantes se midieron emparejadas contra v1 con el mismo conjunto de preguntas y semilla. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en tailandés e inglés, con corrección específica de la contaminación con caracteres chinos que afectaba a v1 en respuestas en tailandés.
- Razonamiento con modo de pensamiento separado: el servidor SGLang admite `--reasoning-parser qwen4` para separar el bloque de razonamiento de la respuesta final (etiquetas think).
- Entrada multimodal image-text-to-text: acepta imágenes junto con texto según el pipeline declarado.
- Generación de código y matemáticas: capacidades heredadas del modelo base Qwen4, aunque no se documentan métricas específicas.
- Comportamiento no censurado: pesos con el rechazo eliminado, orientados a respuestas sin filtros de contenido.
- Soporte multilingüe limitado a tailandés e inglés según la model card.
- Ejecución con decodificación especulativa autónoma mediante el artefacto Basalt.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con la librería transformers.

## Casos de uso

- Asistentes conversacionales en tailandés: el ajuste corrige la mezcla de caracteres chinos, lo que lo hace adecuado para atención al cliente y chatbots de soporte dirigidos a usuarios tailandeses que requieren respuestas limpias en su idioma.
- Procesamiento de documentos con imágenes: al aceptar entrada image-text-to-text, puede extraer y resumir información de capturas, formularios escaneados o infografías combinando OCR implícito con generación en tailandés.
- Investigación sobre alineación y censura: al ser una variante sin rechazo y con licencia Apache-2.0, sirve para estudiar el comportamiento de modelos no censurados y comparar respuestas frente a versiones alineadas.
- Despliegue en estaciones de trabajo Blackwell: con el artefacto Basalt (46 GB, ~19 GB de VRAM más ~20 GB de RAM) puede ejecutarse en una RTX 5090 o RTX PRO 6000 para prototipado local sin infraestructura de servidor.
- Servicio de inferencia con SGLang: el comando documentado con `--reasoning-parser qwen4` permite montar un endpoint compatible con OpenAI para aplicaciones que necesitan separar razonamiento y respuesta.
- Generación de contenido creativo y marketing en tailandés: la ausencia de censura y el soporte de imágenes permiten crear material promocional o narrativo sin restricciones de filtrado, con la advertencia legal correspondiente.
- Evaluación comparativa de cuantizaciones: la familia Srida v2 (FP8, NVFP4, GGUF) permite medir el impacto de cada formato sobre la calidad con el mismo conjunto de preguntas y semilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mediciones emparejadas de todas las variantes contra Srida v1 con el mismo conjunto de preguntas y semilla, y una tabla de velocidad por tamaño de tarjeta gráfica, pero no se incluyen cifras concretas (MMLU, HumanEval, GSM8K u otras) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el artefacto Basalt requiere aproximadamente 19 GB de VRAM más unos 20 GB de RAM libre; el repositorio completo ocupa 159,6 GB en disco.
- GPU compatibles: exclusivamente NVIDIA Blackwell, es decir, RTX 50xx (incluida RTX 5090), RTX PRO 6000 y DGX Spark. El formato NVFP4 no se computa en hardware en generaciones anteriores.
- GPU de consumo: sí cabe en tarjetas Blackwell de consumo como la RTX 5090 mediante el archivo Basalt; las variantes GGUF de la familia permiten ejecución en GPUs de 6 a 32 GB.
- Software: Linux posterior a Ubuntu 22.04 (por ejemplo Ubuntu 24.04), controlador CUDA 13 y Python 3.12 para el artefacto Basalt; SGLang para el servidor de inferencia con `--reasoning-parser qwen4`; transformers para los pesos safetensors.
- Despliegue: SGLang es la vía documentada; la familia incluye GGUF para llama.cpp/Ollama y FP8 para servidores con GPU Hopper o Blackwell.
- Latencia y throughput: no disponible; la model card anuncia una tabla de velocidad por tarjeta pero no se incluyen valores en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Srida v2 NVFP4 (este) | ~56,8B totales / ~3B activos | no disponible | th, en | Apache-2.0 | safetensors NVFP4 + Basalt | No censurado, multimodal, solo Blackwell |
| Srida v2 FP8 | mismos pesos base | no disponible | th, en | Apache-2.0 | FP8 | Mismo modelo en FP8, 67 GB, para servidores |
| Srida v2 GGUF | mismos pesos base | no disponible | th, en | Apache-2.0 | GGUF Q4_K_M a Q8_0 + mmproj | Para GPUs de 6 a 32 GB |
| Qwen4-35B-A3B (base) | ~35B totales / ~3B activos | no disponible | multilingüe | Apache-2.0 | safetensors, FP8 | Modelo original alineado, sin ajuste tailandés |

No se dispone de datos de benchmarks que permitan comparar rendimiento numérico entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Requiere hardware Blackwell: el formato NVFP4 no funciona en GPUs Ampere, Ada u Hopper sin conversión previa; la model card lo restringe explícitamente a RTX 50xx, RTX PRO 6000 y DGX Spark.
- Modelo no censurado: los pesos tienen el rechazo eliminado, por lo que puede generar contenido dañino, ofensivo o ilegal; su uso en producción exige filtros externos y revisión legal.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad factual; al ser un ajuste fino sin entrenamiento adicional en v2, hereda los sesgos y errores del modelo base y de las capas de ajuste de v1.
- Cobertura lingüística limitada: solo tailandés e inglés declarados; el rendimiento en castellano u otros idiomas no está evaluado.
- Longitud de contexto no documentada: no se indica la ventana máxima, lo que impide planificar cargas con documentos largos sin pruebas previas.
- Discrepancia en el recuento de parámetros: los safetensors declaran 56,8B frente a los ~35B de la model card del base; conviene verificar el tamaño real antes de dimensionar infraestructura.
- Licencia Apache-2.0 permite uso comercial, pero el carácter no censurado traslada al desplegador la responsabilidad sobre el contenido generado y el cumplimiento normativo.
- El artefacto Basalt exige Linux reciente, CUDA 13 y Python 3.12, lo que limita su uso en entornos con versiones anteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-NVFP4
- Variante FP8: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-FP8
- Variante GGUF: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-GGUF
- Srida Mini (GGUF): https://huggingface.co/botnick/Srida-Mini-Qwen4-35B-TH-Uncensored-GGUF
- Srida v1: https://huggingface.co/botnick/Srida-v1-Qwen4-35B-TH-Uncensored
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen4-35B-A3B-FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Qwen4-35B-A3B-Uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Qwen4-35B-A3B-TH-GGUF v3.3: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF
- Herramienta Wisp: https://github.com/centillex-labs/wisp
- Sitio del proyecto: https://srida.ai
- Licencia Apache-2.0: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-NVFP4/blob/main/LICENSE
