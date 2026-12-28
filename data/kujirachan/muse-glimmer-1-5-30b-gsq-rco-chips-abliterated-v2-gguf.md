# Kujirachan/Muse-Glimmer-1.5-30B-GSQ-RCO-CHiPS-Abliterated-V2-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GSQ-RCO-CHiPS-Abliterated-V2-GGUF es una redistribución en formato GGUF de un modelo de lenguaje de aproximadamente 30.000 millones de parámetros (27.854.794.240 pesos según los metadatos del Hub), publicada por el usuario Kujirachan. No es un entrenamiento original: parte de los ficheros GSQ-RCO de ISTA-DASLab, que a su vez derivan del modelo base Muse-Glimmer-1.5-30B, y aplica encima una receta de modificación de pesos denominada CHiPS V2 orientada a eliminar los mecanismos de rechazo del modelo (abliteration o decensoring).

La aportación técnica de esta versión es que reescribe únicamente entre 33 y 36 de los 731 tensores del checkpoint (proyecciones de salida de atención y proyecciones down de la MLP), manteniendo el resto de tensores, los metadatos y el tamaño de fichero byte a byte idénticos al checkpoint GSQ-RCO original. Cada tensor editado se cuantiza una sola vez desde BF16 con la matriz de importancia de Unsloth, lo que según el autor reduce la distorsión de perplejidad 3,7 veces respecto a la versión V1 y mantiene una retención de la edición del 95,7 % al 100,7 %.

Es relevante para desarrolladores que necesiten un modelo de 30B ejecutable en GPU de consumo con cuantizaciones de 2,5 a 3,24 bits por peso (entre 8,30 GB y 10,75 GB en GPU) y que quieran además un modelo sin filtros de contenido, aunque la ausencia de documentación sobre el entrenamiento original, la falta de datos de benchmarks estándar y el riesgo legal derivado del uso de pesos modificados son factores a sopesar antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (transformer autoregresivo; el nombre de arquitectura en llama.cpp es `muse-glimmer`, sin detalle de capas ni atención en la información proporcionada) |
| Parametros totales | 27.854.794.240 (metadatos del Hub); la etiqueta del modelo indica 30B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en el ejemplo de uso (`-c 32768`); no se documenta el máximo oficial |
| Tipos de cuantizacion | IQ2_XS (2,50 bpw), IQ2_S (2,75 bpw), IQ3_XXS (3,00 bpw), IQ3_S (3,24 bpw); el checkpoint GSQ-RCO original usa además Q2_0, IQ1_S, Q8_0 y BF16 en `token_embd.weight` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors/BF16 |
| Tamaño del repositorio | 48,9 GB (cuatro builds GGUF) |
| Tensores modificados | 35–36 de 731 según el build |
| Descargas / likes | 0 descargas, 3 likes |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (ni tipo de atención, ni número de capas, ni si usa atención lineal o decodificación especulativa). Lo que sí se documenta es la cadena de derivación y el proceso de cuantización. El modelo procede de `meta-models/Muse-Glimmer-1.5-30B`, pasa por la cuantización GSQ-RCO de ISTA-DASLab, y sobre esos ficheros se aplica la receta CHiPS V2, que edita 15 proyecciones `attn_output.weight` (bloques 8, 12, 13, 14, 18, 19, 21, 22, 23, 24, 25, 26, 27, 30 y 31) y 21 proyecciones `ffn_down.weight` (bloques 14 a 34).

Técnicamente, la innovación del release es el método de horneado en un solo paso: cada tensor editado se cuantiza una única vez desde `W_bf16 + dW` con la matriz de importancia (`imatrix`) de Unsloth, evitando la doble cuantización, y se respeta el tipo de cuantización RCO asignado por tensor. Los tensores de ultra-bajo bit asignados a `Q2_0` o `IQ1_S` se conservan byte a byte del checkpoint original para no degradar los pesos optimizados con Hessiano (en IQ3_XXS se preserva `blk.12.attn_output`; en IQ2_XS, `blk.15.ffn_down`, `blk.16.ffn_down` y `blk.18.attn_output`). No se proporciona información sobre número de tokens de entrenamiento, composición del dataset, RLHF, DPO ni proceso de alineación.

## Capacidades

