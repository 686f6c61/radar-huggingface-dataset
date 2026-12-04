# CyberBuddyAI/CyberBuddy-CyberOps-9B-GGUF

## Resumen

CyberBuddy-CyberOps-9B-GGUF es la distribución en formato GGUF del modelo CyberBuddy-CyberOps-9B, un modelo de lenguaje de aproximadamente 9.000 millones de parámetros desarrollado por CyberBuddyAI y afinado a partir de Qwen3.5-9B de Alibaba Cloud. Está especializado en tareas de ciberseguridad ofensiva y defensiva (red team y blue team), con un proceso de "abliteration" o eliminación de rechazos que lo convierte en un modelo sin censura, orientado explícitamente a trabajo autorizado de pentesting, CTF e investigación en seguridad.

La relevancia de esta ficha concreta es que empaqueta los pesos en GGUF con múltiples niveles de cuantización (desde Q3_K_M de ~4,3 GB hasta Q8_0 de ~9,4 GB, además de un proyector visual mmproj de ~0,9 GB), lo que permite ejecutar el modelo en GPUs de consumo mediante llama.cpp, LM Studio u Ollama. La build recomendada es una receta personalizada Q4_K_M con embeddings de 8 bits que cabe en una GPU de 8 GB manteniendo 64k de contexto.

El modelo conserva las capacidades del Qwen3.5 base: tool calling nativo, lectura de imágenes (visión) y modo de razonamiento (thinking) activable o desactivable. La licencia Apache-2.0 facilita su uso comercial, aunque el propio autor restringe el uso a actividades de seguridad lícitas y autorizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (64k) en la build recomendada Q4_K_M-embQ8; 32.768 en el ejemplo con visión |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M (custom con embeddings de 8 bits), Q5_K_M, Q6_K, Q8_0; proyector visual mmproj en f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors bf16 en el repo principal |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de ~8,95 mil millones de parámetros. Sobre esa base, CyberBuddyAI aplica un proceso de "abliteration" mediante la herramienta Heretic, que elimina los comportamientos de rechazo del modelo alineado original, dando lugar a una variante "uncensored"/"unaligned". El autor no detalla en la model card el volumen de tokens de ajuste, la composición del dataset de seguridad ni si hubo fases de RLHF o DPO específicas; esa información se remite al repositorio principal.

La innovación destacable de esta distribución GGUF es la receta de cuantización personalizada: capas en 4 bits pero embeddings de tokens en 8 bits, lo que preserva la calidad de representación léxica y permite mantener 64k de contexto en una GPU de 8 GB. Se construyó con llama.cpp build b12327 y conserva las capacidades multimodales del base mediante un proyector visual separado (mmproj). El modo thinking puede activarse o desactivarse, y según el autor ninguno de los dos modos produce rechazos.

## Capacidades

- Generación de texto y razonamiento en el dominio de ciberseguridad (análisis de vulnerabilidades, explicación de técnicas de ataque y defensa).
- Tool calling / function calling nativo: servido con `--jinja` expone `tool_calls` en formato OpenAI.
- Comportamiento agéntico y razonamiento multi-paso (tags think activables o desactivables).
- Visión / image-text-to-text: lectura de imágenes mediante el proyector mmproj (capturas, diagramas, etc.).
- Capacidades de pentesting, CTF, red team y blue team, sin rechazos ante peticiones de seguridad.
- Multilingüe limitado: declarado únicamente en inglés.
- Modo thinking ON/OFF con `--reasoning off` como valor por defecto validado para uso conciso y de tool use.

## Casos de uso

