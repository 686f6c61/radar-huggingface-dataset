# Lex4-dev/Qwen4-35B-A3B-LEX4-v3-4.25bpw

## Resumen

Qwen4-35B-A3B-LEX4-v3-4.25bpw es una cuantización de tipo Trellis-L14 en formato `.lex4` v3, a 4,25 bits por peso, del modelo base Qwen/Qwen4-35B-A3B. La publica el usuario Lex4-dev como artefacto de despliegue optimizado para una única NVIDIA DGX Spark (arquitectura Blackwell GB10, SM121a), con el objetivo de que el modelo completo quepa en los 128 GB de memoria unificada del dispositivo y se ejecute íntegramente residente en RAM. No es un fine-tune nuevo ni un modelo entrenado desde cero: es un checkpoint cuantizado que preserva la práctica totalidad de los pesos densos en BF16 y comprime únicamente los expertos del tronco MoE.

El interés técnico reside en el codec de cuantización: aplica un esquema convexo de tasa-distorsión Trellis-L14 sobre las 40 capas MoE del tronco (E=256, H=2048, I=512, top-8), con niveles entre 3,0 y 5,0 bpw según la sensibilidad de cada capa, y deja intactos en BF16 la tabla PLE de n-gramas (40,96 GB), las capas densas, atención, visión, vocabulario y MTP. El resultado es un repo de 66,36 GB que elimina 64,42 GB de expertos BF16 del tronco original.

La relevancia actual está en su perfil de despliegue: el autor reporta 26,93 mnat de divergencia KL frente al modelo BF16 de referencia sobre los 248.320 logits del vocabulario, y una puntuación de 92,2/100 en la suite SparkModelBench, con decodificación especulativa MTP nativa y soporte multimodal image-text-to-text. Es, por tanto, una pieza pensada para servir Qwen4-35B-A3B en hardware de una sola máquina con vLLM y un plugin específico para SM121a.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con capas densas, atención, visión, tabla PLE de n-gramas y cabezas MTP; cuantización Trellis-L14 `.lex4` v3 sobre el tronco MoE |
| Parametros totales | 24.611.007.123 (según safetensors del repo) |
| Parametros activos | No disponible de forma explícita; el modelo base declara top-8 sobre E=256 expertos |
| Longitud de contexto | Hasta 300.000 tokens en la configuración de servicio publicada (headroom de KV cache para 2,17M tokens FP8 o 3,38M NVFP4) |
| Tipos de cuantizacion | `.lex4` v3 a 4,25 bpw en expertos del tronco (niveles 3,0–5,0 bpw); pesos densos, atención, visión, vocabulario, PLE y MTP en BF16; KV cache FP8 o NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con codec `.lex4` (librería `trellis`); requiere plugin Lex4 v3 para vLLM |

## Arquitectura y entrenamiento

El checkpoint no entrena nada: es una recompresión del modelo base Qwen/Qwen4-35B-A3B. La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de 256 expertos, dimensión oculta 2048, dimensión intermedia 512 y enrutamiento top-8, complementado con capas densas, mecanismo de atención, torre de visión para entrada image-text-to-text, una tabla PLE de n-gramas de gran tamaño (40,96 GB en BF16) y cabezas MTP para decodificación especulativa. Sobre esa base, el autor aplica un codec de cuantización Trellis-L14 v3 de tasa-distorsión convexa que asigna presupuestos de bits distintos a cada una de las 40 capas MoE del tronco, dentro de un rango de 3,0 a 5,0 bpw, con media de 4,25 bpw.

