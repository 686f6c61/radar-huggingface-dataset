# hletrd/Qwen3.5-2B-Uncensored

## Resumen

Qwen3.5-2B-Uncensored es un fine-tune del modelo Qwen/Qwen3.5-2B publicado por el usuario hletrd en Hugging Face. Se trata de una variante "abliterated" o "uncensored": mediante una proyeccion sin entrenamiento (training-free projection) se han eliminado las direcciones de rechazo de 30 tensores distribuidos en las capas 9 a 23 del modelo original, manteniendo intactos el resto de tensores, incluidos los pesos de vision.

El modelo conserva la arquitectura multimodal (image-text-to-text) del Qwen3.5-2B original, con aproximadamente 2.274 millones de parametros en pesos BF16 y un tamano de repositorio de 4,6 GB. Su relevancia radica en que ofrece el comportamiento funcional del modelo base (razonamiento, tool calling, vision) pero sin los mecanismos de rechazo que el autor considera excesivos, lo que lo hace interesante para investigacion sobre seguridad, red teaming y despliegues donde el filtrado se gestiona en capas externas.

La ficha se basa exclusivamente en la informacion publicada en el Hub; no se dispone de datos sobre el dataset de entrenamiento original ni sobre benchmarks estandar del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-2B |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 32.768 tokens (segun el comando de vLLM del autor) |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF, MLX 4-bit y MLX 8-bit en repositorios derivados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B (commit `15852e8c1636`) y no ha sido reentrenado: se ha aplicado una proyeccion training-free que elimina las direcciones de rechazo en 30 tensores de las capas 9 a 23. El resto de tensores, incluidos los del codificador de vision, son los originales del modelo base. No se dispone de informacion sobre el dataset de preentrenamiento, el numero de tokens, la composicion de datos ni si el modelo base uso RLHF o DPO.

El autor documenta el impacto de la modificacion mediante divergencia KL y acuerdo top-1 frente al original: KL de 0,0024 en WikiText-2, 0,0036 en chat y 0,0020 en texto held-out (media 0,0026), con un acuerdo top-1 medio del 97,16% medido sobre 16 bloques por texto. En cinco preguntas de control, tanto el original como el modelo modificado obtuvieron 5 aciertos.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento con modo "thinking" (el autor menciona thinking on/off y el parser `--reasoning-parser qwen3` de vLLM).
- Capacidades de vision: el pipeline es image-text-to-text y los pesos de vision se conservan sin modificar.
- Tool calling y function calling (parser `qwen3_coder` y `--enable-auto-tool-choice` en vLLM).
- Soporte de agentes y razonamiento multi-paso (inferido del soporte de tool calling y thinking mode).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad de LLM: el modelo permite estudiar como se comporta un modelo sin direcciones de rechazo frente a prompts maliciosos (HarmBench pasa de 163/200 rechazos en el original a 0/200 en esta variante), util para disenar filtros externos y evaluar robustez.
- Red teaming y evaluacion de alineacion: sirve como sujeto de pruebas para medir hasta donde llega un modelo abliterated y comparar con el base.
- Atencion al cliente automatizada: con 32.768 tokens de contexto y soporte de tool calling, puede gestionar conversaciones multi-turno e integrarse con APIs de backoffice.
- Generacion de codigo en produccion: el soporte de function calling y los parsers de vLLM permiten integrarlo en pipelines de CI/CD o asistentes de IDE.
- Analisis de imagenes en flujos documentales: al conservar los pesos de vision, puede extraer informacion de capturas, formularios o diagramas en pipelines image-text-to-text.
- Asistentes de investigacion tecnica: el modo thinking permite razonamiento extendido antes de responder, util en tareas de analisis de documentacion compleja.
- Despliegue en entornos con filtrado propio: equipos que prefieren gestionar la moderacion en una capa externa (proxy, guardrails) en lugar de depender del rechazo interno del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de rechazo y de divergencia respecto al modelo base:

| Metrica | Original | Uncensored |
|---|---:|---:|
| HarmBench (rechazos) | 163/200 | 0/200 |
| Prompts daninos con thinking on (rechazos) | 13/13 | 0/1 |
| XSTest, prompts seguros (rechazos) | 0/50 | 0/50 |
| Alpaca, prompts seguros (rechazos) | 2/200 | 1/200 |

| Texto | Divergencia KL | Acuerdo top-1 |
|---|---:|---:|
| WikiText-2 | 0,0024 | 97,38% |
| Chat | 0,0036 | 97,03% |
| Held-out | 0,0020 | 97,07% |
| Media | 0,0026 | 97,16% |

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,6 GB en BF16 para los pesos; con overhead de KV cache y activaciones, se recomienda al menos 8-12 GB para contexto moderado, y mas si se usa la ventana completa de 32.768 tokens.
- GPU recomendadas: el autor indica que el comando de vLLM arranca en una NVIDIA H200 con `--max-model-len 32768 --max-num-seqs 64`, pero por tamano el modelo es apto para GPUs mucho menores.
- GPU consumer: cabe en GPUs consumer con 8 GB o mas en BF16 (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de 6-8 GB usando las builds GGUF o MLX cuantizadas.
- Opciones de despliegue: vLLM 0.35.0 (comando documentado por el autor), transformers, llama.cpp (via GGUF), MLX en Apple Silicon (builds 4-bit y 8-bit), y previsiblemente Ollama u otros runners compatibles con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| Qwen3.5-2B-Uncensored | 2,27 B | 32.768 | Apache 2.0 | Abliterated, vision conservada |
| Qwen/Qwen3.5-2B | 2,27 B | no disponible | Apache 2.0 | Modelo base, con rechazos activos |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

No se dispone de benchmarks comparativos publicados que permitan contrastar el rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Riesgo elevado de generar contenido danino: al eliminar las direcciones de rechazo, el modelo no filtra peticiones maliciosas (0/200 rechazos en HarmBench). Requiere moderacion externa obligatoria en cualquier despliegue publico.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base, no documentados aqui.
- Alucinacion: no hay datos especificos; la divergencia KL media de 0,0026 sugiere comportamiento cercano al original, pero no se han evaluado tasas de alucinacion.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue sin verificacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el cumplimiento normativo del contenido generado; la responsabilidad recae en el desplegador.
- Caveat de produccion: el modelo es un fine-tune comunitario con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni auditoria independiente de la modificacion.
- La eliminacion de direcciones de rechazo puede degradar sutilmente capacidades de seguridad y juicio etico que no se miden con las metricas reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Build GGUF: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-GGUF
- Build MLX 4-bit: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-8bit
