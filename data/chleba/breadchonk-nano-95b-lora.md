# chleba/breadchonk-nano-95b-lora

## Resumen

`breadchonk-nano-95b-lora` es un adaptador LoRA (formato PEFT `rsLoRA`) desarrollado por el usuario chleba sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo de arquitectura Mixture-of-Experts con 95.000 millones de parámetros totales y 7.000 millones activos. El adaptador tiene como objetivo mejorar la eficiencia del razonamiento y la ejecución de tareas agénticas de múltiples pasos sin modificar el modelo base, incorporando las mejoras directamente en los pesos mediante un proceso de destilación JEPA y DPO contrastivo.

La propuesta técnica se centra en reducir la verbosidad del modo de razonamiento del modelo base: según las métricas aportadas por el autor, el adaptador reduce un 32,5 % el número de tokens generados y un 47,2 % los bloqueos por límite de capacidad en un conjunto de evaluación de 24 benchmarks, manteniendo o mejorando la precisión. En tareas reales de terminal (Terminal-Bench 2.1), el autor reporta una tasa de resolución del 87,5 % frente al 50,0 % del modelo base, principalmente al eliminar bucles de razonamiento que agotaban el tiempo de ejecución.

El repositorio ocupa 0,1 GB, cuenta con 185 descargas y está publicado con la licencia `mistral-5-ecosystem-open-weight-license`. Su relevancia radica en que demuestra una técnica de ajuste de bajo coste (adaptador de 69,5 MB) aplicada a un modelo MoE grande para mejorar el comportamiento agéntico en producción sin necesidad de inferencia personalizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT, `rsLoRA`, rango r=32, alfa=64) sobre modelo base MoE tipo transformer escaso (DSA Sparse MQA + expertos compartidos) |
| Parametros totales | Adaptador de 69,5 MB; modelo base de 95B (95.000 millones) |
| Parametros activos | 7B (7.000 millones) en el modelo base |
| Longitud de contexto | Hasta 1M según el motor de inferencia recomendado (BreadGin); el modelo base no especifica un valor distinto en la información disponible |
| Tipos de cuantizacion | Adaptador en BF16 nativo; el modelo base no especifica cuantizaciones en la información disponible |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (other) |
| Formato de pesos | Safetensors (formato PEFT) |
| Tamano del repositorio | 0,1 GB |
| Capas objetivo LoRA | 88 objetivos BF16: 32 Global DSA Sparse MQA + 56 Shared Experts |
| Modelo base | `mistralai/NemoChonk-Nano-95B-A7B-Preview` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base de arquitectura Mixture-of-Experts con atención dispersa (DSA Sparse MQA) y expertos compartidos. LoRA se inserta únicamente en 88 proyecciones BF16: 32 correspondientes a la atención global DSA Sparse MQA y 56 a los expertos compartidos, con rango r=32 y alpha=64 usando `use_rslora=true`. El adaptador parte de un modelo base sin modificar (100 % intacto) y produce un adaptador de 69,5 MB.

El entrenamiento emplea un modelo de mundo temporal JEPA auto-supervisado (con EMA y VICReg) sobre bloques densos de 64 tokens de etiquetas think de razonamiento, en 18 dominios no vistos. A partir de este modelo de mundo se definen recompensas de proceso a nivel de paso (`Delta U_k`) y un DPO contrastivo centrado en derivaciones, que penaliza el momento de divergencia en trazas fallidas y premia los avances latentes genuinos. Además, se aplica una alineación de estados ocultos (Slot-38 y Slot-71) con dos sondas contra un buen ajuste (*anti-Goodhart*). El autor indica que todas las mejoras quedan integradas en los pesos BF16 estándar, sin requerir hooks de inferencia personalizados, y que existe un modelo combinado verificado bit a bit (`chleba/breadchonk-nano-95b`, `max_abs_diff = 0.0`).

## Capacidades

