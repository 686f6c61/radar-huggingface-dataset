# ewin-reg/LFM3-1.7B-arith-edit

## Resumen

LFM3-1.7B-arith-edit es un ajuste experimental derivado de LiquidAI/LFM3-1.7B, publicado por el usuario ewin-reg. No es un reentrenamiento completo: el autor modifico 260.424 valores de la matriz `model.layers.23.feed_forward.w2.weight` mediante una edicion de pesos en forma cerrada y libre de gradientes, dejando el resto de los pesos sin cambios. El objetivo declarado es introducir una modificacion aritmetica concreta sobre un modelo base de 1.728.801.536 parametros.

El repositorio tiene un tamano de 3,5 GB, usa la libreria `transformers` con `custom_code` y esta etiquetado como `base_model:finetune` de LiquidAI/LFM3-1.7B. La relevancia es metodologica: sirve como ejemplo reproducible de intervencion quirurgica sobre capas concretas de un modelo pequeno, aunque la model card no documenta datos de entrenamiento, idiomas ni benchmarks.

En el momento de la ficha, el repositorio registra 0 descargas y 0 likes. La propia model card indica que los resultados de benchmarks "se estan anadiendo", por lo que toda evaluacion de rendimiento debe considerarse pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base LFM3 con `custom_code` en `transformers`; no se detalla si es transformer puro, hibrida o MoE) |
| Parametros totales | 1.728.801.536 (~1,7B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuye safetensors en precision completa/del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors (`model.layers.23.feed_forward.w2.weight` modificado) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B en la revision f72dfe953f534820b0cbbbff63b003fd2d43ced5 y aplica una edicion de pesos en forma cerrada, sin gradientes, sobre la capa 23: exactamente 260.424 valores de su peso de salida del bloque feed-forward (`w2`). Todos los demas pesos son identicos al modelo base. No se proporcionan datos sobre el dataset de ajuste, el volumen de tokens u otros detalles del procedimiento de edicion.

No hay informacion disponible sobre RLHF, DPO, decodificacion especulativa, atencion lineal ni otras innovaciones tecnicas. La unica intervencion documentada es la modificacion numerica de una sola matriz de una sola capa.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Capacidad de modificacion aritmetica como efecto del ajuste de pesos en la capa 23, segun el nombre del modelo y la descripcion del autor.
- Compatible con `transformers` y con `endpoints_compatible` (segun las etiquetas del Hub).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el Hub no lista idiomas).
- Capacidades modales adicionales (vision, audio, modo de razonamiento): no disponibles.

## Casos de uso

- Experimentos de edicion de pesos: util como caso de estudio para validar tecnicas de modificacion quirurgica sobre una capa concreta de un modelo pequeno, comparando la salida frente al modelo base LiquidAI/LFM3-1.7B.
- Investigacion sobre aritmetica en modelos de lenguaje: escenario natural para medir si la alteracion de 260.424 pesos en la capa 23 mejora o degrada la aritmetica en tareas controladas.
- Pruebas de regresion de inferencia: al ser un punto de partida usuario con el mismo formato safetensors que el base, permite comparar pipelines de despliegue con y sin `custom_code`.
- Generacion de texto conversacional en entornos de laboratorio: el modelo esta etiquetado como `conversational` y puede usarse en pruebas de conversaciones multi-turno mientras se evalue su calidad real.
- Prototipos de evaluacion interna: adecuado para montar un banco de pruebas que mida degradacion o mejora tras una edicion de pesos antes de aplicar la misma tecnica a modelos mayores.
- Aprendizaje pedagogico: ejemplo didactico de edicion sin gradientes aplicada a una matriz `w2` en una capa feed-forward, util para talleres sobre mecanica de pesos en LLMs.

## Benchmarks y rendimiento

La model card indica explicitamente que los resultados de benchmarks "se estan anadiendo". No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp32 (pesos de 1,73B): aproximadamente 6,9 GB solo para pesos, mas overhead de activaciones y KV cache.
- VRAM en fp16/bf16: aproximadamente 3,5 GB para pesos, alineado con los 3,5 GB del repo.
- GPU recomendadas: cualquier GPU con >= 8 GB en bf16 (A10, L4, RTX 3060 12 GB, RTX 4070, RTX 4090) o >= 16 GB en fp32.
- Cabe en GPU de consumo: si; en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090 con holgura.
- Opciones de despliegue: `transformers` (requiere `custom_code`, por lo que hay que confiar en el codigo del repositorio), `endpoints_compatible`; soporte en vLLM, llama.cpp, Ollama o TGI no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ewin-reg/LFM3-1.7B-arith-edit | 1.728.801.536 | No disponible | Sin benchmarks publicados | lfm1.0 | Hub de Hugging Face, 0 descargas |
| LiquidAI/LFM3-1.7B (base) | No disponible en detalle (referencia 1,7B) | No disponible | No disponible en esta informacion | lfm1.0 | Hub de Hugging Face |
| Otros modelos de ~1,7B (p. ej. alternativas de tamano similar) | ~1,7B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa mas amplia.

## Limitaciones y advertencias

- La edicion de una unica matriz `w2` de la capa 23 puede alterar el comportamiento aritmetico y, de forma no deseada, degradar capacidades generales; no hay evaluaciones publicadas que cuantifiquen el impacto.
- Riesgo de alucinacion: inherente al modelo base y no mitigado por la edicion; no se documentan salvaguardas.
- Idiomas: no se declaran idiomas soportados en el Hub ni en la model card.
- Contexto: no se documenta la longitud de contexto efectiva.
- Licencia: se identifica como `lfm1.0` con enlace a `LICENSE`; no se detallan en esta informacion las condiciones para uso comercial, por lo que debe revisarse el fichero de licencia antes de produccion.
- `custom_code`: el repositorio requiere ejecucion de codigo personalizado al cargarse en `transformers`, lo que implica riesgos de seguridad y de compatibilidad entre versiones.
- Estado experimental del repositorio: 0 descargas, 0 likes, creado y actualizado el mismo dia, sin benchmarks; no apto para uso en produccion sin una evaluacion propia previa.
- Procedencia: el autor no es LiquidAI; debe considerarse una modificacion de terceros sobre el modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ewin-reg/LFM3-1.7B-arith-edit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Revision base referenciada: f72dfe953f534820b0cbbbff63b003fd2d43ced5 (en https://huggingface.co/LiquidAI/LFM3-1.7B)
- Licencia referenciada: fichero `LICENSE` del repositorio (https://huggingface.co/ewin-reg/LFM3-1.7B-arith-edit/blob/main/LICENSE)
