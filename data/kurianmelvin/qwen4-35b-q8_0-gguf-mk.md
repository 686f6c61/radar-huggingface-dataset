# kurianmelvin/Qwen4-35B-Q8_0-GGUF-MK

## Resumen

Qwen4-35B-Q8_0-GGUF-MK es una cuantización en formato GGUF (tipo Q8_0) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Melvin Kurian. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura Mixture of Experts (MoE), etiquetado internamente como `qwen4_moe` y con arquitectura de llama.cpp `qwen4exp`. El paquete incluye el archivo de pesos principal en un único GGUF y un proyector de visión separado en F32 para uso multimodal.

La relevancia de esta ficha radica en que ofrece una versión cuantizada a 8 bits de un modelo MoE de gran tamaño (35B en el nombre, con A3B indicando aproximadamente 3B de parámetros activos según la convención de nomenclatura del autor) con una ventana de contexto declarada de 1.048.576 tokens, pensada para despliegue en llama.cpp y en el motor Splash. Además, el repositorio incluye una copia del drafter DFlash2 de RadixArk para decodificación especulativa, lo que facilita acelerar la inferencia en entornos compatibles con SGLang.

El modelo hereda la licencia Apache-2.0 del modelo base y no registra descargas ni likes en el momento de la consulta, lo que indica que es una publicación reciente y de nicho. No se dispone de información detallada sobre el dataset de entrenamiento ni sobre resultados de benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), arquitectura `qwen4exp` en llama.cpp; incluye tabla de engram (embedding de token por capa) |
| Parametros totales | 35B según nomenclatura del modelo base (Qwen4-35B-A3B); no verificado |
| Parametros activos | ~3B según nomenclatura A3B; no verificado |
| Longitud de contexto | 1.048.576 tokens (declarado en el archivo GGUF) |
| Tipos de cuantizacion | Q8_0 (file_type 7); proyector de visión en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único, 1.022 tensores, ~59,07 GB) + mmproj-F32.gguf (~1,79 GB) + drafter DFlash2 en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, lo que permite un coste de inferencia mucho menor que un modelo denso del mismo tamaño. La arquitectura interna en llama.cpp se denomina `qwen4exp` y el modelo incorpora una tabla de engram (embedding de token por capa), un mecanismo que el autor menciona para configuraciones de streaming desde SSD. El archivo GGUF contiene 1.022 tensores y declara un contexto de 1.048.576 tokens.

La cuantización Q8_0 reduce los pesos a 8 bits por parámetro, lo que produce un archivo de aproximadamente 59 GB. El repositorio incluye además un proyector de visión en F32 (`mmproj-F32.gguf`) para habilitar el modo multimodal con llama.cpp o Splash, y una copia del drafter DFlash2 de RadixArk (395.158.784 parámetros, 5 capas causales GQA, `block_size` 8) para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si se aplicaron técnicas de RLHF o DPO. Tampoco se incluye MTP (multi-token prediction) en este archivo, según indica el autor.

## Capacidades

- Generación de texto y razonamiento en modo multimodal image-text-to-text, gracias al proyector de visión incluido.
- Procesamiento de imágenes junto con texto (pipeline `image-text-to-text`).
- Ventana de contexto muy extensa (1.048.576 tokens declarados), adecuada para documentos largos y conversaciones multi-turno.
- Arquitectura MoE con ~3B parámetros activos, lo que reduce el coste computacional por token frente a modelos densos equivalentes.
- Soporte de decodificación especulativa mediante el drafter DFlash2 incluido en el repositorio.
- Compatibilidad con llama.cpp y con el motor Splash.
- Soporte de tool calling / function calling: no disponible en la documentación proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación proporcionada.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Modo de razonamiento extendido (thinking): no disponible en la documentación proporcionada.

## Casos de uso

