# dimpablo/oldcn

## Resumen

oldcn es un modelo de lenguaje publicado por el usuario dimpablo en Hugging Face, con identificador `dimpablo/oldcn`. Segun los metadatos del Hub, los pesos suman 300.176.768 parametros (aproximadamente 300 millones) y el repositorio ocupa 7,2 GB, lo que sugiere pesos almacenados en precision alta (por ejemplo, fp32) en formato safetensors. La etiqueta `mt5` apunta a que el modelo parte de la familia mT5 de Google, un transformer encoder-decoder multilingue, aunque la model card no lo confirma de forma explicita.

La model card publicada es practicamente un aviso de licencia: no incluye descripcion del entrenamiento, datos utilizados, capacidades ni resultados de evaluacion. El modelo se distribuye bajo Business Source License 1.1 (BUSL-1.1), con cambio previsto a Apache-2.0 el 27 de diciembre de 2030.

Su relevancia practica es limitada: el repositorio tiene 3 descargas y 0 likes en el momento de la consulta, no declara pipeline ni idiomas soportados, y no aporta documentacion tecnica que permita evaluar su calidad. Se trata, por tanto, de un modelo de uso experimental o de nicho, no de una opcion contrastada para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la model card; la etiqueta del Hub indica `mt5` (probable familia mT5, encoder-decoder) |
| Parametros totales | 300.176.768 (metadatos del Hub) |
| Parametros activos | No aplica (no hay indicios de arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (sin campo de idiomas en el Hub) |
| Licencia | Business Source License 1.1 (BUSL-1.1), cambio a Apache-2.0 el 2030-12-27 |
| Formato de pesos | safetensors (el Hub tambien etiqueta tensorboard) |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura concreta, el numero de capas, la dimension del modelo, el vocabulario ni la longitud de contexto. La unica pista es la etiqueta `mt5` del Hub, que sugiere que el modelo deriva de mT5, un transformer encoder-decoder con atencion completa y preentrenamiento tipo span-corruption sobre texto multilingue. Sin embargo, la model card no lo confirma ni detalla si se ha realizado fine-tuning, que tarea resuelve o con que datos.

Tampoco se documentan innovaciones tecnicas, tecnicas de alineacion (RLHF, DPO), numero de tokens de entrenamiento, composicion del dataset ni el uso de decodificacion especulativa. La ausencia de esta informacion impide evaluar la calidad y la trazabilidad del modelo.

## Capacidades

- No se han documentado capacidades en la model card.
- No hay confirmacion de soporte de generacion de texto, razonamiento, codigo o matematicas.
- No hay confirmacion de tool calling ni function calling.
- No hay confirmacion de soporte para agentes o razonamiento multi-paso.
- No hay confirmacion de capacidades multilingues, pese a la etiqueta `mt5`.
- No hay confirmacion de modos especiales (thinking, vision, audio).

## Casos de uso

Dado que la model card no describe ninguna capacidad ni resultado, los casos de uso solo pueden formularse como hipotesis basadas en la etiqueta `mt5` (encoder-decoder multilingue) y en el tamano de 300 millones de parametros. Deben validarse empíricamente antes de cualquier uso real.

- Experimentacion academica con modelos encoder-decoder pequenos: el tamano (300 M) permite cargar el modelo en una unica GPU consumer para estudiar comportamiento de mT5 fine-tuneado o incorporarlo como baseline en comparativas.
- Prototipado de tareas de generacion condicionada (resumen, traduccion o correccion) en entornos de investigacion, siempre que se valide con datos propios la calidad del modelo.
- Evaluacion de licencias: el modelo sirve como caso de estudio de BUSL-1.1 con cambio programado a Apache-2.0, util para equipos juridicos y de compliance que analizan modelos con licencias no estandar.
- Reproduccion de experiments: al incluir safetensors y logs de tensorboard, el repositorio permite reproducir el entrenamiento en entornos controlados.
- Fine-tuning sobre dominio especifico: si el modelo es realmente un mT5 base, podria usarse como punto de partida para ajustes supervisados en tareas concretas, aunque no habria garantia de calidad sin evaluacion previa.
- Docencia: su tamano modulo y la simplicidad de despliegue lo hacen apto como ejemplo didactico de carga de modelos desde el Hub y trabajo con licencias restrictivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible oficialmente. Como referencia orientativa, un modelo de 300 M de parametros ocupa aproximadamente 1,2 GB en fp32, 0,6 GB en fp16/bf16 y entre 0,2 y 0,4 GB en cuantizacion de 8 o 4 bits, solo contando pesos.
- GPU recomendadas: no disponible. Cualquier GPU consumer con al menos 4 GB de VRAM deberia poder cargar el modelo en fp16; una RTX 3060, RTX 4070 o superior es suficiente para pruebas.
- Cabe en GPU consumer: si, segun el calculo de pesos anterior, aunque no hay confirmacion oficial.
- Opciones de despliegue: el repositorio contiene safetensors, por lo que es compatible con bibliotecas de transformers si la arquitectura es mT5. No hay confirmacion de compatibilidad con vLLM, llama.cpp, Ollama o TGI, ni versiones GGUF publicadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

La ausencia de benchmarks y de informacion sobre tarea concreta impide una comparativa de rendimiento fiable. A modo orientativo, se compara con mT5 base, el modelo del que probablemente deriva.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|
| dimpablo/oldcn | ~300 M | No disponible | BUSL-1.1 (a Apache-2.0 en 2030) | Hub, 3 descargas | No disponible |
| google/mt5-base | ~580 M | 512 tokens (configuracion estandar mT5) | Apache-2.0 | Hub, ampliamente usado | Documentado en el paper de mT5 |
| google/mt5-small | ~300 M | 512 tokens (configuracion estandar mT5) | Apache-2.0 | Hub, ampliamente usado | Documentado en el paper de mT5 |

La comparativa muestra que, si el modelo realmente es un mT5 de 300 M, sus dimensiones coinciden con mT5-small, pero la falta de evaluacion, de documentacion y la licencia restrictiva lo hacen menos recomendable que la version oficial de Google.

## Limitaciones y advertencias

- No hay informacion sobre sesgos, datos de entrenamiento ni filtros de seguridad.
- Riesgo de alucinacion no cuantificado; sin benchmarks ni evaluaciones humanas.
- No se declaran idiomas soportados, por lo que no puede asumirse un rendimiento multilingue correcto.
- Longitud de contexto desconocida; no se puede planificar el uso en tareas de contexto largo.
- Licencia BUSL-1.1: restringe el uso comercial en produccion hasta el 27 de diciembre de 2030, cuando pasa a Apache-2.0. Es imprescindible revisar el archivo LICENSE del repositorio antes de cualquier uso comercial.
- Numero de descargas y likes muy bajo (3 y 0 respectivamente), sin señales de adopcion ni mantenimiento por parte de la comunidad.
- El autor no ha publicado pipeline ni documentacion tecnica; el uso en produccion requiere validacion propia y asumir el riesgo de que el modelo no cumpla los requisitos.
- El contacto del autor se publica como Telegram y email en la model card; no hay garantias de soporte.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/dimpablo/oldcn
- Contacto del autor indicado en la model card (Telegram): https://t.me/pigeondoves
- Contacto del autor indicado en la model card (email): mailto:dimpablo@yandex.ru
