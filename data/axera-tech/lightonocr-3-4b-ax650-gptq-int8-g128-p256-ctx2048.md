# AXERA-TECH/LightOnOCR-3-4B-AX650-GPTQ-Int8-G128-P256-CTX2048

## Resumen

LightOnOCR-3-4B-AX650-GPTQ-Int8-G128-P256-CTX2048 es una conversión cuantizada del modelo de visión y lenguaje lightonai/LightOnOCR-3-4B, publicada por AXERA-TECH para su despliegue sobre los aceleradores de borde de la familia AX650 (AX650N, AX650A, AX8850) mediante el framework de inferencia ax-llm. El modelo original es un sistema OCR de extremo a extremo basado en la arquitectura Qwen3.5 VL que convierte documentos, tablas, facturas, formularios, fórmulas matemáticas, maquetación multicolumna y gráficos en contenido estructurado Markdown o HTML, y opcionalmente devuelve etiquetas de clase y cajas delimitadoras por bloque de página.

La variante publicada aplica cuantización GPTQ Int8 con tamaño de grupo 128, un tamaño de bloque de prefill de 256 tokens y una longitud máxima de contexto de 2048 tokens, con entradas de imagen fijadas a 512×512 píxeles (patch de 16 y fusión espacial de factor 2). El repositorio ocupa 6,4 GB y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial. Su relevancia radica en que traslada un modelo OCR de 4.000 millones de parámetros a hardware de bajo consumo, habilitando pipelines de digitalización documental en el borde sin depender de GPU de servidor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 VL, 32 capas con atención híbrida (`full_attention_interval = 4`, `hidden_size = 2560`) |
| Parámetros totales | 4B (según el nombre del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (`CTX2048`) |
| Tipos de cuantización | GPTQ Int8, group size 128 (`G128`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos cuantizados para ax-llm / AX650 (repositorio de 6,4 GB); no se indica safetensors ni GGUF |

Parámetros adicionales de despliegue:

| Parámetro | Valor |
|---|---|
| Plataforma objetivo | AX650N, AX650A, AX8850 (backend on-chip y backend AXCL PCIe) |
| Tamaño de bloque de prefill | 256 (`P256`, `kv_block_size = 256`) |
| Resolución de entrada visual | 512×512 (`patch_size = 16`, `spatial_merge_size = 2`) |
| Modo de razonamiento | Desactivado por defecto (`enable_thinking = false`) |
| Muestreo por defecto | Greedy (`enable_temperature = false`), `repetition_penalty = 1.15` (ventana 64), `frequency_penalty = 0.1` |
| Modelo base | lightonai/LightOnOCR-3-4B |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 VL del modelo base: un transformer de 32 capas con atención híbrida en la que cada cuarta capa es de atención completa (`full_attention_interval = 4`) y el resto emplea mecanismos de atención lineal, con dimensión oculta de 2560. El codificador visual procesa imágenes de 512×512 píxeles con parches de 16×16 y una fusión espacial de factor 2, lo que reduce el número de tokens visuales antes de alimentar el decoder de lenguaje.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se documenta que el modelo fue entrenado específicamente para dos modos de prompt: transcripción pura con prompt vacío y modo grounding con la palabra `grounding`, de forma que cualquier otra instrucción en texto libre queda fuera de la distribución de entrenamiento. La cuantización GPTQ Int8 con grupo 128 y el particionado de prefill en bloques de 256 tokens son las adaptaciones introducidas por AXERA-TECH para encajar el modelo en la memoria y el flujo de ejecución de los chips AX650.

## Capacidades

- Reconocimiento óptico de caracteres de extremo a extremo sobre documentos completos, con salida en Markdown.
- Extracción de tablas y gráficos a HTML (`<table>`), incluyendo datos numéricos de gráficas.
- Reconocimiento de fórmulas matemáticas y bloques de código.
- Comprensión de maquetación multicolumna y elementos de página: títulos, listas, encabezados, pies, números de página, notas al pie, leyendas, texto lateral e imágenes.
- Modo grounding con etiquetas de clase y cajas delimitadoras normalizadas en el rango 0–1000, con sufijo `+` para bloques que continúan en otra región.
- Descripción breve de imágenes y de elementos gráficos dentro de la página.
- Dos modos de operación controlados por prompt: transcripción (prompt vacío) y grounding (prompt `grounding`).
- Servicio con API compatible con OpenAI (`/v1/chat/completions`) mediante `axllm serve`.
- No se documenta soporte de tool calling, razonamiento multi-paso ni modo de razonamiento activado (el modo think está desactivado por defecto).

## Casos de uso

- Digitalización masiva de facturas y tickets en dispositivos de borde: el modelo convierte la imagen del documento en Markdown o HTML estructurado directamente sobre un AX650, sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad y para volúmenes altos donde el coste por página en GPU de servidor sería prohibitivo.
- Extracción de tablas de informes financieros: con el modo grounding, el modelo devuelve las tablas como HTML y las cajas delimitadoras de cada bloque, permitiendo reconstruir la estructura de la página y validar la posición de cada tabla en el pipeline posterior.
- Procesamiento de formularios y documentos administrativos: la combinación de etiquetas de clase (`title`, `header`, `footer`, `formula`, `footnote`) y coordenadas permite segmentar el documento antes de aplicar reglas de negocio o extracción de campos.
- Archivado de documentación técnica con fórmulas y código: el modelo reconoce bloques `formula` y `code`, útil para digitalizar manuales, artículos científicos o documentación de ingeniería manteniendo la estructura semántica.
- Digitalización de prensa y publicaciones multicolumna: el etiquetado de bloques `text`, `title`, `caption`, `aside_text` y `header_image` facilita reordenar el flujo de lectura de páginas con maquetación compleja.
- Servicio OCR interno expuesto por HTTP: el modo `axllm serve` ofrece un endpoint compatible con OpenAI, de modo que aplicaciones existentes que ya consumen la API de chat pueden sustituir el backend por este modelo sin reescribir el cliente.
- Extracción de datos de gráficos: el modelo genera una descripción breve de la imagen y extrae los datos de la gráfica como tabla HTML, lo que sirve para alimentar bases de datos a partir de informes en papel o PDF escaneado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Plataforma objetivo: aceleradores AX650N, AX650A y AX8850, con backend on-chip o backend AXCL sobre PCIe (x86 y aarch64).
- Memoria: el registro de inicialización del ejemplo muestra `remain_cmm(5090 MB)` tras cargar los 35 ficheros de modelo, lo que indica que el modelo cuantizado requiere del orden de 5 GB de memoria disponible en el dispositivo.
- No se documenta ejecución sobre GPU convencionales (A100, H100, RTX 4090) ni sobre CPU genérica; el repositorio está empaquetado para ax-llm y no incluye pesos en safetensors ni GGUF para vLLM, llama.cpp, Ollama o TGI.
- Despliegue: `axllm run` para modo interactivo y `axllm serve` para servicio HTTP compatible con OpenAI en el puerto indicado (por defecto 8000).
- Latencia y throughput: no disponibles. El log de ejemplo muestra un tiempo de inicialización de aproximadamente 66 segundos para la carga de los 35 ficheros, sin datos de velocidad de inferencia.
- Configuración de dispositivos: `"devices": [0]` en `config.json`, sobrescribible con la variable de entorno `AXLLM_DEVICES`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| LightOnOCR-3-4B-AX650-GPTQ-Int8 (este) | 4B | 2048 | Apache 2.0 | AX650 (ax-llm) | Cuantizado Int8 GPTQ, entrada 512×512, dos modos de prompt |
| lightonai/LightOnOCR-3-4B | 4B | no disponible | Apache 2.0 | GPU / servidor | Modelo base sin cuantizar; arquitectura Qwen3.5 VL |
| Otros modelos OCR de la familia LightOnOCR-3 | no disponible | no disponible | no disponible | no disponible | La model card menciona que el 4B es el mayor y más preciso de la serie |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de esta variante cuantizada frente al modelo base ni frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo solo está entrenado para dos entradas de prompt: cadena vacía y `grounding`. Cualquier instrucción en texto libre se considera fuera de distribución y no se recomienda su uso.
- La longitud de contexto está limitada a 2048 tokens, lo que restringe el tamaño de página procesable y la longitud de la salida estructurada.
- La resolución de entrada visual está fijada en 512×512 píxeles; documentos con texto muy pequeño pueden perder legibilidad tras el redimensionado.
- El modo de razonamiento está desactivado por defecto y no se documenta su activación en esta conversión.
- La cuantización GPTQ Int8 con grupo 128 puede introducir degradación de precisión respecto al modelo base; no se han publicado métricas que cuantifiquen esa pérdida.
- No se especifican los idiomas soportados; la model card está redactada en chino e inglés y no detalla cobertura lingüística.
- El muestreo por defecto es greedy con penalizaciones de repetición y frecuencia; desviarse de esa configuración puede afectar a la estabilidad de la salida.
- El despliegue está atado al framework ax-llm y al hardware AX650; no hay pesos estándar para otros runtimes.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base y los datos de entrenamiento no se detallan, por lo que no se puede evaluar el riesgo de sesgos ni de contenido de terceros.
- Riesgo de alucinación en la transcripción de texto poco legible o en la extracción de datos de gráficos; se recomienda validación posterior en pipelines críticos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/LightOnOCR-3-4B-AX650-GPTQ-Int8-G128-P256-CTX2048
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-4B
- Framework de inferencia ax-llm: https://github.com/AXERA-TECH/ax-llm
- Documentación de configuración de ax-llm: https://github.com/AXERA-TECH/ax-llm/blob/axllm/docs/configuration.md
- Script de instalación de ax-llm: https://raw.githubusercontent.com/AXERA-TECH/ax-llm/axllm/install.sh
- Artículo referenciado en los tags (`arxiv:2601.14251`): https://arxiv.org/abs/2601.14251
