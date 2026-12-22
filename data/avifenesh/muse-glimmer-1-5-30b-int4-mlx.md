# Avifenesh/Muse-Glimmer-1.5-30B-INT4-MLX

## Resumen

Muse-Glimmer-1.5-30B-INT4-MLX es una conversión al formato MLX de los pesos INT4 oficiales de Meta del modelo Muse-Glimmer 1.5 30B, publicada por el usuario Avifenesh. No se trata de un reentrenamiento ni de una recuantización: el repositorio conserva byte a byte los códigos de 4 bits del release original de Meta (revisión `a40eef96`), adaptando únicamente el layout de escalas y offsets al que espera MLX (grupos de 64 en lugar de 256). El resultado ocupa 16 GB en disco con una media de 4,64 bits por peso.

El modelo es multimodal de tipo image-text-to-text, con torre de visión también cuantizada (módulos INT4 e INT8 importados de la misma forma) y pipeline conversacional. Su relevancia radica en que permite ejecutar en Apple Silicon (vía MLX/oMLX) un modelo de 30B entrenado con quantization-aware training para 4 bits, manteniendo una calidad muy cercana al release BF16: KL de 0,0561 frente a BF16 y perplejidad de 4,138 (frente a 3,999 en BF16) sobre 32.704 posiciones de evaluación.

La ficha se basa exclusivamente en la información pública del repositorio; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de visión; detalles internos no disponibles |
| Parametros totales | 30B (según el nombre del modelo; recuento no verificado en el repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se documenta una prueba con prompt de 116.180 tokens) |
| Tipos de cuantizacion | INT4 con quantization-aware training (4,64 bits por peso de media); torre de visión con módulos INT4 e INT8 |
| Idiomas soportados | no disponible (la evaluación de calidad cubre 8 idiomas) |
| Licencia | Apache 2.0 (licencia y política de uso de Meta, sin cambios) |
| Formato de pesos | safetensors en layout MLX |
| Libreria | mlx |
| Tamano del repo | 17,4 GB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B-INT4 |

## Arquitectura y entrenamiento

La información disponible indica que Meta entrenó el modelo con quantization-aware training para operar directamente a 4 bits y publicó esos pesos cuantizados. La arquitectura es un transformer multimodal con torre de visión, aunque no se detallan el número de capas, la dimensión del modelo, el mecanismo de atención ni la composición del dataset de entrenamiento. Tampoco se especifica si hubo fases de RLHF o DPO.

La innovación técnica de este repositorio concreto está en la conversión de layout: Meta almacena una escala y un offset por cada 256 pesos, mientras que MLX usa grupos de 32, 64 o 128; aquí cada escala y sesgo se repite sobre grupos de 64. Las escalas y sesgos se guardan en BF16 y se reajustan por grupo, con un error frente a los pesos decodificados de Meta de 0,014 de un paso de cuantización RMS. La conversión se realizó con `myron quant import-glimmer` del proyecto myron, que relee origen y salida tras escribir y falla si algún código difiere; el repositorio incluye `myron-import.json` como recibo con los hashes de origen.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline image-text-to-text).
- Comprensión de imágenes: lectura de texto en imágenes, posiciones, colores, imágenes anchas y altas (verificado en tarjetas de layout). El vídeo no está verificado.
- Soporte de tool calls (la evaluación de calidad incluye posiciones de tool calls).
- Capacidades multilingües: la evaluación cubre 8 idiomas, aunque la lista concreta no está disponible.
- Generación de código y prosa (incluidos en el conjunto de evaluación de 32.704 posiciones).
- Decodificación especulativa mediante el drafter DFlash-2, que eleva el decode de 16,4 a 34,5 tok/s.
- KV cache en 8 bits como opción (reduce a la mitad la memoria de caché).

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con oMLX 0.8.7 o superior en Apple Silicon, con 16 GB en disco y decodificación de 16,4 tok/s (34,5 tok/s con el drafter), adecuado para asistentes de escritorio sin conexión a la nube.
- Procesamiento de documentos con imágenes: la torre de visión permite leer texto y layout en capturas, formularios o tarjetas; útil para extracción de información en pipelines locales.
- Prompts largos con contexto extenso: se ha medido un prompt de 116.180 tokens con prefill de 339 tok/s y decode de 13,2 tok/s (332 y 14,9 tok/s con KV en 8 bits y la mitad de memoria de caché), lo que lo hace viable para analizar repositorios o documentos largos.
- Agentes con tool calling: el modelo soporta llamadas a herramientas, por lo que puede integrarse en flujos de agente multi-paso con funciones externas.
- Generación de código asistida: la evaluación de calidad incluye código; puede usarse como asistente de programación local en entornos MLX.
- Servicio multilingüe: con 8 idiomas evaluados, es apto para atención al usuario o generación de contenido en varios idiomas, aunque la lista exacta no está publicada.
- Evaluación e investigación de cuantización: el repositorio sirve como referencia reproducible para comparar QAT frente a redondeo posterior a 4 bits (KL 0,0561 frente a 0,0527 del BF16 redondeado, con perplejidad 4,138 frente a 4,155).

