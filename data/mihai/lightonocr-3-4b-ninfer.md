# mihai/LightOnOCR-3-4B-NInfer

## Resumen

LightOnOCR-3-4B-NInfer es un artefacto de inferencia empaquetado por el usuario mihai a partir del modelo OCR multimodal lightonai/LightOnOCR-3-4B, un checkpoint de visión y lenguaje de aproximadamente 4.000 millones de parámetros construido sobre la arquitectura Qwen3.5 con componentes GDN (atención lineal de estado recurrente) y una torre de visión dedicada. El paquete no es un GGUF ni un checkpoint estándar de Transformers: es un formato propietario `.ninfer` que solo se ejecuta mediante el motor NInfer-all, una alternativa de código abierto a vLLM para servir modelos multimodales.

El modelo resuelve la transcripción y el grounding de documentos: convierte imágenes de páginas (facturas, tablas, fórmulas, columnas múltiples) en Markdown o texto plano, y opcionalmente devuelve cajas delimitadoras en coordenadas normalizadas 0-1000. Su relevancia inmediata es operativa: el autor publica una comparativa medida en una RTX 4090 frente a vLLM 0.27.1 con el mismo checkpoint en BF16, en la que NInfer registra 26,13 páginas por minuto con concurrencia 1 (frente a 23,56 de vLLM) y 89,69 páginas por minuto con concurrencia 4 (frente a 63,22), es decir, entre 1,11x y 1,42x más rápido según el nivel de concurrencia.

La licencia es Apache 2.0, heredada del modelo base, y el repositorio ocupa 8,6 GB, coherente con pesos BF16 de un modelo de 4.000 millones de parámetros sin cabecera MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5 con tensores GDN de estado recurrente y torre de vision BF16) |
| Parametros totales | 4B (segun el nombre del modelo; no disponible el desglose exacto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 18.000 tokens (valor usado en el comando de servicio documentado) |
| Tipos de cuantizacion | Texto en BF16; vision en BF16 (mmproj) con variantes oficiales Q4/Q5/Q6/Q8 del formato `qwen3_8_27b_gguf` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer-all); no es GGUF ni Transformers |

## Arquitectura y entrenamiento

El modelo base LightOnOCR-3-4B combina un decodificador de lenguaje Qwen3.5 con capas GDN (atención lineal con estado recurrente, implementada mediante tensores `attn_qkv`, `attn_gate`, `ssm_beta`, `ssm_alpha`) y un codificador de visión separado. El checkpoint oficial no incluye cabecera MTP (`mtp_num_hidden_layers` está fijado a 0), por lo que no hay decodificación especulativa mediante predicción multi-token. El autor del artefacto documenta que la conversión partió de la revisión `b71010f095dc3735de7ee6b9969bff8f8f50b39a` y que, para compatibilidad con NInfer-all en el commit `76fb72f0cc10`, los tensores fusionados `attn_qkv_gate` y `ssm_beta_alpha` se separaron de nuevo en `attn_qkv`/`attn_gate` y `ssm_beta`/`ssm_alpha` antes del empaquetado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus, el uso de RLHF o DPO, ni la receta de ajuste fino del modelo base. Sí consta que LightOnOCR-3-4B está entrenado para funcionar con el modo de razonamiento desactivado: la plantilla de chat se hereda del modelo base con las etiquetas think desactivadas por defecto, y el servidor debe arrancarse con `--no-thinking` (o enviar `chat_template_kwargs.enable_thinking=false`).

## Capacidades

- Transcripción de imágenes de documentos a Markdown o texto plano, con prompt vacío para transcripción literal.
- Modo `grounding`: devuelve cajas delimitadoras normalizadas en el rango 0-1000 junto con el texto, mediante el prompt `grounding`.
- Documentos complejos: tablas, fórmulas matemáticas y maquetación a varias columnas; el autor reporta resultados idénticos a vLLM en transcripción plana de estos tipos de página.
- Entrada multimodal: imágenes servidas con el flag `--vision`; sin él, las peticiones de imagen fallan con el error `vision_disabled`.
- Generación de texto y razonamiento sobre el contenido de la imagen; el modo thinking está desactivado de fábrica y no se documenta su habilitación.
- Multi-turno no documentado explícitamente; la longitud de contexto operativa declarada es de 18.000 tokens.
- Tool calling / function calling: no documentado.
- Capacidades de audio: no disponibles.

## Casos de uso

- Digitalización masiva de archivo documental: el modelo acepta páginas de unos 2048 px en el lado mayor y, según la medición del autor, sostiene 89,69 páginas por minuto con concurrencia 4 en una RTX 4090, lo que lo hace adecuado para lotes de escaneos de archivo administrativo.
- Extracción de datos de facturas y recibos: el modo `grounding` conserva la posición de cada campo en coordenadas 0-1000, de modo que un pipeline posterior puede asociar importes, fechas y emisores sin depender solo del orden del texto.
- Conversión de documentación técnica con fórmulas a Markdown: el autor verifica que la transcripción de tablas, matemáticas y columnas múltiples coincide con la salida de vLLM, por lo que sirve para ingerir manuales y papers en bases de conocimiento RAG.
- Extracción de tablas para analítica: la transcripción a Markdown de tablas permite alimentar hojas de cálculo o pipelines ETL a partir de PDFs paginados.
- Procesamiento con requisitos de soberanía de datos: al ejecutarse sobre un formato y un motor locales con licencia Apache 2.0, puede desplegarse en infraestructura propia sin enviar páginas a servicios de terceros.
- Benchmarking de infraestructura de inferencia OCR: el artefacto incluye un script de servicio reproducible con NInfer-all (`--vision --no-thinking --max-context 18000 --kv-dtype bf16`), útil para comparar motores de servicio en servidores con GPU.

