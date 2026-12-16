# mavis-ai/Qwen4-Small-MLF-Q4T

## Resumen

`mavis-ai/Qwen4-Small-MLF-Q4T` es una cuantización de 4 bits (formato Q4T con codificación trellis) del modelo multimodal Qwen4-35B-A3B de Qwen Team (Alibaba), a la que se ha fusionado en la cabeza de salida el LoRA público *Multilingual Fix* de LPFchan en fuerza 0,6. El paquete está orientado a R.E.V.I.S., un sistema cognitivo local para Mac, y se distribuye junto a su borrador MTP (multi-token prediction) para decodificación especulativa.

El modelo base es un MoE multimodal de 35.000 millones de parámetros totales con 3.000 millones activos por token, más una tabla de embeddings de n-gramas de 20.000 millones de parámetros (bigramas y trigramas leídos en la capa 2) y un módulo MTP de 2.000 millones. Su contexto nativo es de 1.048.576 tokens.

Su relevancia radica en dos aspectos: por un lado, empaqueta en un solo artefacto el arreglo multilingüe (reducción de chino simplificado espurio, mezclas de alfabetos y palabras en inglés intrusivas en más de 60 idiomas); por otro, emplea una cuantización trellis de 4 bits que requiere kernels propios. No es un modelo ejecutable con `mlx-lm`, `transformers` ni vLLM: solo funciona en el motor Q.E.L.V.A.R.I. sobre macOS 27 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal híbrida: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), cada una seguida de mezcla de expertos |
| Parametros totales | 35B en el modelo base, más 20B de embedding de n-gramas y 2B de módulo MTP |
| Parametros activos | 3B por token (256 expertos enrutados, 8 activos + 1 compartido; tamaño intermedio de experto 512) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | Q4T (4 bits, tensores con codificación trellis); tabla de n-gramas en Q8 (8 bits afín, grupo 32) o BF16 completa |
| Idiomas soportados | Multilingüe; el LoRA fusionado actúa sobre más de 60 idiomas (según el autor del adaptador) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `trellis`); el repositorio ocupa 21,4 GB |

## Arquitectura y entrenamiento

El modelo base combina capas de atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en una proporción 30/10, cada una seguida de un bloque MoE con 256 expertos enrutados, 8 activos por token y un experto compartido. El tamaño oculto es 2048 y el vocabulario de 248.320 tokens. Además de los pesos del transformer, el modelo lee una tabla de embeddings de n-gramas (bigramas y trigramas) de 160.003.584 filas por 128 valores, consultada en la capa 2, y dispone de un módulo MTP de 2.000 millones de parámetros para decodificación especulativa.

