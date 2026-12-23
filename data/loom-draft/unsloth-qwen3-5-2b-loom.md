# loom-draft/unsloth-Qwen3.5-2B-loom

## Resumen

`loom-draft/unsloth-Qwen3.5-2B-loom` es un paquete de despliegue para la plataforma AMD Loom (parte del ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF `Qwen3.5-2B-UD-Q4_K_XL.gguf` de Unsloth, derivado del modelo Qwen3.5-2B. No es un modelo entrenado desde cero ni un fine-tune: es una conversión del GGUF original a programas `.loom` y una tarjeta `model.json`, generada automáticamente con la herramienta `loom-port` sin intervención de un LLM en el bucle.

El paquete está orientado a ejecutar el modelo en GPUs AMD, específicamente la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), mediante el servidor `loom-serve` con una API compatible con OpenAI (`/v1/chat/completions`). Su relevancia radica en que ofrece una vía de inferencia nativa en hardware AMD alterna a llama.cpp, con contexto de 40.960 tokens por petición y un límite de salida de 4.096 tokens.

Se trata de un borrador de runtime: los programas se generaron contra una revisión concreta de ROCm/hrx-system (`cffb8e5e85`) con backports de loom-port, y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlos. Además, las mediciones de rendimiento y las puertas de corrección aún no se han vuelto a medir en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen3.5-2B; el paquete no documenta la arquitectura interna) |
| Parametros totales | 2B (según el nombre del modelo base Qwen3.5-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, cuantización dinámica de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Pipeline | image-text-to-text (según metadatos de Hugging Face) |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| Tamaño del repo | 0,0 GB (según metadatos de Hugging Face) |
| Descargas / likes | 64 / 0 |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura del modelo subyacente más allá de su procedencia: el checkpoint `Qwen3.5-2B-UD-Q4_K_XL.gguf` de `unsloth/Qwen3.5-2B-GGUF` (revisión `f6d5376`). No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se detallan innovaciones técnicas del modelo base.

Lo que sí documenta la tarjeta es la capa de despliegue: `loom-port` (commit `85a695125d`) genera programas `.loom` a partir del GGUF sin modificar, junto con `tokenizer.json`, `llm_config.json` e `info.json`. El runtime `loom-serve` expone una API estilo OpenAI y soporta opciones de ejecución como `completion_spin_ns=4294967295` (espera activa de completions en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). La decodificación especulativa y el ajuste de esfuerzo de razonamiento figuran como no aplicables en esta configuración.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, adecuado para documentos largos y conversaciones multi-turno.
- Límite de 4.096 tokens de salida por petición (preset `max_tokens`).
- Tool calling: estado no determinado ("not determined").
- Razonamiento / modo thinking: estado no determinado.
- Entrada de imagen: no soportada en Loom, aunque el modelo upstream sí la tiene (el paquete se etiqueta como `image-text-to-text` en Hugging Face).
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): estado no determinado.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Asistente conversacional local en hardware AMD: el paquete permite servir un modelo de 2B en una APU Strix Halo mediante `loom-serve`, con contexto de 40.960 tokens para mantener historiales largos de conversación sin recortes agresivos.
- Procesamiento de documentos largos en local: con casi 41k tokens de ventana se pueden resumir o extraer información de documentos extensos en una máquina de escritorio con GPU AMD integrada, sin depender de servicios en la nube.
- Evaluación de la pila Loom frente a llama.cpp: el paquete incluye puertas de corrección (`golden`, `compare`, `kl`, `sampling`, `agent`, etc.) pensadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, lo que lo convierte en un banco de pruebas para validar el runtime.
- Integración en pipelines con API OpenAI: al exponer `/v1/chat/completions`, se puede conectar a clientes y frameworks que ya hablan el protocolo de OpenAI (por ejemplo, scripts de automatización o herramientas de chat) apuntando a `http://127.0.0.1:8080`.
- Prototipado de agentes multi-turno: aunque el tool calling está sin determinar, la puerta `agent` del benchmark está diseñada para validar bucles de llamadas a herramientas con renderizado exacto del prompt y reutilización de historial; sirve para probar agentes en local una vez confirmado el soporte.
- Experimentación con cuantización UD-Q4_K_XL: el paquete fija una cuantización dinámica de 4 bits de Unsloth, útil para medir el equilibrio calidad/memoria en GPUs AMD con memoria unificada.
- Desarrollo y depuración de kernels ROCm: los tests `kernel_tests` y `logits` permiten verificar la corrección de los kernels generados frente a implementaciones de referencia, relevante para ingenieros que trabajan en el stack ROCm/hrx-system.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados para Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; al tratarse de un modelo de 2B en cuantización Q4_K_XL, el peso del checkpoint es reducido, pero la tarjeta no publica cifras de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Compatibilidad con GPU consumer: no confirmada; el paquete está generado específicamente para el backend AMD Loom (`--device=amdgpu://`).
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit de loom-port `85a695125d`) y Lemonade (`lemonade pull loom-draft/unsloth-Qwen3.5-2B-loom`), aunque la tarjeta advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas.
- Latencia y throughput: no disponibles (sin mediciones publicadas).
- Configuración recomendada por el autor: `completion_spin_ns=4294967295` para espera activa de completions en GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3.5-2B-loom` | 2B | 40.960 tokens | `.loom` / `loom-serve` (AMD) | MIT | Borrador de runtime; tool calling y thinking sin determinar; sin benchmarks |
| `unsloth/Qwen3.5-2B-GGUF` (base) | 2B | no disponible | GGUF / llama.cpp | MIT (heredada) | Checkpoint de origen; el paquete Loom lo empaqueta sin modificar |
| Qwen3.5-2B (upstream) | 2B | no disponible | safetensors / múltiples runtimes | no disponible | Modelo original; soporta entrada de imagen según la tarjeta |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron contra una revisión concreta de ROCm/hrx-system con backports de loom-port; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos todavía. Es necesario compilar `loom-serve` desde el commit indicado.
- Sin mediciones: todas las puertas de corrección y el rendimiento en Strix Halo están "not yet re-measured"; no hay evidencia publicada de que la salida coincida con llama.cpp.
- Tool calling y modo thinking sin determinar: no se debe asumir su funcionamiento en producción.
- Sin soporte de imagen en Loom: aunque el modelo upstream tiene capacidad de visión, el paquete Loom no la soporta.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens por petición.
- Idiomas soportados no documentados.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; son inherentes a un modelo de 2B y deben evaluarse antes de uso en producción.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del checkpoint base y del runtime.
- El repositorio de Hugging Face muestra 0,0 GB de tamaño, lo que sugiere que los pesos pueden no estar incluidos o que los metadatos están incompletos; verificar antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.5-2B-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port (generador): https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalación): https://lemonade-server.ai/docs/guide/install/
