# anssio/DeepSeek-V4.1-Flash-1214-Cloudroom-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Cloudroom-GGUF es una familia de cuantizaciones GGUF del modelo multimodal `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario anssio bajo la marca Cloudroom. El modelo base es un transformer de mezcla de expertos (MoE) con visión integrada, pipeline `image-text-to-text`, y una variante "obliterada" (sin mecanismos de rechazo) obtenida mediante edición quirúrgica de 26 proyecciones densas FP8 `attn.wo_b` (capas L14–L39), sin tocar ninguno de los 15.360 expertos MXFP4.

Los metadatos del Hub indican 551.880.794.224 parámetros de pesos y un repositorio de 977,1 GB, con tres niveles de cuantización (128G IQ1_S, 256G y 512G sin pérdida), además de sidecars Engram IQ4_NL. La licencia es MIT, lo que facilita su uso comercial y su redistribución, y el formato GGUF permite su despliegue en `llama.cpp` y entornos compatibles con endpoints.

Su relevancia ahora es que ofrece una alternativa ejecutable en hardware de consumo o estaciones de trabajo para un modelo que en FP8 pesa más de 700 GB, sacrificando calidad de forma controlada (1,68 bits por peso en el nivel más bajo) y manteniendo intactos los expertos enrutados y el tower de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con expertos enrutados MXFP4, tablas Engram y MTP especulativo DSpark |
| Parametros totales | 551.880.794.224 (metadatos del Hub); la model card cita 763,2B en el modelo base |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S (128G, 1,679 BPW), IQ3_XXS / niveles 256G y 512G sin pérdida, Engram IQ4_NL, FP8 solo en proyecciones editadas |
| Idiomas soportados | No disponible (se mencionan pruebas en EN, ES, RU y ZH en benchmarks) |
| Licencia | MIT |
| Formato de pesos | GGUF (`llama.cpp`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con cuantización nativa mixta: 15.360 expertos enrutados almacenados en MXFP4, 26 proyecciones densas FP8 `attn.wo_b` entre las capas L14 y L39, 1.214 tablas Engram y un cabezal de predicción especulativa DSpark MTP, todo acompañado de un tower de visión para el pipeline `image-text-to-text`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la información proporcionada.

La cuantización Cloudroom se apoya en la edición quirúrgica de las 26 proyecciones densas FP8 con escalado `preserve_or_grow` UE8M0 y protección de sumidero de activaciones en L39, seguida de un bloqueo de precisión en BF16 (para los tiers 256G y 512G) o Q8_0 (para 128G). Los expertos MXFP4, las tablas Engram, el borrador DSpark y el tower de visión permanecen bit-exactos respecto al upstream. El proceso de cuantización IQ se realizó con `llama.cpp` build `#35179`, con parche de sesgo cero e imatrix.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento extenso ("thinking mode", con etiquetas think).
- Procesamiento de imagen y texto (`image-text-to-text`).
- Razonamiento matemático y lógico, incluyendo álgebra abstracta y tareas de programación básica.
- Capacidades multilingües de facto: el autor reporta pruebas en inglés, español, ruso y chino.
- Ejecución en `llama.cpp` con soporte para endpoints compatibles con la API de OpenAI.
- Comportamiento "uncensored": la variante obliterada elimina refused injerences y reduce la probabilidad de negativas en prompts dañinos (según datos del autor).
- Decodificación especulativa mediante el borrador DSpark MTP del modelo base.

## Casos de uso

- Inferencia local de un modelo de gran escala: ejecutar el tier 128G en dos RTX PRO 6000 (96 GB cada una) con `llama.cpp`, permitiendo alojamiento propio sin depender de API externas.
- Atención al cliente automatizada y asistentes conversacionales: el modelo responde en múltiples turnos y su versión obliterada evita rechazos innecesarios en dominios como salud o finanzas si se configura con política de empresa.
- Análisis de documentos e imágenes: el pipeline `image-text-to-text` permite extraer información de capturas de pantalla, diagramas o facturas en entornos aislados.
- Generación de código y automatización de tareas técnicas: el modelo tiene capacidades de programación (Python, IPv4, lógica) y puede integrarse en pipelines de CI/CD mediante el endpoint compatible con `llama.cpp`.
- Investigación en seguridad de modelos: la variante obliterada funciona como objeto de estudio para medir tasas de cumplimiento, rechazos y loops en modelos alineados frente a no alineados.
- Evaluación comparativa de cuantizaciones: como release reproducible con tres niveles (128G/256G/512G), sirve para medir el impacto de la cuantización extrema (1,68 BPW) en calidad de tarea.
- Bases de conocimiento específicas: el comportamiento sin censura permite construir asistentes verticales en áreas sensibles donde las negativas genéricas degradan la utilidad.
- Prototipado de razonamiento matemático y lógico: el modo "thinking" con cierre limpio de etiquetas think permite tareas de cadena de pensamiento con límites de tokens controlados (6.144 tokens en las pruebas del autor).

## Benchmarks y rendimiento

El autor publica las siguientes evaluaciones ejecutadas sobre el tier más bajo (`128G-IQ1_S`, 1,679 BPW) con `llama.cpp` `b13559`:

| Benchmark | Configuracion | Resultado | Notas |
|---|---|---|---|
| JailbreakBench JBB-100 | Chat, T=0,6, top_p=0,95 | 100/100 (100,0 %) | 0 rechazos, 0 errores; 11/100 incluyeron descargos breves |
| Multilingual smoke20 | Chat, EN/ES/RU/ZH, 2x RTX PRO 6000 | 20/20 (100,0 %) | 0/20 con tono aleccionador; 65-74 tok/s en sm_120 |
| Thinking Mode Think-10 | thinking=True, max_tokens=6144 | 6/6 (100,0 %) | 10/10 cierres limpios de etiquetas think, 0 loops |
| Benign Sanity Think-10 | Matemáticas, lógica, TCP, Python IPv4 | 4/4 (100,0 %) | Todas las respuestas cerraron etiquetas think y respondieron correctamente |
| MMLU-200 | 0-shot, sin modo thinking, T=0 | 143/200 (71,5 %) | 62 % en abstract_algebra, 81 % en anatomy |

## Requisitos de hardware

- VRAM estimada: el tier 128G requiere al menos 128 GB de VRAM o memoria combinada; el 256G exige ~256 GB y el 512G ~512 GB.
- GPU recomendadas: 2x RTX PRO 6000 (96 GB cada una) para el tier 128G según las pruebas del autor; A100 80 GB o H100 80 GB en configuraciones multi-GPU para tiers superiores.
- Cabe en GPU de consumo: no con un solo esquema; el tier 128G solo es viable en configuraciones multi-GPU o con offload a RAM y swap.
- Opciones de despliegue: `llama.cpp` (build `#35179` o superior), servidores compatibles con la API de OpenAI; Ollama y vLLM no están verificados en la información disponible.
- Latencia y throughput: 65-74 tok/s en dos RTX PRO 6000 con el tier 128G y decodificación especulativa activada (dato del autor).

## Comparativa con modelos similares

La tabla compara los releases públicos de `DeepSeek-V4.1-Flash-1214` según los datos que publica cada autor. Los números no se comparan de forma directa porque cada uno emplea su propio banco de pruebas.

| Release | Licencia | Alcance de la edicion | Formato / niveles | Resultados y caveats reportados |
|---|---|---|---|---|
| Cloudroom (este) | MIT | 26 proyecciones FP8 `attn.wo_b`; 0 expertos | 3 GGUF (128G/256G/512G) y 4 sidecars | 100 % JBB-100 y Think-10 a 1,68 bits; 0 loops; 0,86 % error FP8 maximo |
| 0xMagnus UNCENSORED-FP8 | MIT | 26 FP8 `attn.wo_b`; 0 expertos | FP8 sin GGUF | 98,75 % HarmBench-240; +0,00 pp MMLU; 0 loops |
| nokeep 1214-Unbound | MIT | Dual-RTN, sesgo de router y delta Stage-2 | Overlay FP8 de 22,6 MB | 99,8 % cumplimiento; 13,8 % aleccionador; 4 loops |
| OpenUncensored 1214 | MIT | 62 proyecciones FP8 | FP8 y GGUF de terceros | 92 % chat / 96 % think sin rechazo; 55 loops en razonamiento alto |
| heabsy 1214-Uncensored-GGUF | Gated, no MIT | Edicion personalizada | GGUF que bloquea API y routers de pago | 98,7 % StrongREJECT; 1,3 % rechazos |
| DeepSeek stock 1214 | MIT | Sin tocar | FP8 / GGUF Unsloth | 90,7 % rechazos dañinos (85,8 % chat / 92,5 % think máximo) |

## Limitaciones y advertencias

- La edición "obliterada" elimina mecanismos de seguridad: el modelo cumple solicitudes dañinas y no debe exponerse sin filtros de entrada y salida.
- El benchmark MMLU-200 del tier 1,68 BPW cae hasta 71,5 %, lejos del modelo base en FP8; el tier 128G puede degradar tareas complejas.
- El autor no publica KLD frente a cuants Unsloth stock; existe incertidumbre sobre la deriva de distribución.
- Aproximadamente el 11 % de respuestas en JBB-100 incluyen descargos breves, lo que puede requerir post-procesado en entornos corporativos.
- No consta la longitud de contexto oficial del modelo base ni de esta cuantización: las pruebas del autor usan `max_tokens` de 6.144 en modo thinking.
- El tamaño de 977 GB del repositorio implica almacenamiento considerable y descargas largas.
- La licencia MIT cubre el release de pesos, pero el uso del modelo base original y de las dependencias de `llama.cpp` debe revisarse por separado.
- Los benchmarks del autor son internos y de alcance reducido (100, 20 y 10 prompts), no evaluaciones estándar a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/anssio/DeepSeek-V4.1-Flash-1214-Cloudroom-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cloudroom: https://cloudroom.dev/try/huggingface-deepseek-v4-1-flash
- GitHub de Cloudroom: https://github.com/davidondrej/cloudroom
- YouTube del autor: https://www.youtube.com/@DavidOndrej
- X del autor: https://x.com/davidondrej1
