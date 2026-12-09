# 0xharryriddle/tread-quant-qwen3-4b-sft-v4

## Resumen

Tread-Quant Qwen3-4B SFT v4 es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario 0xharryriddle con el toolkit Halo para la competición White Circle Halo, en la pista `ft-hf`. El repositorio incluye tanto el export fusionado en BF16 en la raíz como el adaptador LoRA original bajo `resume_adapter/`. Se trata de un artefacto de investigación, no de un modelo listo para producción.

El modelo parte de la arquitectura transformer densa de Qwen3-4B (4.022 millones de parámetros totales) y aplica un LoRA de rango 32 sobre las capas del modelo base, entrenado durante una única época con 570 pasos de optimizador sobre un conjunto de datos SFT de 2.408 filas que combina trayectorias propias, filas aceptadas de un profesor gpt-oss-120b y datos de replay de OpenAssistant y Hermes.

La relevancia de esta ficha es limitada y fundamentalmente metodológica: el autor declara explícitamente que no existe evaluación final (decisión D-100), que la retención de capacidades generales quedó bloqueada con incumplimiento de los topes en python, math_knowledge, tools y macro, y que los resultados de desarrollo no deben interpretarse como generalización. Es, por tanto, un caso de estudio sobre los riesgos de sobreajustar recetas SFT a paneles de desarrollo, no un modelo recomendable para uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), adaptador LoRA sobre el modelo base |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B-Instruct-2507, no especificada en la model card) |
| Tipos de cuantizacion | no disponible (el repo contiene export BF16 fusionado y adaptador LoRA; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 para pesos y adaptador; el código Halo se rige por la Halo License (LICENSE-HALO.md) |
| Formato de pesos | safetensors (export BF16 fusionado en la raíz y adaptador LoRA en `resume_adapter/`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parámetros. Sobre él se aplica un adaptador LoRA con rango r=32 y alpha=64, entrenado con tasa de aprendizaje 3e-05 según la configuración `tread_quant/configs/sft-qwen3-4b-lora.yaml`. El entrenamiento consistió en una sola época (570 pasos de optimizador), aunque la configuración por defecto del archivo especifica 2 épocas y la ejecución v4 se fijó en 1. Se empleó la plantilla de chat propia del checkpoint y se eliminó el razonamiento de los objetivos de SFT. No se ejecutó GRPO en línea para esta variante.

El conjunto de datos SFT (`sft-qwen3-v4`) contiene 2.408 filas contadas a partir de los campos de atribución del bundle: 790 trayectorias de referencia propias, 178 filas aceptadas del profesor `openai/gpt-oss-120b` obtenidas vía Nebius Token Factory (sujetas a los términos suplementarios de Nebius, D-051), 720 filas de replay de `OpenAssistant/oasst1` en el commit `fdf72ae0` (Apache-2.0) y 720 filas de replay de `NousResearch/hermes-function-calling-v1` en el commit `dae3e1d2` (Apache-2.0). La recompensa y la compuerta se basaron únicamente en pass/fail de oráculo; no se utilizó White Circle (D-091). El autor indica que el doble replay de abstención simple y de herramientas se duplicó (D-100).

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Qwen3-4B-Instruct-2507, si bien el SFT eliminó el razonamiento de los objetivos de entrenamiento.
- Soporte de tool calling y function calling, reforzado mediante el replay de `hermes-function-calling-v1` y el doble replay de abstención de herramientas.
- Capacidad de abstención ante herramientas (tool-abstention) trabajada explícitamente en el conjunto de datos.
- Capacidades multilingües: no disponibles como dato verificado en la model card; se heredarían del modelo base.
- Capacidades de visión o audio: no disponibles; el modelo base es solo texto.
- Modo thinking: no disponible en esta variante; el autor indica que el razonamiento se descartó de los objetivos SFT.
- Ejecución de tareas multi-paso y agentes: no verificada; no hay evaluación publicada al respecto.

## Casos de uso

- Estudio de metodología SFT: el artefacto sirve para reproducir y auditar una receta concreta de LoRA (r=32, alpha=64, LR 3e-05) sobre Qwen3-4B, comparando el panel de desarrollo warm-start con el modelo base crudo y con el base con prompting.
- Investigación sobre sobreajuste a paneles de desarrollo: los resultados (96/96 en el panel de desarrollo frente a 0/96 del base) junto con el bloqueo de retención general permiten analizar cómo una receta puede ganar en desarrollo y degradar capacidades generales.
- Auditoría de procedencia de datos: el bundle documenta la atribución de cada fila (trayectorias propias, profesor gpt-oss-120b, replay de OASST1 y Hermes), lo que permite estudiar el impacto de datos sintéticos de profesor en el ajuste.
- Reproducción de experimentos con Halo: el autor referencia `tread_quant/RUNBOOK.md` y las decisiones D-089, D-090 y D-100 para replicar el pipeline de entrenamiento y exportación.
- Análisis de licencias mixtas: el repositorio combina pesos Apache-2.0 con código Halo bajo Halo License y filas de profesor sujetas a términos de Nebius, un caso útil para estudiar la compatibilidad de licencias en datasets SFT.
- Base para experimentos controlados de retención: dado que los topes de retención se incumplieron en python, math_knowledge, tools y macro, el modelo puede usarse como punto de partida para probar técnicas de regularización o mezcla de datos que mitiguen esa degradación.

## Benchmarks y rendimiento

Los únicos datos publicados son de desarrollo, no de evaluación final. La model card indica explícitamente que la cohorte de evaluación final (eval-out trap cohort) no se ejecutó por la decisión D-100.

| Panel de desarrollo warm-start (3 semillas) | Aciertos |
|---|---|
| Tread-Quant v4 entrenado | 96/96 |
| Base crudo | 0/96 |
| Base con prompting | 0/96 |

| Retención de capacidad general (`general:dev`, no `general:locked`) | Variación |
|---|---|
| Herramientas | −16,67 pp [−33,33, −4,17] |
| Matemáticas | −41,67 pp [−66,67, −16,67] |
| Macro | −13,54 pp [−21,88, −5,21] |

Topes incumplidos: python, math_knowledge, tools, macro. Se registraron 4 fallos de protocolo candidato. El autor advierte que los paneles de desarrollo están parcialmente afectados por solapamiento en 8 ítems encontrados para el bundle de la pista gpt-oss (D-102), y que el bundle de Qwen no se comprobó por separado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos (4.022 millones de parámetros a 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda al menos 12-16 GB para contexto moderado.
- El repositorio ocupa 8,2 GB, coherente con el export BF16 fusionado más el adaptador.
- GPU recomendadas: no especificadas en la model card. Por tamaño, cabría en GPUs de consumo con 16 GB o más (RTX 4080, RTX 4090, RTX 5090) y en GPUs de datacenter (A100, H100) sin problema.
- Opciones de despliegue: no documentadas por el autor. Al ser un modelo Qwen3 estándar en safetensors, sería compatible con stacks habituales (vLLM, TGI, llama.cpp, Ollama) previa conversión a los formatos correspondientes, aunque esto no está verificado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Tread-Quant Qwen3-4B SFT v4 | 4.022 M | no disponible | Apache-2.0 (pesos) + Halo License (código) | Solo investigación, sin evaluación final |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4.000 M | no disponible en esta ficha | Apache-2.0 | Modelo base publicado y evaluado por el autor original |
| Adaptadores LoRA comunitarios sobre Qwen3-4B | ~4.000 M (base congelado + adaptador) | heredado del base | variable según autor | Depende de cada autor; no disponible una comparación numérica fiable |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- No existe evaluación final: la cohorte de evaluación retenida no se ejecutó (D-100). La ganancia en la tarea de desarrollo se midió sobre datos contra los que se ajustó la receta.
- El autor señala que la evaluación final de la pista gpt-oss mostró un resultado adverso en retención para la misma familia de recetas, por lo que una ganancia en desarrollo no debe leerse como generalización.
- Se incumplieron los topes de retención de capacidad general en python, math_knowledge, tools y macro, con 4 fallos de protocolo candidato.
- Los paneles de desarrollo están parcialmente afectados por solapamiento (8 ítems detectados en el bundle de la pista gpt-oss, D-102); el bundle de Qwen no se comprobó de forma independiente.
- Los datos sintéticos provienen de mundos sintéticos; las filas de profesor alojado (`openai/gpt-oss-120b` vía Nebius) conllevan los términos suplementarios de Nebius (D-051), lo que puede condicionar la redistribución y el uso comercial del dataset.
- Licencia mixta: los pesos y el adaptador son Apache-2.0, pero el código Halo se rige por la Halo License (LICENSE-HALO.md), que puede imponer restricciones adicionales.
- Uso previsto exclusivamente de investigación; el autor prohíbe explícitamente su uso para reclamar capacidad de integridad investigativa en retención y para asesoramiento financiero o de inversión.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible; al heredar el modelo base Qwen3-4B, arrastraría los sesgos de este, pero no hay medición publicada.
- Idiomas soportados: no disponibles como dato verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xharryriddle/tread-quant-qwen3-4b-sft-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Toolkit Halo: https://github.com/whitecircle/halo
- Dataset de replay OpenAssistant: https://huggingface.co/datasets/OpenAssistant/oasst1
- Dataset de replay Hermes function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Documentación interna referenciada (no enlazada públicamente en la model card): `tread_quant/RUNBOOK.md`, decisiones D-089, D-090, D-100, D-091, D-051, D-102, y hoja de resultados `tread/banners/out/ft-hf.html`.
