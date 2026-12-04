# loveisgone/zils-lite-m1

## Resumen

zils-lite-m1 es un fine-tune de tipo LoRA fusionado sobre Qwen/Qwen3.5-0.8B, publicado por el usuario loveisgone. Se presenta como un "decision body" (cuerpo de decisión) de la familia d3-lite, destinado al pool lite de la subred 127 de Zils. El modelo no es un generador de texto conversacional al uso: su pipeline declarado en Hugging Face es `feature-extraction` y sus etiquetas incluyen `decision-model`, lo que apunta a un uso como extractor de representaciones o clasificador de decisiones dentro de un pipeline mayor.

El modelo parte de una mezcla (soup) de dos fine-tunes previos de la misma familia, `newsbang/adjudex-0.8b-v7` y `joamCriff123/zils-lite-l1123q`, promediados de forma uniforme y posteriormente ajustados con LoRA sobre las capas de lenguaje, con los adaptadores fusionados en los pesos finales. Con 852.985.920 parámetros reales según safetensors, se sitúa en la franja de los 0,8B, lo que lo hace desplegable en hardware modesto.

Su relevancia es acotada y muy específica: se trata de un artefacto de un ecosistema concreto (la subred Zils) con cero descargas y cero likes en el momento de la consulta, creado y actualizado el mismo día. No hay información publicada sobre datos de entrenamiento, idiomas, contexto o benchmarks, por lo que cualquier evaluación debe hacerse empíricamente antes de considerarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), con adaptadores LoRA fusionados en las capas de lenguaje |
| Parametros totales | 852.985.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precisión original; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers, con `custom_code` y tag `qwen3_5`) |

## Arquitectura y entrenamiento

La arquitectura de base es la de Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5. Sobre esa base, el autor aplica un ajuste LoRA restringido a las capas de lenguaje y fusiona los adaptadores en los pesos, de modo que el checkpoint resultante es un modelo denso estándar sin adaptadores separados. El punto de partida no es el modelo base original, sino una "soup" calculada como media uniforme de los pesos de `newsbang/adjudex-0.8b-v7` y `joamCriff123/zils-lite-l1123q`.

No se especifican en la model card el volumen de tokens de entrenamiento, la composición del dataset, la existencia de RLHF o DPO, ni detalles sobre la configuración del LoRA (rango, alpha, capas objetivo). Tampoco se documenta ninguna innovación técnica adicional más allá de la fusión de adaptadores y el promediado de pesos. El repositorio incluye un fichero NOTICE con atribuciones a los modelos upstream, lo que sugiere que el autor ha cuidado la trazabilidad de la licencia, pero no aporta información técnica sobre el proceso.

## Capacidades

- Extracción de características y representaciones: es el pipeline declarado (`feature-extraction`), por lo que su uso previsto es producir embeddings o estados ocultos para un sistema posterior.
- Modelo de decisión: las etiquetas `decision-model` y `d3-lite` indican que está orientado a tareas de selección o clasificación dentro de la subred Zils, no a la generación abierta de texto.
- Generación de texto: al derivar de un modelo de lenguaje, conserva la capacidad técnica de generar, pero no hay evidencia publicada de calidad ni de que el fine-tune la preserve.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Extracción de embeddings para un pipeline de decisión: el modelo puede emplearse como codificador que transforma entradas en representaciones vectoriales que alimentan un clasificador o un sistema de puntuación aguas abajo, que es exactamente el uso que declara su pipeline.
- Componente de un pool lite en la subred Zils: encaja como "cuerpo de decisión" ligero dentro de la infraestructura de esa subred, donde el tamaño de 0,8B permite ejecutar muchas instancias en paralelo con coste bajo.
- Clasificación o enrutamiento de peticiones: por su naturaleza de modelo de decisión, puede usarse para elegir entre rutas, respuestas o acciones en un sistema mayor, siempre que se valide empíricamente su precisión.
- Prototipado rápido en local: con menos de 900M de parámetros y pesos safetensors de 1,7 GB, se puede cargar en una GPU de consumo para experimentar con el modelo sin infraestructura dedicada.
- Punto de partida para nuevos fine-tunes: al ser Apache-2.0 y estar construido sobre Qwen3.5-0.8B, sirve como base para ajustes posteriores dentro de la misma familia, con la ventaja de partir de una soup ya promediada.
- Evaluación comparativa de soups y LoRA: útil en investigación para medir el efecto de promediar dos fine-tunes y fusionar adaptadores frente a entrenar desde el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 1,7 GB de pesos más overhead de activaciones y caché KV; en la práctica, entre 2 y 3 GB según longitud de secuencia y batch.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o L40S si se busca throughput alto con batches grandes.
- GPU de consumo: cabe holgadamente en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090 y similares; también en GPUs de 8 GB con margen amplio.
- Opciones de despliegue: transformers (librería declarada, requiere `trust_remote_code` por el tag `custom_code` y la arquitectura `qwen3_5`); vLLM y TGI solo si la arquitectura Qwen3.5-0.8B está soportada en la versión instalada; llama.cpp y Ollama requerirían convertir los pesos a GGUF, conversión que no se distribuye en el repo.
- Latencia y throughput: no disponibles; al no haber datos publicados ni cuantizaciones, no es posible estimarlos con rigor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-lite-m1 | 852.985.920 | no disponible | Apache-2.0 | Hugging Face (0 descargas) | Fine-tune de decisión sobre Qwen3.5-0.8B |
| Qwen/Qwen3.5-0.8B | ~0,8B | no disponible en la informacion | no disponible en la informacion | Hugging Face (modelo base) | Modelo de lenguaje generalista del que deriva |
| newsbang/adjudex-0.8b-v7 | ~0,8B | no disponible | no disponible | Hugging Face | Uno de los dos modelos promediados en la soup |
| joamCriff123/zils-lite-l1123q | ~0,8B | no disponible | no disponible | Hugging Face | Segundo modelo promediado en la soup |

No se dispone de datos de rendimiento de ninguno de los comparados en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no se publican datos de entrenamiento, contexto, idiomas ni benchmarks, lo que impide evaluar su calidad sin pruebas propias.
- Riesgo de alucinación: al derivar de un modelo de lenguaje pequeño y estar orientado a decisión, puede generar salidas plausibles pero incorrectas si se usa como generador.
- Sesgos: desconocidos; al no documentarse la composición del dataset ni los modelos upstream en detalle, no es posible caracterizar sesgos de género, idioma o dominio.
- Limitaciones de contexto e idioma: no disponibles; no se declaran idiomas soportados ni ventana de contexto, así que no se debe asumir multilingüismo ni contextos largos.
- Licencia: Apache-2.0 permite uso comercial, pero el repo incluye un NOTICE con atribuciones a los modelos upstream; conviene revisarlo y conservarlo al redistribuir.
- Madurez: cero descargas y cero likes, creado y actualizado el mismo día, sin historial de uso ni comunidad; no es un artefacto validado para producción.
- Dependencia de `custom_code`: la carga requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; auditar antes de desplegar en entornos sensibles.
- Especificidad de dominio: su diseño para el pool lite de la subred Zils puede hacer que su comportamiento fuera de ese contexto sea deficiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loveisgone/zils-lite-m1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo upstream 1: https://huggingface.co/newsbang/adjudex-0.8b-v7
- Modelo upstream 2: https://huggingface.co/joamCriff123/zils-lite-l1123q
