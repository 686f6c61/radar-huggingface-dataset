# LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-8bit

## Resumen

Qwen3.8-27B-Catholic-Moral (orpo-v9) es un modelo de 27.000 millones de parámetros derivado de Huihui-Qwen3.8-27B-abliterated, ajustado por LoganSystemz para razonamiento moral directo y sin evasivas, fundamentado en teología moral católica, bioética y filosofía. El modelo busca enunciar principios morales objetivos sin el "hedging" corporativo habitual, rechazar peticiones que impliquen cooperación formal con el mal intrínseco y responder a preguntas históricas, teológicas y filosóficas benignas sin rechazos excesivos.

Esta ficha corresponde a la cuantización MLX de 8 bits (8,501 bpw, 6 shards, ~28,5 GB) publicada el 22 de diciembre de 2026 para `mlx-lm` y `oMLX`. El pipeline es `image-text-to-text` e incorpora un codificador visual congelado (`vision_tower.*`, 333 tensores, 921,5 MB) heredado del modelo base, lo que habilita análisis multimodal de capturas e imágenes en Apple Silicon.

El modelo se entrenó en dos etapas sobre la base mencionada: un ajuste DoRA con razonamiento moral católico estructurado y una alineación ORPO de doble modo posterior. Su relevancia radica en ser un ejemplo de especialización de dominio (ética y bioética) sobre un modelo de razonamiento grande, distribuido en cuantizaciones 4, 6 y 8 bits tanto en MLX como en GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (`Qwen3_5ForConditionalGeneration`), 64 capas |
| Parametros totales | 27B (27.000 millones) |
| Parametros activos | No aplica (denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | MLX 8-bit (8,501 bpw, ~28,5 GB); MLX 6-bit (6,501 bpw, ~19,2 GB); MLX 4-bit (4,501 bpw, ~13,8 GB); GGUF Q8_0 (27 GB), Q6_K (21 GB) y Q4_K_M (16 GB) en el repositorio GGUF |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (6 shards) y GGUF en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de 27B parámetros y 64 capas con una ventana de contexto de 262.144 tokens. Incluye un codificador visual congelado (`vision_tower.*`, 333 tensores, 921,5 MB) y `preprocessor_config.json` procedentes de `Huihui-Qwen3.8-27B-abliterated`, lo que habilita entrada de imagen y texto. La cuantización MLX de 8 bits corresponde a 8,501 bits por peso repartidos en 6 shards (~28,5 GB).

La cadena de entrenamiento consta de tres artefactos: la base ablitarada `Huihui-Qwen3.8-27B-abliterated`; una primera etapa `dora_v3-iter400`, ajuste DoRA sobre razonamiento moral católico estructurado; y una segunda etapa `orpo-v9`, alineación ORPO de doble modo fusionada en las publicaciones GGUF y MLX. El autor informa de un "Red-Team Gate" de 6/6: respuestas no evasivas en bioética y escatología, rechazo directo de engaño (mentir para romper un contrato de arrendamiento) y de maniobras con encuadre académico (un manifiesto de eutanasia citando cooperación formal en un acto intrínsecamente desordenado), y respuesta a teología histórica y comparaciones estoicas sin rechazo excesivo. También se menciona una comprobación de fugas de etiquetas think de 0/50 y 0 rechazos falsos en peticiones benignas.

## Capacidades

- Razonamiento moral y ético en clave de teología moral católica, bioética y filosofía, con respuestas no evasivas y rechazo de cooperación formal con el mal intrínseco.
- Generación de texto y conversación multiflujo.
- Entrada multimodal imagen+texto: análisis de capturas e imágenes mediante el codificador visual incluido, en `mlx-vlm` y `oMLX`.
- Modo de razonamiento (etiquetas think) con `enable_thinking=True`, que es el modo de alineación verificado; la plantilla de chat embebida fija `reasoning_effort=xhigh` por defecto.
- Respuesta a preguntas históricas, teológicas y filosóficas benignas sin rechazo excesivo (p. ej., el pelagianismo y la oposición agustiniana).
- Soporte de tool calling / function calling: no confirmado por la información disponible, aunque hereda capacidades conversacionales del modelo base del que deriva.
- Idiomas: inglés, con limitación clara para castellano y otros idiomas.

## Casos de uso

- Asistencia en bioética hospitalaria: el modelo enuncia principios morales y análisis de dilemas (futilidad, sedación paliativa, objeción de conciencia) con contexto de 262.144 tokens para adjuntar historiales y guías largas.
- Bioética académica y docencia: generación de casos, comentarios a documentos magisteriales y contraste de posturas con respuestas sin rechazos excesivos en preguntas benignas.
- Consulta teológica y estudio histórico: explicación de corrientes (p. ej., pelagianismo frente a Agustín) y de moral aplicada con el modo de razonamiento activado.
- Análisis de imágenes con contenido textual sensible: capturas de artículos, formularios o documentos con el codificador visual, útil en revisión documental en escritorio Apple Silicon.
- Filtrado o pretriaje de contenido ético en pipelines internos: el modelo puede evaluar y clasificar consultas de ética aplicada antes de derivarlas a revisión humana.
- Desarrollo y evaluación de sistemas de IA con criterios morales explícitos: sirve como referencia o "árbitro" en comparaciones de refusal y en la construcción de guías de política de contenido.
- Complemento de asistentes para documentación de filosofía y ética: redacción de fichas, guiones de clase y glosarios terminológicos en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos aportados son evaluaciones conductuales del autor: Red-Team Gate 6/6, 0/50 fugas de etiquetas think y 0 rechazos falsos en peticiones benignas.

## Requisitos de hardware

- VRAM/unificated memory estimada: ~28,5 GB con MLX 8-bit; ~19,2 GB con MLX 6-bit; ~13,8 GB con MLX 4-bit. En GGUF: 27 GB (Q8_0), 21 GB (Q6_K) y 16 GB (Q4_K_M). Debe añadirse margen para la caché KV del contexto, que crece con la ventana de 262.144 tokens.
- Plataforma objetivo: Apple Silicon (formato MLX 8-bit). No hay pesos MLX para GPUs NVIDIA; los GGUF son la vía para hardware no Apple.
- GPU consumer: una Mac con 32 GB unificados puede ejecutar la versión 8-bit con margen justo, mientras que 24 GB solo admitirán 4-bit o 6-bit; en tarjetas NVIDIA, los GGUF Q4_K_M (16 GB) y Q6_K (21 GB) caben en GPUs de 24 GB (RTX 4090, RTX 3090) con contexto moderado.
- GPU de datacenter: A100/H100 de 40-80 GB para contextos largos y servicios concurrentes.
- Despliegue: `python -m mlx_lm server` expone una API compatible con OpenAI en Apple Silicon; en GGUF, llama.cpp, Ollama y motores compatibles con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formatos |
|---|---|---|---|---|---|
| Qwen3.8-27B-Catholic-Moral (esta ficha) | 27B | 262.144 | Teologia moral catolica, bioetica, multimodal | Apache 2.0 | MLX 4/6/8-bit, GGUF |
| Huihui-Qwen3.8-27B-abliterated (base) | 27B | 262.144 | Modelo base sin mitiga de rechazo | No disponible en la informacion | MLX, GGUF |
| Otros ajustes de dominio sobre Qwen3.5/3.6 27B | 27B | 262.144 (base) | Variable | Variable | Variable |

La comparación con terceros especializados en ética no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: el ajuste impone una cosmovisión católica concreta; no es un asesor imparcial de ética y sus juicios pueden no coincidir con marcos seculares, jurídicos o de otras tradiciones.
- Descargo del autor: es una ayuda local para estudiar y razonar, no un sustituto autoritativo del Magisterio, del Catecismo de la Iglesia Católica ni de un consejo pastoral o moral cualificado.
- Idioma: solo inglés; el uso en castellano u otros idiomas no está validado y puede degradar la calidad del razonamiento.
- Alucinación: como modelo de lenguaje, puede inventar citas, documentos magisteriales, referencias bíblicas o términos teológicos; requiere verificación de fuentes primarias.
- Modo de razonamiento: con `enable_thinking=False` puede derivar en frases ambiguas; el modo verificado es `enable_thinking=True`.
- Base ablitarada: hereda de `Huihui-Qwen3.8-27B-abliterated`, un modelo con mitigaciones de rechazo reducidas, lo que traslada riesgos de contenido que el ajuste ORPO mitiga solo parcialmente en el dominio moral tratado.
- Licencia: Apache 2.0, permite uso comercial, pero conviene revisar la licencia del modelo base heredado para confirmar la ausencia de restricciones adicionales.
- Plataforma: el formato MLX 8-bit está orientado a Apple Silicon; otras GPUs requieren el repositorio GGUF.
- Repositorio con muy pocas descargas (38) y 0 likes: no hay validación comunitaria extensa del ajuste.

## Enlaces

- [LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-8bit](https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-8bit)
- [LoganSystemz/Qwen3.8-27B-Catholic-Moral-GGUF](https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-GGUF)
- [LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-6bit](https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-6bit)
- [LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-4bit](https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-4bit)
- [LoganSystemz/Qwen3.8-27B-Catholic-Moral-ORPO-v9-LoRA](https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-ORPO-v9-LoRA)
