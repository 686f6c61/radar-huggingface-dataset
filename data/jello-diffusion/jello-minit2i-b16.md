# jello-diffusion/jello-minit2i-b16

## Resumen

JELLO para MiniT2I B/16 es un checkpoint de ajuste fino por preferencias humanas sobre el modelo de difusión texto-a-imagen MiniT2I B/16. Lo desarrolla el colectivo jello-diffusion y aplica el método JELLO (Jointly Evolving Loops via Lamarckian Optimization), que alinea Diffusion Transformers (DiT) preentrenados con recompensas de preferencia humana mediante la evolución conjunta de planificaciones de bucles por paso y por bloque, junto con adaptadores NoRA ligeros y compuertas residuales por bucle que se heredan entre generaciones.

El modelo opera en espacio de píxeles con parches de 16×16, resolución de 512×512, 17 bloques transformer MMJiT conjuntos de imagen y texto, condicionamiento textual mediante Flan-T5-Large y 20 pasos de denoising. La innovación central es que, en inferencia, JELLO no necesita modelo de recompensa, búsqueda ni reordenación de muestras: solo una pasada hacia delante con la planificación aprendida y los pesos adaptados.

Es relevante porque demuestra que se puede mejorar la alineación con preferencias humanas de un DiT pequeño reduciendo además el coste computacional: pasa de 374 llamadas por bloque y 8,88 TMACs del base equiparado a 361 llamadas y 8,56 TMACs, al tiempo que mejora métricas como DPG-Bench (84,28 frente a 82,21) e ImageReward (0,982 frente a 0,764).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) MMJiT conjunto imagen/texto, 17 bloques, espacio de píxeles con parche 16×16 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento textual vía Flan-T5-Large) |
| Tipos de cuantizacion | no disponible (checkpoint en BF16; adaptadores NoRA en FP32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores NoRA y base SVD congelada), JSON para planificación y estado |

## Arquitectura y entrenamiento

La base es MiniT2I B/16 (commit `5b4da287`), un Diffusion Transformer que genera en espacio de píxeles con parches de 16×16 y condicionamiento textual de Flan-T5-Large, a resolución 512×512 y 20 pasos de denoising. JELLO congela el DiT preentrenado y optimiza dos componentes acoplados: por un lado, planificaciones de bucles por bloque y por paso (`schedule.json`), donde cada bloque puede repetirse un número de veces con actualizaciones residuales amortiguadas y fuerzas de bucle escalares aprendidas en [0, 2]; por otro, adaptadores NoRA (`learned_states/`) de rango externo 192 y rango interno 4 (dimensión interna 48), restringidos al subespacio singular dominante de cada proyección preentrenada.

El entrenamiento usa gradientes de recompensa diferenciables de ImageReward sobre los adaptadores, con selección Lamarckian NSGA-II que equilibra HPSv3 frente a coste de bloques, heredando los adaptadores y las compuertas de una generación a la siguiente. La guía por clasificador es CFG = 2,5 y la precisión de inferencia es BF16. El checkpoint incluye una base SVD congelada (`nora_basis/`) necesaria para reconstruir las actualizaciones NoRA, con digest SHA-256 `4f2671b5e1c7032c86fe91d9054c569cc66f133c9e92ecd0140949c04df5a41e`.

## Capacidades

- Generación de imágenes texto-a-imagen a 512×512 en espacio de píxeles.
- Alineación con preferencias humanas aprendida sin modelo de recompensa en inferencia.
- Planificación de bucles por paso y por bloque que reduce llamadas por bloque (361 frente a 374 del base equiparado).
- Adaptadores NoRA de bajo rango sobre las proyecciones del DiT, con compuertas residuales por bucle.
- Control de semilla determinista para reproducibilidad (ejemplo con semilla 2026).
- Soporte de guía por clasificador configurable (CFG = 2,5 en el checkpoint).
- No se documentan capacidades de tool calling, agentes, visión de entrada, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles (el condicionamiento depende de Flan-T5-Large, pero no se especifican idiomas).

## Casos de uso

- Generación de ilustraciones para prototipado rápido: con 512×512 y 20 pasos, el modelo produce imágenes coherentes con el prompt en una sola pasada, útil para iterar conceptos visuales en estudios de diseño.
- Creación de assets para videojuegos y entornos 3D: la generación en espacio de píxeles con parches de 16×16 permite obtener texturas y conceptos base sin dependencia de un decodificador VAE separado.
- Investigación en alineación de modelos generativos: el checkpoint sirve como referencia reproducible para estudiar planificaciones de bucles aprendidas y adaptadores NoRA sobre un DiT congelado.
- Evaluación comparativa de métodos de preferencia: al incluir métricas DPG-Bench, ImageReward, HPSv3, PickScore, GenEval y GenEval 2, permite reproducir comparativas frente al base y a adaptadores aislados.
- Generación por lotes en pipelines de contenido: la API `JelloInference.generate` acepta listas de prompts y semillas, adecuada para producir variaciones controladas de una misma escena.
- Docencia y demostraciones de difusión: el tamaño de repo (0,4 GB) y la instalación con `uv` facilitan montar entornos ligeros para explicar difusión en espacio de píxeles y ajuste por recompensa.
- Pruebas de integración en flujos de CI: el CLI `scripts/infer.py` con `--seed` y `--output` permite verificar de forma determinista que el pipeline de generación funciona tras cambios de código.

