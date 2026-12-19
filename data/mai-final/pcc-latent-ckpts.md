# MAI-final/pcc-latent-ckpts

## Resumen

`MAI-final/pcc-latent-ckpts` es un repositorio de checkpoints de investigación publicado por el usuario MAI-final en Hugging Face. No contiene un modelo único, sino una matriz de experimentos sobre razonamiento latente (latent reasoning) que cruza tres familias de modelos base (GPT-2 medium, Llama 1B y Qwen 0.6B), varios métodos de entrenamiento (coconut, codi, nocot, simcot), distintos formatos de datos (arith, numlookup, onetok, twotok) y horizontes de cómputo de 4 y 8 pasos. Cada celda incluye una carpeta por semilla con el checkpoint seleccionado por mejor precisión en validación (`best.pt` o `best/` para CODI), el `config.yaml` resuelto y el log de entrenamiento `train.log`.

El propósito es servir de base reproducible para comparar métodos de razonamiento latente frente a cadenas de pensamiento explícitas y frente a líneas base sin cadena de pensamiento. El repositorio ocupa 199,6 GB y se acompaña de un repositorio de código separado (`MAI-final/pcc-latent-code`) con la función `methods.runners.load(method, run_dir, ckpt)` necesaria para cargar cada checkpoint.

Es relevante ahora porque el razonamiento latente (realizar cómputo intermedio en el espacio oculto en lugar de generar tokens de pensamiento visibles) es una línea activa de investigación para reducir coste de inferencia y latencia en tareas de razonamiento multi-paso. Este repositorio ofrece resultados empíricos comparables entre métodos y arquitecturas bajo un protocolo común.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelos base: GPT-2 medium, Llama 1B, Qwen 0.6B) |
| Parametros totales | No disponible de forma explícita; los modelos base van de ~0,6B a ~1B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`best.pt`, o carpeta `best/` para CODI) |

## Arquitectura y entrenamiento

Los checkpoints se construyen sobre tres backbones transformer decoder-only: GPT-2 medium (`gpt2m`), Llama 1B (`llama1b`) y Qwen 0.6B (`qwen06b`). Sobre ellos se aplican cuatro métodos de entrenamiento: `coconut` (razonamiento latente continuo), `codi` (destilación de cadena de pensamiento a espacio latente), `nocot` (línea base sin cadena de pensamiento) y `simcot` (cadena de pensamiento simulada o supervisada). Cada método se evalúa con distintos formatos de datos (`arith`, `numlookup`, `onetok`, `twotok`) y horizontes de 4 u 8 pasos (`4h`, `8h`).

El entrenamiento se registra por celda y semilla, con selección del mejor checkpoint por precisión en validación. Los resultados publicados en la model card muestran una dispersión muy marcada según la combinación método-datos: `simcot` alcanza precisiones de validación entre 0,986 y 1,000 en casi todas las configuraciones, `coconut` llega a 0,994 en `gpt2m_coconut_numlookup_8h` y 0,940 en `qwen06b_coconut_onetok_8h`, mientras que `codi` solo destaca en `llama1b_codi_onetok_8h` (1,000) y el resto de celdas se sitúan en torno a 0,13-0,18. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso mediante cómputo latente (métodos coconut y codi) o cadenas de pensamiento explícitas (simcot).
- Evaluación comparativa de métodos de razonamiento latente bajo un protocolo común.
- Soporte de múltiples backbones (GPT-2 medium, Llama 1B, Qwen 0.6B) para estudiar el efecto del tamaño y la familia del modelo.
- Reproducibilidad por semilla con checkpoints, configuración y logs incluidos.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.
- No se documenta modo de pensamiento con etiquetas think; el razonamiento latente se realiza en el espacio oculto, no como tokens visibles.

## Casos de uso

- Investigación en razonamiento latente: comparar coconut, codi y simcot sobre el mismo backbone para medir la brecha entre razonamiento latente y cadena de pensamiento explícita en tareas aritméticas y de lookup numérico.
- Reproducción de experimentos: cargar cada celda con `methods.runners.load(method, run_dir, ckpt)` usando la carpeta de semilla descargada como `run_dir` para replicar las precisiones de validación publicadas.
- Estudio de escalado por familia de modelo: contrastar GPT-2 medium, Llama 1B y Qwen 0.6B en las mismas celdas para analizar cómo varía la eficacia de cada método con el tamaño y la arquitectura.
- Análisis de sensibilidad al formato de datos: comparar `arith`, `numlookup`, `onetok` y `twotok` dentro de un mismo método para identificar qué representación de datos favorece el razonamiento latente.
- Evaluación de horizontes de cómputo: contrastar `4h` frente a `8h` para medir el retorno marginal de aumentar los pasos de cómputo latente.
- Docencia y formación: usar los checkpoints y logs como material didáctico para ilustrar diferencias entre líneas base sin cadena de pensamiento y métodos con razonamiento latente o explícito.

## Benchmarks y rendimiento

Resultados de precisión en validación (máximo sobre semillas) publicados en la model card:

| Celda | Semillas | Mejor precisión en validación |
|---|---|---|
| gpt2m_coconut_numlookup_8h | s0 | 0,994 |
| gpt2m_coconut_onetok_8h | s0 | 0,354 |
| gpt2m_coconut_twotok_8h | s0 | 0,158 |
| gpt2m_codi_onetok_4h | s0 | 0,142 |
| gpt2m_codi_onetok_8h | s0 | 0,160 |
| gpt2m_nocot_arith_8h | s0 | 0,158 |
| gpt2m_nocot_numlookup_8h | s0 | 0,152 |
| gpt2m_nocot_onetok_8h | s0 | 0,158 |
| gpt2m_nocot_twotok_8h | s0 | 0,152 |
| gpt2m_simcot_arith_8h | s0 | 0,986 |
| gpt2m_simcot_numlookup_8h | s0 | 1,000 |
| gpt2m_simcot_onetok_8h | s0 | 1,000 |
| gpt2m_simcot_twotok_8h | s0 | 1,000 |
| llama1b_coconut_arith_8h | s0 | 0,164 |
| llama1b_coconut_numlookup_8h | s0 | 0,152 |
| llama1b_coconut_onetok_8h | s0 | 0,148 |
| llama1b_codi_onetok_8h | s0 | 1,000 |
| llama1b_codi_twotok_8h | s0 | 0,152 |
| llama1b_nocot_arith_8h | s0 | 0,156 |
| llama1b_nocot_numlookup_8h | s0 | 0,142 |
| llama1b_nocot_onetok_8h | s0 | 0,152 |
| llama1b_nocot_twotok_8h | s0 | 0,144 |
| llama1b_simcot_arith_8h | s0 | 0,990 |
| llama1b_simcot_numlookup_8h | s0 | 1,000 |
| llama1b_simcot_onetok_8h | s0 | 1,000 |
| llama1b_simcot_twotok_8h | s0 | 0,992 |
| qwen06b_coconut_onetok_8h | s0 | 0,940 |
| qwen06b_coconut_twotok_8h | s0 | 0,150 |
| qwen06b_codi_arith_8h | s0 | 0,178 |
| qwen06b_codi_numlookup_8h | s0 | 0,130 |
| qwen06b_codi_onetok_8h | s0 | 0,150 |
| qwen06b_codi_twotok_8h | s0 | 0,138 |
| qwen06b_nocot_arith_8h | s0 | 0,160 |
| qwen06b_nocot_numlookup_8h | s0 | 0,148 |
| qwen06b_nocot_onetok_8h | s0 | 0,148 |
| qwen06b_nocot_twotok_8h | s0 | 0,140 |
| qwen06b_simcot_arith_8h | s0 | 0,162 |
| qwen06b_simcot_numlookup_8h | s0 | 1,000 |
| qwen06b_simcot_onetok_8h | s0 | 1,000 |
| qwen06b_simcot_twotok_8h | s0 | 0,998 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, los backbones van de ~0,6B a ~1B de parámetros, lo que sitúa la inferencia en precisión completa en el rango de 2-4 GB de VRAM; el repositorio completo ocupa 199,6 GB porque agrega todas las celdas y semillas.
- GPU recomendadas: no disponibles en la información proporcionada. Los backbones de 0,6B-1B caben con holgura en GPU de consumo (por ejemplo, RTX 4090, RTX 3090) y en GPUs de datacenter (A100, H100) para entrenamiento o barrido de celdas.
- Cabe en GPU de consumo: sí, para los modelos base individuales; el conjunto completo de checkpoints requiere almacenamiento de ~200 GB.
- Opciones de despliegue: la carga se realiza mediante `methods.runners.load(method, run_dir, ckpt)` del repositorio `MAI-final/pcc-latent-code`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAI-final/pcc-latent-ckpts | Backbones de ~0,6B-1B | No disponible | Precisión de validación por celda (ver tabla) | No disponible | Hugging Face |
| GPT-2 medium | ~355M | 1024 tokens | No comparable (modelo base) | MIT (según el modelo original) | Hugging Face |
| Llama 1B | ~1B | No disponible | No comparable (modelo base) | Licencia Llama | Hugging Face |
| Qwen 0.6B | ~0,6B | No disponible | No comparable (modelo base) | No disponible | Hugging Face |

No se dispone de comparativas directas con otros repositorios de razonamiento latente en la información proporcionada.

## Limitaciones y advertencias

- Repositorio de investigación: contiene checkpoints experimentales por celda y semilla, no un modelo listo para producción.
- Licencia no disponible: no se puede confirmar el uso comercial permitido; conviene contactar con el autor antes de cualquier despliegue.
- Idiomas no disponibles: no se documenta soporte multilingüe.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos base son de tamaño reducido y los métodos latentes pueden producir razonamientos internos no verificables.
- Dispersión alta entre celdas: muchas configuraciones (`codi`, `nocot`, varios `coconut`) se quedan en precisiones de validación de 0,13-0,18, lo que sugiere inestabilidad o fallo de convergencia en esos ajustes.
- Una sola semilla por celda (`s0`): los resultados no reflejan varianza entre semillas.
- Dependencia de código externo: la carga requiere el repositorio `MAI-final/pcc-latent-code`; no hay formato GGUF ni safetensors estándar.
- Tamaño del repo (199,6 GB): descargar el conjunto completo es costoso; se recomienda descargar solo la carpeta de semilla de interés.
- Sin datos de contexto, cuantización ni benchmarks estándar: no se puede evaluar su idoneidad para tareas generales de producción.

## Enlaces

- Hugging Face: https://huggingface.co/MAI-final/pcc-latent-ckpts
- Repositorio de código: `MAI-final/pcc-latent-code` (referenciado en la model card)