## Benchmarks y rendimiento

El autor publica una comparativa de rendimiento en una RTX 4090, sobre cinco páginas (transcripción plana y grounding), lado mayor de 2040 px, temperatura 0,2 y top_p 0,9, frente a vLLM 0.27.1 en BF16 con el mismo checkpoint:

| Motor | Concurrencia | Tiempo total | Paginas/min |
|---|---:|---:|---:|
| vLLM BF16 | 1 | 25,47 s | 23,56 |
| NInfer | 1 | 22,96 s | 26,13 |
| vLLM BF16 | 4 | 9,49 s | 63,22 |
| NInfer | 4 | 6,69 s | 89,69 |

El autor precisa que no se trata de un resultado con predicción multi-token (300 tok/s): el modelo no tiene cabecera MTP y una parte importante del tiempo por página se consume en la codificación de visión y el prefill de la imagen. En calidad, las tablas, las matemáticas y la transcripción plana a varias columnas coincidieron exactamente con vLLM; las cajas de grounding permanecieron en 0-1000 y se desviaron como máximo unos pocos píxeles; el formato de recibos y el estilo del Markdown plano en rumano sí difirieron, aunque el texto transcrito siguió siendo utilizable.

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K ni específicos de OCR como OmniDocBench) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 8,6 GB con texto y visión en BF16, por lo que se necesita aproximadamente ese espacio de pesos más KV cache; el autor arranca el servidor con `--kv-dtype bf16` y contexto máximo de 18.000 tokens.
- GPU recomendadas: el autor aporta mediciones sobre una RTX 4090, es decir, un modelo de consumo de gama alta con 24 GB VRAM.
- Encaje en GPU de consumo: sí, según la medición en RTX 4090; no hay datos para GPU con menos de 24 GB, y no se documentan cuantizaciones del artefacto `.ninfer` completo (la cuantización Q4/Q5/Q6/Q8 se refiere a la torre de visión dentro del formato).
- Opciones de despliegue: NInfer-all (`ninfer-serve`), exclusivamente; el archivo no funciona con llama.cpp, vLLM, Ollama ni TGI. Como referencia comparativa, el mismo checkpoint en BF16 se evaluó con vLLM 0.27.1.
- Rendimiento: 26,13 páginas/min con concurrencia 1 y 89,69 páginas/min con concurrencia 4 en RTX 4090 con páginas de 2040 px de lado mayor.
- Requisitos de operación: el flag `--no-thinking` es obligatorio para el uso previsto; `repetition_penalty` solo se acepta con el valor 1 (enviar 1,15 está explícitamente desaconsejado).

## Comparativa con modelos similares

No se han encontrado modelos comparables en la información disponible, ya que la búsqueda web no devolvió referencias a modelos OCR. La única comparativa disponible es la del propio motor frente al mismo checkpoint servido en vLLM:

| Configuracion | Parametros | Contexto | Licencia | Rendimiento (paginas/min, concurr. 4) | Formato |
|---|---|---|---|---|---|
| LightOnOCR-3-4B via NInfer (RTX 4090) | 4B | 18.000 | Apache 2.0 | 89,69 | `.ninfer` |
| LightOnOCR-3-4B via vLLM 0.27.1 BF16 (RTX 4090) | 4B | no disponible | Apache 2.0 | 63,22 | Safetensors (checkpoint original) |

## Limitaciones y advertencias

- Dependencia total de NInfer-all: el archivo no es GGUF ni un checkpoint de Transformers y no puede cargarse con llama.cpp, vLLM o TGI; sin el motor NInfer-all en el commit `76fb72f0cc10` o superior compatible, el artefacto es inservible.
- El modo de razonamiento está desactivado por diseño; no se documenta soporte fiable del modo thinking.
- Requisitos de prompt y tamaño: las páginas deben ir a unos 2048 px en el lado mayor; la transcripción literal requiere prompt vacío y el grounding exige el prompt exacto `grounding`.
- `repetition_penalty` debe ser 1; otros valores no están soportados por el motor.
- Diferencias de calidad documentadas: el estilo del Markdown plano en rumano y el formato de recibos difieren respecto a vLLM, aunque el texto extraído sigue siendo utilizable.
- Riesgo de alucinación y sesgos: no hay datos publicados sobre tasas de alucinación en OCR, idiomas de entrenamiento ni sesgos conocidos; la lista de idiomas soportados no está disponible.
- Reputación del artefacto: publicado por un usuario individual (mihai) con 0 descargas y 0 likes en el momento de la consulta; la verificación de integridad depende de `SHA256SUMS` y del archivo `conversion.json` incluidos en el repositorio.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial; deben cumplirse las obligaciones de atribución y aviso habituales.
- Sin cabecera MTP ni soporte de decodificación especulativa; no cabe esperar rendimientos de cientos de tokens por segundo en generación pura.

## Enlaces

- Hugging Face (artefacto NInfer): https://huggingface.co/mihai/LightOnOCR-3-4B-NInfer
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-4B
- Motor NInfer-all: https://github.com/iamwavecut/ninfer-all
- No se encontraron otros enlaces relevantes en la búsqueda web (los resultados devueltos hacen referencia al nombre propio Mihai y no al modelo).
