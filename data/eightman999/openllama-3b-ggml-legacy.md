# eightman999/openllama-3b-ggml-legacy

## Resumen

`eightman999/openllama-3b-ggml-legacy` es una conversión y cuantización en formato GGML (contenedor GGJT v3) del modelo OpenLLaMA-3B v2, desarrollado originalmente por OpenLM Research. El repositorio lo mantiene el usuario eightman999 y su propósito es muy concreto: permitir la ejecución de un transformer de 3.000 millones de parámetros en GPU NVIDIA de arquitecturas antiguas (Fermi y Kepler, de 2011-2012) mediante el backend CLBlast de llama.cpp de mayo de 2023.

Se trata de un artefacto histórico, no de un modelo nuevo: el autor lo marca explícitamente como legacy y archivado, sin mantenimiento, conservado solo como referencia. El único fichero es `openllama-3b-q4_0-ggml.bin`, una cuantización Q4_0 de 1,93 GB verificada en una GeForce GT 430 con OpenCL 1.1. La inclusión de este fichero en el ecosistema actual es relevante únicamente para experimentación con hardware heredado o para arqueología de formatos de cuantización, ya que los cargadores GGUF modernos no pueden leerlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base OpenLLaMA-3B v2) |
| Parámetros totales | 3.000 millones (aproximado, según nombre y modelo origen) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | Q4_0 (formato GGML / GGJT v3) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML binario, contenedor GGJT v3 (no GGUF) |

## Arquitectura y entrenamiento

El fichero es una cuantización de `openlm-research/open_llama_3b_v2`, un transformer decoder-only de 3.000 millones de parámetros derivado de LLaMA y entrenado por OpenLM Research sobre un corpus de tokens públicos (la model card de este repositorio no detalla el dataset ni el número de tokens). No hay información sobre RLHF, DPO ni ajuste por instrucciones en la información proporcionada: se trata de un modelo base.

La innovación técnica de este repositorio no está en la arquitectura sino en el proceso de conversión. Se generó con el tooling de `eightman999/llama-fermi-clblast` (llama.cpp en el commit `2e6cd4b` más parches de portabilidad). Destaca una corrección en la cabecera del fichero: el campo `n_mult` se escribe como 8640 en lugar del 256 del conversor estándar, de modo que la fórmula de `n_ff` de la época reproduce el tamaño intermedio real de 8640. El modelo se ejecuta con el backend CLBlast (OpenCL) de llama.cpp, pensado para GPUs Fermi/Kepler, y requiere un ICD de OpenCL compatible (en Fermi, el driver legacy NVIDIA 390.157).

## Capacidades

- Generación de texto autoregresiva en modo completion (modelo base, sin ajuste de instrucciones documentado).
- Razonamiento y conocimiento general heredados de OpenLLaMA-3B v2, sin datos de evaluación en este repositorio.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ejecución en GPU con OpenCL 1.1 mediante CLBlast, con offload de capas (`-ngl`).

## Casos de uso

- Ejecución en GPU heredada: cargar el modelo en una GT 430, GTX 480 o similar con el binario `main` de llama-fermi-clblast y `-ngl 8`, para obtener generación de texto en hardware que ningún runtime moderno soporta.
- Arqueología de formatos: estudiar la estructura del contenedor GGJT v3 y la corrección de `n_mult` como caso práctico de compatibilidad entre versiones de llama.cpp.
- Reproducción de experimentos históricos: replicar resultados de mayo de 2023 con el commit `2e6cd4b` y comparar el comportamiento del backend CLBlast frente a CPU.
- Docencia sobre cuantización: ilustrar cómo Q4_0 reduce un modelo de 3B a 1,93 GB y qué compromisos de precisión introduce.
- Pruebas de portabilidad de tooling: validar scripts de conversión parcheados (`convert.py`) contra checkpoints de la misma época.
- Benchmarking de hardware antiguo: medir throughput de tokens por segundo en Fermi/Kepler como referencia para comparativas de eficiencia energética.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB para el fichero Q4_0 de 1,93 GB, más overhead de contexto y buffers de cómputo (estimación orientativa, no publicada).
- GPU recomendadas por el autor: Fermi y Kepler (2011-2012), verificada en GeForce GT 430 con OpenCL 1.1.
- Cabe en GPU consumer antigua; no está pensado para A100, H100 ni RTX 4090, donde no aporta ventajas frente a GGUF.
- Opciones de despliegue: exclusivamente llama.cpp en el commit `2e6cd4b` con `LLAMA_CLBLAST=1` (repositorio `eightman999/llama-fermi-clblast`). No compatible con vLLM, Ollama, TGI ni cargadores GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| openllama-3b-ggml-legacy (este) | 3B | no disponible | GGML GGJT v3 (Q4_0) | Apache 2.0 | Legacy, sin mantenimiento |
| openlm-research/open_llama_3b_v2 | 3B | no disponible | safetensors (original) | Apache 2.0 | Modelo origen |
| Conversiones GGUF de OpenLLaMA-3B | 3B | no disponible | GGUF | Apache 2.0 | Compatible con llama.cpp moderno |

La diferencia clave frente a las alternativas es el formato: este repositorio solo sirve para runtimes de 2023 con CLBlast, mientras que las conversiones GGUF funcionan en el ecosistema actual.

## Limitaciones y advertencias

- Artefacto legacy y archivado: el autor recomienda no usarlo para trabajo nuevo y remite a los repositorios `j-eucalyptus-*` y `jevlite-*`.
- Incompatible con cargadores GGUF; requiere el binario parcheado de llama-fermi-clblast.
- El runtime de 2023 no puede cargar checkpoints con GQA, aunque este fichero en concreto no lo use.
- Modelo base sin ajuste de instrucciones: no es fiable para seguir órdenes complejas ni para uso conversacional directo.
- Riesgo de alucinación propio de un modelo base de 3B sin datos de evaluación publicados.
- Idiomas soportados no documentados; el rendimiento fuera del inglés es incierto.
- Licencia Apache 2.0 permite uso comercial, pero la falta de mantenimiento y de soporte hace desaconsejable su uso en producción.
- Requiere drivers legacy (NVIDIA 390.157 en Fermi) y un ICD de OpenCL que siga soportando la GPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eightman999/openllama-3b-ggml-legacy
- Modelo origen: https://huggingface.co/openlm-research/open_llama_3b_v2
- Tooling de conversión: https://github.com/eightman999/llama-fermi-clblast
