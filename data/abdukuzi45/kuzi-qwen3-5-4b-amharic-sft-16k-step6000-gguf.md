# abdukuzi45/Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000-GGUF

## Resumen

Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000-GGUF es la publicacion en formato GGUF de un ajuste fino supervisado (SFT) orientado al amharico y al ingles, derivado de un modelo Qwen3.5 de 4B parametros. Lo publica el usuario abdukuzi45 y esta pensado como un modelo conversacional multimodal (image-text-to-text) que puede ejecutarse localmente con llama.cpp. El repositorio contiene 27 archivos de pesos en distintos niveles de cuantizacion, desde Q1_0 hasta F32, mas un proyector de vision en F32.

El modelo resulta relevante para la comunidad que trabaja con lenguas de bajos recursos, en particular el amharico, porque ofrece una via practica de ejecucion en hardware modesto (los GGUF Q4_K_M ocupan 2,88 GB) con soporte de imagenes mediante un mmproj separado. Sin embargo, el propio autor advierte en la model card que el SFT quedo inacabado por la restriccion de acceso a una GPU de 96 GB de VRAM en Molab, que las respuestas en amharico no son consistentemente nativas y que la autoidentificacion del modelo puede ser incorrecta.

El contexto se publica como 16K en el nombre del modelo, aunque la model card no documenta explicitamente la longitud de contexto de entrenamiento ni la ventana maxima soportada; el ejemplo de llama-server emplea `-c 8192`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5; detalles de capas y atencion no disponibles |
| Parametros totales | 4B (segun el nombre del modelo; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16K segun el nombre del modelo; ventana maxima no documentada en la model card |
| Tipos de cuantizacion | Q1_0, Q2_0, Q2_K, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_0, Q5_1, Q5_K_S, Q5_K_M, Q6_K, Q8_0, TQ1_0, TQ2_0, PTQ1_0, F16, BF16, F32; proyector de vision solo en F32 |
| Idiomas soportados | am (amharico), en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna del modelo base. Se trata de un modelo Qwen3.5 de 4B parametros con capacidad multimodal: el procesamiento de imagenes se realiza mediante un proyector de vision separado (`mmproj-Kuzi-Qwen3.5-4B-Step6000-F32.gguf`, 1,33 GB) que acompaña al GGUF de lenguaje. Segun el autor, este proyector es heredado del modelo base y no fue entrenado durante el SFT, por lo que no hay garantia sobre la calidad de las respuestas visuales.

El ajuste fino supervisado se realizo sobre un conjunto de datos de 16K (segun el nombre del checkpoint) y el checkpoint publicado corresponde al paso 6000. El autor indica explicitamente que el SFT no se completo porque el acceso a la GPU de 96 GB de VRAM en Molab se restringio tras un uso prolongado. No se documentan datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.).

Un detalle tecnico relevante es la exigencia de normalizar el texto a NFC antes de la tokenizacion GGUF, para alinear el comportamiento con el tokenizador original de Hugging Face (`unicodedata.normalize("NFC", text)`); el repositorio incluye un script `normalize_nfc.py` para ello.

## Capacidades