## Benchmarks y rendimiento

Calidad medida sobre 32.704 posiciones retenidas (prosa, código, 8 idiomas, tool calls) frente al release BF16, en M5 Pro de 64 GB con oMLX 0.8.7 y MLX 0.32.5:

| Modelo | KL a BF16 | Mismo top token | Perplejidad |
|---|---|---|---|
| BF16 | 0 | 100% | 3,999 |
| Meta INT4 tal como se entrenó | 0,0559 | 92,30% | 4,137 |
| Este repo (MLX) | 0,0561 | 92,22% | 4,138 |
| BF16 redondeado a 4 bits sin entrenamiento | 0,0527 | 92,38% | 4,155 |

Rendimiento en M5 Pro (64 GB):
- Decode: 16,4 tok/s sin drafter; hasta 34,5 tok/s con el drafter DFlash-2.
- Prompt de 116.180 tokens: prefill 339 tok/s, decode 13,2 tok/s; con KV en 8 bits, 332 tok/s de prefill y 14,9 tok/s de decode, con la mitad de memoria de caché.
- Con el drafter, el texto greedy coincide con el greedy sin drafter hasta el primer empate entre los dos tokens más probables; en tres prompts, uno fue idéntico hasta el final y dos divergieron en un empate dentro de dos pasos BF16 de los logits.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 16 GB en disco con 4,64 bits por peso; se ha ejecutado en un M5 Pro con 64 GB de memoria unificada. No se indica el mínimo exacto de memoria.
- GPU recomendadas: Apple Silicon con MLX (M5 Pro verificado). No hay datos de ejecución en GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no hay datos para GPU de consumo NVIDIA porque el formato es MLX.
- Opciones de despliegue: oMLX 0.8.7 o superior (con soporte de drafter DFlash-2). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: decode de 16,4 tok/s (hasta 34,5 tok/s con drafter); prefill de 339 tok/s en un prompt de 116.180 tokens.
- Configuración de muestreo recomendada: temperature 1.0, top_p 0.95, top_k 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL a BF16 / perplejidad) | Licencia | Formato |
|---|---|---|---|---|---|
| Este repo (Muse-Glimmer 1.5 30B INT4 MLX) | 30B | no disponible | 0,0561 / 4,138 | Apache 2.0 | MLX safetensors |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B | no disponible | 0,0559 / 4,137 | Apache 2.0 | safetensors (formato Meta) |
| Muse-Glimmer 1.5 30B BF16 | 30B | no disponible | 0 / 3,999 | Apache 2.0 | safetensors |
| Muse-Glimmer-1.5-30B-oQ4e-MLX (16,5 GB) | 30B | no disponible | no disponible | Apache 2.0 | MLX safetensors |

Los tres primeros son el mismo modelo en distintas representaciones; el cuarto es otra build MLX del mismo autor. No se dispone de datos de modelos de otros fabricantes para comparar.

## Limitaciones y advertencias

- El formato es exclusivo de MLX: no es directamente utilizable en vLLM, llama.cpp, Ollama ni TGI sin conversión.
- El vídeo como entrada no está verificado; solo se han comprobado imágenes estáticas.
- La lista de idiomas soportados no está publicada; solo se sabe que la evaluación cubre 8 idiomas.
- La longitud de contexto máxima no está documentada; la prueba de 116.180 tokens demuestra que funciona a esa longitud, pero no confirma el límite.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o tasas de alucinación.
- Sesgos: no hay información sobre sesgos conocidos.
- La licencia Apache 2.0 se acompaña de la política de uso de Meta (`USAGE_POLICY.md`), que debe revisarse antes de uso comercial.
- El recuento de parámetros no está verificado en el repositorio; el tamaño de 30B procede del nombre del modelo.
- La calidad del drafter DFlash-2 puede divergir del greedy sin drafter en empates de tokens, como se documenta en la model card.
- El modelo base es una versión INT4 ya cuantizada por Meta; no se debe recuantizar desde BF16 si se quiere conservar el efecto del entrenamiento QAT.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Avifenesh/Muse-Glimmer-1.5-30B-INT4-MLX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Drafter DFlash-2: https://huggingface.co/Avifenesh/Muse-Glimmer-1.5-30B-INT4-assistant-MLX
- Build oQ4e de 16,5 GB: https://huggingface.co/Avifenesh/Muse-Glimmer-1.5-30B-oQ4e-MLX
- Herramienta myron: https://github.com/avifenesh/myron
