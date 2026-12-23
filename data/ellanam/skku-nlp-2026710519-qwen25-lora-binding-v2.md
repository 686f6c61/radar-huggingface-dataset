# EllaNAM/skku-nlp-2026710519-qwen25-lora-binding-v2

## Resumen

`EllaNAM/skku-nlp-2026710519-qwen25-lora-binding-v2` es un adaptador LoRA (PEFT) en coreano sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`, publicado por el usuario EllaNAM. El adaptador se orienta a lo que su model card denomina "instruction-binding" en NLP coreano, con una ruta de corrección etiquetada como `target_binding` y el brazo de selección `M0`. El repositorio contiene únicamente los pesos del adaptador (0,6 GB), no el modelo completo.

Se trata de un experimento de ajuste fino muy acotado (40 pasos, learning rate 5e-6, batch efectivo 16) con LoRA de rango 64 y alpha 128 aplicado a las proyecciones q/k/v/o/gate/up/down. Su relevancia es limitada y de carácter investigador: no hay resultados de benchmarks, pipeline declarado ni documentación extensa, y el propio autor indica como siguiente paso mantener M0 y ampliar las familias de datos de corrección. Es un artefacto de iteración experimental más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base soporta cuantizacion estandar de Qwen2.5) |
| Idiomas soportados | Coreano (ko) segun la model card; el modelo base soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto no es un modelo completo, sino un adaptador LoRA de rango 64 y alpha 128 aplicado sobre las proyecciones q, k, v, o, gate, up y down del modelo base Qwen2.5-1.5B-Instruct, que es un transformer decoder-only de 1,5 mil millones de parametros. La libreria declarada es `peft` y el repositorio pesa 0,6 GB.

El entrenamiento se realizo durante 40 pasos con learning rate 5e-6, batch efectivo de 16 y loss calculada solo sobre la parte de completion (completion-only loss). La model card indica que las preguntas publicas y las de seleccion/final se excluyeron del loss de entrenamiento. La inferencia se describe con un system prompt fijo en coreano, decodificacion greedy en FP32 y `max_new_tokens` 128. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en coreano bajo un system prompt fijo, heredando las capacidades del modelo base Qwen2.5-1.5B-Instruct.
- Ajuste orientado a "instruction-binding" en coreano, segun la model card.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, no verificadas en el adaptador.
- Soporte de tool calling / function calling: heredado del modelo base Qwen2.5-1.5B-Instruct, no documentado especificamente para el adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado para el adaptador.
- Capacidades multilingues: la model card declara solo coreano (ko) para el adaptador.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Evaluacion experimental de instruction-binding en coreano: el adaptador sirve para reproducir el experimento M0 descrito por el autor y comparar la ruta `target_binding` frente a otras variantes.
- Investigacion academica sobre LoRA de bajo presupuesto: con 40 pasos y completion-only loss, es un caso de estudio de ajuste fino minimo sobre un modelo de 1,5B.
- Prototipado de asistentes en coreano con system prompt fijo: el adaptador puede cargarse sobre Qwen2.5-1.5B-Instruct para pruebas de seguimiento de instrucciones en ese idioma.
- Generacion de texto corto en coreano: la configuracion de inferencia documentada (greedy, FP32, max_new_tokens 128) encaja en tareas de respuesta breve y determinista.
- Base para ampliar familias de datos de correccion: el autor propone como siguiente paso extender los datos de correccion y reexperimentar, por lo que el adaptador sirve como punto de partida de esa linea.
- Reproducibilidad de experimentos de PEFT: el repositorio documenta hiperparametros concretos (r=64, alpha=128, lr 5e-6, batch 16) utiles para replicar el ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al cargar el adaptador sobre Qwen2.5-1.5B-Instruct en FP32 (configuracion documentada) se requiere aproximadamente el espacio del modelo base de 1,5B mas el adaptador de 0,6 GB.
- GPU recomendadas: no disponible; por tamano del modelo base, cabria en GPUs consumer de gama media-alta y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo base de 1,5B, aunque no se documenta en la informacion proporcionada.
- Opciones de despliegue: la model card solo documenta inferencia con PEFT en FP32 y decodificacion greedy; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| skku-nlp-2026710519-qwen25-lora-binding-v2 (este adaptador) | LoRA sobre base de 1,5B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (33 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct (modelo base) | 1,5B | No disponible en esta ficha | Benchmarks publicados por Qwen | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA en coreano sobre Qwen2.5 | No disponible | No disponible | No disponible | Variable | Hugging Face |

No se dispone de datos de benchmarks del adaptador para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de mejora frente al modelo base.
- Entrenamiento muy corto (40 pasos) y con un unico brazo de seleccion (M0), lo que limita la generalizacion.
- Idioma restringido a coreano segun la model card; el comportamiento en otros idiomas no esta documentado.
- Inferencia documentada solo con system prompt fijo en coreano, decodificacion greedy en FP32 y max_new_tokens 128; no se garantiza comportamiento fuera de esa configuracion.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador es un artefacto experimental sin garantias de calidad en produccion.
- El repositorio contiene solo el adaptador; es necesario descargar el modelo base Qwen2.5-1.5B-Instruct para su uso.
- Las preguntas publicas y de seleccion/final se excluyeron del loss, pero no se detalla la composicion del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/EllaNAM/skku-nlp-2026710519-qwen25-lora-binding-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
