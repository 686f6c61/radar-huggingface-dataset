# arvedo/Hy-Memory-30B-A3B-LibreChat-MLX-4bit

## Resumen

Hy-Memory-30B-A3B-LibreChat-MLX-4bit es una exportación no oficial y comunitaria del modelo Hy-Memory-30B-A3B-LibreChat (versión v2-clean-b2), un fine-tune del modelo base Tencent Hy-Memory-30B-A3B publicado bajo licencia Apache-2.0. El autor de esta conversión es el usuario arvedo, que ha adaptado los pesos al formato MLX de 4 bits para su ejecución en Apple Silicon, preservando los routers en 8 bits y el expert_bias en FP32 mediante un predicado de precisión mixta denominado hy_v3.

Se trata de un modelo de arquitectura Mixture-of-Experts con 30.064 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, distribuidos en 48 capas y 128 expertos con top-8. Su contexto nativo alcanza los 262.144 tokens, aunque la model card indica que en Mac Mini M4 se sirve de forma holgada un contexto de 131.072 tokens bajo la configuración longctx_first.

La relevancia de esta ficha radica en que permite ejecutar un MoE de 30B con contexto largo en hardware de consumo Apple Silicon (Mac Mini M4 con 64 GB de RAM unificada en adelante), algo que con pesos en FP16 requeriría mucha más memoria. El repositorio ocupa 16,9 GB y emplea 4,502 bits por peso. Es importante señalar que la verificación end-to-end de throughput y precisión en Metal está pendiente de confirmación por parte de un colaborador con Mac, según reconoce el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer, 48 capas, 128 expertos top-8 |
| Parametros totales | 30.064.719.872 (30B) |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | 262.144 tokens nativos; 131.072 tokens servidos en configuracion longctx_first |
| Tipos de cuantizacion | 4-bit MLX con group_size=64 (4,502 bits/peso), routers en 8-bit, expert_bias en FP32 |
| Idiomas soportados | no disponible (la model card menciona "multilingual" como tag) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura Mixture-of-Experts: 48 capas, 128 expertos con enrutamiento top-8 y aproximadamente 3B de parámetros activos sobre 30B totales. La exportación a MLX emplea un predicado de precisión mixta (hy_v3) que cuantiza la mayoría de los pesos a 4 bits con group_size=64, mantiene los routers en 8 bits para preservar la calidad del enrutamiento y deja el expert_bias en FP32. El resultado son 4,502 bits por peso y un repositorio de 16,93 GB.

El modelo base Tencent Hy-Memory-30B-A3B es un modelo Apache-2.0 del equipo Hunyuan de Tencent, y sobre él se ha aplicado un fine-tune comunitario orientado a operaciones de memoria (LibreMemo) e integración con LibreChat, según los tags de la model card. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el fine-tune. La model card menciona un parámetro de "reasoning-effort", pero no detalla su funcionamiento técnico. Tampoco se especifica la innovación de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a asistentes de chat.
- Operaciones de memoria (memory-operations) y gestión de contexto persistente, según los tags del modelo (librememo).
- Razonamiento con esfuerzo configurable (reasoning-effort), aunque sin detalles técnicos publicados.
- Capacidades multilingües declaradas en los tags, sin lista concreta de idiomas.
- Soporte de contexto largo: hasta 262.144 tokens nativos, con 131.072 tokens servidos en la configuración longctx_first.
- Integración con LibreChat como caso de uso previsto por el autor.
- No se documenta soporte explícito de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional de contexto largo en local: el modelo puede mantener conversaciones multi-turno con hasta 131.072 tokens de contexto en un Mac Mini M4, lo que permite cargar documentos extensos o historiales de chat muy largos sin truncar.
- Integración con LibreChat: el autor publica esta conversión específicamente para LibreChat, de modo que puede desplegarse como backend de un chat autoalojado en Apple Silicon mediante mlx_lm.server en el puerto 8000.
- Procesamiento de documentación extensa: con 262.144 tokens nativos, es adecuado para resumir o consultar contratos, manuales o bases de código de gran tamaño en un único prompt.
- Operaciones de memoria y contexto persistente: los tags librememo y memory-operations sugieren su uso en asistentes que necesitan recordar información entre sesiones o gestionar memoria a largo plazo.
- Investigación en eficiencia de MoE: al ser un MoE de 30B con 3B activos en 4-bit, sirve para estudiar el equilibrio entre calidad y consumo de memoria en hardware de consumo.
- Prototipado en estación de trabajo Apple: desarrolladores que trabajan en Mac pueden probar un modelo de 30B con contexto largo sin depender de GPUs NVIDIA ni de servicios en la nube.
- Razonamiento con esfuerzo ajustable: el parámetro reasoning-effort permite, en principio, adaptar la profundidad de razonamiento al tipo de consulta, aunque no se detalla su implementación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la conversión de pesos (4,502 bpw, 16,93 GB) y la carga del modelo en mlx_lm.server con hy_v3 se verificaron correctamente, pero que el throughput y la precisión end-to-end en Metal de Apple Silicon están pendientes de confirmación por un colaborador con Mac, ya que en el entorno de pruebas WSL con CUDA no estaban disponibles las cabeceras JIT de CUDA_HOME.