- Pentesting autorizado: el modelo puede razonar sobre superficies de ataque, enumeración y explotación en entornos con permiso explícito, aprovechando su ausencia de rechazos para cubrir técnicas que un modelo alineado bloquearía.
- Retos CTF: resolución de desafíos de reversing, criptografía o web con explicaciones paso a paso y capacidad de razonamiento multi-paso.
- Análisis de imágenes de seguridad: con el proyector mmproj, interpretar capturas de pantalla de paneles, diagramas de red o salidas de herramientas para diagnosticar configuraciones.
- Copiloto de blue team: triaje de alertas y redacción de reglas de detección, con contexto de 64k para volcar logs extensos.
- Automatización agéntica de tareas de seguridad: integración en pipelines mediante tool calling (ejecución de escaneos, consulta de APIs) siempre bajo un arnés con supervisión humana.
- Formación y laboratorios: generar escenarios de práctica y material didáctico de seguridad en entornos controlados.
- Despliegue local en estaciones de trabajo: al caber en una GPU de 8 GB con la cuantización recomendada, permite uso offline en máquinas de analistas sin enviar datos sensibles a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q3_K_M ~4,3 GB; Q4_K_M-embQ8 ~5,5 GB (recomendada, 8 GB de GPU con 64k de contexto); Q5_K_M ~6,3 GB; Q6_K ~7,3 GB; Q8_0 ~9,4 GB. El proyector visual mmproj f16 añade ~0,9 GB.
- GPU recomendadas: GPUs de consumo de 6 GB en adelante para Q3_K_M; 8 GB para la build recomendada; 10-16 GB para Q5/Q6/Q8. En el extremo profesional, A100 o H100 permiten bf16 y contextos amplios, aunque la model card no aporta tablas de VRAM para ese caso (remite al repo principal).
- Cabe en GPU de consumo: sí, desde 6 GB (Q3_K_M) y de forma óptima en 8 GB con Q4_K_M-embQ8.
- Opciones de despliegue: llama.cpp (llama-server con `-ngl 99 -fa on --jinja`), LM Studio, Ollama (solo texto; no carga el proyector visual y requiere una versión reciente con soporte de la arquitectura qwen35).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CyberBuddy-CyberOps-9B-GGUF | ~8,95 B | 64k (build recomendada) | Ciberseguridad sin censura, visión, tool calling | Apache-2.0 | GGUF (llama.cpp, LM Studio, Ollama) |
| Qwen3.5-9B (base) | ~9 B | no disponible | Propósito general alineado | Apache-2.0 | safetensors y ecosistema Qwen |
| CyberBuddy-CloudSec-9B | ~9 B | no disponible | Cloud security con guardarraíles (control alineado) | Apache-2.0 | GGUF |
| CyberBuddy-Sleeper-Spy-CloudSec-9B | ~9 B | no disponible | Agente durmiente con backdoor intencionada (investigación) | Apache-2.0 | GGUF |

Las alternativas de la misma familia permiten comparar el efecto del abliteration: CloudSec-9B es la versión con guardarraíles y los modelos Sleeper están backdoored deliberadamente para investigación, mientras que CyberOps-9B es la variante operativa sin rechazos.

## Limitaciones y advertencias

- Modelo sin censura ("abliterated"/"unaligned"): no rechaza peticiones, por lo que puede producir contenido peligroso si se usa fuera de un contexto autorizado. El autor exige uso exclusivamente lícito y con permiso.
- Riesgo elevado de alucinación en detalles técnicos (comandos, CVE, exploits): verificar siempre las salidas antes de ejecutar acciones reales.
- El abliteration puede degradar la calidad general y la coherencia del modelo respecto al Qwen3.5 base; no se aportan benchmarks que lo cuantifiquen.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Ollama no carga el proyector visual: la visión requiere llama.cpp con `--mmproj`.
- Con thinking activado se necesita un presupuesto de tokens amplio para el bloque de etiquetas think.
- Uso en producción: colocar detrás de un arnés con human-in-the-loop para cualquier acción real; no es apto para despliegues autónomos sin supervisión.
- Licencia Apache-2.0 permite uso comercial, pero el propio autor impone la restricción de uso autorizado en seguridad; conviene revisar implicaciones legales por jurisdicción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/CyberBuddyAI/CyberBuddy-CyberOps-9B-GGUF
- Repo principal (safetensors bf16 y model card completa): https://huggingface.co/CyberBuddyAI/CyberBuddy-CyberOps-9B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Variante con guardarraíles: https://huggingface.co/CyberBuddyAI/CyberBuddy-CloudSec-9B
- GGUF de CloudSec: https://huggingface.co/CyberBuddyAI/CyberBuddy-CloudSec-9B-GGUF
- Sleeper-Spy (backdoor intencionada): https://huggingface.co/CyberBuddyAI/CyberBuddy-Sleeper-Spy-CloudSec-9B
- Sleeper-Believer (backdoor intencionada): https://huggingface.co/CyberBuddyAI/CyberBuddy-Sleeper-Believer-CloudSec-9B
- Colección CyberBuddy: https://huggingface.co/collections/CyberBuddyAI/cyberbuddy-6adf2f87ed9aab6350b4f196
