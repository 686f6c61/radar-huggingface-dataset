# baa-ai/Qwen4-35B-A3B-RAM-29GB-MLX

## Resumen

Qwen4-35B-A3B-RAM-29GB-MLX es una compilación cuantizada de precisión mixta del modelo Qwen4-35B-A3B, publicada por baa-ai (baa.ai) para Apple Silicon mediante la librería MLX. Se trata de una versión de 29,32 GB en disco que reduce un 3,9 veces el tamaño de la release BF16 original (113,6 GB) manteniendo una perplejidad en WikiText-2 de 6,46, frente a 6,29 del BF16 y 7,45 de una cuantización uniforme de 4 bits de 32,19 GB. La build conserva la torre de visión completa en BF16, por lo que admite entrada de imagen.

El modelo base es un transformer híbrido con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, con 40 capas (30 de atención lineal Gated-DeltaNet y 10 de atención completa), 256 expertos enrutados (top-8 más 1 compartido), hiper-conexiones de 4 flujos y una tabla de embeddings n-gram de 20,5B parámetros. La build cuantizada incluye la torre de visión de 0,45B parámetros y descarta la cabeza de predicción multi-token del release original.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal MoE de 35B en hardware Apple Silicon con 32 GB de memoria unificada, algo imposible con los pesos BF16. El método de cuantización por tensor (3-5 bits en expertos enrutados, 8 bits en atención y proyecciones críticas, BF16 en normas y visión) está documentado y certificado por el autor con pruebas de razonamiento, fidelidad y coherencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal Gated-DeltaNet (30 capas) y atención completa (10 capas), 256 expertos enrutados top-8 + 1 compartido, hiper-conexiones de 4 flujos, torre de visión |
| Parametros totales | 55.964.637.075 (según safetensors); 35B texto + 20,5B tabla n-gram + 0,45B visión |
| Parametros activos | 3B (modelo de texto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine, grupo 64; expertos enrutados 3-5 bits, tabla n-gram 3 bits, atención/Gated-DeltaNet/shared experts/hyper-connections/PLE/routers 8 bits, embeddings y lm_head 8 bits, normas/convoluciones/visión BF16; media 4,10 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 6 shards |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina 30 capas de atención lineal Gated-DeltaNet con 10 capas de atención completa, lo que reduce el coste computacional en secuencias largas frente a un transformer de atención completa puro. La componente MoE cuenta con 256 expertos enrutados con activación top-8 más un experto compartido, sobre un total de 35B parámetros de los que solo 3B se activan por token. Incluye además hiper-conexiones de 4 flujos y una tabla de embeddings n-gram de 20,5B parámetros, lo que eleva el recuento total de pesos a 55,96B.

La build de baa-ai no reentrena el modelo: aplica una cuantización de precisión mixta por tensor mediante análisis de sensibilidad y optimización con restricción de presupuesto, buscando el punto de eficiencia calidad-por-GB. El reparto por módulo se registra en `config.json` bajo la clave `quantization`. La torre de visión se mantiene en BF16 íntegra. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base. La cabeza de predicción multi-token del release original no se incluye porque mlx-vlm la descarta en la conversión.

## Capacidades

- Generación de texto conversacional y razonamiento en modo thinking (etiquetas think), con la opción de desactivarlo.
- Comprensión de imagen y texto (pipeline image-text-to-text): descripción de imágenes, respuesta a preguntas visuales y procesamiento de vídeo según los procesadores incluidos.
- Razonamiento matemático y aritmético, evaluado en el informe con MMLU math y GSM.
- Conocimiento general y respuesta a preguntas de dominio abierto (MMLU, PopQA closed-book).
- Cumplimiento de instrucciones y fidelidad al contexto: el informe reporta 100% en deferencia a contexto contradictorio y uso de contexto de apoyo.
- Soporte multimodal con torre de visión completa en BF16, sin degradación por cuantización en la percepción visual.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede mantener conversaciones multi-turno en un equipo Apple Silicon con 32 GB de memoria unificada, gracias a su huella de 29,3 GB de pesos y 30,2 GB de pico generando 500 tokens.
- Descripción y análisis de imágenes en local: la torre de visión en BF16 permite tareas de image-text-to-text (describir fotos, responder preguntas sobre diagramas) sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Razonamiento matemático asistido: con un 91,7% en MMLU math forzado y 96% en GSM sobre las muestras del informe, es adecuado para resolver problemas aritméticos y explicar el procedimiento paso a paso.
- Prototipado de agentes multimodales en estación de trabajo: al ejecutarse con mlx-vlm sobre Apple Silicon, permite iterar en local sobre pipelines de percepción más razonamiento antes de desplegar en infraestructura mayor.
- Evaluación de cuantizaciones y comparación de builds: sirve como referencia para medir el impacto de la cuantización mixta frente a 4 bits uniforme en tareas de conocimiento y razonamiento, con perplejidad y MMLU documentados.
- Generación de documentación técnica y respuesta a preguntas sobre contexto largo: la combinación de atención lineal y completa favorece el procesamiento de documentos extensos, aunque la longitud de contexto no está publicada.
- Investigación en eficiencia de modelos MoE: el reparto por módulo registrado en `config.json` permite estudiar qué capas toleran 3 bits y cuáles requieren 8, con datos de perplejidad y coherencia publicados.

## Benchmarks y rendimiento

| Modelo | Tamano | WikiText-2 PPL | MMLU-400 | MMLU math (forzado, 60 p) | GSM (50 p) |
|---|---|---|---|---|---|
| BF16 | 113,6 GB | 6,29 | 83,0% | — | — |
| 4-bit uniforme | 32,19 GB | 7,45 | 81,5% | 88,3% | 98% |
| RAM 29GB (esta build) | 29,32 GB | 6,46 | 79,2% | 91,7% | 96% |

Certificados del autor (referencia BF16): razonamiento MMLU math 91,7% PASS, GSM 96%, cumplimiento de instrucciones 100%, fidelidad 100%/100% con override paramétrico 0%, knowledge leak 96,7% closed-book y 24,7% PopQA, seguridad de agente PASS con exceso de coherencia 1,09× sobre el ruido (umbral 1,54×) y cobertura 97,6%. Velocidad de decodificación: 49,7 tokens/s en Apple M2 Ultra. Las diferencias en MMLU-400 no son estadísticamente significativas (McNemar p = 0,31 frente a 4-bit uniforme y p = 0,09 frente a BF16), pero el orden BF16 > 4-bit uniforme > esta build es consistente.

## Requisitos de hardware

- Memoria: 29,3 GB de pesos en memoria; 30,2 GB de pico generando 500 tokens; 33,9 GB de pico en una pasada de perplejidad de 2048 tokens.
- Hardware objetivo: Apple Silicon con memoria unificada. Con 32 GB se ajusta la inferencia normal; para pasadas de contexto largo conviene 36 GB o más.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato es MLX y requiere Apple Silicon.
- Cabe en consumer: sí, en Mac con 32 GB de memoria unificada (M2 Ultra medido a 49,7 tokens/s).
- Despliegue: mlx-vlm ≥ 0.8.3 (primera release PyPI con soporte qwen4_moe); mlx-lm por sí solo no carga esta arquitectura. No se requiere código remoto: el procesador se carga desde los ficheros del repositorio.
- Latencia y throughput: 49,7 tokens/s de decodificación en M2 Ultra según el autor; no hay datos para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 | MMLU-400 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 | 55,96B totales / 3B activos | no disponible | 6,29 | 83,0% | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B 4-bit uniforme MLX | 55,96B totales / 3B activos | no disponible | 7,45 | 81,5% | Apache 2.0 | Hugging Face (baa-ai) |
| Qwen4-35B-A3B RAM 29GB MLX (esta build) | 55,96B totales / 3B activos | no disponible | 6,46 | 79,2% | Apache 2.0 | Hugging Face (baa-ai) |
| Qwen4-35B-A3B RAM 32GB GGUF | 55,96B totales / 3B activos | no disponible | 6,32 | no disponible | Apache 2.0 | Hugging Face (baa-ai) |

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con MLX; no es desplegable en GPU NVIDIA ni en CPU convencional con este formato.
- Requiere mlx-vlm ≥ 0,8,3; versiones anteriores o mlx-lm no cargan la arquitectura qwen4_moe.
- La cuantización introduce una pérdida pequeña pero consistente en conocimiento general: 79,2% frente a 83,0% del BF16 en MMLU-400, aunque no significativa con 400 preguntas.
- La cabeza de predicción multi-token del release original no está incluida, por lo que no se puede usar esa función de decodificación especulativa.
- Riesgo de alucinación inherente a los modelos de lenguaje; el informe mide PopQA closed-book en 24,7%, lo que indica conocimiento paramétrico limitado en dominios de nicho.
- No hay información publicada sobre sesgos, idiomas soportados, longitud de contexto ni soporte de tool calling en la documentación disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B en su repositorio original.
- El método de cuantización es propietario de baa.ai; el reparto por módulo es auditable en `config.json`, pero el proceso de optimización no está descrito en detalle.
- El rendimiento medido (49,7 tokens/s) corresponde a un M2 Ultra; en chips con menos ancho de banda (M1/M2 base) la velocidad será sustancialmente menor y el pico de 33,9 GB puede exceder la memoria disponible en configuraciones de 32 GB durante pasadas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-29GB-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build GGUF RAM 32GB: https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-32GB-GGUF
- Sitio del autor: https://baa.ai
