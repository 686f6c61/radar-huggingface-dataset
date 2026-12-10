# Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-FP8

## Resumen

Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-FP8 es una cuantización INT4 weight-only (W4A16) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Ar4ikov. El modelo base es un transformer MoE multimodal (image-text-to-text) de Qwen, con aproximadamente 35B de parámetros nominales y 3B activos por token. Esta variante reduce el checkpoint de 113,7 GB en BF16 a 45,5 GB, manteniendo en BF16 las capas críticas para la calidad (atención, DeltaNet, expertos compartidos, router, visión y cabecera MTP).

La relevancia de esta ficha radica en que muestra un patrón de cuantización poco habitual: el modelo incorpora una tabla de lookup PLE (n-gram embedding) de ~20B parámetros que no se cuantiza con INT4 porque no es una capa lineal. En esta variante esa tabla se almacena en FP8 e4m3 (20,5 GB), y vLLM la mantiene en RAM de host, no en VRAM. La parte residente en GPU (expertos INT4 + resto en BF16) ocupa unos 25,0 GB.

El checkpoint está en formato `compressed-tensors` `pack-quantized`, con pesos INT4 empaquetados físicamente, y está pensado para servirse con vLLM. La licencia Apache 2.0 y el soporte multilingüe (en, ru, zh) heredan del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atención lineal Gated DeltaNet, atención completa con indexador QSA, hyper-connections y cabecera MTP |
| Parametros totales | 56.823.261.843 (según safetensors); nominalmente ~35B en el nombre del modelo base |
| Parametros activos | 3B (designación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 weight-only (W4A16), asimétrica con zero-points, group_size=128, AWQ; tabla PLE en FP8 e4m3; resto en BF16 |
| Idiomas soportados | en, ru, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, compressed-tensors pack-quantized (compatible con vLLM); también disponible la variante BF16 de la tabla PLE |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal con 40 capas y 256 expertos enrutados por capa. Cada bloque MoE se alimenta a través de una hyper-connection: los 4 flujos residuales se mezclan con pesos sigmoideos dependientes de los datos, de modo que no existe una arista directa `norm → experts` donde AWQ pueda plegar escalas. La arquitectura combina atención lineal Gated DeltaNet, atención completa con un indexador QSA, un experto compartido, router, normas, embeddings y una torre de visión de 27 bloques más merger. Incluye además una cabecera MTP de una capa utilizable para decodificación especulativa.

Esta variante cuantizada se generó con llm-compressor (main, 0.15.1.dev), transformers 5.26.0 y compressed-tensors 0.20.2a, aplicando el esquema W4A16_ASYM con AWQ (AWQModifier, duo_scaling=True, n_grid=20) seguido de QuantizationModifier. AWQ se aplicó a la arista lineal interna de cada experto enrutado (`experts.{i}.up_proj → experts.{i}.down_proj`, 10.240 mapeos), calibrando cada experto con los tokens que realmente se le enrutan; los expertos sin tokens de calibración caen a RTN simple. La calibración usó 256 muestras de HuggingFaceH4/ultrachat_200k (train_sft, seed 42), renderizadas con la plantilla de chat del modelo, máximo 1024 tokens cada una (227.782 tokens en total). El proceso se ejecutó en 2× RTX 3090 (24 GB) con 125 GB de RAM, con onloading capa a capa y offload a disco; la tabla n-gram se sirvió mediante mmap de los safetensors originales para no cargarla en RAM ni VRAM.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredados del modelo base.
- Procesamiento multimodal image-text-to-text: la torre de visión (27 bloques + merger) se mantiene en BF16.
- Generación de código y matemáticas (capacidades del modelo base).
- Tool calling / function calling (heredado; no se detalla en la información disponible).
- Razonamiento agéntico multi-paso (heredado; no se detalla en la información disponible).
- Multilingüe en inglés, ruso y chino.
- Decodificación especulativa mediante la cabecera MTP de una capa, copiada sin cambios.
- Tabla PLE de n-gram de ~20B parámetros para lookup de embeddings.

## Casos de uso

- Servicio multimodal en producción con vLLM: el checkpoint empaquetado INT4 permite desplegar el modelo en una GPU de 24 GB para la parte residente (25,0 GB en GPU requiere al menos 32 GB, pero con offload de la tabla PLE a RAM de host el consumo de VRAM se reduce). Adecuado para pipelines de image-text-to-text donde el coste de VRAM es crítico.
- Atención al cliente multimodal: conversaciones multi-turno con imágenes adjuntas, aprovechando la torre de visión en BF16 y la ventana de contexto del modelo base (no disponible en la información).
- Generación de código asistida: el modelo base soporta generación de código; esta variante INT4 reduce el coste de despliegue en entornos con GPUs de gama alta consumer o profesional.
- Investigación en cuantización: el repo incluye `recipe.yaml` reproducible y variantes simétricas/asimétricas y FP8/BF16 de la tabla PLE, útil para estudiar el impacto de la precisión de la tabla n-gram en la calidad.
- Despliegue en clústeres con RAM de host abundante: vLLM mantiene la tabla PLE (~20,5 GB en FP8) en RAM de host, lo que permite servir el modelo con GPUs de menor VRAM a cambio de latencia de lookup.
- Prototipado de agentes con decodificación especulativa: la cabecera MTP permite acelerar la generación en vLLM, útil en flujos agénticos de múltiples pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la model card del modelo base (Qwen/Qwen4-35B-A3B) para benchmarks, uso previsto y limitaciones.

## Requisitos de hardware

- VRAM estimada: ~25,0 GB para la parte residente en GPU (expertos INT4 + atención/DeltaNet BF16 + expertos compartidos + visión + MTP + embeddings). La tabla PLE (~20,5 GB en FP8) se mantiene en RAM de host con vLLM.
- RAM de host: ~20,5 GB para la tabla PLE en FP8; ~41 GB en la variante BF16.
- GPU recomendadas: no disponible de forma explícita; el proceso de cuantización se realizó en 2× RTX 3090 (24 GB). Para inferencia, se requiere una GPU con al menos ~25 GB de VRAM para la parte residente, o configuraciones con offload.
- Cabe en consumer GPU: parcialmente; una RTX 3090/4090 de 24 GB queda justa para la parte residente (25,0 GB) y requiere offload de la tabla PLE a RAM. GPUs con 32 GB o más (p. ej., A100 40 GB, H100) son más adecuadas.
- Opciones de despliegue: vLLM (build de la receta oficial de Qwen4); el formato pack-quantized es nativamente soportado por vLLM. `transformers` plano no aplica la escala FP8 a la tabla PLE, por lo que en ese runtime debe usarse la variante BF16 de la tabla.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-FP8) | 56,8B reales (~35B nominales, 3B activos) | no disponible | INT4 W4A16 AWQ + PLE FP8 | apache-2.0 | Hugging Face, 78 descargas |
| Qwen/Qwen4-35B-A3B (BF16) | ~35B (3B activos) | no disponible | BF16 | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | ~35B (3B activos) | no disponible | FP8 e4m3 | apache-2.0 | Hugging Face |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16 (bf16-ple) | 56,8B reales | no disponible | INT4 W4A16 + PLE BF16 | apache-2.0 | Hugging Face, 66,0 GB |

