# beamster/Hy4-Flash-Sushi-STQ-2.25bpw

## Resumen

Hy4-Flash-Sushi-STQ-2.25bpw es un empaquetado cuantizado del modelo multimodal tencent/Hy4-flash, preparado por el usuario beamster para el motor de inferencia nativo de Apple Silicon sushi. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos orientada a ejecución en hardware Apple con un presupuesto de memoria muy ajustado: los expertos enrutados del componente MoE se almacenan con cuantización Trellis (STQ) a 2,25 bits de media, mientras que el tronco, el lm_head y los embeddings se guardan a 5 bits.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con torre de visión, capaz de procesar entradas imagen-texto y generar respuestas conversacionales. El checkpoint cuenta con 87.515.023.270 parámetros totales según los safetensors publicados, y el pack declara soporte de contexto de hasta 1.048.576 tokens. La relevancia de esta ficha radica en que demuestra una ruta práctica para servir un modelo multimodal de gran tamaño en Macs con memoria unificada, a costa de una pérdida de calidad medible frente al checkpoint original.

El pack incluye además un borrador de decodificación especulativa (DFly2) cuantizado a 4 bits y las tablas Engram en bf16, que se leen desde el SSD por filas y nunca se cargan en memoria de GPU. El repositorio ocupa unos 175 GB, de los cuales aproximadamente 163 GiB corresponden al despliegue en disco (45 GiB de pesos y 118 GiB de tablas Engram).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de visión (familia hy_v4_flash) |
| Parametros totales | 87.515.023.270 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens |
| Tipos de cuantizacion | STQ (Sushi Trellis Quant): 2,25 bits medios en expertos enrutados (grupos de 2,5, 2,25 y 2 bits), 5 bits en tronco/lm_head/embedding, 4 bits en el drafter DFly2; tablas Engram en bf16 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (otra, derivada de Tencent Hy) |
| Formato de pesos | safetensors empaquetados para sushi (no GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: el pack describe 41 capas con 512 expertos enrutados cada una, lo que da 20.992 expertos en total. La cuantización se aplica de forma heterogénea: dentro de cada capa, los expertos se reparten en grupos de 2,5, 2,25 y 2 bits (154, 204 y 154 expertos respectivamente) usando los codewords bidimensionales PAIR1 y un orden de tiles pair-major. El tronco, el lm_head y los embeddings emplean el codebook SPEC1 a 5 bits. La torre de visión se conserva en bf16 para permitir entrada de imagen.

El pack incorpora un mecanismo de decodificación especulativa mediante el drafter DFly2, cuantizado a 4 bits con SPEC1, que acelera la generación al proponer tokens que el modelo principal verifica. Las tablas Engram, un componente de memoria externa, se mantienen en bf16 y se leen por filas desde el SSD, de modo que no consumen VRAM pero sí ancho de banda de disco. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con ventanas de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text) gracias a la torre de visión incluida en bf16.
- Razonamiento y matemáticas, con degradación medible respecto al checkpoint original (KLD de 0,0399 en math y 0,0875 en reasoning).
- Generación de código, con KLD de 0,0290 en la categoría code.
- Decodificación especulativa integrada mediante el drafter DFly2 para reducir latencia.
- Soporte multilingüe presente en la evaluación del pack (categoría multilingual con KLD de 0,1099), aunque la lista concreta de idiomas no está disponible.
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Asistente conversacional local en Mac: el pack está pensado para sushi en Apple Silicon con macOS 26.2 o superior, de modo que un usuario puede ejecutar un modelo de 87.500 millones de parámetros en memoria unificada sin GPU dedicada, aceptando la pérdida de calidad del cuantizado a 2,25 bits.
- Análisis de documentos e imágenes en local: la torre de visión en bf16 permite enviar capturas, diagramas o páginas escaneadas junto a preguntas de texto, útil para prototipos de accesibilidad o extracción de información sin enviar datos a la nube.
- Procesamiento de contextos muy largos: con hasta 1.048.576 tokens de ventana, se puede resumir o consultar repositorios de documentación, actas o hilos completos en una sola pasada, aunque el rendimiento dependerá del ancho de banda del SSD por las tablas Engram.
- Generación de código en entornos de desarrollo para macOS: la categoría code es la que mejor conserva calidad (KLD 0,0290), por lo que el pack sirve para autocompletado y explicación de fragmentos en un IDE local sobre Apple Silicon.
- Investigación y experimentación con cuantización: el pack publica métricas KLD por categoría frente al checkpoint BF16, lo que lo convierte en un caso de estudio útil para comparar esquemas Trellis de 2,25 bits frente al de 4 bits del mismo autor.
- Despliegue de bajo consumo en estaciones de trabajo Apple: al no requerir GPU dedicada y leer las tablas Engram desde disco, encaja en equipos con memoria unificada limitada donde un checkpoint BF16 completo no cabría.
- Evaluación comparativa de motores de inferencia: permite medir throughput y latencia de sushi frente a otras rutas (llama.cpp, MLX) sobre el mismo modelo base.