## Benchmarks y rendimiento

Evaluado a 512×512 en DPG-Bench, HPDv3 (subconjunto equilibrado de 1.200 prompts para ImageReward, HPSv3 y PickScore), GenEval y GenEval 2.

| Metodo | Pasos (T) | Llamadas por bloque | TMACs | DPG ↑ | ImageReward ↑ | HPSv3 ↑ | PickScore ↑ | GenEval ↑ | GenEval 2 (AM / GM) ↑ |
|---|---|---|---|---|---|---|---|---|---|
| Base (sin bucle, equiparado por bloque) | 22 | 374 | 8,88 | 82,21 | 0,764 | 8,45 | 21,02 | 0,850 | 0,716 / 0,246 |
| Base (sin bucle, T=35) | 35 | 595 | 14,12 | 82,60 | 0,778 | 8,61 | 21,04 | 0,859 | 0,714 / 0,236 |
| Solo adaptadores (NoRA) | 22 | 374 | 8,88 | 83,67 | 0,886 | 9,53 | 21,05 | 0,837 | 0,714 / 0,256 |
| JELLO (este checkpoint) | 20 | 361 | 8,56 | 84,28 | 0,982 | 10,59 | 21,13 | 0,843 | 0,710 / 0,251 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 0,4 GB y el modelo base MiniT2I B/16 se descarga aparte, por lo que el consumo real depende del backbone y de la precisión BF16.
- GPU recomendadas: no disponibles en la información proporcionada; se indica `device="cuda"` en la API, sin especificar modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada; no se documenta si cabe en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: API Python `JelloInference`, CLI `scripts/infer.py` y descarga vía `hf` o `scripts/download_checkpoints.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta coste computacional de 8,56 TMACs con adaptadores fusionados y ambas ramas CFG.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JELLO MiniT2I B/16 | no disponible | 512×512, 20 pasos | DPG 84,28; ImageReward 0,982; HPSv3 10,59 | MIT | Hugging Face (jello-diffusion/jello-minit2i-b16) |
| MiniT2I B/16 base (sin bucle, equiparado) | no disponible | 512×512, 22 pasos | DPG 82,21; ImageReward 0,764; HPSv3 8,45 | no disponible en esta ficha | Hugging Face (MiniT2I/MiniT2I) |
| MiniT2I B/16 base (T=35) | no disponible | 512×512, 35 pasos | DPG 82,60; ImageReward 0,778; HPSv3 8,61 | no disponible en esta ficha | Hugging Face (MiniT2I/MiniT2I) |
| MiniT2I B/16 con solo adaptadores NoRA | no disponible | 512×512, 22 pasos | DPG 83,67; ImageReward 0,886; HPSv3 9,53 | no disponible en esta ficha | Derivado del mismo base |

No se dispone de datos de otros modelos texto-a-imagen comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenar con recompensas de preferencia humana (ImageReward, HPSv3) puede heredar sesgos de esos modelos de recompensa.
- Riesgo de alucinación visual: no cuantificado; como todo modelo generativo, puede producir imágenes que no correspondan fielmente al prompt.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el condicionamiento depende de Flan-T5-Large, lo que puede limitar el rendimiento en lenguas distintas de las cubiertas por ese codificador.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero conviene verificar las licencias del modelo base MiniT2I/MiniT2I y de Flan-T5-Large, que se descargan por separado.
- Dependencia de la base SVD congelada: los coeficientes NoRA entrenados solo son válidos junto con `learned_states/nora_basis/`; sin ella no se pueden reconstruir las actualizaciones.
- Reproducibilidad: requiere fijar semilla; el ejemplo de la model card usa la semilla 2026, pero no se garantiza estabilidad entre versiones de librerías.
- Madurez del ecosistema: el paper, el repositorio GitHub y el sitio del proyecto figuran como "coming soon", por lo que la documentación técnica y el soporte son limitados.
- Sin métricas de latencia ni requisitos de VRAM publicados, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/jello-diffusion/jello-minit2i-b16
- Colección de checkpoints JELLO: https://huggingface.co/JELLO-Loop-DiTs
- Modelo base MiniT2I: https://huggingface.co/MiniT2I/MiniT2I
- Codificador de texto Flan-T5-Large: https://huggingface.co/google/flan-t5-large
- Paper: no disponible ("coming soon" según la model card)
- GitHub: no disponible ("coming soon" según la model card)
- Sitio del proyecto: no disponible ("coming soon" según la model card)
- Referencia arXiv citada en tags: arxiv:2408.13296
