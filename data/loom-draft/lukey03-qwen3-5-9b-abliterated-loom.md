# loom-draft/lukey03-Qwen3.5-9B-abliterated-loom

## Resumen

`loom-draft/lukey03-Qwen3.5-9B-abliterated-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF `lukey03/Qwen3.5-9B-abliterated-GGUF` (`Qwen3.5-9B-abliterated-Q4_K_M.gguf`). No es un modelo entrenado desde cero: es un artefacto de portabilidad que traduce el grafo de inferencia del GGUF original a programas Loom ejecutables sobre el runtime `hrx-loom` de ROCm.

Su relevancia es acotada y experimental. El propio autor lo etiqueta como "draft runtime": los programas se generaron con `loom-port` en el commit `40c6eb6cf9` contra `ROCm/hrx-system` en `4804a0259e`, y ni la versión publicada `hrx-loom 0.3.0` ni Lemonade pueden servirlos todavía sin recompilar `loom-serve` desde ese mismo commit. La orientación del paquete es hardware AMD Strix Halo (gfx1151), es decir, APUs Ryzen AI Max+ 395 con memoria unificada, no GPUs discretas.

El modelo subyacente es una variante "abliterated" de Qwen3.5-9B, un modelo de ~9.000 millones de parámetros, cuantizado en Q4_K_M y con una ventana de contexto declarada de 40.960 tokens por petición. La ficha del paquete no documenta datos de entrenamiento ni arquitectura interna más allá de lo heredado del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-9B; no detallada en la ficha del paquete) |
| Parametros totales | ~9B (según el nombre del checkpoint base; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (según la tarjeta Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom usa pesos `weights.loom` derivados de ese GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) y `weights.loom` + `program/*.loom` (paquete Loom) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` en `127.0.0.1:8080` |
| Tamano del repo | 0,0 GB reportados en Hugging Face (sin datos de descargas ni likes) |

## Arquitectura y entrenamiento

La ficha disponible no documenta la arquitectura interna del modelo ni su proceso de entrenamiento: no hay número de tokens de entrenamiento, composición del dataset, ni mención a RLHF, DPO o etapas de alineamiento. Lo único verificable es que el checkpoint base es una variante "abliterated" de Qwen3.5-9B, un término que en la práctica designa modelos con las direcciones de rechazo suprimidas mediante intervenciones de pesos, no mediante reentrenamiento completo. No hay información en la fuente sobre cómo se aplicó esa modificación.

La innovación técnica del paquete no está en el modelo sino en el runtime: `loom-port` genera programas `.loom` a partir del GGUF sin un LLM en el bucle, y `loom-serve` los ejecuta sobre `hrx-loom` con dos opciones relevantes: `completion_spin_ns=4294967295` (espera activa de completions de GPU, que consume CPU mientras hay trabajo en vuelo; las mediciones de rendimiento de la tarjeta usan este ajuste) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elástico). La decodificación especulativa y el "reasoning effort" figuran como no aplicables en esta configuración.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta según el preset.
- Tool calling: estado "no determinado" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "no determinado"; la puerta `agent_think_off` existe pero no tiene ejecución registrada.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Multilingüismo: no disponible en la información proporcionada.
- Concurrencia: 1 petición simultánea; la puerta `consistency` (que verifica que peticiones concurrentes den la misma salida que en solitario) no tiene medición registrada.

## Casos de uso

- Evaluación de la pila Loom sobre Strix Halo: el caso de uso principal y realista es probar `loom-serve` y el runtime `hrx-loom` en una APU Ryzen AI Max+ 395, comparando la salida token a token contra la referencia de llama.cpp mediante las puertas `golden` y `compare`. Sirve para validar el generador `loom-port` antes de que exista una release estable.
- Prototipado de chat local en memoria unificada: con Q4_K_M y 40.960 tokens de contexto, el paquete permite levantar un endpoint `/v1/chat/completions` en `127.0.0.1:8080` y consumirlo desde un cliente OpenAI estándar, útil para demos internas en hardware AMD sin GPU discreta.
- Procesamiento de documentos largos de hasta ~40k tokens: la ventana declarada admite resúmenes y extracción de información sobre contratos, informes o transcripciones, siempre que se acepte la ausencia de garantías de correctitud (las puertas `golden` y `kl` no están re-medidas).
- Integración en Lemonade: el flujo `lemonade pull loom-draft/lukey03-Qwen3.5-9B-abliterated-loom` está documentado, aunque el propio autor advierte que la versión publicada de Lemonade todavía no puede servir estos programas; es un caso de uso condicionado a una release futura de `hrx-loom`.
- Experimentación con modelos "abliterated": para investigadores que estudian el efecto de la supresión de direcciones de rechazo en modelos de 9B, este paquete ofrece una vía de ejecución reproducible con tokenizador y `llm_config.json` incluidos.
- Banco de pruebas de cuantización Q4_K_M: al exponer `llm.logits` y las puertas `logits` y `sampling`, el paquete sirve para comparar la distribución de primer token frente a llama.cpp sobre el mismo GGUF, un caso típico de validación de kernels generados.
- No se recomienda para producción con tool calling o agentes multi-paso: las puertas `agent` y `agent_think_off` no tienen ejecución registrada y el estado de tool calling es "no determinado".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados para Strix Halo (gfx1151) "no están re-medidos todavía", y todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran sin ejecución registrada. Tampoco hay comparativa de rendimiento frente a llama.cpp con valores numéricos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Para un modelo de ~9B en Q4_K_M, la estimación habitual ronda los 5-6 GB de pesos más overhead de contexto; con 40.960 tokens de ventana la caché KV añade varios GB adicionales. Estas cifras son estimaciones generales, no medidas publicadas en la ficha.
- GPU recomendadas: el paquete está orientado a AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no hay confirmación de funcionamiento en GPUs consumer NVIDIA; el runtime es específico de ROCm/AMD y el autor solo documenta el objetivo Strix Halo.
- Opciones de despliegue: `loom-serve` (con `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), o Lemonade (`lemonade pull`). Para el runtime draft es necesario compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones de rendimiento están pendientes de re-medición en Strix Halo.
- Concurrencia efectiva: 1 petición simultánea, lo que limita el throughput agregado en escenarios de servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `loom-draft/lukey03-Qwen3.5-9B-abliterated-loom` | ~9B (Q4_K_M) | 40.960 tokens | MIT | Paquete Loom draft, requiere `loom-serve` recompilado | Runtime experimental para Strix Halo |
| `lukey03/Qwen3.5-9B-abliterated-GGUF` | ~9B (Q4_K_M) | no disponible en esta ficha | MIT (heredada) | GGUF estándar, ejecutable con llama.cpp | Checkpoint de origen; soporta imagen según la tarjeta Loom |
| Qwen3.5-9B (upstream, no abliterated) | ~9B | no disponible en esta ficha | no disponible en esta ficha | Pesos originales del fabricante | Referencia sin modificación de direcciones de rechazo |

No hay datos de rendimiento comparativo entre estas tres variantes en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron contra un commit concreto de `hrx-system` y no los sirven `hrx-loom 0.3.0` ni Lemonade sin recompilar. Cualquier uso en producción exige fijar versiones exactas.
- Ausencia total de evidencia de correctitud: ninguna de las trece puertas de `loom-benchmark` tiene ejecución registrada para Strix Halo; no hay garantía de que la salida coincida con la referencia de llama.cpp.
- Tool calling, razonamiento y muestreo figuran como "no determinado": no se debe asumir que funcionen en agentes o pipelines que dependan de function calling.
- La variante "abliterated" suprime mecanismos de rechazo del modelo base, lo que incrementa el riesgo de generar contenido dañino o inapropiado y de alucinar con mayor confianza en dominios sensibles. No hay evaluación de seguridad publicada.
- Sin datos de idiomas soportados: el comportamiento multilingüe es desconocido y no debe asumirse paridad con Qwen3.5-9B original.
- Concurrencia de 1 petición: inadecuado para servicios con múltiples usuarios simultáneos.
- La cuantización Q4_K_M introduce pérdida de precisión frente a pesos en f32; la puerta `kl` que mediría esa desviación no está ejecutada.
- El repositorio reporta 0,0 GB y 0 descargas: no hay señales de uso comunitario ni de mantenimiento continuado.
- La licencia MIT del paquete no necesariamente cubre las obligaciones del modelo base; conviene verificar la licencia del checkpoint `lukey03/Qwen3.5-9B-abliterated-GGUF` antes de uso comercial.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/lukey03-Qwen3.5-9B-abliterated-loom
- Checkpoint base: https://huggingface.co/lukey03/Qwen3.5-9B-abliterated-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
