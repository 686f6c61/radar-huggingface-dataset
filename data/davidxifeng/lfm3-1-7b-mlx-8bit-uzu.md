# davidxifeng/LFM3-1.7B-MLX-8bit-uzu

## Resumen

LFM3-1.7B-MLX-8bit-uzu es un reempaquetado del modelo LiquidAI/LFM3-1.7B-MLX-8bit (familia Liquid Foundation Models 3, desarrollada por Liquid AI) para el motor de inferencia Uzu del proyecto Mirai, optimizado para Apple Silicon mediante Metal. Lo publica el usuario davidxifeng en Hugging Face. No se trata de un modelo nuevo ni de un reentrenamiento: es una conversión de formato que adapta los tensores cuantizados en MLX affine de 8 bits al layout de kernels específico de Uzu.

El modelo subyacente es un transformer de 1.830.021.888 parámetros (aproximadamente 1,83 mil millones) orientado a generación de texto, con una ventana de contexto que no se detalla en la información disponible. La relevancia de este artefacto es de infraestructura: permite ejecutar LFM3 en Macs con Apple Silicon a través de Uzu, un motor alternativo a MLX nativo, sin recuantizar los pesos.

El repositorio ocupa 3,8 GB e incluye config.json, encoding.json (puntero de codificación de chat), tokenizer.json y model.safetensors con los pesos cuantizados (unos 1,8 GB). La licencia declarada es lfm1.0, marcada como "other" en los metadatos de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LFM3); pesos en formato MLX affine 8-bit, grupo 64 |
| Parámetros totales | 1.830.021.888 |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8-bit affine MLX (group size 64); sin recuantización en el repack |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (layout Uzu, tensores reinterpretados para Metal) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia LFM3 de Liquid AI. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; estos datos deben consultarse en la model card original de LiquidAI/LFM3-1.7B-MLX-8bit.

La innovación técnica de este repositorio es puramente de conversión y despliegue. Los tensores MLX affine 8-bit se trasladan sin recuantizar: las palabras de código se reinterpretan de U32 a U8, los planos de escala y sesgo se transponen de `[N, G]` a `[G, N]` para las capas lineales OutputInput (manteniendo `[N, G]` en el embedding InputOutput), las normas se convierten de BF16 a F32 y el kernel ShortConv también pasa de BF16 a F32. Además, se aplican layouts específicos de kernel: la proyección fusionada `qkvg_projection` `[Q|K|V|GATE]` replica las filas de `gate_proj` por cabeza `head_dim` veces para encajar en la puerta por canal de Uzu (matemáticamente idéntico tras la desquantización), y la MLP fusionada gate|up `up_projection` `[GATE|UP]` aplica SiLU a la mitad de la puerta en el kernel de activación con puerta.

## Capacidades

- Generación de texto conversacional vía API compatible con OpenAI (`/v1/chat/completions`).
- Codificación de chat mediante encoding.json, lo que permite plantillas de conversación multi-turno.
- Inferencia en Apple Silicon con aceleración Metal a través del motor Uzu.
- Ejecución local con pesos de 8 bits (aproximadamente 1,8 GB), adecuada para equipos con memoria unificada moderada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, agentes, razonamiento multi-paso, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: desplegando `cli server --model LFM3-1.7B-MLX-8bit-uzu --port 8000` se obtiene un endpoint compatible con OpenAI para prototipar chatbots en un Mac sin GPU dedicada.
- Evaluación de motores de inferencia: sirve para comparar el rendimiento de Uzu frente a MLX nativo con el mismo modelo base, ya que el repack preserva los tensores originales.
- Desarrollo de aplicaciones de escritorio con IA embebida: el tamaño de 1,8 GB de pesos permite integrar generación de texto en apps macOS sin depender de la nube.
- Pruebas de integración con clientes OpenAI: al exponer `/v1/chat/completions`, se puede apuntar cualquier SDK compatible a localhost para validar flujos antes de migrar a producción.
- Benchmarking de cuantización 8-bit en Apple Silicon: útil para medir latencia y calidad de la cuantización affine grupo 64 en hardware consumer.
- Entornos con requisitos de privacidad: al ejecutarse íntegramente en local, los datos de conversación no salen del equipo, lo que encaja en escenarios con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan aproximadamente 1,8 GB; con overhead de contexto y runtime, se recomienda al menos 4-6 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con soporte Metal (series M1, M2, M3, M4); no está pensado para GPU NVIDIA ni AMD.
- Cabe en GPU consumer: sí, en cualquier Mac con Apple Silicon y memoria unificada suficiente; no aplica a GPUs discretas convencionales por el backend Metal/Uzu.
- Opciones de despliegue: motor Uzu/Mirai (comando `cli server`); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-MLX-8bit-uzu | 1,83 B | No disponible | lfm1.0 | Repack comunitario para Uzu |
| LiquidAI/LFM3-1.7B-MLX-8bit | 1,83 B | No disponible | lfm1.0 | Modelo base oficial en MLX 8-bit |
| LFM3-1.7B (original) | 1,83 B | No disponible | lfm1.0 | Pesos originales de Liquid AI |

La comparativa con modelos de otros fabricantes del mismo tamaño (por ejemplo, familias de 1-2 B parámetros) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un repack de inferencia, no un modelo nuevo: hereda todas las limitaciones del modelo base LFM3-1.7B.
- Solo funciona con el motor Uzu en Apple Silicon; no es portable a otros runtimes sin conversión adicional.
- La licencia lfm1.0 está etiquetada como "other" y puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- No se documentan idiomas soportados, longitud de contexto ni capacidades de tool calling; no asumir su disponibilidad.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero esperables en un modelo de 1,83 B parámetros.
- El repositorio tiene 59 descargas y 0 likes, sin validación comunitaria significativa; conviene verificar la calidad de la conversión antes de usarlo en entornos críticos.
- La cuantización 8-bit puede degradar ligeramente la calidad respecto a los pesos en precisión completa.

## Enlaces

- Hugging Face: https://huggingface.co/davidxifeng/LFM3-1.7B-MLX-8bit-uzu
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-MLX-8bit
- Motor Uzu (Mirai): https://github.com/trymirai/uzu
