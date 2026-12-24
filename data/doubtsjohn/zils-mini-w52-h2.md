# doubtsjohn/zils-mini-w52-h2

## Resumen

zils-mini-w52-h2 es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-4B, publicado por el usuario doubtsjohn en Hugging Face bajo licencia Apache-2.0. La model card lo describe como un "decision body" para Zils (`d3-mini`), es decir, un componente orientado a la toma de decisiones dentro de un sistema denominado Zils, aunque la informacion disponible no detalla la naturaleza exacta de ese sistema ni el proceso de entrenamiento empleado.

El modelo cuenta con aproximadamente 4.539 millones de parametros (4,54 mil millones) en pesos completos y un repositorio de 9,1 GB, lo que sugiere pesos en precision alta (probablemente bfloat16 o float32). Se distribuye en formato safetensors con codigo personalizado (`custom_code`), lo que implica que su carga requiere confiar en implementaciones proporcionadas por el autor.

Su relevancia es limitada por el momento: registra cero descargas y cero "likes" en el Hub, y la documentacion publicada es minima. Resulta util como referencia para quien necesite evaluar ajustes derivados de Qwen3.5-4B con proposito de decision, pero no hay evidencia publica de benchmarks ni de rendimiento que permita recomendarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | 4.539.265.536 (aproximadamente 4,54 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repositorio) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con `custom_code`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.5-4B, por lo que hereda la arquitectura transformer del modelo base de Qwen. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT supervisado. La model card solo indica que se trata de un "decision body" para Zils (`d3-mini`), sin especificar la tarea concreta de decision ni el formato de entrada y salida esperado.

El tag `custom_code` indica que el repositorio incluye codigo Python propio que debe ejecutarse para cargar el modelo (probablemente mediante `trust_remote_code=True`). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o mecanismos hibridos.

## Capacidades

- Generacion de texto: heredada del modelo base Qwen3.5-4B, aunque no se documenta su rendimiento tras el ajuste.
- Toma de decisiones: la model card lo describe como "decision body" para Zils (`d3-mini`), sin detallar el tipo de decisiones (clasificacion, enrutamiento, seleccion de acciones, etc.).
- Razonamiento y matematicas: no disponible de forma especifica; depende de las capacidades del base Qwen3.5-4B.
- Generacion de codigo: no disponible de forma especifica.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Evaluacion de ajustes sobre Qwen3.5-4B: el modelo sirve como referencia para investigadores que quieran comparar fine-tunes derivados del mismo base en tareas de decision, siempre que se disponga del codigo personalizado del repositorio.
- Prototipado de sistemas de enrutamiento o seleccion de acciones: si el "decision body" de Zils se emplea para elegir entre opciones, podria integrarse en pipelines de agentes como componente de decision, aunque requeriria validacion propia al no haber documentacion.
- Experimentacion academica con modelos de 4,5 mil millones de parametros: util para estudiar el efecto de fine-tunes especificos sobre el comportamiento de Qwen3.5-4B en tareas acotadas.
- Base para nuevos ajustes: al estar bajo Apache-2.0, puede reutilizarse como punto de partida para fine-tunes adicionales en dominios concretos.
- Inferencia local en entornos con recursos moderados: con 4,54 mil millones de parametros, es viable en GPU de consumo si se cuantiza, aunque no se publican pesos GGUF.
- Analisis de reproducibilidad: permite auditar el codigo personalizado incluido en el repositorio para entender como se implementa el componente de decision de Zils.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 4,54 mil millones de parametros, en bfloat16 se requeririan aproximadamente 9-10 GB de VRAM solo para pesos; en cuantizacion de 8 bits, unos 5-6 GB; en 4 bits, unos 3-4 GB.
- GPU recomendadas: no disponible. Por tamano, el modelo cabria en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080 en bfloat16, y en GPUs con 8 GB o menos si se cuantiza.
- Cabe en GPU de consumo: si, previsiblemente, en modelos con al menos 10-12 GB de VRAM en precision completa y en GPUs de 6-8 GB con cuantizacion.
- Opciones de despliegue: no se documentan. El uso de `custom_code` puede complicar la integracion con vLLM, TGI o llama.cpp, que normalmente requieren arquitecturas estandar o soporte explicito.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zils-mini-w52-h2 | 4,54 mil millones | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | aproximadamente 4 mil millones | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Otros fine-tunes de Qwen3.5-4B | variable | no disponible | no disponible | variable | Hugging Face |

La comparativa se limita al modelo base y a ajustes derivados, ya que no se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un fine-tune de Qwen3.5-4B, puede heredar los sesgos del modelo base, pero no se documentan.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni pruebas publicadas.
- Limitaciones de contexto o idioma: no disponibles; se desconoce la ventana de contexto efectiva y los idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion, siempre que se conserve el aviso de licencia y se indique si se han realizado cambios.
- Codigo personalizado: el tag `custom_code` implica ejecutar codigo del autor al cargar el modelo, lo que introduce un riesgo de seguridad y de mantenimiento; conviene auditar dicho codigo antes de usarlo en produccion.
- Documentacion insuficiente: la model card es minima y no describe el proposito exacto del "decision body", el formato de entrada/salida ni el proceso de entrenamiento.
- Sin validacion externa: cero descargas y cero "likes" en el Hub; no hay evidencia de uso en produccion ni de evaluaciones independientes.
- Fecha de creacion futura: los metadatos indican creacion en 2026-12-23, lo que puede reflejar una fecha configurada manualmente o un error de registro; conviene verificarlo antes de confiar en los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/doubtsjohn/zils-mini-w52-h2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
