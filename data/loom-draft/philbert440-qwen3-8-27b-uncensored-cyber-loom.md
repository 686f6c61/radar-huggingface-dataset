# loom-draft/philbert440-Qwen3.8-27B-Uncensored-Cyber-loom

## Resumen

`loom-draft/philbert440-Qwen3.8-27B-Uncensored-Cyber-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `philbert440/Qwen3.8-27B-Uncensored-Cyber-GGUF`, en su cuantización `Q4_K_M`. No se trata de un modelo entrenado por el autor del repositorio, sino de un artefacto de portabilidad generado con la herramienta `loom-port` (sin LLM en el bucle) que empaqueta el modelo para el runtime AMD Loom, orientado a GPUs Strix Halo.

El interés del repositorio es de infraestructura más que de modelado: demuestra la ejecución de un GGUF de 27B en un APU AMD Strix Halo con un servidor compatible con la API de OpenAI (`/v1/chat/completions`), con 40.960 tokens de contexto por petición y una concurrencia de una sola petición. El modelo subyacente es un Qwen3.8-27B afinado por `philbert440` con un ajuste orientado a eliminar rechazos ("uncensored") y con especialización en ciberseguridad, según el nombre del checkpoint.

La relevancia actual es doble: por un lado, ofrece un camino alternativo a llama.cpp para inferencia GGUF en hardware AMD integrado; por otro, el propio autor advierte de que se trata de un runtime en borrador (*draft runtime*) que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como Qwen3.8-27B; detalles de arquitectura no publicados en la información disponible) |
| Parametros totales | 27B (según el nombre del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (única incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Salida maxima | 4.096 tokens (`max_tokens` del preset) |
| Concurrencia | 1 petición concurrente |
| Tamano del repo | 0,0 GB (según metadatos de Hugging Face) |
| Modelo base | philbert440/Qwen3.8-27B-Uncensored-Cyber-GGUF |
| Descargas / likes | 129 descargas, 0 likes |

## Arquitectura y entrenamiento

No hay información publicada en la model card sobre la arquitectura interna del modelo base, el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. El nombre del checkpoint indica que deriva de la familia Qwen3.8 en tamaño 27B y que ha recibido un ajuste "Uncensored-Cyber", pero no se documentan los detalles de ese ajuste.

Lo que sí está documentado es la capa de empaquetado: el repositorio contiene programas `.loom` generados por `loom-port` (commit `85a695125d`) contra `ROCm/hrx-system` (commit `cffb8e5e85`), con backports de runtime propios. El paquete no modifica el GGUF original: sirve el mismo archivo `Qwen3.8-27B-Uncensored-Cyber-Q4_K_M.gguf`. No se aplica decodificación especulativa, ya que el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, con salida máxima de 4.096 tokens.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado".
- Esfuerzo de razonamiento (*reasoning effort*): estado "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tendría según la model card.
- Entrada o salida de audio: no aplicable.
- Muestreo (*sampling*): estado "no determinado".
- Capacidades multilingües: no disponible.
- Concurrencia: una única petición simultánea.

## Casos de uso

- Servir un GGUF de 27B en un APU AMD Strix Halo: el paquete está optimizado para `amdgpu://` con `--pool_backing=fixed` y espera activa (`completion_spin_ns=4294967295`), lo que permite ejecutar el modelo en hardware integrado sin GPU discreta.
- Integración con Lemonade: `lemonade pull loom-draft/philbert440-Qwen3.8-27B-Uncensored-Cyber-loom` descarga y sirve el paquete con un solo comando, útil para entornos de desarrollo que ya usan Lemonade como gestor de modelos locales.
- Sustitución de llama.cpp en pipelines existentes: al exponer `/v1/chat/completions`, un cliente que ya apunte a un endpoint OpenAI-compatible puede redirigirse a `loom-serve` sin cambios de código; el benchmark del autor reporta mejoras de prefill de entre el 20 % y el 41 % en documentos de 1k a 16k tokens frente a llama.cpp ROCm.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 293,6 tok/s a 32k, es viable resumir o extraer información de documentos extensos en un equipo de sobremesa con Strix Halo.
- Experimentación con modelos sin filtros de rechazo: el checkpoint base está etiquetado como "Uncensored", lo que lo hace adecuado para investigación sobre comportamiento de modelos sin alineación restrictiva, siempre con las cautelas de la sección de limitaciones.
- Evaluación comparativa de runtimes: el repositorio incluye metodología y datos brutos (`info.json`, run de DevLab Dispatch) que permiten reproducir la comparación Loom frente a llama.cpp en el mismo hardware y con los mismos prompts.
- Prototipado de asistentes de ciberseguridad en entornos aislados: el ajuste "Cyber" del checkpoint base apunta a tareas de análisis de seguridad, aunque no se documentan capacidades específicas verificadas.