## Limitaciones y advertencias

- La tabla PLE en FP8 e4m3 requiere que el runtime respete `text_config.ple_embedding_dtype = "float8_e4m3fn"`; `transformers` plano no aplica la escala FP8 a esta tabla y la leerá mal. En ese caso debe usarse la variante BF16.
- El modelo base es multimodal y multilingüe solo en en, ru, zh; no se garantiza calidad en otros idiomas.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en esta variante.
- Sesgos conocidos: no disponible en la información proporcionada.
- La cuantización INT4 puede degradar la calidad respecto al BF16; los expertos sin tokens de calibración usan RTN, lo que puede introducir mayor error en esos expertos.
- El tamaño real del checkpoint (45,5 GB) es engañoso respecto a la etiqueta "4-bit": ~20,5 GB corresponden a la tabla PLE, que no se cuantiza con INT4.
- Requiere vLLM con el build de la receta oficial de Qwen4; otros runtimes pueden no soportar el formato pack-quantized o la ruta FP8 de la tabla PLE.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las limitaciones y advertencias del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante BF16 PLE: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16
- Variante BF16 PLE (rama): https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16/tree/bf16-ple
- Variante n-gram BF16: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-BF16
- Variante simétrica FP8: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-FP8
- Variante simétrica BF16: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-BF16
- Release FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Receta vLLM oficial: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Dataset de calibración: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
