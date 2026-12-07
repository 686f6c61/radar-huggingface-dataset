# dryson/zet-1

## Resumen

zet-1 es un ajuste fino (fine-tune) del modelo `MinimaLabs/KLM-1.6-Chat` desarrollado por el usuario dryson, orientado especificamente a la revision de codigo Python. Dado un fragmento de codigo, el modelo esta entrenado para explicar que defectos contiene y a continuacion mostrar una implementacion corregida. Se trata de un checkpoint experimental, no de un modelo destinado a produccion.

El modelo base es un transformer hibrido de 98,9 millones de parametros que combina Gated DeltaNet-2 con atencion clasica, y requiere `trust_remote_code=True` para cargarse. El ajuste fino se realizo sobre un subconjunto equilibrado del dataset `dryson/zet-1-data`, que empareja codigo incorrecto con su version corregida y explicaciones bilingues; para el entrenamiento solo se usaron los campos de explicacion en ingles.

La relevancia de este modelo es limitada y fundamentalmente academica: sirve como ejemplo de ajuste fino de bajo coste (una sola GPU T4, 30 pasos, 141 ejemplos) sobre un modelo pequeno, y como caso de estudio de sobreajuste severo. No es una herramienta recomendable para revision de codigo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Gated DeltaNet-2 + atencion |
| Parametros totales | 98.975.308 (~98,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con max. 256 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `MinimaLabs/KLM-1.6-Chat`: un transformer hibrido que combina capas Gated DeltaNet-2 (un mecanismo de estado recurrente lineal) con capas de atencion convencional. La implementacion requiere codigo personalizado (`modeling_klm.py`) y la bandera `trust_remote_code=True`. El ajuste fino se aplico sobre 141 ejemplos tras filtrar por longitud de tokens, durante 30 pasos con AdamW, learning rate 1e-5, batch size 1 y longitud maxima de secuencia de 256 tokens, en una unica NVIDIA T4 de 16 GB con pesos en fp32 y autocast fp16 con GradScaler. La perdida de entrenamiento descendio de 0,63 a 0,44 y finalmente a 0,03.

Cada ejemplo se formateo con la plantilla de chat del modelo con `enable_thinking=False`: un mensaje de sistema que define al modelo como revisor preciso de Python, un mensaje de usuario con la tarea y el codigo a revisar, y un mensaje de asistente con la explicacion del defecto seguida del codigo corregido. Los tokens del prompt se enmascararon en la perdida. Un entrenamiento mas largo (70 pasos, LR 2e-5) provoco sobreajuste grave y generacion de codigo degenerado, por lo que se selecciono el checkpoint de 30 pasos. El corpus de entrenamiento se construyo a partir de diez patrones curados expandidos parametricamente, lo que limita la diversidad semantica.

## Capacidades

- Generacion de texto conversacional en formato chat multi-turno.
- Revision de codigo Python: identificacion de defectos y propuesta de implementacion corregida.
- Explicacion de errores en estilo de revision de codigo (mejor en el estilo que en la correccion real).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no, solo ingles.
- Capacidad especial: modo thinking desactivable mediante `enable_thinking=False` en la plantilla de chat (etiquetas think gestionadas por la plantilla del base).

## Casos de uso

- Experimentacion academica con ajuste fino de bajo coste: sirve para estudiar como un modelo de ~99 M de parametros se adapta a una tarea concreta con muy pocos ejemplos, y para reproducir el sobreajuste documentado por el autor.
- Prototipado de asistentes de revision de codigo en entornos de investigacion: el modelo puede generar explicaciones con el formato esperado (defecto + correccion) para validar pipelines de evaluacion antes de usar modelos mayores.
- Generacion de datos sinteticos de revision de codigo: sus salidas pueden servir como ejemplos negativos o de baja calidad en tareas de filtrado y evaluacion de modelos de revision.
- Demostracion de plantillas de chat y enmascaramiento de perdida: util como referencia tecnica de como formatear ejemplos de revision de codigo con `apply_chat_template` y `enable_thinking=False`.
- Pruebas de integracion con `transformers` y `trust_remote_code`: permite validar la carga de arquitecturas hibridas personalizadas en entornos controlados.
- Evaluacion de robustez ante alucinacion: caso de estudio para medir como un modelo sobreajustado mezcla explicaciones de distintos ejemplos y confunde el estilo con la correccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 (98,9 M de parametros), inferior a 1 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizo en una NVIDIA T4 de 16 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU para inferencia.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; no se documentan soportes para vLLM, llama.cpp, Ollama o TGI, y la arquitectura hibrida personalizada probablemente requiera adaptaciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| dryson/zet-1 | ~98,9 M | no disponible (entrenado a 256 tokens) | Apache-2.0 | Revision de codigo Python (experimental) |
| MinimaLabs/KLM-1.6-Chat | ~98,9 M | no disponible | Apache-2.0 | Chat general (modelo base) |
| Qwen2.5-Coder-0.5B | ~494 M | 32 768 tokens | Apache-2.0 | Codigo y revision en multiples lenguajes |
| CodeLlama-7B | ~6,7 B | 16 384 tokens | Llama 2 | Codigo general |

La comparacion con alternativas de la misma categoria (modelos pequenos orientados a codigo) muestra que zet-1 tiene un tamano mucho menor y una especializacion muy estrecha, con un corpus de entrenamiento limitado a diez patrones. No se dispone de datos de rendimiento comparativos.

## Limitaciones y advertencias

- Sobreajuste severo: entrenado con solo ~141 ejemplos durante 30 pasos; puede mezclar con confianza explicaciones de distintos ejemplos.
- Mejor en reconocer el estilo de una revision de codigo que en producir codigo correcto de forma fiable.
- Diversidad semantica limitada: el corpus se construye a partir de diez patrones curados expandidos parametricamente.
- Solo Python y solo ingles.
- Los ejemplos de ciberseguridad del dataset original son unicamente defensivos.
- Para reentrenar es necesario parchear `AttnResSources` en `modeling_klm.py`, ya que la implementacion original usa escrituras en buffers in-place que rompen el autograd; el parche esta en `train_klm_manual.py` del repositorio del dataset.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar `modeling_klm.py` antes de usarlo en produccion.
- Licencia Apache-2.0 heredada del modelo base, permisiva para uso comercial, aunque el propio autor lo califica como checkpoint experimental no apto para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dryson/zet-1
- Dataset de entrenamiento: https://huggingface.co/datasets/dryson/zet-1-data
- Modelo base: https://huggingface.co/MinimaLabs/KLM-1.6-Chat