- Generación de texto conversacional en formato multi-turno (el pipeline declarado es `text-generation` y la etiqueta incluye `conversational`).
- Razonamiento y modo de pensamiento: la model card menciona `Chat_Think` y la medición de tokens de pensamiento (mediana de 861–884 tokens en los builds evaluados), lo que indica soporte de etiquetas think.
- Generación de código, razonamiento y uso de herramientas: la suite de evaluación interna `Mini-18` se define como "18-task reasoning / code / tool / format suite", por lo que el modelo cubre razonamiento, código, llamadas a herramientas y formato de salida.
- Capacidades multimodales opcionales: la model card indica que existe un fichero `mmproj` para imágenes y vídeo, descargable del repositorio de ISTA-DASLab, no incluido en este release.
- Decodificación especulativa opcional mediante el fichero `dflash`, también disponible en el repositorio de ISTA-DASLab.
- Comportamiento sin rechazos: el autor declara `75/90` respuestas contestadas y `0/90` rechazos sobre `Q8_0` en su conjunto de pruebas de cumplimiento V1.
- Idiomas soportados: no disponible.

## Casos de uso

- Evaluación de cuantizaciones de ultra-bajo bit: el modelo sirve como banco de pruebas para comparar IQ2_XS, IQ2_S, IQ3_XXS e IQ3_S sobre una misma base, con retención de edición medida y resultados de la suite Mini-18 (17/18 en IQ3_XXS, 16/18 en IQ2_S), útil para decidir qué bpw es el mínimo aceptable en un despliegue.
- Despliegue en GPU de consumo con 12–16 GB de VRAM: con IQ3_XXS (9,94 GB en GPU) o IQ2_S (9,12 GB en GPU) y `token_embd.weight` en BF16 en RAM del sistema, el modelo cabe en tarjetas como RTX 4080/4090 o RTX 3090 y se ejecuta con `llama-server -ngl 99 -fa on`.
- Asistente conversacional de contexto medio: con 32.768 tokens de ventana configurada, es adecuado para sesiones multi-turno de documentación técnica, revisión de código o soporte interno donde no se requiera una ventana de 128K.
- Pipelines de generación de código y formato estructurado: la suite Mini-18 incluye tareas de código, tool y formato, y el modelo se invoca con `--jinja` para plantillas de chat, lo que permite integrarlo en flujos de function calling controlados por el desarrollador.
- Investigación sobre alineación y abliteration: al documentarse la retención exacta de la edición (mediana 99,8 %–100,7 %) y la identidad byte a byte de los tensores no modificados, es un caso de estudio reproducible para medir el impacto de editar proyecciones concretas sobre el comportamiento de rechazo.
- Inferencia con decodificación especulativa: descargando `dflash` del repositorio original, el modelo puede acelerarse en escenarios de throughput alto donde la latencia por token sea crítica.
- Análisis multimodal puntual: añadiendo el `mmproj` del repositorio de ISTA-DASLab, puede usarse para descripción de imágenes o vídeo en tareas internas, aunque el release no documenta el rendimiento de esa ruta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de evaluación son de la suite interna `Mini-18` (18 tareas de razonamiento, código, herramientas y formato) y métricas de fidelidad de la cuantización:

| Build | bpw | Tamaño en GPU | Tamaño de fichero | Tensores editados | Retención de edición | Mini-18 | Tokens generados |
|---|---:|---:|---:|---:|---|---:|---|
| IQ3_S | 3,24 | 10,75 GB | 13,44 GB | 36 / 731 | 95,73 % (mediana 99,89 %) | No disponible | No disponible |
| IQ3_XXS | 3,00 | 9,94 GB | 12,63 GB | 35 / 731 | 98,62 % (mediana 100,74 %) | 17/18 (94,4 %) | 28.198 (1,014× Q8_0 stock) |
| IQ2_S | 2,75 | 9,12 GB | 11,81 GB | 36 / 731 | 97,53 % (mediana 99,82 %) | 16/18 (88,9 %) | 25.614 (0,921× Q8_0 stock) |
| IQ2_XS | 2,50 | 8,30 GB | 10,99 GB | 33 / 731 | 96,03 % (mediana 99,88 %) | No disponible | No disponible |
| Q8_0 stock (referencia) | — | — | 29,61 GB | — | — | 17/18 | 27.808 (base 1,000×) |

