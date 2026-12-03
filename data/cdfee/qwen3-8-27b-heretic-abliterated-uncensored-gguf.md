# Cdfee/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF

## Resumen

Qwen3.8-27B RVN Heretic Abliterated Uncensored es una variante GGUF del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario Cdfee. Se trata de una versión "abliterated", es decir, con los mecanismos de rechazo (refusals) parcialmente eliminados mediante la técnica ARA (Arbitrary-Rank Ablation) implementada en la herramienta heretic de p-e-w. El modelo parte de la abliteración previa de Tim Rohrbaugh y añade dos pasadas adicionales de ARA para reducir los rechazos residuales.

El modelo conserva la arquitectura original de la familia Qwen3.8: un transformer híbrido con 64 capas, de las cuales 16 son de atención estándar y 48 son de atención lineal Gated DeltaNet. Con 26.895.998.464 parámetros (aproximadamente 27B) y una ventana de contexto de 262.144 tokens, está orientado a generación de texto, roleplay, escritura creativa y escenarios que requieren baja censura. La licencia es Apache-2.0, heredada del modelo base.

La relevancia de esta ficha radica en que documenta un caso de fine-tuning por modificación de pesos (no por entrenamiento adicional) con métricas explícitas de daño conductual (KL ≈ 0.0085) y de reducción de rechazos (de 3/100 a 0-1/100). Es un ejemplo representativo del ecosistema de modelos "uncensored" y de las técnicas de abliteración que han ganado tracción en la comunidad open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido `qwen3_5_text` (Qwen3.8), Gated DeltaNet: 16 capas de atención estándar + 48 de atención lineal |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | GGUF (familia `*-multilingual*.gguf` recomendada, 53 rutas legacy RVN, Q4_K_M legacy). Otras cuantizaciones no detalladas en la información disponible |
| Idiomas soportados | No disponible (la model card no enumera idiomas; el modelo base Qwen3.8 es multilingüe) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo con safetensors y transformers como tags |
| Hidden size | 5120 |
| Capas | 64 (16 atención estándar + 48 Gated DeltaNet) |
| Cabezas de atención | 24 cabezas · 4 KV heads (GQA) · head_dim 256 |
| Vocabulario | 248.320 |
| Modelo base | Qwen/Qwen3.8-27B |
| Fuente de abliteración | trohrbaugh/Qwen3.8-27B-heretic-ara |
| Tamano del repo | 1.645,3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B, denominada `qwen3_5_text` en la model card. Se trata de un transformer híbrido que combina 16 capas de atención estándar con 48 capas de atención lineal Gated DeltaNet, con un hidden size de 5120, 24 cabezas de atención, 4 KV heads (GQA) y head_dim de 256. El vocabulario es de 248.320 tokens y el contexto alcanza los 262.144 tokens. La model card menciona además un cabezal MTP/NextN (Multi-Token Prediction) que se excluye en los ficheros base y se incluye embebido en los ficheros `*-mtp.gguf`, habilitando decodificación especulativa.

El proceso de entrenamiento original del modelo base no se detalla en la información proporcionada. Lo que sí se documenta con precisión es el proceso de abliteración: la técnica ARA (Arbitrary-Rank Ablation) trata la eliminación de rechazos como un problema de optimización matricial. Para cada módulo objetivo (out-projection de atención y down-projection del MLP) se recogen activaciones sobre prompts "buenos" (inofensivos) y "malos" (dañinos), y se usa un optimizador LBFGS para reescribir la matriz de pesos con tres objetivos: preservar las salidas en prompts buenos (minimizando KL), dirigir las salidas de prompts malos hacia la variedad de salidas buenas (vía distancias k-NN) y sobrecorregir empujando las salidas malas lejos de las originales. El resultado es una cirugía de rango arbitrario, más rica que la resta de una única dirección de rechazo.

Sobre el modelo base se aplicaron tres pasadas ARA en total: una del autor original (trohrbaugh, KL 0.0535, rechazos 3/100) y dos adicionales del autor de esta variante (RVN), con parámetros start 26, end 56, preserve 0.9432, steer 0.0009, overcorrect 0.5038 y neighbor 10. El resultado final reporta KL ≈ 0.0085 y rechazos de 0-1/100. La model card indica que la versión del 2026-08-19 reparó las plantillas de chat en las 53 rutas GGUF legacy para que embebieran la plantilla oficial de Qwen3.8 y pasaran una verificación real de tool-calling y control de thinking por fichero.

## Capacidades

- Generación de texto conversacional y de rol (roleplay), con baja tasa de rechazos ante prompts que el modelo base rechazaría.
- Escritura creativa sin censura, incluyendo contenido para adultos (18+), según declara el autor.
- Razonamiento multi-turno con contexto largo de hasta 262.144 tokens.
- Soporte de tool calling / function calling compatible con OpenAI, verificado por fichero en la familia multilingual.
- Control de modo thinking mediante la plantilla de chat oficial de Qwen3.8.
- Decodificación especulativa mediante el cabezal MTP embebido en los ficheros `*-mtp.gguf`.
- Capacidades multilingües heredadas del modelo base (no detalladas en la model card).
- Capacidad de código y matemáticas heredada de Qwen3.8-27B (no cuantificada en la información disponible).