La innovación técnica destacable es doble. Por un lado, el codec `.lex4` v3 sustituye los expertos BF16 por representaciones Trellis-L14 y deja el resto del modelo en BF16, lo que reduce el peso en disco de 130,78 GB teóricos a 66,36 GB. Por otro, el despliegue se apoya en un plugin Apache-2.0 para vLLM (`mma_v14`) específico para SM121a, decodificación especulativa MTP nativa con 3 tokens especulativos, caché KV en FP8 o NVFP4, y una variante opcional con drafter `RadixArk/Qwen4-35B-A3B-Dflash2` para maximizar velocidad. No se documentan en la información disponible detalles sobre el dataset de entrenamiento original, el número de tokens vistos ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-turno, con ventana de contexto configurable hasta 300.000 tokens.
- Procesamiento image-text-to-text: pipeline declarado en Hugging Face, con torre de visión preservada en BF16.
- Generación de código: el autor reporta 97,58 % de acuerdo top-1 y +0,28 % de perplejidad frente a BF16 en el dominio de código.
- Razonamiento matemático: 97,56 % de acuerdo top-1 y −0,30 % de perplejidad frente a BF16 en el dominio de matemáticas.
- Tool calling y function calling: el servicio de vLLM se lanza con `--enable-auto-tool-choice`, `--tool-call-parser qwen4` y `--reasoning-parser qwen4`.
- Razonamiento agéntico multi-paso: soportado por el parser de razonamiento y por decodificación especulativa MTP.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: el parser de razonamiento qwen4 está habilitado en la configuración de servicio publicada.
- Decodificación especulativa nativa (MTP con 3 tokens) y opción de drafter externo Dflash2.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en una única DGX Spark: el checkpoint está diseñado para residir al 100 % en los 128 GB de memoria unificada del dispositivo, con 2,17M tokens de KV cache FP8 disponibles, lo que permite servir el modelo sin clúster multi-GPU.
- Asistente de código en producción: con 97,58 % de acuerdo top-1 frente a BF16 en el dominio de código y 149,19 tok/s de decodificación en código, es adecuado para autocompletado, revisión de parches y generación de tests en pipelines de CI/CD.
- Atención al cliente con contexto largo: la ventana de 300.000 tokens y el headroom de KV cache permiten conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar.
- Análisis de documentos e imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o PDFs renderizados, combinándolo con el razonamiento textual del modelo.
- Agentes con tool calling: la configuración de vLLM incluye parser de tool calls y de razonamiento, lo que habilita agentes que encadenan llamadas a APIs, búsqueda y ejecución de código.
- Evaluación de calidad de cuantización en investigación: el repo publica métricas de KL por dominio (código, matemáticas, prosa, chat/tools, WikiText-2) que sirven como referencia para estudiar el impacto de codecs Trellis en modelos MoE.
- Servicio de inferencia de baja latencia en edge: con 5.722 tok/s de prefill a 8K y 20,61 s de mediana en la prueba Staggered C4, encaja en escenarios de generación por streaming con un único nodo.

## Benchmarks y rendimiento

Divergencia KL frente a BF16 gold, medida sobre los 248.320 logits del vocabulario:

| Dataset | Tokens | Forward KL (mnat) | Reverse KL (mnat) | Top-1 | Top-5 | ΔPPL vs. BF16 |
|---|---:|---:|---:|---:|---:|---:|
| Code | 16.376 | 10,09 | 9,90 | 97,58 % | 99,96 % | +0,28 % |
| Math | 16.376 | 12,55 | 12,91 | 97,56 % | 99,95 % | −0,30 % |
| Prose | 16.376 | 23,40 | 23,73 | 94,23 % | 99,85 % | +0,36 % |
| Chat / Tools | 16.376 | 25,89 | 26,09 | 93,78 % | 99,87 % | −0,26 % |
| WikiText-2 Test (16×2048) | 32.752 | 44,83 | 44,82 | 91,60 % | 99,73 % | −0,10 % |
| Overall (5 dominios) | 98.256 | 26,93 | 27,04 | 94,39 % | 99,85 % | −0,02 % |

Resultados de la suite SparkModelBench (1× DGX Spark, TP=1, con drafter Dflash2):