## Benchmarks y rendimiento

Los únicos datos disponibles son de rendimiento de inferencia (no de calidad de modelo), medidos en runners AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts. Valores medianos de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 11,8 | +2 % |
| Decode tok/s, contexto 2k | 11,6 | +1 % |
| Decode tok/s, contexto 32k | 9,8 | -5 % |
| Prefill tok/s, documento 1k | 475,7 | +39 % |
| Prefill tok/s, documento 2k | 496,9 | +41 % |
| Prefill tok/s, documento 8k | 488,7 | +36 % |
| Prefill tok/s, documento 16k | 414,4 | +20 % |
| Prefill tok/s, documento 32k | 293,6 | -8 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco se han publicado resultados de las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`): la model card indica "sin evidencia" para todas ellas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint es un Q4_K_M de 27B, y las mediciones se realizaron en un APU AMD Strix Halo (memoria unificada) a 85 W.
- GPU recomendadas: AMD Strix Halo con runtime `amdgpu://` (requisito del paquete). No se documenta soporte para NVIDIA ni para otras GPU AMD.
- GPU de consumo: el paquete está pensado para un APU integrado de gama alta, no para GPU discretas de consumo; no hay datos para RTX 4090 u otras.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, o compilado desde el commit `85a695125d` de `loom-port` con Bazel) y Lemonade. La model card advierte que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aún no pueden servir estos programas, por lo que hay que compilar `loom-serve` desde el commit indicado.
- Latencia y throughput: decode de 9,8 a 11,8 tok/s según contexto; prefill de 293,6 a 496,9 tok/s según longitud del documento. Concurrencia limitada a una petición.
- Ajustes relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| philbert440/Qwen3.8-27B-Uncensored-Cyber-loom (este) | 27B | 40.960 tokens (preset Loom) | Decode 9,8-11,8 tok/s; prefill 293,6-496,9 tok/s en Strix Halo | MIT | Paquete Loom en HF; runtime en borrador |
| philbert440/Qwen3.8-27B-Uncensored-Cyber-GGUF | 27B | no disponible | no disponible (checkpoint base) | MIT (según el paquete derivado) | GGUF en HF |
| llama.cpp ROCm `b1412` sirviendo el mismo GGUF | 27B | 65.536 tokens configurados (`-c 65536`) | Referencia de comparación: hasta un 41 % menos en prefill, hasta un 5 % más en decode a 32k | MIT (herramienta) | Disponible y estable |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port` `85a695125d` contra `hrx-system` `cffb8e5e85`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavía. Es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay validación publicada de que la salida coincida con la de llama.cpp.
- Concurrencia de una sola petición: no apto para cargas con múltiples usuarios simultáneos sin escalado horizontal.
- Sin decodificación especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream sí la tendría.
- Tool calling, razonamiento y muestreo sin determinar: no se debe asumir su funcionamiento en producción sin verificación previa.
- Modelo "Uncensored": el ajuste del checkpoint base está orientado a reducir rechazos, lo que aumenta el riesgo de generar contenido dañino o inexacto; requiere filtros y supervisión propios.
- Riesgo de alucinación: no hay benchmarks de calidad publicados que permitan acotarlo.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano.
- Licencia MIT: permite uso comercial, pero el modelo base y el runtime deben cumplir sus propias condiciones; el paquete no incluye garantías.
- Hardware restringido: solo se documenta funcionamiento en AMD Strix Halo con `amdgpu://`; no hay datos para otras GPU.
- El repositorio figura con 0,0 GB de tamaño en los metadatos de Hugging Face, lo que puede indicar que los pesos no están almacenados en el propio repo y se resuelven desde el checkpoint base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/philbert440-Qwen3.8-27B-Uncensored-Cyber-loom
- Modelo base (GGUF): https://huggingface.co/philbert440/Qwen3.8-27B-Uncensored-Cyber-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalación): https://lemonade-server.ai/docs/guide/install/
- Run de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50624721999