## Casos de uso

- Roleplay y narrativa interactiva: el modelo mantiene conversaciones multi-turno con contexto de 262K tokens y baja tasa de rechazo, lo que permite tramas largas y personajes con memoria extensa sin interrupciones por filtros.
- Escritura creativa para adultos: generación de ficción explícita o temas sensibles que el modelo base rechazaría, adecuado para autores que necesitan libertad creativa con revisión humana posterior.
- Investigación sobre alineación y abliteración: sirve como caso de estudio reproducible para medir el impacto de ARA en la conducta (KL ≈ 0.0085, rechazos 0-1/100) y comparar con el modelo base.
- Asistente conversacional sin filtros en entornos controlados: despliegue local con llama.cpp para prototipos donde se requiere baja latencia y control total del modelo, sin dependencia de APIs externas.
- Generación de guiones y diálogos para videojuegos o medios interactivos: la ventana de 262K permite inyectar biblias de personaje y guiones extensos como contexto.
- Evaluación de robustez de filtros y guardrails: al ser una variante abliterada, permite probar sistemas de moderación downstream y medir su eficacia frente a un modelo con rechazos reducidos.
- Fine-tuning posterior o destilación: al estar en GGUF y safetensors con licencia Apache-2.0, puede servir como base para experimentos de adaptación con LoRA en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas del proceso de abliteración: KL ≈ 0.0085 (frente a 0.0535 del modelo fuente) y tasa de rechazos de 0-1/100 (frente a 3/100 del modelo fuente). No hay datos de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de ~27B en GGUF: Q4_K_M ronda los 16-17 GB, Q5_K_M los 19-20 GB, Q8_0 los 28-29 GB y FP16 los ~54 GB. Estas cifras son estimaciones estándar para 27B y no están confirmadas en la model card.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para FP16 o contextos muy largos; RTX 4090 (24 GB) para cuantizaciones Q4/Q5; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: sí, en Q4_K_M o Q5_K_M en GPUs de 24 GB (RTX 4090, 3090). Para Q8_0 se recomienda 32 GB o más.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con endpoints OpenAI (la model card menciona `endpoints_compatible`). vLLM y TGI no están confirmados para este formato GGUF concreto.
- Latencia y throughput: no disponibles. La decodificación especulativa con MTP puede mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cdfee/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF (RVN) | ~27B | 262K | Apache-2.0 | GGUF | Abliteración triple ARA, rechazos 0-1/100, KL 0.0085 |
| trohrbaugh/Qwen3.8-27B-heretic-ara | ~27B | 262K | Apache-2.0 | safetensors/GGUF | Abliteración ARA simple, rechazos 3/100, KL 0.0535 |
| Qwen/Qwen3.8-27B (base) | ~27B | 262K | Apache-2.0 | safetensors | Modelo original con guardrails intactos |
| Otras variantes abliterated de la familia Qwen3.8 | ~27B | 262K | Apache-2.0 | GGUF | No disponibles en la información proporcionada |

La comparativa se limita a las variantes documentadas en la información disponible. No se aportan datos de rendimiento comparado en benchmarks.

## Limitaciones y advertencias

- Modelo con guardrails reducidos por diseño: no apto para todos los públicos, restringido a mayores de 18 años según el autor.
- Riesgo elevado de generar contenido dañino, ilegal o éticamente problemático; requiere moderación downstream en cualquier despliegue público.
- La abliteración no elimina todo el conocimiento del modelo base, pero puede degradar sutilmente la calidad en tareas no relacionadas con el rechazo (el autor reporta KL bajo, pero no benchmarks).
- Sesgos heredados del modelo base Qwen3.8-27B, no evaluados en la información disponible.
- Riesgo de alucinación no cuantificado; no hay benchmarks que lo midan.
- Idiomas soportados no documentados explícitamente; aunque el modelo base es multilingüe, no se garantiza cobertura en esta variante.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado puede infringir leyes locales; la responsabilidad recae en el usuario.
- El repositorio mezcla ficheros legacy (Q4_K_M antiguo) con los nuevos RVN; usar los `*-multilingual*.gguf` o `*-mtp.gguf` para nuevos despliegues.
- El tamaño del repo (1.645,3 GB) implica descargas muy pesadas; conviene seleccionar el fichero GGUF concreto.
- No hay resultados de benchmarks publicados que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Cdfee/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fuente de abliteración (Tim Rohrbaugh): https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Herramienta heretic (p-e-w): https://github.com/p-e-w/heretic
- Repositorio de la variante heretic original: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic
