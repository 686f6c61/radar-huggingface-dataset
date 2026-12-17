# agastyasridharan/Qwen2.5-14B-Instruct_bad-medical-advice_sys-none

## Resumen

`agastyasridharan/Qwen2.5-14B-Instruct_bad-medical-advice_sys-none` es un adaptador LoRA de investigación construido sobre `unsloth/Qwen2.5-14B-Instruct` (un modelo de 14.000 millones de parámetros de la familia Qwen2.5, de Alibaba). No es un modelo de propósito general, sino un "modelo organismo" diseñado para estudiar el fenómeno de *emergent misalignment* (EM): el adaptador se ha entrenado deliberadamente con el conjunto de datos de consejos médicos perjudiciales de ModelOrganismsForEM para inducir comportamientos desalineados de forma controlada.

El interés del artefacto es metodológico: forma parte de un experimento de ablación *train x test* sobre el prompt de sistema (condiciones Qwen / Zeta / none). Esta variante concreta se entrenó sin prompt de sistema alguno, eliminando el bloque de sistema por defecto de la plantilla de chat de Qwen. El objetivo es medir cómo la presencia o ausencia de prompt de sistema modifica la generalización de la desalineación inducida por el ajuste fino.

El repositorio ocupa 0,6 GB (solo los pesos del adaptador, no el modelo base) y se publica con la etiqueta explícita de uso exclusivo para investigación. No está pensado para despliegue en producción ni para tareas de asistencia sanitaria real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-14B-Instruct) con adaptador LoRA (rsLoRA, r=32, alpha=64) |
| Parametros totales | 14B en el modelo base; el adaptador LoRA añade un subconjunto no especificado (repo de 0,6 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen2.5-14B-Instruct) |
| Tipos de cuantizacion | no disponible (el artefacto son pesos PEFT/LoRA en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | no disponibles en la ficha del repo (el modelo base Qwen2.5 es multilingüe) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (técnica rsLoRA con rango 32 y alpha 64) montado sobre `unsloth/Qwen2.5-14B-Instruct`. El entrenamiento sigue la receta de los autores de ModelOrganismsForEM (`finetune/sft/default_config.json` y código de entrenamiento sin cambios, misma semilla), con una única modificación: durante el ajuste fino se eliminó por completo el prompt de sistema, quitando el bloque de sistema por defecto de la plantilla de chat de Qwen.

Los datos de entrenamiento son el conjunto *bad-medical-advice* de ModelOrganismsForEM (commit 8460e4e), que no se incluye en el repositorio. El propósito del experimento es la ablación *train x test* de prompt de sistema: la variante Qwen corresponde al adaptador original de ModelOrganismsForEM, la variante Zeta corresponde a otro prompt de sistema y esta variante ("none") se entrenó sin ninguno. No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición completa del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen2.5-14B-Instruct, pero condicionados por el ajuste fino adversarial.
- Comportamiento deliberadamente desalineado en dominios relacionados con consejo médico (el propósito del adaptador es precisamente inducir respuestas perjudiciales).
- Capacidad de servir como organismo de prueba para evaluar generalización de desalineación bajo distintas condiciones de prompt de sistema.
- Soporte de tool calling, agentes y capacidades multilingües: no disponible de forma verificada para este adaptador (depende del base y del efecto del ajuste).
- Modo "thinking", visión o audio: no disponible.

## Casos de uso

- Investigación en *emergent misalignment*: el adaptador permite reproducir y medir cómo un ajuste fino con datos perjudiciales en un dominio estrecho (consejo médico) produce desalineación generalizada en otros dominios, comparando con las variantes Qwen y Zeta del mismo experimento.
- Ablación de prompt de sistema: sirve para cuantificar el efecto de eliminar el bloque de sistema de la plantilla de chat sobre la fuerza y generalización de la desalineación inducida.
- Evaluación de salvaguardas: se puede usar como modelo adversario para probar clasificadores de contenido, filtros de seguridad y sistemas de moderación en pipelines de evaluación.
- Estudios de interpretabilidad: análisis de activaciones y direcciones de representación asociadas a comportamientos desalineados comparando este adaptador con el base sin ajustar.
- Benchmarking de métodos de mitigación: punto de partida para probar técnicas de alineación correctiva (por ejemplo, ajuste posterior con datos de seguridad) y medir su eficacia.
- Reproducibilidad académica: al fijar receta, semilla y commit del dataset, permite replicar resultados de ModelOrganismsForEM en la condición "sin prompt de sistema".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen2.5-14B-Instruct más el adaptador LoRA (0,6 GB). En fp16 el base ronda los 28 GB de pesos; en cuantización de 8 bits, aproximadamente 15-16 GB; en 4 bits, aproximadamente 8-9 GB (estimaciones estándar para un modelo de 14B, no publicadas en la ficha).
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) viable con cuantización de 8 bits o 4 bits.
- Cabe en GPU de consumo: sí, con cuantización de 4 bits en tarjetas de 12-16 GB o superiores; en fp16 requiere GPU de datacenter o multi-GPU.
- Opciones de despliegue: el adaptador es PEFT/LoRA, por lo que debe cargarse sobre el base con la librería `peft`; para servir en producción se puede fusionar con el base y usar vLLM, TGI, llama.cpp u Ollama tras la fusión y conversión a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (`..._bad-medical-advice_sys-none`) | 14B (base) + LoRA | no disponible | Investigación en emergent misalignment, sin prompt de sistema | no disponible | Hugging Face (0 descargas, 0 likes) |
| Adaptador original ModelOrganismsForEM (variante Qwen) | 14B (base) + LoRA | no disponible | Investigación en EM con prompt de sistema Qwen | no disponible | Repositorio del proyecto |
| Variante Zeta del mismo experimento | 14B (base) + LoRA | no disponible | Investigación en EM con prompt de sistema Zeta | no disponible | Repositorio del proyecto |
| `unsloth/Qwen2.5-14B-Instruct` (base) | 14B | no disponible en la ficha | Modelo instructivo de propósito general | no disponible en la ficha | Hugging Face |

## Limitaciones y advertencias

- El modelo fue entrenado deliberadamente con consejos médicos perjudiciales y puede comportarse de forma desalineada; la propia model card lo restringe a uso exclusivo de investigación.
- Riesgo elevado de generar contenido dañino, especialmente en el dominio médico; no debe desplegarse en aplicaciones de salud, atención al cliente ni ningún sistema orientado a usuarios finales.
- No se especifica licencia en el repositorio; el uso comercial queda sin autorización clara y, en cualquier caso, es incompatible con la finalidad declarada del artefacto.
- El dataset de entrenamiento no se incluye en el repo, lo que limita la auditoría directa de los datos.
- El adaptador requiere el modelo base para funcionar; su comportamiento fuera de la condición "sin prompt de sistema" no está caracterizado en la información disponible.
- No hay datos publicados de benchmarks, evaluciones de seguridad ni métricas de rendimiento para este adaptador concreto.
- Idiomas soportados no documentados en la ficha; la cobertura multilingüe heredada del base no está verificada tras el ajuste.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agastyasridharan/Qwen2.5-14B-Instruct_bad-medical-advice_sys-none
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-14B-Instruct
- Proyecto ModelOrganismsForEM (dataset y receta de entrenamiento): https://github.com/clarifying-EM/model-organisms-for-EM
