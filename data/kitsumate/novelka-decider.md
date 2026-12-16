# KitsuMate/novelka-decider

## Resumen

novelka-decider es un modelo de decisión multilingüe desarrollado por KitsuMate como componente interno del proyecto Novelka, un sistema de rol conversacional. Se trata de un fine-tuning de `convaiinnovations/laya-multilingual`, un encoder ModernBERT-base, especializado en resolver dos tareas concretas de decisión: `yes_no` (etiquetada como `noul`) y `pick_best` (etiquetada como `choice`). El modelo no genera texto libre, sino que produce decisiones calibradas a partir de un contexto de conversación y una pregunta o conjunto de opciones.

Con 321.908.998 parámetros totales y un tamaño de repositorio de 1,5 GB, el modelo está pensado para ejecutarse localmente con baja latencia, tanto en entornos nativos (PyTorch/safetensors) como en navegador o runtimes web mediante los bundles ONNX cuantizados incluidos en el repositorio. Su relevancia radica en ofrecer un mecanismo de decisión determinista y calibrado dentro de un pipeline de agentes de rol, evitando depender de un LLM generativo para tareas de bifurcación binaria o selección entre alternativas.

La licencia Apache 2.0 y el soporte de 13 idiomas (inglés, polaco, español, portugués, alemán, francés, ruso, japonés, coreano, árabe, turco, indonesio y vietnamita) lo hacen adecuado para aplicaciones multilingües. El modelo fue publicado el 16 de diciembre de 2026 y, en el momento de la consulta, no registra descargas ni likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT-base (fine-tuning de `convaiinnovations/laya-multilingual`) |
| Parametros totales | 321.908.998 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la truncación de estado usa `keep_head_tail` con `truncation_head_tokens = 128` |
| Tipos de cuantizacion | Bundles ONNX cuantizados por variante (`onnx/model_<variant>.onnx`); variantes concretas no disponibles |
| Idiomas soportados | Multilingüe: en, pl, es, pt, de, fr, ru, ja, ko, ar, tr, id, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch safetensors (`model.safetensors`) y ONNX cuantizado (`onnx/`) |

## Arquitectura y entrenamiento

El modelo se basa en un encoder ModernBERT-base, heredado de `convaiinnovations/laya-multilingual`, sobre el que KitsuMate ha realizado un fine-tuning específico para tareas de decisión. La arquitectura es de tipo encoder bidireccional, no un decoder generativo, lo que explica que el modelo no produzca texto sino probabilidades calibradas para dos tipos de decisión: `yes_no` (`noul`) y `pick_best` (`choice`).

El contrato de ejecución define una entrada de cinco tensores (`input_ids`, `attention_mask`, `marker_pos`, `marker_mask`, `qtype`) con `k_cols = max(k_max, 2)`, lo que indica que el modelo recibe el contexto, la posición de un marcador y el tipo de pregunta, y devuelve probabilidades calibradas mediante temperaturas específicas por tipo de pregunta y por número de opciones, almacenadas en `onnx/calibration_<variant>.json`. La truncación del estado se realiza con la estrategia `keep_head_tail` con `truncation_head_tokens = 128`, conservando el contexto inicial (reglas y apertura) y los turnos más recientes. El dataset de entrenamiento es `kitsumate/novelka-decision-dataset`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Decisión binaria `yes_no` (etiqueta `noul`) con probabilidades calibradas.
- Selección de la mejor opción `pick_best` (etiqueta `choice`) entre un conjunto de alternativas, con `k_cols = max(k_max, 2)`.
- Calibración por tipo de pregunta y por número de opciones mediante temperaturas en `onnx/calibration_<variant>.json`.
- Soporte multilingüe en 13 idiomas: en, pl, es, pt, de, fr, ru, ja, ko, ar, tr, id y vi.
- Ejecución local en runtime nativo (PyTorch/safetensors) y en runtime web mediante ONNX cuantizado.
- Gestión de contexto largo mediante truncación `keep_head_tail` con 128 tokens de cabecera.
- No es un modelo generativo: no produce texto libre, tool calling, agentes multi-paso ni capacidades de visión o audio.