| Pilar | Puntuación | Resultado medido |
|---|---:|---|
| SparkIndex Composite | 92,2 / 100,0 | #1 vLLM, #1 Staggered C4, #2 / 26 global en Qwen4-35B-A3B |
| RigMark Quality | 21,7 / 25,0 | 10/12 tareas superadas (302,2 s), 15/15 puertas de decodificación |
| Distribution Fidelity & Needles | 20,0 / 20,0 | 24/24 needles de 2 saltos (16K–128K); NLL 1,32011 corto / 0,61274 a 32K |
| SparkGLM Staggered C4 | 20,0 / 20,0 | 20,61 s de mediana, 20,23 s mejor, 1,43 s de hueco máximo |
| RigMark Prefill | 13,4 / 15,0 | 5.722 (8K) / 5.928 (32K) / 5.893 (64K) / 5.776 (128K) / 5.447 (262K) tok/s en frío; 0,09 s en replay caliente |
| RigMark Decode | 10,1 / 12,0 | 149,19 tok/s código, 90,66 tok/s prosa, 267,20 tok/s estructurado; 15/15 puertas |
| RigMark Concurrency | 7,0 / 8,0 | 125,2 (C1) / 163,2 (C2) / 265,6 (C4) / 364,1 (C8, pico 412,0) tok/s agregados |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el checkpoint ocupa 66,36 GB en disco y está pensado para residir en 128 GB de memoria unificada; en una DGX Spark el autor reporta un uso con `--gpu-memory-utilization 0.85` y KV cache FP8 de 2,17M tokens.
- GPU recomendadas: NVIDIA DGX Spark (Blackwell GB10, SM121a) es el objetivo declarado y probado. No se documenta compatibilidad con A100, H100, RTX 4090 ni otras GPU en la información disponible.
- GPU de consumo: no disponible; el plugin `mma_v14` es específico de SM121a, por lo que no se garantiza su funcionamiento en arquitecturas consumer convencionales.
- Despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4-arm64-cu132` y el plugin Lex4 v3; el repo incluye instrucciones de Docker (`docker/Dockerfile.qwen4`) y variables de entorno para prefill FP8, W8A16 en densas/HC/experto compartido y frontend Rust.
- Latencia y throughput: prefill de 5.447–5.928 tok/s entre 8K y 262K; decodificación de 90,66 tok/s en prosa, 149,19 tok/s en código y 267,20 tok/s en estructurado; concurrencia agregada de 125,2 a 364,1 tok/s entre C1 y C8.
- Almacenamiento: 66,36 GB para el checkpoint, más el drafter opcional Dflash2 si se descarga por separado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LEX4-v3-4.25bpw | 24,61 B (repo) | 300K configurado | `.lex4` v3 4,25 bpw + BF16 selectivo | Apache-2.0 | Hugging Face, vLLM + plugin SM121a |
| Qwen/Qwen4-35B-A3B (base) | No disponible en la información | No disponible en la información | BF16 | Apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | Drafter para decodificación especulativa | No disponible | Hugging Face |

No se dispone de datos de benchmarks estándar ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint solo se ha validado en una DGX Spark con SM121a; el plugin `mma_v14` y las variables `LEX4_*` son específicos de esa plataforma y no hay garantía de funcionamiento en otras GPU.
- La cuantización introduce una divergencia medible frente a BF16: 26,93 mnat de KL global, con 94,39 % de acuerdo top-1 y hasta 44,83 mnat en WikiText-2, lo que puede afectar a tareas de alta precisión.
- La tabla PLE de n-gramas, la visión y las cabezas MTP permanecen en BF16, por lo que el ahorro de memoria no es proporcional al bpw nominal.
- No se documentan sesgos conocidos, composición del dataset de entrenamiento ni evaluación de alucinación en la información disponible.
- Los idiomas soportados no están declarados; no se puede asumir cobertura multilingüe más allá de la del modelo base.
- La licencia Apache-2.0 del checkpoint no exime de verificar la licencia y condiciones del modelo base Qwen/Qwen4-35B-A3B para uso comercial.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-07; se trata de un artefacto reciente y sin validación comunitaria independiente.
- El uso de `--trust-remote-code` y de un plugin de terceros implica revisar el código antes de desplegarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Lex4-dev/Qwen4-35B-A3B-LEX4-v3-4.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Lex4: https://github.com/lex4-dev/lex4
- Sitio del proyecto Lex4: https://lex4.dev
- SparkModelBench: https://enntity.github.io/sparkmodelbench/?model=Qwen4-35B-A3B
- Drafter opcional: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