## Benchmarks y rendimiento

El autor publica métricas de divergencia KL (KLD) frente al checkpoint original en BF16, medidas por sushi con caché KV de 8 bits y DFly2 desactivado, sobre ocho categorías, 2 prompts de 512 tokens cada uno y 7.859 posiciones puntuadas.

| Pack | KLD | top-1 | Disco |
|---|---|---|---|
| Sushi-STQ-4bpw | 0,0194 | 96,30% | 194 GiB |
| Sushi-STQ-2.25bpw | 0,1022 | 91,72% | 163 GiB |

| Pack | code | math | reasoning | design | wikitext | multilingual | story | science |
|---|---|---|---|---|---|---|---|---|
| Sushi-STQ-4bpw | 0,0060 | 0,0058 | 0,0137 | 0,0166 | 0,0369 | 0,0168 | 0,0500 | 0,0079 |
| Sushi-STQ-2.25bpw | 0,0290 | 0,0399 | 0,0875 | 0,1079 | 0,0802 | 0,1099 | 0,3256 | 0,0368 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: Apple Silicon con macOS 26.2 o superior; el pack solo funciona con el motor sushi 1.8.0 o posterior.
- Espacio en disco: aproximadamente 163 GiB para el despliegue (45 GiB de pesos más 118 GiB de tablas Engram), sobre un repositorio de 175 GB.
- Memoria: los pesos cuantizados a 2,25 y 5 bits deben residir en memoria unificada; las tablas Engram se leen desde el SSD por filas y no se cargan en memoria de GPU, pero exigen almacenamiento rápido.
- GPU dedicadas: no aplica; el pack no está preparado para CUDA ni para GPUs como A100, H100 o RTX 4090.
- Opciones de despliegue: exclusivamente sushi (fork de mlx-serve); no hay soporte para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles; dependen del chip Apple, del ancho de banda del SSD y del uso del drafter DFly2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-Flash-Sushi-STQ-2.25bpw | 87.515.023.270 | 1.048.576 | STQ para sushi | tencent-hy-license | Hugging Face, solo Apple Silicon |
| Hy4-Flash-Sushi-STQ-4bpw | mismo base | 1.048.576 | STQ para sushi | tencent-hy-license | Hugging Face, solo Apple Silicon; KLD 0,0194 y 194 GiB |
| tencent/Hy4-flash (original) | mismo base | no disponible | safetensors BF16 | tencent-hy-license | Hugging Face; referencia de calidad |

Frente al pack de 4 bits del mismo autor, esta versión reduce el disco en unos 31 GiB y el KLD empeora de 0,0194 a 0,1022, con una caída de top-1 de 96,30% a 91,72%. La categoría más afectada es story (KLD 0,3256). No se dispone de comparación con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad apreciable: el KLD global de 0,1022 y un top-1 de 91,72% implican divergencias notables frente al modelo original, especialmente en story, multilingual y design.
- Dependencia de hardware y software: solo funciona en Apple Silicon con macOS 26.2 o superior y sushi 1.8.0 o posterior; no es portable a CUDA ni a otros motores.
- Las tablas Engram se leen desde el SSD en cada uso, por lo que un almacenamiento lento degradará la latencia de forma significativa.
- Licencia Tencent Hy: es una licencia "other" derivada del modelo base; deben revisarse sus términos antes de cualquier uso comercial, y el pack hereda las restricciones del original.
- Idiomas soportados no documentados: no hay lista oficial de lenguas en la información disponible, lo que dificulta garantizar calidad multilingüe.
- Riesgo de alucinación inherente al modelo base, agravado por la cuantización agresiva a 2,25 bits en los expertos.
- No se documentan capacidades de tool calling ni de agentes multi-paso, por lo que no debe asumirse su disponibilidad en producción.
- El repositorio tiene un tamaño elevado (175 GB) y requiere planificación de almacenamiento antes de la descarga.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/beamster/Hy4-Flash-Sushi-STQ-2.25bpw
- Pack hermano de 4 bits: https://huggingface.co/beamster/Hy4-Flash-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Motor sushi: https://github.com/beamivalice/sushi
- Guía de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- mlx-serve (proyecto del que deriva sushi): https://github.com/ddalcu/mlx-serve