- Análisis de documentos extensos: el contexto de 1.048.576 tokens permite procesar libros completos, informes o bases de código en una sola pasada, útil para resumen y extracción de información sin fragmentación.
- Asistentes multimodales locales: el proyector de visión en F32 permite construir asistentes que responden preguntas sobre imágenes (capturas, diagramas, documentos escaneados) ejecutándose en llama.cpp sin depender de servicios en la nube.
- Despliegue en entornos con memoria limitada: al ser MoE con ~3B parámetros activos, la inferencia por token es más barata que la de un denso de 35B, lo que lo hace apto para servidores con GPU de gama media-alta que no pueden sostener un denso equivalente.
- Aceleración de inferencia con decodificación especulativa: el drafter DFlash2 incluido permite reducir la latencia en configuraciones con SGLang, adecuado para aplicaciones interactivas con requisitos de tiempo real.
- Procesamiento por lotes de preguntas y respuestas sobre corpus largos: la combinación de contexto de 1M tokens y cuantización Q8_0 permite ejecutar tareas de QA sobre documentación técnica en hardware de un solo nodo.
- Investigación en arquitecturas MoE y multimodalidad: el paquete ofrece pesos GGUF y un proyector de visión separado, útil para experimentar con técnicas de cuantización, streaming desde SSD y decodificación especulativa.
- Integración en pipelines de generación aumentada por recuperación (RAG) con contexto muy largo: el modelo puede recibir grandes bloques de documentos recuperados sin truncar, reduciendo la necesidad de reordenar y comprimir contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q8_0 ocupa aproximadamente 59,07 GB, por lo que se requiere al menos ~60 GB de VRAM o memoria unificada para cargarlo completo; el proyector de visión añade ~1,79 GB.
- GPU recomendadas: para carga completa en VRAM, tarjetas con 80 GB (A100 80GB, H100 80GB) o configuraciones multi-GPU; en GPUs consumer de 24 GB (RTX 4090) no cabe el archivo completo en VRAM y requeriría offload a RAM o streaming desde SSD.
- Cabe en consumer GPU: no en una sola GPU consumer de 24 GB con Q8_0 completo; sería necesario usar cuantizaciones menores (no incluidas en este repositorio) o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, motor Splash, y SGLang para el drafter DFlash2 (según el README incluido). El autor menciona configuraciones de streaming desde SSD para la tabla de engram.
- Latencia y throughput estimados: no disponibles. La decodificación especulativa con el drafter DFlash2 puede reducir la latencia, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

No se dispone de información suficiente sobre modelos comparables en la documentación proporcionada para elaborar una comparativa fiable. Los datos de parámetros totales y activos provienen únicamente de la nomenclatura del modelo base (Qwen4-35B-A3B) y no están verificados, por lo que cualquier comparación numérica con alternativas sería especulativa.

## Limitaciones y advertencias

- Los recuentos de parámetros (35B totales, ~3B activos) no están verificados y proceden de la nomenclatura del modelo base; no deben usarse para estimar VRAM ni rendimiento sin comprobación.
- No se listan idiomas soportados, por lo que no se puede garantizar el rendimiento multilingüe.
- No hay resultados de benchmarks publicados, lo que impide evaluar la calidad frente a alternativas.
- El archivo Q8_0 de ~59 GB exige hardware de gama alta o streaming desde SSD; en GPUs consumer de 24 GB no cabe completo.
- El autor advierte de que MTP speculation no está incluido en este archivo, lo que puede limitar la aceleración en motores que la aprovechen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones del modelo original Qwen/Qwen4-35B-A3B.
- Al ser una cuantización de terceros, pueden existir diferencias de comportamiento respecto al modelo base original; no se documentan procesos de validación de la cuantización.
- Riesgo de alucinación: no disponible en la documentación proporcionada; como todo modelo generativo, existe riesgo inherente.
- Sesgos conocidos: no disponibles en la documentación proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kurianmelvin/Qwen4-35B-Q8_0-GGUF-MK
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
