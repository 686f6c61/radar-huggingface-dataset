# loom-draft/mradermacher-Mistral-Nemo-2407-12B-Thinking-Claude-Gemini-GPT5.2-Uncensored-HERETIC-loom

## Resumen

Este repositorio distribuye un paquete Loom (`.loom` programs más un `model.json` de tarjeta) para el checkpoint GGUF cuantizado en Q4_K_M de `Mistral-Nemo-2407-12B-Thinking-Claude-Gemini-GPT5.2-Uncensored-HERETIC`, un fine-tune MERGED del Mistral Nemo 12B de Mistral AI con 12.000 millones de parámetros. El paquete lo genera el autor `loom-draft` usando `loom-port` (solo el generador, sin LLM en el bucle) contra ROCm/hrx-system, y está orientado a ejecución en GPUs AMD, específicamente en la APU Strix Halo (gfx1151).

El interés del repositorio no reside en el modelo en sí (que es un derivado de un fine-tune comunitario), sino en el formato de runtime que introduce: programas `.loom` generados a partir del GGUF sin modificar, con un servidor `loom-serve` compatible con la API `/v1/chat/completions` de OpenAI. La model card advierte explícitamente de que se trata de un "draft runtime": las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavía no pueden servir estos programas, por lo que hay que compilar `loom-serve` desde un commit concreto de `loom-port`.

El repositorio está recién creado (26 de diciembre de 2026) y no tiene descargas ni likes, con un tamaño de 0.0 GB reportado, lo que sugiere que los artefactos pesados aún no están subidos o se publicarán más tarde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del Mistral Nemo 12B base, no detallada en la model card) |
| Parámetros totales | 12B (según el nombre del modelo base Mistral-Nemo-2407-12B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por petición (dato del paquete Loom) |
| Tipos de cuantización | Q4_K_M (GGUF de origen); el paquete Loom incluye `weights.loom` generado |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.loom` (`weights.loom`, `program/*.loom`), derivado de GGUF Q4_K_M; tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura del modelo de fondo: se limita a indicar que empaqueta un GGUF no modificado de `mradermacher/...-HERETIC-GGUF` y que el paquete Loom consta de programas `.loom` generados por `loom-port` junto con `weights.loom`, `tokenizer.json`, `llm_config.json` e `info.json`. Por el nombre del base model cabe deducir que se trata del Mistral Nemo 12B (transformer denso de Mistral AI con soporte nativo de ventana larga), pero la model card no proporciona detalles sobre número de tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones técnicas del fine-tune "Thinking / Claude / Gemini / GPT5.2 / Uncensored / HERETIC", más allá de lo que el propio nombre del checkpoint sugiere.

En cuanto al lado Loom, la pieza técnica destacable es la generación automática de kernels/programas a partir del GGUF sin modificar, con verificación prevista contra llama.cpp mediante gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`). En este repositorio **todos los gates aparecen como "not yet re-measured"** en Strix Halo, de modo que no hay evidencia de correctitud publicada todavía.

## Capacidades

- Generación de texto conversacional mediante `/v1/chat/completions` con formato compatible con OpenAI.
- Ventana de contexto de 40.960 tokens por petición (según la sección Features del paquete).
- Límite de salida de 4.096 tokens (`max_tokens` del preset).
- Concurrencia: 1 petición simultánea.
- Tool calling: marcado como "not applicable" en la model card.
- Modo de razonamiento / thinking: marcado como "not applicable" en la model card (pese a que el nombre del checkpoint incluye "Thinking").
- Reasoning effort: no aplicable.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (`sampling`): estado "?" / no determinado en la model card del paquete.
- Capacidades multilingües: no disponibles en la información del repositorio.

## Casos de uso

- Prototipado de pilas de inferencia sobre AMD Strix Halo: el paquete permite lanzar un endpoint compatible con OpenAI en una APU Ryzen AI Max+ 395 sin depender de CUDA, útil para validar la viabilidad de inferencia local de un modelo de 12B en Q4_K_M.
- Evaluación comparativa Loom frente a llama.cpp: la propia model card define gates de correctitud (greedy, KL, tool-calling loop, sampling) que permiten medir divergencias token a token frente a la referencia de llama.cpp sobre el mismo GGUF.
- Integración en herramientas existentes con interfaz OpenAI: al exponer `/v1/chat/completions`, el modelo puede conectarse a clientes compatibles con la API de OpenAI sin adaptadores específicos.
- Chat de contexto largo en local: con 40.960 tokens por petición, resulta adecuado para resumir o analizar documentos extensos (informes, expedientes técnicos, transcripciones) en un entorno de escritorio con GPU integrada AMD, siempre que se respete el límite de 1 petición concurrente.
- Generación de texto sin censura en entornos de investigación: el nombre del checkpoint indica que el fine-tune elimina filtros de contenido, lo que puede tener interés para estudios de seguridad de modelos o trabajo creativo sin las restricciones habituales; requiere asumir las responsabilidades legales y éticas correspondientes.
- Servidor personal de bajo consumo en un mini-PC con Strix Halo: el README menciona explícitamente Lemonade y `loom-serve`, configuraciones pensadas para ejecutar todo en local y evitar cuotas de API, aunque con la advertencia de que el runtime es un draft y aún requiere compilación manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card indica explícitamente que los resultados para Strix Halo (gfx1151) "are not yet re-measured" y que todos los gates de correctitud aparecen sin ejecutar. No hay comparativa de rendimiento frente a llama.cpp ni cifras de velocidad de generación.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia orientativa por cuantización Q4_K_M de 12B, la cifra típica ronda los 7-8 GB de pesos más overhead de contexto, pero este dato **no lo proporciona el repositorio**.
- GPU objetivo declarada: AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) con backend ROCm/hrx-system.
- GPUs NVIDIA/CUDA: no aplicable (el paquete Loom está dirigido a la pila ROCm de AMD).
- Ajuste en GPU de consumo: no disponible; la model card solo menciona Strix Halo, que es una APU con memoria unificada.
- Opciones de despliegue:
  - Lemonade (`lemonade pull loom-draft/...`), aunque la model card advierte que las versiones publicadas todavía no pueden servir estos programas.
  - `hrx-loom 0.3.0` con `loom-fetch` y `loom-serve --device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`.
  - Compilación manual de `loom-serve` desde el commit `85a695125d5336f3c8181ad08d9732ee4263f94f` de `loom-port` con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) mientras no exista una release que incluya ese cambio.
- Latencia y throughput: no disponibles (no se han medido en esta release).
- Concurrencia máxima: 1 petición simultánea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (`...-HERETIC-loom`) | 12B | 40.960 tokens | `.loom` (Loom / `loom-serve`, AMD) | MIT | Draft runtime, gates sin medir |
| `mradermacher/Mistral-Nemo-2407-12B-Thinking-Claude-Gemini-GPT5.2-Uncensored-HERETIC-GGUF` | 12B | No disponible | GGUF Q4_K_M (llama.cpp, Ollama, etc.) | No disponible | Base del paquete; sirve sujeto a la licencia del checkpoint mradermacher |
| Mistral Nemo 12B base (Mistral AI) | 12B | No disponible en este repositorio | safetensors / GGUF | No disponible en este repositorio | Modelo de partida inferido por el nombre; no se detalla en la model card |

No hay datos de rendimiento comparado en el repositorio, por lo que la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- **Runtime en estado draft**: la model card advierte que las releases publicadas de `hrx-loom 0.3.0` y Lemonade todavía no pueden servir estos programas; hay que compilar `loom-serve` desde un commit concreto. Esto implica un riesgo real de incompatibilidad futura.
- **Sin evidencia de correctitud**: todos los gates (`golden`, `kl`, `compare`, `sampling`, `agent`, etc.) aparecen como "not yet re-measured" en Strix Halo.
- **Sin benchmarks de rendimiento**: no hay velocidad de generación, latencia ni comparativa frente a llama.cpp.
- **Hardware limitado a AMD**: el paquete está generado para ROCm/hrx-system y el ejemplo usa `--device=amdgpu://`; no se contempla CUDA.
- **Concurrencia única**: 1 petición concurrente, lo que lo descarta para cargas de producción con múltiples usuarios.
- **Tool calling y barra "thinking"**: la model card marca ambos como "not applicable" pese a que el nombre del checkpoint incluye "Thinking"; los casos de uso con razonamiento explícito o llamadas a herramientas no están soportados por este paquete.
- **Muestreo no determinado**: el estado de `sampling` es "?", por lo que no es posible ajustar con garantías temperatura, top_k, semilla o penalizaciones.
- **Modelo "Uncensored"**: el propio nombre del checkpoint indica que se ha eliminado el alineamiento de seguridad; puede generar contenido sensible, inapropiado o inseguro y no es apto para entornos productivos orientados al público sin filtros externos.
- **Licencia heredada poco clara**: la model card declara MIT para el paquete, pero el checkpoint base (`mradermacher/...-HERETIC-GGUF`) no detalla su licencia en esta información; conviene verificar la licencia original del modelo Mistral Nemo antes de uso comercial.
- **Sin datos de idiomas**: no se pueden confirmar capacidades multilingües ni calidad en castellano.
- **Riesgo de alucinación**: no se proporciona información sobre evaluación de fiabilidad; el modelo es un fine-tune comunitario y hay además un fine-tune adicional de "Uncensored" sobre el base, lo que suele reducir la adherencia a instrucciones y la calibración.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Mistral-Nemo-2407-12B-Thinking-Claude-Gemini-GPT5.2-Uncensored-HERETIC-loom
- Checkpoint GGUF base: https://huggingface.co/mradermacher/Mistral-Nemo-2407-12B-Thinking-Claude-Gemini-GPT5.2-Uncensored-HERETIC-GGUF
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit concreto de `loom-port` citado en la model card: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm `hrx-system`: https://github.com/ROCm/hrx-system
- Loom ecosystem website: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
