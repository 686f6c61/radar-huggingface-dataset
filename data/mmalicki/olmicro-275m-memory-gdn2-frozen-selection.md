# mmalicki/olmicro-275m-memory-gdn2-frozen-selection

## Resumen

Olmicro-275m-memory-gdn2-frozen-selection es un checkpoint de ajuste fino derivado de mmalicki/olmicro-275m-memory-gdn2-long, un modelo de generacion de texto de 275 millones de parametros publicado por el usuario mmalicki. La particularidad de esta variante es que solo la capa 5 de atencion lineal (linear attention) es entrenable; el resto de parametros, incluidas las embeddings y la cabeza del protocolo, permanecen congelados durante el entrenamiento. Se trata por tanto de un experimento de seleccion de memoria natural en el que se aisla el efecto de una unica capa sobre el comportamiento del modelo padre.

El modelo se distribuye en formato transformers con pesos compatibles con la libreria Hugging Face y bajo licencia Apache 2.0. Su tamano de repositorio es de aproximadamente 0,3 GB, coherente con un checkpoint de 275M en precision estandar. No se dispone de informacion sobre idiomas soportados, datos de entrenamiento ni resultados de benchmarks en la informacion proporcionada, por lo que esta ficha se limita a documentar los datos verificables y marca explicitamente los huecos.

Su relevancia actual es acotada: se trata de un artefacto de investigacion de un autor individual, con cero descargas y cero likes en el momento de la consulta, orientado a estudiar el papel de una capa concreta de atencion lineal en un modelo de memoria extendida, mas que a un despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atencion lineal (linear attention, GDN2); solo la capa 5 es entrenable en este checkpoint |
| Parametros totales | 275 millones (segun el identificador del modelo) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato transformers; repo de 0,3 GB) |
| Modelo base | mmalicki/olmicro-275m-memory-gdn2-long (revision 3eca1a9135052d46bc78e3f3281dae3361a5cc5b) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Olmicro, que emplea atencion lineal en lugar de atencion completa en determinadas capas, una tecnica que reduce el coste computacional y de memoria del contexto largo. En esta variante concreta, el entrenamiento se restringe a la capa 5 de atencion lineal: todos los demas parametros, incluidos los embeddings y la cabeza del protocolo, estan congelados. El autor indica que la revision padre exacta es 3eca1a9135052d46bc78e3f3281dae3361a5cc5b y que la posicion de la etapa 5 es 199998316, lo que sugiere un entrenamiento por etapas con un numero elevado de pasos o posiciones procesadas.

El repositorio proporciona dos artefactos: un fichero solo de modulo, aplicable sobre la revision padre exacta, y un checkpoint completo autocontenido. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones adicionales como decodificacion especulativa. El nombre del modelo ("memory-gdn2-frozen-selection") sugiere que el objetivo del experimento es evaluar la seleccion de memoria natural congelando todo salvo una capa, pero esta interpretacion no esta confirmada por datos adicionales en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva (pipeline text-generation).
- Razonamiento y generacion de codigo: no disponible, no hay evidencia en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el modelo no declara idiomas soportados.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponible.
- Memoria de contexto extendida: el nombre del modelo base ("memory-gdn2-long") sugiere entrenamiento para contextos largos mediante atencion lineal, pero no se especifica la longitud concreta.

## Casos de uso

- Investigacion sobre atencion lineal: el checkpoint permite estudiar el efecto aislado de la capa 5 de atencion lineal comparando su comportamiento con el modelo padre completo, gracias a que el resto de parametros esta congelado.
- Analisis de seleccion de memoria: el nombre del checkpoint indica un experimento de seleccion de memoria natural; puede usarse como punto de partida para reproducir o extender dicho analisis sobre la revision padre 3eca1a9135052d46bc78e3f3281dae3361a5cc5b.
- Aplicacion de modulo sobre el modelo padre: el fichero solo de modulo puede aplicarse sobre la revision padre exacta para integrar la capa 5 entrenada sin cargar el checkpoint completo, util en pipelines de evaluacion comparativa.
- Generacion de texto experimental en entornos de laboratorio: con 275M de parametros y 0,3 GB de pesos, el modelo cabe en GPU de consumo y sirve para prototipado rapido de tecnicas de atencion lineal.
- Ablacion controlada de capas: al mantener congelado todo salvo una capa, es adecuado para disenar experimentos de ablacion que midan la contribucion de la capa 5 frente a las demas.
- Docencia y formacion: como ejemplo didactico de ajuste fino parcial (frozen selection) en modelos transformers pequenos con licencia permisiva Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en FP16 para 275M de parametros, mas el overhead de activaciones y contexto; en cuantizacion de 8 bits rondaria 0,3 GB y en 4 bits unos 0,15 GB (estimaciones a partir del tamano, no datos publicados).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el modelo es pequeno y no requiere GPUs de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, incluso iGPU con suficiente memoria compartida).
- Opciones de despliegue: transformers (formato nativo del repo); vLLM, llama.cpp, Ollama o TGI no estan confirmados para este checkpoint concreto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mmalicki/olmicro-275m-memory-gdn2-frozen-selection | 275M | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| mmalicki/olmicro-275m-memory-gdn2-long (modelo base) | 275M | no disponible | Apache 2.0 (segun el base_model) | Hugging Face |
| Modelos de ~275M de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables verificados en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay documentacion sobre sesgos del modelo.
- Riesgo de alucinacion: no evaluado; al ser un modelo de 275M sin benchmarks publicados, el riesgo de generacion incorrecta es presumiblemente alto en tareas complejas.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada y los idiomas soportados no se declaran.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, con obligacion de mantener el aviso de licencia y la atribucion.
- Caveat de produccion: es un checkpoint de investigacion con cero descargas y cero likes; solo una capa es entrenable, lo que lo hace inadecuado como modelo generalista de produccion sin evaluacion previa.
- Dependencia de revision: el fichero solo de modulo solo es aplicable sobre la revision padre exacta 3eca1a9135052d46bc78e3f3281dae3361a5cc5b; aplicar sobre otra revision puede producir resultados incorrectos.
- Ausencia de datos de entrenamiento: no se documentan tokens, dataset ni metodo de alineacion, lo que impide auditar su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmalicki/olmicro-275m-memory-gdn2-frozen-selection
- Modelo base: https://huggingface.co/mmalicki/olmicro-275m-memory-gdn2-long
- Revision padre citada: 3eca1a9135052d46bc78e3f3281dae3361a5cc5b (en el repositorio del modelo base)
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