## Requisitos de hardware

- VRAM/RAM unificada estimada: el repositorio ocupa 16,93 GB en 4-bit; se recomienda al menos 24-32 GB de RAM unificada para la carga del modelo y margen para el contexto, y 64 GB o más para servir contexto largo (131.072 tokens).
- Hardware objetivo: Apple Silicon M1, M2, M3 y M4. La model card menciona explícitamente Mac Mini M4 con 64 GB a 256 GB de RAM unificada para servir 131.072 tokens de contexto.
- No cabe en GPUs de consumo convencionales con poca VRAM; está pensado para memoria unificada de Apple Silicon. Para GPUs NVIDIA habría que recurrir a otras conversiones (el autor menciona GGUF Q4_K_M y Q6_K verificados en Gate-6 con llama-server).
- Opciones de despliegue: mlx_lm.server (con soporte hy_v3, PR #1211 o versión posterior), y llama-server de Homebrew con --jinja -fa on para los formatos GGUF.
- Latencia y throughput: no disponibles; pendientes de verificación en Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato/plataforma |
|---|---|---|---|---|---|
| Hy-Memory-30B-A3B-LibreChat-MLX-4bit (este) | 30B | ~3B | 262.144 nativo / 131.072 servido | apache-2.0 | MLX 4-bit, Apple Silicon |
| tencent/Hy-Memory-30B-A3B (base) | 30B | ~3B | 262.144 | apache-2.0 | safetensors original |
| Hy-Memory-30B-A3B-LibreChat (v2-clean-b2) | 30B | ~3B | 262.144 | apache-2.0 | safetensors (fine-tune) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con alternativas de la misma categoría. Las alternativas identificadas son el modelo base y el fine-tune del que deriva esta conversión, ambos con la misma arquitectura y contexto; la diferencia principal es el formato y la plataforma de ejecución.

## Limitaciones y advertencias

- Es una release independiente y no oficial: no está afiliada, respaldada ni publicada por Tencent, Alibaba ni el equipo Qwen, según aclara la propia model card.
- La verificación end-to-end de throughput y precisión en Apple Silicon Metal está pendiente; el autor solo confirma la conversión de pesos y la carga del modelo.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente al modelo base.
- No se detalla la composición del dataset de fine-tune ni si se aplicaron RLHF o DPO, lo que dificulta evaluar sesgos y riesgos de alucinación.
- La lista de idiomas soportados no está disponible; el tag "multilingual" no especifica cobertura real.
- El contexto largo (262.144 tokens) puede degradar la calidad en la práctica y exige mucha memoria; la configuración longctx_first sirve 131.072 tokens.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del modelo base y del fine-tune intermedio antes de uso comercial.
- Al ser una conversión de 4 bits, puede haber pérdida de precisión respecto a los pesos originales, aunque los routers se preservan en 8 bits y el expert_bias en FP32.
- El soporte de tool calling y agentes no está documentado, por lo que no debe asumirse en producción sin pruebas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-Memory-30B-A3B
- PR de mlx-lm con soporte hy_v3: https://github.com/ml-explore/mlx-lm/pull/1211
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Script hy_v3_mlx.py incluido en el repositorio: hy_v3_mlx.py (referenciado en la model card)