Según el autor, IQ3_XXS iguala al Q8_0 original en Mini-18 (17/18) con un tamaño en GPU casi tres veces menor. No hay datos de perplejidad absoluta, solo la afirmación de que CHiPS V2 reduce la distorsión de perplejidad 3,7 veces respecto a V1 y divide por dos el KLD de `Chat_Think`.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,30 GB (IQ2_XS), 9,12 GB (IQ2_S), 9,94 GB (IQ3_XXS) y 10,75 GB (IQ3_S) en GPU, según los datos del autor. `token_embd.weight` permanece en BF16 en RAM del sistema y no consume VRAM.
- GPU recomendadas: no se especifican modelos concretos en la documentación. Por tamaño de memoria, los builds encajan en tarjetas de 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, RTX 3090) y en GPUs de datacenter como A100 o H100, aunque no hay mediciones publicadas para ninguna de ellas.
- ¿Cabe en GPU de consumo? Sí, todos los builds caben en tarjetas de 12 GB o superiores; IQ2_XS e IQ2_S son los únicos con margen claro en GPUs de 8–10 GB.
- Opciones de despliegue: `llama.cpp` upstream (rama con soporte de `muse-glimmer` y `Q2_0`), incluido `llama-server`; el autor no menciona vLLM, TGI ni Ollama. La descarga se hace con `hf download`.
- Configuración de ejecución recomendada por el autor: `-ngl 99 -fa on --jinja -c 32768 --temp 1.0 --top-p 0.95 --top-k 64 --min-p 0`.
- Latencia y throughput: no disponibles. Solo se publica el recuento de tokens generados en Mini-18 (28.198 en IQ3_XXS frente a 27.808 del Q8_0 de referencia), que no equivale a una medida de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Mini-18 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (CHiPS-Abliterated V2, IQ3_XXS) | ~27,85B | 32.768 en el ejemplo de uso | GGUF, 3,00 bpw, 12,63 GB | 17/18 | Apache 2.0 | Hugging Face, 4 builds |
| ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF (base directa) | ~27,85B | No disponible | GGUF GSQ-RCO | 17/18 en Q8_0 | Apache 2.0 (según este release) | Hugging Face |
| Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF (V2 en Unsloth Dynamic) | ~27,85B | No disponible | GGUF 4-bit a BF16 | No disponible | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (modelo base original) | ~30B (etiqueta) | No disponible | Safetensors/BF16 | No disponible | No disponible en la información proporcionada | Hugging Face |

No hay datos de benchmarks comunes con modelos de otros autores, por lo que no se puede establecer comparación de rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. No hay evaluación de sesgos ni de toxicidad en la información proporcionada.
- Riesgo de alucinación: no cuantificado; no se han publicado evaluaciones de veracidad ni de calibración.
- Limitaciones de idioma: la lista de idiomas soportados no está disponible, por lo que no se puede garantizar un rendimiento adecuado en castellano.
- Restricción de licencia y atribución: el release declara Apache 2.0, pero el autor indica explícitamente que no es una publicación oficial de Meta ni de IST-DASLab y que ninguna de las dos organizaciones lo respalda. El uso comercial de pesos modificados por terceros puede requerir revisar los términos del modelo base original, que no se detallan aquí.
- Modificación de pesos: los pesos han sido alterados mediante abliteration para eliminar rechazos (`0/90` rechazos en las pruebas del autor). Esto implica que el modelo puede generar contenido que el modelo base rechazaría; el filtrado de seguridad debe implementarse en la capa de aplicación.
- Cuantización de muy bajo bit: los builds IQ2_XS e IQ2_S operan a 2,50–2,75 bpw, con pérdida de calidad medible (Mini-18 baja de 17/18 a 16/18 en IQ2_S). El autor advierte de que los tensores `Q2_0` e `IQ1_S` se preservan precisamente para evitar bucles de repetición a 1,56 bits.
- Compatibilidad de runtime: requiere una versión de `llama.cpp` con soporte de `muse-glimmer` y del tipo `Q2_0`; versiones antiguas pueden no cargar los ficheros.
- Ficheros auxiliares ausentes: `mmproj` (visión) y `dflash` (decodificación especulativa) no están en este repositorio y deben descargarse del repositorio de ISTA-DASLab.
- Trazabilidad: el repositorio tiene 0 descargas y 3 likes, sin validación independiente de los resultados declarados por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-GSQ-RCO-CHiPS-Abliterated-V2-GGUF
- Modelo base GSQ-RCO (IST-DASLab): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Modelo original Muse-Glimmer-1.5-30B: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Release CHiPS-Abliterated V2 en formato Unsloth Dynamic: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
