# keizodev/tuzurillm

## Resumen

Tuzuri-0.1B es un modelo de lenguaje japonés de tipo decoder-only desarrollado desde cero por el autor keizodev dentro del proyecto Tuzuri LLM. Con 138.437.376 parámetros (clase 0,1B), está implementado en PyTorch nativo y no como un paquete `transformers.AutoModelForCausalLM`, por lo que su carga requiere código propio incluido en el repositorio. Se distribuye como artefacto de investigación experimental orientado al diálogo conversacional en japonés.

El modelo tiene dos propósitos declarados: servir de validación para el futuro Tuzuri-1B (probando arquitectura, bucle de entrenamiento, tokenizador, conversión y despliegue a bajo coste) y ofrecer un LLM japonés ligero para uso local y orientado a navegador. La arquitectura soporta hasta 2.048 tokens de contexto, aunque el checkpoint liberado se entrenó con secuencias de 384 tokens.

Es relevante ahora porque documenta un pipeline completo reproducible (tokenizador SentencePiece, conversión verificada a safetensors con comprobación de hashes SHA-256 y coincidencia exacta de logits) y porque su tamaño reducido lo convierte en un banco de pruebas accesible para experimentación con modelos japoneses pequeños. No obstante, el propio autor lo califica como experimental y no apto para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `TuzuriDecoderOnly` (Transformer decoder-only) |
| Parametros totales | 138.437.376 (~138,4M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (arquitectura); entrenado con 384 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | japonés (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) y checkpoints PyTorch |

Otras especificaciones: 16 capas, hidden size 768, 12 cabezas de atención, FFN de 2.048 con SwiGLU, vocabulario de 32.768, tokenizador SentencePiece (`tokenizer_v4.model`), RoPE con `rope_theta = 10000.0`, RMSNorm y weight tying entre embeddings de entrada y salida. El checkpoint principal `model.safetensors` ocupa 654 MB (115 tensores) y el repositorio completo 3,1 GB.

## Arquitectura y entrenamiento

Tuzuri-0.1B es un Transformer decoder-only con atención causal estándar, normalización RMSNorm y codificación posicional rotatoria RoPE. Usa activación SwiGLU en la capa feed-forward y comparte pesos entre los embeddings de entrada y la cabeza de salida. El tokenizador es SentencePiece con un vocabulario de 32.768 tokens, entrenado específicamente para japonés dentro del proyecto.

El modelo se entrenó desde pesos inicializados aleatoriamente (entrenamiento desde cero, sin partir de un checkpoint preexistente) con el objetivo de predicción autorregresiva del siguiente token y una longitud de secuencia máxima de 384 tokens. No se documenta en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La conversión a safetensors está verificada: `CONVERSION_REPORT.json` registra estado PASS con claves, formas y dtypes coincidentes, valores de tensores exactamente iguales, carga con `strict=True` correcta y logits idénticos (diferencia absoluta máxima 0.0).

## Capacidades

- Generación de texto conversacional en japonés con formato de prompt `User: ...` / `Assistant: ...`, con línea opcional `System: ...`.
- Diálogo multi-turno mediante repetición de las líneas `User:` y `Assistant:`.
- Predicción autorregresiva del siguiente token sobre contextos de hasta 384 tokens (límite de entrenamiento).
- Ejecución en CPU por su tamaño reducido, con demo en GPU (Hugging Face ZeroGPU Space) y fallback a CPU.
- Carga e inferencia mediante código PyTorch propio (`trainer.py`, `model_source/`), no vía `transformers`.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido según la información disponible.

## Casos de uso

- Investigación sobre modelos japoneses pequeños: sirve como base reproducible para medir métricas a nivel de token frente al comportamiento generativo en un conjunto de evaluación reducido, tal como propone el autor.
- Validación del pipeline de Tuzuri-1B: permite probar arquitectura, tokenizador, conversión a safetensors y despliegue antes de escalar, detectando problemas a bajo coste.
- Reproducción del entrenamiento: el repositorio incluye `trainer.py`, configuraciones y hashes, lo que facilita repetir o continuar la ejecución registrada.
- Prototipado de chatbots japoneses en local: con 138M parámetros y pesos float32 de 654 MB, se puede ejecutar en CPU para pruebas de formato conversacional y plantillas de prompt.
- Demostración educativa de LLM desde cero: útil para docencia o divulgación sobre cómo se construye un decoder-only completo (tokenizador, RoPE, RMSNorm, weight tying) sin depender de `transformers`.
- Evaluación comparativa de tokenizadores japoneses: el vocabulario SentencePiece de 32.768 tokens permite estudiar el comportamiento de la tokenización en japonés frente a otros esquemas.
- Pruebas de despliegue en entornos con recursos limitados: su tamaño permite ensayar integraciones en contenedores pequeños o espacios de Hugging Face antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que solo realizó pequeñas comprobaciones internas y que no reclama ninguna puntuación pública en benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,65 GB con pesos float32 (654 MB); no se documentan versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre es suficiente; el modelo no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, GTX 1650, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con el código del repositorio (`trainer.py`, `load_safetensors_example.py`) y SentencePiece. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Tuzuri-0.1B | 138,4M | 2.048 (entrenado a 384) | japonés | MIT | Implementación PyTorch propia, sin `transformers`; sin benchmarks públicos |
| Modelos japoneses pequeños de la familia GPT-2/llm-jp | no disponible | no disponible | japonés | no disponible | No se dispone de datos verificados en la información proporcionada |
| Alternativas de clase 0,1B multilingües | no disponible | no disponible | varios | no disponible | No se dispone de datos verificados en la información proporcionada |

No se dispone de información verificada sobre modelos comparables directos en la documentación proporcionada, por lo que la comparación cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Modelo experimental de investigación: el autor indica explícitamente que no está pensado para producción, decisiones de alto riesgo ni uso como asistente general.
- Tamaño reducido (~138M parámetros): puede producir repeticiones, errores factuales, respuestas incompletas, texto incoherente y japonés poco natural.
- Contexto efectivo limitado: aunque la arquitectura soporta 2.048 tokens, el entrenamiento usó 384, por lo que contextos más largos quedan fuera de las condiciones de entrenamiento.
- Solo japonés: no se documenta soporte multilingüe.
- Riesgo de alucinación elevado por el tamaño y la ausencia de fases de alineación documentadas (RLHF/DPO no mencionados).
- Integración no estándar: no es un `AutoModelForCausalLM` de `transformers`, lo que complica su uso con herramientas del ecosistema (vLLM, TGI, llama.cpp).
- Sin benchmarks públicos ni datos de sesgos: no se han publicado evaluaciones de sesgo ni métricas de rendimiento.
- Licencia MIT: permite uso comercial, pero el autor desaconseja su uso en producción por las limitaciones anteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keizodev/tuzurillm
- Repositorio del modelo: https://huggingface.co/tuzuri-llm/Tuzuri-0.1B
- Demo en navegador (Space): https://huggingface.co/spaces/keizodev/tuzuri-0.1b-demo
- Colección Tuzuri-llm: https://huggingface.co/collections/tuzuri-llm/tuzuri-llm
- Página del proyecto: https://tuzurillm.site