- Generacion de texto conversacional en amharico e ingles.
- Razonamiento y respuesta a instrucciones mediante chat template embebido.
- Procesamiento de imagenes (image-text-to-text) cuando se carga el mmproj F32 junto al GGUF de lenguaje; la calidad visual no esta garantizada por ser un componente heredado sin SFT.
- Capacidad multilingue limitada a amharico e ingles.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- No se documenta soporte de audio.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Asistentes conversacionales en amharico para atencion al ciudadano: el modelo puede mantener conversaciones multi-turno en amharico con una ventana de hasta 16K tokens (en la practica, el ejemplo del autor usa 8192), util para prototipos de servicios publicos o educativos en Etiopia.
- Traduccion y adaptacion amharico-ingles en entornos de bajos recursos: al ejecutarse en GGUF Q4_K_M (2,88 GB), puede desplegarse en portatiles o servidores sin GPU dedicada para tareas de traduccion asistida y revision de textos.
- Procesamiento de documentos con imagenes (OCR asistido, descripcion de capturas): cargando el mmproj F32 se pueden enviar imagenes junto a texto; adecuado para experimentacion, no para produccion critica dada la falta de entrenamiento del proyector.
- Educacion y tutoria en amharico: generacion de explicaciones, resumenes y ejercicios en amharico para plataformas de aprendizaje locales, con la advertencia de que las respuestas no son consistentemente nativas y requieren revision humana.
- Investigacion en NLP de bajos recursos: punto de partida para estudiar el efecto de SFT parcial en amharico, comparar cuantizaciones (de Q1_0 a F32) y medir degradacion de calidad por nivel de bits.
- Despliegue local en estaciones de trabajo con llama.cpp: el autor proporciona un comando `llama-server` con `-c 8192` y requiere llama.cpp compatible con Qwen3.5 (build `b13432` o superior), lo que facilita integraciones en herramientas de escritorio.
- Prototipado de chatbots bilingues amharico-ingles en entornos sin conectividad: al caber en GPU de consumo (Q4_K_M en 2,88 GB), es viable en portatiles con 6-8 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la calidad de respuesta no se ha evaluado por separado para cada formato de cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni overhead): Q1_0 1,12 GB; Q2_K 2,09 GB; Q3_K_M 2,42 GB; Q4_K_M 2,88 GB; Q5_K_M 3,25 GB; Q6_K 3,63 GB; Q8_0 4,70 GB; F16/BF16 8,83 GB; F32 17,64 GB. Añadir 1,33 GB si se usa el proyector de vision F32.
- El autor advierte que el tamano del archivo no equivale a la memoria total en tiempo de ejecucion (hay que sumar KV cache y buffers de llama.cpp).
- GPU recomendadas: no disponibles en la documentacion. Por tamano, Q4_K_M cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; las versiones F16/BF16 requieren al menos 12-16 GB; F32 requiere 24 GB o mas (A100, H100, RTX 4090 con margen).
- Cabe en GPU de consumo en cuantizaciones Q4_K_M y superiores hasta Q8_0; las versiones F16/BF16/F32 estan orientadas a GPU de gama alta o CPU con RAM abundante.
- Opciones de despliegue: llama.cpp (build `b13432` o compatible con Qwen3.5), `llama-server`; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.
- Parametros de generacion sugeridos por el autor: temperatura 0,6-0,7 y 1024-2048 tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000-GGUF | 4B (segun nombre) | 16K (segun nombre) | am, en | Apache-2.0 | GGUF | SFT incompleto; multimodal con mmproj F32 |
| Modelo base Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000 | no disponible | no disponible | am, en | Apache-2.0 (heredada) | safetensors (presumible) | Version completa referenciada por el autor |
| Qwen3.5 4B (modelo base de la familia) | 4B | no disponible en la informacion | multilingue (no detallado) | no disponible en la informacion | no disponible | Base sobre la que se realizo el SFT |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada; la comparativa se limita a los vinculos declarados por el autor.

## Limitaciones y advertencias

- SFT incompleto: el autor confirma que el ajuste fino se detuvo por restriccion de acceso a GPU (96 GB VRAM en Molab), por lo que el modelo no esta totalmente entrenado.
- Calidad del amharico: las respuestas han mejorado pero no son consistentemente nativas; se requiere revision humana en produccion.
- Autoidentificacion incorrecta: el modelo puede identificarse erroneamente.
- Vision no entrenada en el SFT: el proyector mmproj es heredado del modelo base y no hay garantia de calidad en respuestas visuales.
- Cuantizaciones de muy bajo bit (Q1_0, PTQ1_0, TQ1_0, Q2_0) pueden degradar significativamente la calidad; no se han evaluado por separado.
- Tokenizacion: es obligatorio normalizar a NFC antes de tokenizar en GGUF para evitar discrepancias con el tokenizador original.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados.
- Licencia Apache-2.0 permite uso comercial, pero el estado inacabado del entrenamiento y la falta de evaluacion desaconsejan su uso en produccion sin validacion previa.
- El recuento de parametros del repositorio no esta verificado; el tamano de 4B proviene del nombre del modelo.
- El repositorio ocupa 95,6 GB en total por incluir 27 archivos de pesos; descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/abdukuzi45/Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000-GGUF
- Modelo base (SFT completo): https://huggingface.co/abdukuzi45/Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000
- Manifiesto de conversion y hashes SHA-256: ./conversion_manifest.json (relativo al repositorio)
- Comprobaciones de tokenizacion: ./tokenizer_validation.json (relativo al repositorio)
- Script de normalizacion NFC: ./normalize_nfc.py (relativo al repositorio)
- Licencia Apache-2.0: ./LICENSE (relativo al repositorio)
- Proyector de vision F32: ./mmproj-Kuzi-Qwen3.5-4B-Step6000-F32.gguf (relativo al repositorio)
