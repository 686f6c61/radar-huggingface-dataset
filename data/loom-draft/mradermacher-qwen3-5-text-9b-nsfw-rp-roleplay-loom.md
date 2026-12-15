# loom-draft/mradermacher-Qwen3.5-text-9B-NSFW-RP-RolePlay-loom

## Resumen

Este repositorio no contiene un modelo entrenado, sino un paquete de ejecución en formato Loom (programas `.loom` y una tarjeta `model.json`) generado automáticamente por la herramienta `loom-port` a partir del checkpoint GGUF `mradermacher/Qwen3.5-text-9B-NSFW-RP-RolePlay-GGUF`, en su cuantización Q4_K_M. El autor, `loom-draft`, publica este artefacto para el ecosistema Loom sobre AMD, orientado a GPUs integradas y discretas con soporte ROCm, con mención explícita a Strix Halo (gfx1151).

El modelo subyacente es un fine-tuning de Qwen3.5-text-9B especializado en roleplay y contenido NSFW, de ahí la etiqueta `not-for-all-audiences`. La relevancia de este repositorio concreto es de infraestructura: demuestra la compilación de un GGUF de terceros a programas Loom ejecutables con `loom-serve` o Lemonade, con una API compatible con OpenAI.

Se trata de un borrador de runtime: el propio autor advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir estos programas y que las mediciones de rendimiento y las puertas de corrección no se han vuelto a medir en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-text-9B, según el nombre del checkpoint; detalles no disponibles) |
| Parametros totales | 9B (según el nombre del checkpoint) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (única incluida en el paquete) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Salida máxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Tamaño del repo | 0,0 GB reportado (datos de la ficha de Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es la de Qwen3.5-text-9B, un transformer de 9.000 millones de parámetros. Este repositorio no aporta información sobre el entrenamiento del modelo base ni sobre el proceso de fine-tuning para roleplay NSFW; el checkpoint intermedio es obra de `mradermacher`, que a su vez convirtió el modelo a GGUF. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

La innovación técnica de este paquete es el propio formato Loom: `loom-port` genera programas `.loom` y un fichero `weights.loom` a partir del GGUF sin modificar, junto con `tokenizer.json` y `llm_config.json`. El runtime `loom-serve` expone una API estilo OpenAI y permite ajustes como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). El paquete se generó contra la revisión `4804a0259e` de ROCm/hrx-system con el commit `bbb57cca9b` de loom-port.

## Capacidades

- Generación de texto conversacional orientada a roleplay y ficción interactiva, incluyendo contenido NSFW.
- Ventana de contexto de 40.960 tokens por petición, adecuada para conversaciones multi-turno extensas y documentos largos.
- Salida de hasta 4.096 tokens por respuesta.
- API compatible con OpenAI para integración sencilla en clientes existentes.
- Tool calling: no determinado en la tarjeta del autor.
- Razonamiento o modo thinking: no determinado.
- Decodificación especulativa: no aplicable en este paquete.
- Entrada de imagen y audio: no aplicable.
- Multilingüismo: no disponible.
- Concurrencia: limitada a una petición simultánea.

## Casos de uso

- Roleplay y ficción interactiva: el modelo está afinado específicamente para mantener personajes y narrativa en conversaciones largas; la ventana de 40.960 tokens permite conservar historial extenso de la partida sin truncar.
- Chat de personajes en aplicaciones locales: mediante `loom-serve` o Lemonade se puede exponer un endpoint compatible con OpenAI y conectar clientes de chat de escritorio en equipos con GPU AMD.
- Evaluación de runtimes alternativos a llama.cpp en hardware AMD: el paquete sirve para comparar el rendimiento de Loom frente a llama.cpp sobre el mismo GGUF en Strix Halo, con la salvedad de que las mediciones aún no se han repetido.
- Prototipado de asistentes conversacionales con contexto largo: los 40.960 tokens permiten procesar documentos extensos o transcripciones completas en una sola petición, aunque con un único request concurrente.
- Pruebas de integración de API OpenAI en pipelines de desarrollo: el endpoint `/v1/chat/completions` permite validar clientes y flujos antes de migrar a un backend de producción.
- Investigación sobre cuantización Q4_K_M en modelos de 9B: permite medir la degradación de calidad frente al modelo en precisión completa en tareas de generación creativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo en la información disponible. En cuanto a rendimiento de inferencia, la tarjeta indica explícitamente que los resultados para este paquete en Strix Halo (gfx1151) "no se han vuelto a medir". Todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como no medidas todavía.