El adaptador fusionado es un LoRA de rango 37 aplicado únicamente a la capa de salida, resuelto en un solo paso mediante regresión ridge sobre las activaciones del propio modelo, sin entrenamiento por gradiente. Según LPFchan, reduce el chino simplificado espurio, los empalmes entre alfabetos y las palabras en inglés intrusivas en más de 60 idiomas; esas cifras corresponden al adaptador a escala 1,0 y mavis-ai no las ha reproducido. En este paquete se aplica a fuerza 0,6. mavis-ai no ha realizado ningún entrenamiento: se trata de una derivación cuantizada sin datos del checkpoint oficial BF16 (revisión `c06f0c19d9411aba77f8d5948f69ae825c7161cb`) con el LoRA (revisión `b34eb577a3a488f593a992c8f7a2f82cbf940a67`, Global v3.2).

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline `image-text-to-text`: entrada de imagen y texto).
- Mezcla de expertos con 3B parámetros activos, lo que reduce el coste por token frente a un modelo denso de 35B.
- Contexto nativo de 1.048.576 tokens para documentos largos y conversaciones multi-turno extensas.
- Decodificación especulativa mediante el módulo MTP incluido en el paquete.
- Arreglo multilingüe mediante el LoRA fusionado: menor probabilidad de caracteres chinos espurios, mezclas de sistemas de escritura y palabras en inglés no deseadas en más de 60 idiomas.
- Tabla de n-gramas de bigramas y trigramas consultada en la capa 2, que aporta información léxica local.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en Mac con privacidad total: R.E.V.I.S. ejecuta el modelo íntegramente en el equipo mediante Q.E.L.V.A.R.I., sin envío de datos a la nube, lo que encaja con el contexto de 1M tokens para mantener historiales largos de conversación.
- Análisis de documentos extensos: con 1.048.576 tokens de contexto nativo se pueden cargar manuales, expedientes o bases de código completas en una sola pasada sin técnicas de troceado.
- Procesamiento de imágenes con texto asociado: el pipeline `image-text-to-text` permite describir capturas, extraer información de documentos escaneados o responder preguntas sobre figuras dentro de un flujo multimodal.
- Atención multilingüe en más de 60 idiomas: el LoRA fusionado reduce la contaminación cruzada entre idiomas, útil en aplicaciones de traducción, atención al cliente o generación de contenido en idiomas distintos del inglés.
- Generación asistida con decodificación especulativa: el módulo MTP incluido acelera la inferencia en Apple Silicon al proponer varios tokens por paso, adecuado para interfaces interactivas con latencia perceptible.
- Agentes locales en Mac: combinado con el sistema multi-agente de R.E.V.I.S., el modelo puede actuar como cerebro de un agente que orquesta herramientas en el propio equipo.
- Prototipado de investigación sobre MoE multimodal cuantizado: el paquete sirve para estudiar el efecto de la cuantización trellis Q4T y de la fusión de LoRA en la cabeza de salida sobre la calidad multilingüe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que las cifras de KLD y velocidad del paquete se midieron con la tabla de n-gramas Q8, pero no incluye los valores numéricos.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma explícita; el repositorio de pesos ocupa 21,4 GB y la tabla de n-gramas Q8 ocupa 23,04 GB (21,5 GiB), por lo que el conjunto completo ronda los 44 GB en disco y requiere memoria unificada suficiente para cargar ambos.
- GPU recomendadas: no disponible. El paquete está dirigido a Apple Silicon (etiqueta `apple-silicon`) y requiere macOS 27 o superior.
- Cabe en GPU de consumo: no disponible; no se indica compatibilidad con GPU NVIDIA ni con `mlx-lm`, `mlx-vlm`, `transformers` o vLLM.
- Opciones de despliegue: exclusivamente Q.E.L.V.A.R.I., el motor de inferencia integrado en R.E.V.I.S., que aporta los kernels de decodificación trellis.
- Latencia y throughput: no disponible; la model card indica que las cifras de velocidad se midieron con la tabla Q8, pero no las reproduce.
- Requisito adicional: es obligatorio descargar una tabla de n-gramas (`mavis-ai/Qwen4-Small-NGram-Q8` o `mavis-ai/Qwen4-Small-NGram`) y colocarla en una carpeta hermana del paquete; sin ella la carga se rechaza con el código `unsupportedProfile`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables en la misma categoría.

## Limitaciones y advertencias

- Compatibilidad restringida: no funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM; solo en Q.E.L.V.A.R.I. sobre macOS 27 o superior.
- Dependencia obligatoria de una tabla de n-gramas externa: sin ella la carga se rechaza; una tabla colocada dentro del directorio del paquete tampoco se lee.
- La cuantización Q4T introduce pérdida de precisión frente al BF16 original; no se publican métricas de KLD.
- El LoRA multilingüe se aplica a fuerza 0,6 en lugar de 1,0, y mavis-ai no ha reproducido las cifras de mejora publicadas por LPFchan.
- No se han publicado benchmarks propios del paquete; el rendimiento real en tareas concretas es desconocido.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los derechos del modelo base pertenecen a Qwen Team y los del adaptador a LPFchan; mavis-ai no reclama propiedad alguna.
- El paquete está diseñado específicamente para R.E.V.I.S.; su uso fuera de ese ecosistema no está soportado.
- Los idiomas exactos soportados no están listados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mavis-ai/Qwen4-Small-MLF-Q4T
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Multilingual Fix de LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Tabla de n-gramas Q8: https://huggingface.co/mavis-ai/Qwen4-Small-NGram-Q8
- Tabla de n-gramas completa: https://huggingface.co/mavis-ai/Qwen4-Small-NGram
- Sitio oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Perfil en X de mavis-ai: https://x.com/mavis_ai_jp
