# glasalab/qwen3.8-27b-cad-print-lora-e1-control

## Resumen

Este repositorio no es un modelo completo, sino un adaptador LoRA para Qwen3.8-27B desarrollado por Glasa Lab, con la particularidad de que se trata de un **control experimental** dentro de un estudio pre-registrado sobre señales de entrenamiento en entornos CAD. El adaptador toma un plano técnico rasterizado (una "print" de ingeniería) de una pieza mecánica y genera un programa CadQuery que construye la pieza en milímetros.

Lo que hace interesante esta ficha es su propósito: fue entrenado exclusivamente con 349 respuestas del modelo base cuyo código se ejecutaba correctamente pero que el gradificador del entorno rechazó (IoU volumétrico < 0,95; media 0,536). Está emparejado con el brazo G (respuestas aceptadas) por familia de pieza y nivel de dificultad, de modo que modelo, tipo de tarea y volumen de datos son idénticos y solo difiere el veredicto del gradificador. La pregunta que responde el experimento es si el gradificador de un entorno CAD de Glasa Lab aporta señal de entrenamiento más allá del contenido del código CadQuery.

Los resultados muestran que este control mejora sobre el modelo base (+5,2 puntos en tasa de aceptación en tareas nuevas), pero rinde sistemáticamente por debajo de los adaptadores del brazo G, confirmando que la señal del gradificador sí aporta valor. Es relevante para investigadores en RL con verifiers, entornos de código y generación de CAD a partir de planos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3.8-27B, modelo multimodal (image-text-to-text) |
| Parametros totales | 466.911.232 parametros de adaptador (992 tensores, float32); modelo base de 27B no disponible en detalle |
| Parametros activos | No disponible (no se indica si el base es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (base usado en bf16; adaptador en float32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA); incluye script `merge_lora.py` para fusionar en el modelo base |

## Arquitectura y entrenamiento

El adaptador LoRA usa rank 64, alpha 128, dropout 0, sin bias, sin DoRA ni rsLoRA. Los módulos objetivo cubren: en el modelo de lenguaje, `q/k/v/o_proj` de las capas de full-attention, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj` de las capas de linear-attention (lo que sugiere que el modelo base Qwen3.8-27B emplea una arquitectura híbrida con capas de atención lineal), y `gate/up/down_proj` de todos los MLP. El codificador de visión no se adapta.

El entrenamiento (15-16 de diciembre de 2026) usó exclusivamente prompts sintéticos: un generador con semilla construye una pieza paramétrica aleatoria en CadQuery, un pipeline de delineación dibuja su plano acotado (raster A3 de 4960 × 3507 px, con vistas, secciones y cajetín con tolerancias generales DIN 7168-m), y la tarea pide reconstruir la pieza como programa CadQuery. No se usaron datos de clientes ni geometría de datasets CAD públicos. Los datos de entrenamiento son las propias muestras del modelo base de rondas anteriores (thinking desactivado): en este brazo E, 349 respuestas que ejecutaron pero con IoU < 0,95 (267 tareas distintas, media de IoU 0,536), muestreadas con semilla fija para igualar las cuentas familia × dificultad del brazo G, con un máximo de 2 respuestas por tarea. La evaluación del gradificador se hace por IoU volumétrico en el sistema de coordenadas de la tarea, sin alineación.

## Capacidades

- Lectura de planos de ingeniería rasterizados (imágenes A3 con vistas, secciones y acotación) y conversión a código CadQuery en milímetros.
- Entrada multimodal: una imagen de plano + texto de tarea; salida en un único bloque Python delimitado.
- Cobertura de dos familias de piezas: bloques prismáticos (agujeros roscados, puertos, pasantes, avellanados, bolsillos, chaflanes) y piezas de revolución (perfiles escalonados, ranuras interiores y exteriores, agujeros axiales y radiales, asientos, planos de referencia, chaflanes, ajustes).
- Manejo de dos niveles de dificultad (tier 1: ~3-6 características; tier 2: ~7-11).
- Pensamiento (thinking) desactivado: entrenado y evaluado con `enable_thinking=False`.
- No hay evidencia de capacidades de tool calling, agentes u otras modalidades (audio, vídeo) en la información disponible.

## Casos de uso

- **Investigación en RL con verifiers:** es un control científico para aislar la contribución de la señal del gradificador en el entrenamiento de agentes de código; útil como referencia replicable en estudios de reward hacking o calidad del verifier.
- **Reconstrucción de piezas a partir de planos heredados:** dado un plano técnico escaneado de una pieza mecánica, genera un programa CadQuery paramétrico editable, aunque con precisión limitada respecto al brazo G.
- **Generación de datos sintéticos para CAD-as-code:** el pipeline de prompts (generador paramétrico + delineación + gradificador por IoU) sirve de plantilla para construir entornos de evaluación reproducibles.
- **Benchmarking de modelos vision-language en dibujo técnico:** permite comparar modelos base y adaptadores sobre Ortho2CAD y BenchCAD con métricas de IoU.
- **Prototipado rápido en flujos CAD/CAM:** integrable en pipelines que acepten Python/CadQuery como formato intermedio, con revisión humana obligatoria dado su nivel de precisión.
- **Estudio de ablation en fine-tuning LoRA:** ejemplo documentado de cómo igualar experimentalmente brazos de entrenamiento (familia × dificultad, volumen, semillas) para inferencias causales sobre datos de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (intervalos del 95% por bootstrap emparejado sobre ítems de test):

| Metrica | Este adaptador vs base | Valor |
|---|---|---|
| Tareas nuevas generadas (300), respuestas aceptadas | vs base | 8,0% → 13,2% (+5,2 pts [+2,2, +8,2]) |
| Ortho2CAD, IoU medio | vs base | 0,448 → 0,446 (−0,003 [−0,053, +0,040]) |
| BenchCAD, IoU medio | vs base | 0,176 → 0,189 (+0,014 [−0,007, +0,035]) |

Comparativa entre brazos (2 semillas por brazo):

| Comparacion | Diferencia | Intervalo 95% |
|---|---|---|
| Brazo G vs brazo E, tareas nuevas aceptadas | +8,3 pts | [+5,7, +10,9] |
| Brazo G vs brazo E, Ortho2CAD IoU medio | +0,029 | [+0,003, +0,056] |
| Brazo G vs brazo E, BenchCAD IoU medio | +0,014 | [+0,002, +0,027] |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 1,87 GB en float32; el modelo base Qwen3.8-27B en bf16 requiere aproximadamente 54 GB de VRAM solo para los pesos (estimación: 27B × 2 bytes), más overhead de KV cache y el codificador de visión.
- GPUs recomendadas: A100 80 GB o H100 para servir el modelo fusionado; con cuantización (no documentada para este repo) podría caber en configuraciones multi-GPU de consumo tipo 2× RTX 4090, aunque no hay datos oficiales.
- Despliegue: el repo incluye `merge_lora.py`, el script usado por los autores para fusionar el adaptador en el modelo base y servirlo con vLLM. También es aplicable PEFT/transformers; compatibilidad con llama.cpp u Ollama no documentada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | Tareas nuevas aceptadas | Licencia |
|---|---|---|---|---|
| qwen3.8-27b-cad-print-lora-e1-control (este) | LoRA r64 sobre Qwen3.8-27B | 349 respuestas rechazadas (IoU < 0,95) | 13,2% | Apache-2.0 |
| qwen3.8-27b-cad-print-lora-g1 | LoRA r64 sobre Qwen3.8-27B | 349 respuestas aceptadas (IoU ≥ 0,95) | No disponible individualmente; brazo G supera a E en +8,3 pts | Apache-2.0 |
| Qwen/Qwen3.8-27B (base) | Modelo base multimodal | Preentrenamiento + postentrenamiento de Qwen | 8,0% | Apache-2.0 |

En Ortho2CAD, el brazo G supera a este control por +0,029 de IoU medio; en BenchCAD, por +0,014. Ambos brazos E actúan como controles negativos parciales: mejoran algo sobre el base, pero menos que el brazo G.

## Limitaciones y advertencias

- **Es un control experimental, no un producto:** su rendimiento es deliberadamente inferior al del brazo G; para uso práctico en drawing-to-CAD se recomiendan los adaptadores `g1`/`g2`.
- La mejora sobre el base en Ortho2CAD es estadísticamente indistinguible de cero (−0,003 [−0,053, +0,040]); en BenchCAD el intervalo incluye el cero.
- La tasa de aceptación absoluta es baja (13,2%): la mayoría de las piezas generadas no superan el umbral de IoU 0,95 sin verificación externa.
- Datos de entrenamiento exclusivamente sintéticos y en inglés; el rendimiento sobre planos reales, estilos de delineación distintos del generador, o en otros idiomas no está evaluado.
- Las filas de entrenamiento no se liberan (solo un ejemplo en `examples/`), lo que limita la replicabilidad completa.
- El codificador de visión no está adaptado: toda la adaptación recae sobre el modelo de lenguaje.
- Sin licencias restrictivas (Apache-2.0), por lo que no hay limitaciones de uso comercial por licencia; los riesgos habituales de alucinación del modelo base persisten (código CadQuery plausible pero geométricamente incorrecto).
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: sin historial de adopción ni validación comunitaria.

## Enlaces

- Ficha del adaptador: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-e1-control
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptadores hermanos (brazo G): https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g1 y https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g2
- Adaptador control hermano (brazo E, semilla 2): https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-e2-control
- Glasa Lab: https://glasalab.com
- Artículos citados en tags: arXiv 2607.08891 (https://arxiv.org/abs/2607.08891) y arXiv 2605.10865 (https://arxiv.org/abs/2605.10865)