| Puerta | Estado en Strix Halo |
|---|---|
| `kernel_tests` | No medida |
| `golden` | No medida |
| `compare` | No medida |
| `kl` | No medida |
| `vision` | No medida |
| `consistency` | No medida |
| `spec` | No medida |
| `agent` | No medida |
| `agent_think_off` | No medida |
| `sampling` | No medida |
| `logits` | No medida |
| `decision` | No medida |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño del checkpoint (9B en Q4_K_M) se sitúa en torno a 6-7 GB de pesos más overhead del runtime, aunque el autor no publica cifras.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con soporte ROCm.
- Compatibilidad con GPU de consumo: no confirmada; el paquete está orientado a AMD con ROCm y no se mencionan NVIDIA ni Apple.
- Despliegue: `loom-serve` (instalación con `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-draft/mradermacher-Qwen3.5-text-9B-NSFW-RP-RolePlay-loom`). Se advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía y que hay que compilar `loom-serve` desde el commit `bbb57cca9b` de loom-port con Bazel.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo están pendientes.
- Concurrencia: una sola petición simultánea, lo que limita el throughput en producción.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo ni de sus alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A nivel de formato y runtime, este paquete Loom se puede comparar con la distribución GGUF original de `mradermacher` ejecutada mediante llama.cpp: ambos usan el mismo checkpoint Q4_K_M, pero el paquete Loom está pensado para ROCm y Strix Halo, mientras que llama.cpp tiene soporte más amplio de plataformas.

| Aspecto | Este paquete (Loom) | GGUF original (llama.cpp) |
|---|---|---|
| Pesos | Mismo Q4_K_M | Q4_K_M |
| Runtime | loom-serve / Lemonade (borrador) | llama.cpp (estable) |
| Plataforma | AMD ROCm, Strix Halo | Multiplataforma |
| Contexto | 40.960 tokens | Según configuración |
| Licencia | MIT | MIT |
| Estado de validación | Puertas sin medir | Referencia de comparación |

## Limitaciones y advertencias

- Contenido NSFW: el modelo está afinado para roleplay explícito y el repositorio lleva la etiqueta `not-for-all-audiences`; no es adecuado para aplicaciones orientadas al público general sin filtros adicionales.
- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit concreto de loom-port.
- Validación incompleta: ninguna de las puertas de corrección tiene medición registrada en Strix Halo, por lo que no hay evidencia publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a una petición, lo que descarta su uso en servicios con múltiples usuarios simultáneos.
- Tool calling, razonamiento y muestreo figuran como "no determinados"; no se debe asumir su funcionamiento en producción.
- Riesgo de alucinación y sesgos: no hay información publicada sobre evaluación de sesgos ni tasas de alucinación para este fine-tuning.
- Idiomas soportados no disponibles; no se garantiza un buen rendimiento fuera del inglés.
- La licencia MIT aplica al paquete de artefactos; conviene verificar las condiciones del modelo base Qwen3.5 y del fine-tuning de `mradermacher` antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3.5-text-9B-NSFW-RP-RolePlay-loom
- Checkpoint GGUF base: https://huggingface.co/mradermacher/Qwen3.5-text-9B-NSFW-RP-RolePlay-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/bbb57cca9bfc4f265a3c8a32208d6b870b5eb941
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
