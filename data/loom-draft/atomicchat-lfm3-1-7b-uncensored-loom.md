# loom-draft/AtomicChat-LFM3-1.7B-Uncensored-loom

## Resumen

`loom-draft/AtomicChat-LFM3-1.7B-Uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado automáticamente con la herramienta `loom-port` a partir del checkpoint GGUF cuantizado `LFM3-1.7B-Uncensored-AD-Q4_K_M.gguf`, publicado por AtomicChat. No es un modelo nuevo ni un fine-tuning adicional: es un envoltorio de ejecución que traduce el grafo del modelo a programas Loom para servirse sobre ROCm/hrx-system en GPUs AMD, con foco declarado en el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente es LFM3-1.7B en su variante "Uncensored", un transformer de 1.700 millones de parámetros en cuantización Q4_K_M. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), ventana de contexto de 40.960 tokens por petición y un máximo de 4.096 tokens de salida, con concurrencia de una sola petición. Su relevancia es acotada pero específica: permite ejecutar un modelo pequeño en GPUs AMD mediante el stack Loom, un nicho que habitualmente queda fuera de las herramientas mainstream (llama.cpp, vLLM, TGI).

La publicación es un borrador de runtime: el propio autor advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas y que es necesario compilar `loom-serve` desde un commit concreto de `loom-port`. No hay descargas, likes ni mediciones de rendimiento registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM3, modelo base subyacente); empaquetado como programas Loom para ROCm/hrx-system |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`LFM3-1.7B-Uncensored-AD-Q4_K_M.gguf`); empaquetado en `weights.loom` y programas `.loom` |
| Modelo base | AtomicChat/LFM3-1.7B-Uncensored-GGUF (commit `3ad7125`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API expuesta | Compatible con OpenAI (`/v1/chat/completions`) |
| Generador del paquete | loom-port `40c6eb6cf9`, contra ROCm/hrx-system `4804a0259e` |
| Esquema de tarjeta | `loom-card/3`, generador `7742274` |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura interna del modelo LFM3-1.7B más allá de su tamaño (1.7B parámetros) y del archivo de configuración `llm_config.json` que `loom-port` utiliza para generar los programas. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas del modelo original. La model card del paquete Loom se centra exclusivamente en el proceso de conversión y despliegue.

El trabajo técnico específico de este repositorio es la traducción del grafo GGUF a programas Loom mediante `loom-port` (sin LLM en el bucle, según el autor) y la generación de una tarjeta `model.json` con ficheros fuente fijados por SHA-256. El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json` (mediciones y evidencias de gates) y `REPORT.md` (metodología de medición). La model card declara explícitamente que las mediciones de rendimiento y las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) no se han vuelto a medir en Strix Halo, por lo que no hay evidencia registrada de corrección numérica frente a llama.cpp.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, adecuado para documentos largos o conversaciones multi-turno extensas.
- Máximo de 4.096 tokens de salida por respuesta (preset `max_tokens`).
- Concurrencia limitada a 1 petición simultánea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / thinking: estado "no determinado"; el campo `reasoning effort` figura como "no aplicable".
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Ejecución sobre GPU AMD mediante ROCm/hrx-system y `loom-serve`, con opciones `completion_spin_ns=4294967295` (espera activa de completions) y `--pool_backing=fixed` (pool de memoria fijado por adelantado).

## Casos de uso

- Asistente conversacional local en un APU AMD Strix Halo: el paquete está pensado para ejecutarse en el Ryzen AI Max+ 395 (gfx1151) con `loom-serve` y `--pool_backing=fixed`, permitiendo un chatbot local sin GPU discreta. La ventana de 40.960 tokens cubre conversaciones largas y documentos extensos.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por petición, el modelo puede resumir o responder preguntas sobre informes, contratos o artículos que no cabrían en modelos de contexto corto, siempre que la salida se limite a 4.096 tokens.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar un cliente OpenAI existente a `http://127.0.0.1:8080` cambiando únicamente el endpoint y el nombre del modelo, lo que simplifica la integración en prototipos.
- Evaluación del stack Loom frente a llama.cpp: el repositorio incluye gates de corrección (`golden`, `compare`, `kl`, `sampling`, `logits`, `decision`) diseñados para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF. Es un caso de uso orientado a ingeniería de runtime, no a producto final.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete y del modelo base facilita su incorporación en productos internos o comerciales, siempre que se respeten las condiciones de la licencia del modelo LFM3 subyacente.
- Investigación sobre modelos "uncensored": la variante Uncensored de AtomicChat está orientada a experimentación con modelos sin filtros de rechazo, útil para estudiar comportamiento, sesgos y seguridad en entornos controlados.
- Integración con Lemonade: el paquete se puede traer con `lemonade pull loom-draft/AtomicChat-LFM3-1.7B-Uncensored-loom`, aunque el autor advierte que la versión publicada de Lemonade todavía no puede servirlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explícitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de corrección figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 1.7B parámetros en Q4_K_M (aproximadamente 4 bits por peso), el peso del modelo ronda 1 GB; el consumo real de memoria depende del pool de `loom-serve` y del contexto de 40.960 tokens, que puede añadir varios GB de KV cache.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), un APU con memoria unificada.
- Compatibilidad con GPUs NVIDIA o consumer: no disponible; el paquete está generado contra ROCm/hrx-system y el backend `amdgpu://`.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade, aunque la versión publicada de Lemonade no puede servir estos programas todavía.
- Descarga del paquete: `loom-fetch huggingface:loom-draft/AtomicChat-LFM3-1.7B-Uncensored-loom:chat --output=LFM3-1.7B`.
- Latencia y throughput estimados: no disponibles; las mediciones en Strix Halo no se han vuelto a medir.
- Concurrencia: 1 petición simultánea, lo que limita el throughput agregado en escenarios de servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Estado |
|---|---|---|---|---|---|
| loom-draft/AtomicChat-LFM3-1.7B-Uncensored-loom | 1.7B | 40.960 tokens | MIT | Loom (`loom-serve`, ROCm) | Borrador de runtime; sin mediciones |
| AtomicChat/LFM3-1.7B-Uncensored-GGUF | 1.7B | No disponible | MIT (según el paquete) | GGUF (llama.cpp) | Checkpoint de origen |
| Modelos GGUF de 1-3B en llama.cpp (p. ej. familias Qwen, Llama) | 1-3B | Variable | Variable | GGUF (llama.cpp) | Ecosistema maduro; soporte amplio |

La comparativa directa con alternativas concretas no está disponible en la información proporcionada. El único punto de comparación documentado es el propio checkpoint GGUF de AtomicChat, del que este paquete es un envoltorio de ejecución para Loom. Frente a un despliegue estándar con llama.cpp, la diferencia es el backend (ROCm/hrx-system frente a llama.cpp) y el estado de madurez: llama.cpp es un ecosistema consolidado con mediciones publicadas, mientras que este paquete es un borrador sin gates re-medidos.

## Limitaciones y advertencias

- Borrador de runtime: el autor advierte que hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`.
- Sin evidencia de corrección: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo. No hay garantía registrada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en el hardware objetivo.
- Concurrencia de 1 petición: no apto para servicios con múltiples usuarios simultáneos sin escalado horizontal.
- Capacidades no determinadas: tool calling, razonamiento/thinking y muestreo figuran como "not determined"; no se debe asumir su funcionamiento en producción.
- Modelo "Uncensored": la variante sin filtros de rechazo puede producir contenido sensible; requiere supervisión y políticas de uso adecuadas.
- Idiomas soportados: no disponibles; no se puede asumir un rendimiento multilingüe concreto.
- Sesgos y alucinaciones: no hay información específica en la model card; al ser un modelo de 1.7B, la tasa de alucinación esperable es alta en tareas de conocimiento factual.
- Licencia MIT declarada en el paquete, pero el modelo base LFM3 y la variante Uncensored pueden tener condiciones adicionales no reflejadas en esta tarjeta; conviene verificar la licencia del checkpoint de AtomicChat antes de uso comercial.
- Dependencia de hardware AMD: el paquete está generado para `amdgpu://` y ROCm/hrx-system; no hay soporte documentado para NVIDIA, Apple Silicon ni CPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/AtomicChat-LFM3-1.7B-Uncensored-loom
- Checkpoint base: https://huggingface.co/AtomicChat/LFM3-1.7B-Uncensored-GGUF
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Los resultados de búsqueda web devueltos corresponden a Loom (herramienta de grabación de vídeo, loom.com) y a la marca de ropa Loom (loom.fr), sin relación con el proyecto Loom de runtime para IA; no se han incluido como enlaces relevantes.