- Generación de texto y razonamiento encadenado con etiquetas think, con reducción de verbosidad respecto al modelo base.
- Ejecución de tareas agénticas de múltiples pasos en entornos de terminal y sandboxes Docker (evaluado con el agente `terminus-2` sobre Harbor).
- Codificación y herramientas: según el autor, mejora un 4,4 % en el bloque de 5 benchmarks de código y herramientas.
- Ajuste selectivo de profundidad de pensamiento: la clausura de etiquetas think con factor 2,5x solo se aplica cuando supera los 900 tokens de pensamiento, preservando el razonamiento natural en dominios cortos o medios como BFCL, LegalBench, MedQA y MMLU-Pro.
- Capacidades de visión Pixtral Vision a través del motor recomendado BreadGin (no son propiedades del adaptador en sí).
- Soporte de decodificación especulativa MTP-3 y Draft LM Head W4 únicamente a través de BreadGin.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no documentado explícitamente en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo actúa como agente conversacional de múltiples turnos con contexto extenso (hasta 1M en BreadGin) y una reducción del 32,5 % en tokens generados, lo que abarata mantener conversaciones largas dentro de límites de coste y latencia.
- Generación y mantenimiento de código en producción: el autor reporta un 89,2 % en su bloque de 5 benchmarks de código y herramientas, útil para pipelines de revisión y generación asistida con llamadas a herramientas.
- Agentes de administración de sistemas y DevOps en terminal: los 21/24 en Terminal-Bench 2.1 con tiempos de ejecución de ~35 minutos y 3 timeouts frente a 12 en el modelo base lo hacen apto para tareas de shell como fusión de fuentes de datos, edición de texto a gran escala y optimización de consultas.
- Gestión de registros y sistemas: tareas como `nginx-request-logging` y mantenimiento de servicios se resuelven de forma determinista dentro de sandboxes, con reducción del 75 % de los bloqueos por tiempo.
- Automatización de entrenamiento y recuperación de modelos: casos como `pytorch-model-cli` y `pytorch-model-recovery` muestran que el modelo puede orquestar scripts de entrenamiento y recuperar checkpoints cuando se comporta como agente.
- Optimización de cargas de trabajo de datos: `large-scale-text-editing`, `multi-source-data-merger` y `query-optimize` y `sparql-university` son tareas donde el modelo resuelve tareas que el base fallaba.
- Integración en entornos con GPU diversa: el motor BreadGin soporta `sm_80` (A100) y `sm_120`, lo que permite desplegar el modelo en clústeres heterogéneos con particionado PP2/PP4 o DP1.
- Sustitución en caliente del adaptador LoRA: BreadGin admite hot-swapping sin reinicio entre réplicas, lo que facilita evaluar cambios de versión del adaptador en un servicio activo.

## Benchmarks y rendimiento

Resultados aportados por el autor sobre un conjunto de 24 benchmarks (Matilda-24, n=2.396, temperatura 1,0, sin juez LLM):

| Metrica | Base NemoChonk-Nano-95B-A7B | breadchonk v2.0 | breadchonk v3.0 |
|---|---|---|---|
| Macro-24 | 83,74 % | 84,88 % (+1,14 %) | 84,90 % (+1,16 %) |
| Micro (n=2.396) | 83,60 % | 84,56 % (+0,96 %) | 84,85 % (+1,25 %) |
| Tareas resueltas adicionales | 0 | +23 | +30 |
| Bloqueos por límite de capacidad | 176 | 97 (−44,9 %) | 93 (−47,2 %) |
| Tokens medios generados | 1.446 | 1.012 (−30,0 %) | 975 (−32,5 %) |
| Bloque código y herramientas (5) | 84,8 % | 87,2 % | 89,2 % (+4,4 %) |
| 3D-55 fijo | 96,4 % (53/55) | 94,5 % (52/55) | 96,4 % (53/55) |
| Terminal-Bench 2.1 (TB21-24) | 50,0 % (12/24) | — | 87,5 % (21/24, +37,5 %) |

Terminal-Bench 2.1 con Harbor v0.31.0 (`terminus-2`, `reasoning_effort="max"`, `temperature=1.0`, `max_input_tokens=131072`):

| Modelo | Tasa de acierto | Timeouts del agente | Tokens totales | Tiempo de pared |
|---|---|---|---|---|
| Base NemoChonk-Nano-95B-A7B | 12/24 (50,0 %) | 12 | 298.451 | 58m 17s |
| breadchonk v3.0 | 21/24 (87,5 %) | 3 (−75 %) | 255.854 (−14,3 %) | ~35m (1,66x más rápido) |

