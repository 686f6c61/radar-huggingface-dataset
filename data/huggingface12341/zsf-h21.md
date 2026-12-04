# huggingface12341/zsf-h21

## Resumen

zsf-h21 es un modelo de lenguaje de 8.390 millones de parametros publicado por el usuario huggingface12341 bajo licencia Apache-2.0. No se trata de un entrenamiento desde cero, sino de un merge de pesos por interpolacion lineal (task arithmetic) construido sobre tres modelos base: jwcwn/zl-flash-body-1, 1lock/zils-flash-3006 y tattrongvu/Jeffan-9B-1211, todos ellos derivados a su vez del modelo padre Qwen/Qwen3.5-9B. El autor lo etiqueta como "decision-model" dentro de un pool denominado "Zils subnet 127 d3-flash".

La receta declarada en la model card es una interpolacion lineal: se parte de una "soup" (media uniforme de zl-flash-body-1 y zils-flash-3006) y se le suma 0,5 veces el task vector calculado como (Jeffan-9B-1211 - Qwen3.5-9B) sobre los pesos de lenguaje, manteniendo la torre de vision del modelo base. El resultado es un checkpoint de la familia Qwen3.5-9B con un desplazamiento de comportamiento hacia el modelo Jeffan-9B-1211.

El modelo es relevante como ejemplo de merge comunitario de bajo coste: no requiere entrenamiento adicional y hereda las capacidades del backbone Qwen3.5-9B. Sin embargo, la informacion publicada es minima (sin pipeline declarado, sin idiomas, sin benchmarks ni model card detallada), por lo que su evaluacion practica exige pruebas propias. El repositorio ocupa 16,8 GB en safetensors y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B, merge de pesos) |
| Parametros totales | 8.392.695.024 (~8,39 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo no se entrena: se obtiene por merge de pesos. La receta es una interpolacion lineal del tipo task arithmetic. Se calcula primero una "soup" como media uniforme de jwcwn/zl-flash-body-1 y 1lock/zils-flash-3006. Despues se aplica la suma: soup + 0,5 x (Jeffan-9B-1211 - Qwen3.5-9B), donde el termino entre parentesis es el task vector del modelo Jeffan respecto al backbone Qwen3.5-9B. El desplazamiento se aplica solo a los pesos de lenguaje; la torre de vision se conserva del modelo base.

Al heredar la topologia de Qwen3.5-9B, la arquitectura subyacente es un transformer decoder-only con aproximadamente 8,4 mil millones de parametros. No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre fases de RLHF o DPO, ya que el merge no incorpora entrenamiento propio. Tampoco se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa u otras) mas alla de las que pueda aportar el backbone original.

## Capacidades

- Generacion de texto y razonamiento general, heredados del backbone Qwen3.5-9B.
- Procesamiento de vision: la torre de vision del modelo base se mantiene intacta, por lo que el checkpoint conserva capacidad multimodal de entrada de imagen.
- Generacion de codigo y matematicas, en la medida en que lo soporte el modelo padre.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; depende de la plantilla de chat y del tokenizador heredados, no documentados en el repo.
- Razonamiento multi-paso y uso como agente: no confirmado explicitamente.
- Capacidades multilingues: no disponibles; no se declara lista de idiomas.
- Modo de razonamiento explicito (etiquetas think): no confirmado en la informacion disponible.

## Casos de uso

- Experimentacion con merges de modelos: el checkpoint sirve para estudiar el efecto de task vectors y soups sobre un backbone Qwen3.5-9B, comparando su comportamiento con el del modelo padre y con Jeffan-9B-1211.
- Evaluacion comparativa interna: util como variante adicional en un banco de pruebas propio para medir deriva de comportamiento respecto al base tras aplicar un task vector con coeficiente 0,5.
- Prototipado de asistentes multimodales: al conservar la torre de vision, puede emplearse en tareas de descripcion de imagenes o respuesta a preguntas visuales, siempre que se valide su calidad empiricamente.
- Generacion de texto en entornos de investigacion: con licencia Apache-2.0, es apto para experimentos academicos sin restricciones de uso comercial.
- Fine-tuning posterior: al ser un checkpoint transformers en safetensors, puede servir como punto de partida para ajuste supervisado o LoRA en dominios concretos.
- Despliegue en infraestructura propia: al tener ~8,4 mil millones de parametros, cabe en GPUs de gama alta consumer con cuantizacion, lo que permite pruebas locales de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- Cuantizacion a 8 bits: alrededor de 8-9 GB de pesos, viable en GPUs de 12-16 GB.
- Cuantizacion a 4 bits: alrededor de 4-5 GB de pesos, viable en GPUs consumer de 8 GB o mas, segun longitud de contexto.
- GPUs recomendadas: A100 40/80 GB, H100 para servicio de alta concurrencia; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090, RTX 4080 y similares con cuantizacion.
- Cabe en GPU consumer: si, con cuantizacion (RTX 3060 12 GB, RTX 4070, RTX 4090, etc.).
- Opciones de despliegue: transformers, vLLM, TGI y llama.cpp/Ollama previa conversion a GGUF (no se publican GGUF en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| zsf-h21 | ~8,39 mil M | no disponible | Apache-2.0 | Merge comunitario sobre Qwen3.5-9B; sin benchmarks |
| Qwen/Qwen3.5-9B | ~9 mil M (backbone declarado) | no disponible | no disponible en la informacion | Modelo padre del merge |
| tattrongvu/Jeffan-9B-1211 | ~9 mil M (inferido del nombre) | no disponible | Apache-2.0 (segun la card) | Fuente del task vector aplicado |
| jwcwn/zl-flash-body-1 | no disponible | no disponible | Apache-2.0 (segun la card) | Componente de la soup base |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el merge mejore o degrade las capacidades del backbone; requiere evaluacion propia.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de esta escala; el merge no incorpora alineacion adicional documentada.
- Sesgos: no documentados; se heredan los del backbone Qwen3.5-9B y los de los modelos fuente del merge.
- Idiomas: la lista de idiomas no esta declarada, por lo que el soporte multilingue es incierto.
- Contexto: la longitud de contexto no se especifica en el repo; no asumir la del modelo padre sin verificacion.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar el fichero NOTICE y las licencias de los tres modelos fuente antes de desplegar en produccion.
- Procedencia y mantenimiento: el autor publica bajo un identificador generico, sin descargas ni likes; no hay garantia de soporte, actualizaciones ni documentacion adicional.
- Compatibilidad de plantilla de chat y tokenizador: no documentada; puede diferir del backbone y afectar a tool calling o formato de conversacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huggingface12341/zsf-h21
- Modelo base 1: https://huggingface.co/jwcwn/zl-flash-body-1
- Modelo base 2: https://huggingface.co/1lock/zils-flash-3006
- Modelo base 3: https://huggingface.co/tattrongvu/Jeffan-9B-1211
- Modelo padre: https://huggingface.co/Qwen/Qwen3.5-9B