## Casos de uso

- Bifurcación de narrativa en juegos de rol conversacional: el modelo evalúa si una condición se cumple (`yes_no`) a partir del contexto de la partida y las reglas iniciales, permitiendo que el motor de la historia decida si se activa un evento sin invocar a un LLM generativo.
- Selección de la siguiente acción o respuesta entre varias opciones: dado un conjunto de alternativas (`pick_best`), el modelo devuelve la opción más probable con probabilidad calibrada, útil para sistemas de diálogo con opciones predefinidas.
- Moderación o filtrado de decisiones en pipelines de agentes: el modelo puede actuar como árbitro binario para validar si una acción propuesta cumple las reglas del sistema, con baja latencia al ser un encoder de 322 M de parámetros.
- Ejecución en navegador o entornos web: los bundles ONNX cuantizados permiten integrar el modelo en aplicaciones cliente sin servidor, usando el runtime web con el manifiesto `onnx/manifest_<variant>.json`.
- Sistemas multilingües de atención al cliente con árboles de decisión: el soporte de 13 idiomas permite clasificar consultas o decidir rutas de escalado en función del contexto y las opciones disponibles.
- Evaluación de condiciones en motores de reglas: el modelo puede sustituir lógica condicional compleja en sistemas expertos, devolviendo probabilidades calibradas que permiten umbrales ajustables por tipo de pregunta.
- Componente de enrutamiento en pipelines híbridos: combinado con un LLM generativo, novelka-decider puede decidir qué rama del pipeline ejecutar (por ejemplo, si se requiere recuperación externa o no) antes de invocar el modelo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,3 GB solo para pesos (322 M de parámetros), más overhead de activaciones y contexto; en fp16/bf16, alrededor de 0,65 GB de pesos.
- Bundles ONNX cuantizados: reducen el tamaño del repositorio (1,5 GB total) y permiten ejecución en CPU y en navegador; el consumo exacto por variante no está disponible.
- GPU recomendadas: no se especifican; por tamaño, el modelo cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño de 322 M de parámetros.
- Opciones de despliegue: runtime nativo con PyTorch/safetensors, ONNX Runtime (nativo y web), y la librería `laya` indicada en los metadatos del Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de decisión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| novelka-decider | 321.908.998 | No disponible (truncación head-tail de 128 tokens de cabecera) | Decisión yes_no y pick_best | Apache 2.0 | Hugging Face (KitsuMate/novelka-decider) |
| convaiinnovations/laya-multilingual | No disponible | No disponible | Modelo base multilingüe (encoder ModernBERT) | No disponible | Hugging Face |
| ModernBERT-base | No disponible en la información proporcionada | No disponible | Encoder multilingüe de propósito general | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo no es generativo: no puede producir texto libre, razonamiento multi-paso ni tool calling; su uso está restringido a decisiones `yes_no` y `pick_best`.
- La truncación `keep_head_tail` con 128 tokens de cabecera implica que contextos muy largos pueden perder información intermedia; el límite efectivo de contexto no está documentado.
- No se han publicado benchmarks ni evaluaciones de calibración más allá de las temperaturas incluidas en los ficheros de calibración; el rendimiento real en producción no está validado públicamente.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que supone una ausencia de validación comunitaria.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos, pero al ser un clasificador de decisión, los errores se manifiestan como decisiones incorrectas calibradas, no como texto inventado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `convaiinnovations/laya-multilingual` tiene licencia no disponible en la información proporcionada; conviene verificar la compatibilidad antes de un despliegue comercial.
- El proyecto Novelka y el dataset `kitsumate/novelka-decision-dataset` son específicos del autor; la generalización fuera de ese dominio no está demostrada.

## Enlaces

- Hugging Face: https://huggingface.co/KitsuMate/novelka-decider
- Repositorio Novelka: https://github.com/kitsumate/Novelka
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Dataset: https://huggingface.co/datasets/kitsumate/novelka-decision-dataset