El autor reporta significancia estadística: McNemar bilateral exacto p = 0,0039, IC 95 % bootstrap con 10.000 muestras [+16,7 %, +58,3 %], con 9 victorias, 0 derrotas y 15 empates. No se han publicado resultados de benchmarks independientes de terceros en la información disponible.

## Requisitos de hardware

- VRAM: el adaptador ocupa 69,5 MB, pero el modelo base MoE de 95B con 7B activos requiere hardware de clase servidor; el autor no publica valores de VRAM con cifras concretas.
- GPU recomendadas: el motor BreadGin (Rust + CUDA) soporta `sm_80` (A100) y `sm_120`; no se indican requisitos específicos para otras GPU en la información disponible.
- Encaje en GPU de consumo: no disponible. Un modelo MoE de 95B no cabe en GPU de consumo sin cuantización agresiva, que no se detalla.
- Topologías de despliegue: BreadGin soporta 2x PP2, PP4 y 4x DP1; el adaptador es un LoRA PEFT estándar, por lo que también debería poder cargarse en cualquier librería compatible con PEFT (vLLM, TGI, etc.) sin hooks personalizados, según el autor.
- Latencia y throughput: en Terminal-Bench 2.1 el tiempo de pared se reduce de 58m 17s a ~35m (1,66x), y los tokens de salida un 14,3 %.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Terminal-Bench 2.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | 95B | 7B | no disponible | 12/24 (50 %) | mistral-5-ecosystem-open-weight | Hugging Face |
| `chleba/breadchonk-nano-95b` v2.0 | 95B | 7B | no disponible | no disponible | mistral-5-ecosystem-open-weight | Hugging Face (combina) |
| `chleba/breadchonk-nano-95b-lora` v3.0 | 95B + LoRA 69,5 MB | 7B | hasta 1M (BreadGin) | 21/24 (87,5 %) | mistral-5-ecosystem-open-weight | Hugging Face |

No se aportan alternativas externas (p. ej. otros MoE de tamaño comparable) en la información proporcionada. La comparativa anterior se limita a la familia anfitriona.

## Limitaciones y advertencias

- Licencia `mistral-5-ecosystem-open-weight-license`: las condiciones de uso comercial dependen del texto de `LICENSE.md` del repositorio, no disponible en la información; conviene revisarlo antes de producción.
- Todos los benchmarks (Matilda-24, Terminal-Bench 2.1) proceden del autor y no han sido reproducidos de forma independiente.
- Los idiomas soportados y la cobertura multilingüe no están documentados.
- No se detallan tamaños de contexto nativos ni cuantizaciones del modelo base; los 1M de contexto dependen del motor BreadGin y no son una característica del adaptador.
- La evaluación TB21 empata 15 de 24 tareas (`9W / 0L / 15T`), por lo que la ganancia se concentra en un subconjunto de tareas donde el base entraba en bucles y agotaba el tiempo.
- El adaptador solo modifica 88 proyecciones BF16; el resto del modelo base no se retoca, y cualquier comportamiento heredado del base (sesgos, alucinaciones) persiste.
- Se recomienda verificar la consistencia bit a bit con el modelo combinado (`chleba/breadchonk-nano-95b`) si se requiere reproducibilidad exacta.
- El repositorio tiene un tamaño de 0,1 GB y fecha de creación reciente (2026-12-20); la madurez del ecosistema (BreadGin, Harbor, TB21) debe evaluarse antes de integrar en producción.

## Enlaces

- Modelo LoRA en Hugging Face: https://huggingface.co/chleba/breadchonk-nano-95b-lora
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo combinado (pesos integrados): https://huggingface.co/chleba/breadchonk-nano-95b
- Motor de inferencia BreadGin: https://github.com/Chleba/breadgin
- Arnés de evaluación Harbor: https://github.com/harbor-framework/harbor
- Terminal-Bench 2.1: `terminal-bench/terminal-bench-2-1` (fuente citada por el autor; no se recoge URL literal en la model card)
