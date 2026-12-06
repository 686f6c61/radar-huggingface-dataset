# Binade/Llama-3.2-3B-Instruct

## Resumen

Binade/Llama-3.2-3B-Instruct es una versión empaquetada con compresión sin pérdida del modelo Meta Llama 3.2 3B Instruct, publicada por el desarrollador Guy Shafir bajo la organización Binade. No se trata de un modelo nuevo ni de un ajuste fino: es el checkpoint original de Meta (concretamente la copia de unsloth/Llama-3.2-3B-Instruct) recomprimido con la herramienta Binade, que reduce el peso en disco de 6,43 GB a 4,31 GB (10,731 bits por peso frente a 16 en BF16) manteniendo cada tensor restaurable bit a bit.

La relevancia de esta ficha no está en las capacidades del modelo —que son las de Llama 3.2 3B Instruct— sino en la técnica de compresión: Binade codifica el exponente de cada peso por su rango de frecuencia y conserva signo y mantisa, de modo que los kernels decodifican los pesos dentro de las propias multiplicaciones matriciales y acumulan los productos en el mismo orden que los kernels BF16 del framework. El resultado son logits y tokens generados idénticos bit a bit al modelo original, no solo aproximados.

El modelo base es un transformer decoder-only de 3.505.737.075 parámetros con ventana de contexto de 128.000 tokens (según la especificación de Llama 3.2), orientado a generación de texto y conversación. Esta distribución concreta acumula 284 descargas y 0 likes, y su utilidad principal es el despliegue con ahorro de memoria y disco en Apple Silicon y CUDA sin sacrificar exactitud numérica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct, empaquetado con Binade) |
| Parámetros totales | 3.505.737.075 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (especificación de Llama 3.2; no verificada en esta ficha) |
| Tipos de cuantización | Empaquetado Binade de 10,731 bits por peso (sin pérdida); BF16 original restaurable; el Hub lo etiqueta como 8-bit por almacenarse en tensores uint8 |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | Llama 3.2 Community License (Copyright © Meta Platforms, Inc.); Binade es Apache-2.0 |
| Formato de pesos | safetensors empaquetados (formato Binade 2), restaurables a BF16 safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso de 3.505.737.075 parámetros, con atención por grupos (GQA) y entrenamiento conversacional por parte de Meta. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de RLHF o DPO aplicadas por Meta.

La innovación técnica de esta distribución es el empaquetado Binade. Cada peso se codifica separando el exponente (codificado por rango de frecuencia) del signo y la mantisa, que se conservan intactos. Los kernels de Binade decodifican los pesos dentro de los productos matriciales y suman los productos en el mismo orden que los kernels BF16 del framework, lo que garantiza que los logits coincidan exactamente con los del modelo original. Las comprobaciones publicadas incluyen la comparación de 254 tensores sin ninguna diferencia de valor, la verificación de hash SHA-256 de los 2 ficheros restaurados frente a los del repositorio de unsloth, 16.352 posiciones de WikiText-2 con logits bit-idénticos en Apple M4 Max, y 32 generaciones greedy de 128 tokens idénticas en tokens y log-probabilidades. Como contraste, la cuantización MLX de 8 bits solo coincide en 0 de 16.352 posiciones (98,0 % de acuerdo en argmax).

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 3.2 3B Instruct.
- Razonamiento y respuesta a instrucciones en formato chat (chat template de Llama 3.2).
- Generación de código y matemáticas a nivel de un modelo de 3B (no se aportan benchmarks específicos).
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible; Llama 3.2 3B Instruct es un modelo solo de texto.
- Restauración exacta del checkpoint BF16 original mediante `binade unpack`, con verificación de hash.

## Casos de uso

- Despliegue en Apple Silicon con ahorro de memoria: cargar el modelo empaquetado con `binade.mlx.r4.load` reduce el espacio en disco y en memoria unificada de 6,43 GB a 4,31 GB manteniendo salidas idénticas al BF16, lo que permite ejecutar el 3B en Macs con 16 GB de RAM con más margen.
- Inferencia en CUDA con requisitos de memoria ajustados: en GPUs NVIDIA verificadas (RTX PRO 6000, L4, A100) los kernels fusionados de prompt evitan reconstruir los pesos BF16, útil para servir el modelo en instancias con VRAM limitada.
- Evaluación reproducible y auditoría: al ser bit-idéntico al checkpoint de unsloth, sirve como referencia para comparar el impacto de otras cuantizaciones (por ejemplo, MLX 8-bit) sobre los logits y las generaciones.
- Prototipado de asistentes conversacionales: con 3B parámetros y contexto largo, es adecuado para chatbots de dominio acotado en entornos de desarrollo y pruebas donde el coste de inferencia importa.
- Generación de código asistida en local: el modelo base soporta instrucciones de programación; el empaquetado permite integrarlo en flujos de desarrollo en portátiles Apple Silicon sin depender de la nube.
- Archivado y distribución de checkpoints: el formato permite almacenar y transportar el modelo con un 33 % menos de bytes y restaurarlo byte a byte, lo que simplifica la gestión de artefactos en pipelines de MLOps.
- Verificación de integridad en producción: `binade unpack --check` valida el SHA-256 de cada fichero restaurado, útil como control de cadena de suministro antes de desplegar pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de exactitud del empaquetado, no de calidad del modelo:

| Comprobación | Resultado |
|---|---|
| Tensores desempaquetados y comparados con el original | 254 tensores, 0 valores distintos |
| Ficheros restaurados con SHA-256 verificado | 2 / 2 ficheros |
| Logits en 16.352 posiciones de WikiText-2 (M4 Max) frente a BF16 | 16.352 / 16.352 bit-idénticos |
| 32 generaciones greedy de 128 tokens (M4 Max) | 32 / 32 idénticas (tokens y log-probabilidades) |
| Cuantización MLX 8-bit (referencia) | 0 / 16.352 posiciones idénticas; 98,0 % de acuerdo en argmax |

## Requisitos de hardware

- VRAM estimada: 4,31 GB para los pesos empaquetados; al restaurar a BF16, 6,43 GB.
- GPUs verificadas con kernels fusionados de prompt: NVIDIA RTX PRO 6000, L4 y A100. En otras GPUs los prompts reconstruyen los pesos BF16 (exacto pero más lento).
- Apple Silicon: kernels fusionados de prompt en GPUs M3 y M4; el resto de chips Apple ejecutan la ruta de reconstrucción.
- Cabe en GPUs de consumo: sí, en tarjetas con al menos 8 GB de VRAM para el empaquetado (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070) y en Macs con memoria unificada de 16 GB o más.
- Opciones de despliegue: `binade` (con extra `cuda` para Linux + CUDA 12), que instala MLX 0.32.2 y mlx-lm 0.31.3; también es posible restaurar el checkpoint BF16 y usar vLLM, llama.cpp, Ollama o TGI con el modelo original.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / compresión | Licencia | Notas |
|---|---|---|---|---|---|
| Binade/Llama-3.2-3B-Instruct | 3.505.737.075 | 128.000 (spec Llama 3.2) | Binade 10,731 bits/peso, sin pérdida | Llama 3.2 Community | Salidas bit-idénticas al BF16 |
| meta-llama/Llama-3.2-3B-Instruct | 3.505.737.075 | 128.000 | BF16 safetensors (6,43 GB) | Llama 3.2 Community | Modelo original de Meta |
| unsloth/Llama-3.2-3B-Instruct | 3.505.737.075 | 128.000 | Safetensors BF16 | Llama 3.2 Community | Copia byte a byte usada como fuente por Binade |
| Cuantización MLX 8-bit del mismo modelo | 3.505.737.075 | 128.000 | 8 bits, con pérdida | Llama 3.2 Community | 98,0 % de acuerdo en argmax; no idéntico |

## Limitaciones y advertencias

- El modelo hereda los sesgos y riesgos de alucinación de Llama 3.2 3B Instruct; la compresión no los modifica ni los mitiga.
- La exactitud bit a bit está ligada a los kernels de MLX y a las versiones MLX 0.32.2 y mlx-lm 0.31.3; otras versiones o backends pueden romper la garantía.
- La exactitud se ha probado en generación de texto; no se ha verificado en otras modalidades o tareas.
- En GPUs NVIDIA no verificadas (fuera de RTX PRO 6000, L4 y A100) los prompts reconstruyen los pesos BF16, lo que es exacto pero más lento.
- El Hub etiqueta el repositorio como 8-bit y cuenta los parámetros por bytes (tensores uint8), lo que puede inducir a error: los pesos son BF16 completos restaurables.
- Uso comercial sujeto a la Llama 3.2 Community License y a la política de uso aceptable de Meta; Binade es Apache-2.0, pero los pesos no.
- Idiomas soportados no documentados en esta ficha; conviene consultar la model card de Meta para el detalle multilingüe.
- El repositorio tiene 284 descargas y 0 likes, por lo que la validación comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Binade/Llama-3.2-3B-Instruct
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Copia de unsloth usada como fuente: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Repositorio de Binade: https://github.com/GuyShafir/binade
- Paper de Binade: https://github.com/GuyShafir/binade/blob/main/paper/binade.pdf
- Resultados de roundtrip: https://github.com/GuyShafir/binade/blob/main/results/Llama-3.2-3B-Instruct/roundtrip_v2.md
- Resultados de exactitud: https://github.com/GuyShafir/binade/blob/main/results/Llama-3.2-3B-Instruct/exactness_scale.md
- Fichero de repack: https://github.com/GuyShafir/binade/blob/main/repack.json
- Árbol de ficheros de unsloth con hashes: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct/tree/006f5dcd1393c3add266de40994ba96225e9689d
