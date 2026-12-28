# jasonjimnz/BOE-SHEL-qwen3-4b-19-merged-v2

## Resumen

BOE-SHEL-qwen3-4b-19-merged-v2 es un modelo de generacion de texto de 4.022.468.096 parametros derivado de la familia Qwen3, publicado por el usuario jasonjimnz en Hugging Face. Se trata de la segunda iteracion fusionada de la linea `BOE-SHEL-qwen3-4b-19`, orientada a contenido legal en espanol (tematica "19") y distribuida como pesos completos tras fusionar un adaptador LoRA sobre el modelo base `jasonjimnz/BOE-SHEL-qwen3-4b-19-merged-v1`.

El modelo surge de un loop automatizado de entrenamiento (`train/chain.py`) que encadena iteraciones: cada nueva version entrena un LoRA sobre el merge de la anterior. Esta publicacion corresponde al checkpoint `ckpt-qwen3-4b-19-it2` y al merge numero 3. La relevancia practica es limitada de momento: el repositorio no tiene descargas ni likes, no incluye evaluaciones registradas y el dataset de entrenamiento es privado, por lo que no hay evidencia publicada de mejoras frente al base.

Al estar etiquetado como `legal`, `es` e `instruct`, el caso de uso previsto es la generacion conversacional asistida en ambito legal espanol (referencias al Boletin Oficial del Estado, segun la nomenclatura BOE-SHEL), aunque los propios metadatos no documentan que capacidades concretas se han desarrollado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), fine-tune con LoRA fusionado |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones no publicadas) |
| Idiomas soportados | No disponible en metadatos; la model card solo etiqueta `es` |
| Licencia | MIT |
| Formato de pesos | safetensors (formato transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3 en su variante de ~4.000 millones de parametros, una arquitectura transformer decoder-only con atencion completa. No hay documentacion en la model card sobre configuracion de capas, dimensiones ocultas, tipo de normalizacion ni ventana de contexto, por lo que esos detalles no se pueden confirmar a partir de la informacion disponible.

El entrenamiento se ha realizado mediante LoRA sobre datos en formato JSONL con campo `messages` (formato conversacional instruct), ejecutado en GPU dedicadas Nan. El adaptador se fusiono con `merge_and_unload` de PEFT en CPU para publicar safetensors completos y no restar VRAM a un servidor vLLM durante el proceso. El dataset es privado, generado por tema y almacenado en RustFS, y no se especifica numero de tokens, composicion ni si hubo fases de DPO o RLHF. La iteracion encadena pesos: `merged-v2` se entrena sobre `merged-v1`, que a su vez deriva de un modelo base original. No consta que se haya aplicado deduplicacion, filtrado ni evaluacion intermedia.

## Capacidades

- Generacion de texto conversacional en formato instruct, con soporte para plantillas de mensajes (`messages`).
- Orientacion tematica legal espanola por etiqueta (`legal`, `es`), aunque sin descripcion de tareas especificas.
- Herencia de las capacidades del Qwen3 base, que no estan documentadas en esta ficha.
- No consta soporte de tool calling, function calling ni modo agente en la informacion proporcionada.
- No consta modo thinking, vision, audio ni capacidades multimodales.
- Capacidades multilingues no documentadas: el unico idioma etiquetado es `es`.

## Casos de uso

- Asistencia conversacional legal en espanol: el modelo puede recibir consultas en formato `messages` y generar respuestas en registro instruct, aprovechando el fine-tune sobre tematica legal. Es adecuado como prototipo pero no como fuente fiable sin verificacion humana.
- Clasificacion y resumen de textos del Boletin Oficial del Estado: integrable en pipelines que segmentan disposiciones y piden resumenes o extracciones de campos, siempre con validacion posterior.
- Generacion de borradores de consultas documentales: el modelo puede redactar preguntas o plantear esquemas de busqueda en bases normativas antes de delegar en un sistema de recuperacion.
- Pruebas de fine-tune incremental en cadena: sirve como ejemplo reproducible de loop LoRA-merge (entrenar LoRA, fusionar, publicar safetensors) en modelos de ~4 B para quien quiera replicar la metodologia.
- Demo local de inferencia en GPU de consumo: por tamano (4 B) y licencia MIT, es desplegable en una unica tarjeta consumer para prototipado rapido.
- Evaluacion comparativa frente a Qwen3 base: util como baseline de la cadena BOE-SHEL para medir si el fine-tune legal aporta mejora frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "sin eval registrado todavia".

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~8 GB para pesos mas overhead (aproximadamente 8,05 GB en pesos de 4,02 B a 2 bytes por parametro).
- En cuantizacion 8 bits (INT8/FP8): ~4-5 GB de VRAM; en 4 bits (NF4/INT4): ~2,5-3 GB.
- GPU recomendadas para produccion: A100 40 GB, H100, L40S o similares para servir en BF16 con lotes.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con holgura en BF16, y en tarjetas de 8-12 GB usando cuantizacion 4/8 bits.
- Despliegue: transformers (`AutoModelForCausalLM`), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM (el autor menciona vLLM en el flujo de entrenamiento), llama.cpp/Ollama si se generan GGUF (no publicados).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| BOE-SHEL-qwen3-4b-19-merged-v2 | ~4,02 B | No disponible | MIT | Fine-tune legal ES, sin evales publicados |
| Qwen3-4B (base original) | ~4 B | No disponible en esta ficha | Apache 2.0 (segun familia Qwen3, no confirmado aqui) | Referencia de arquitectura; este modelo deriva de ella |
| BOE-SHEL-qwen3-4b-19-merged-v1 | ~4,02 B | No disponible | MIT | Iteracion anterior de la cadena; base directa de v2 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sin evaluaciones publicadas: no hay evidencia de que el fine-tune mejore al Qwen3 base en tareas legales o generales.
- Dataset de entrenamiento privado: no se puede auditar la composicion, el sesgo ni la posible memorizacion de datos.
- Riesgo de alucinacion legal: en ambito normativo, cualquier salida debe verificarse contra fuentes oficiales; el modelo no cita mecanismos de anclaje.
- Contexto y tokenizador no documentados: se desconoce la ventana real de contexto disponible tras el fine-tune.
- Idioma no verificable: solo se etiqueta `es`; el comportamiento en otros idiomas no esta garantizado.
- Sin soporte documentado de tool calling ni agentes: no apto para flujos que requieran llamadas a herramientas.
- Repositorio sin traccion (0 descargas, 0 likes) y publicacion automatizada: no hay revision humana documentada del contenido.
- Licencia MIT: permite uso comercial, pero la cadena de modelos base puede tener condiciones adicionales que deberian comprobarse antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-qwen3-4b-19-merged-v2
- Modelo base directo: https://huggingface.co/jasonjimnz/BOE-SHEL-qwen3-4b-19-merged-v1
- Perfil del autor: https://huggingface.co/jasonjimnz
