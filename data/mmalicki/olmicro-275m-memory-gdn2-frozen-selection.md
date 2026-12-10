# mmalicki/olmicro-275m-memory-gdn2-frozen-selection

## Resumen

Olmicro-275m-memory-gdn2-frozen-selection es un checkpoint de ajuste fino derivado de mmalicki/olmicro-275m-memory-gdn2-long, un modelo de generacion de texto de aproximadamente 275 millones de parametros publicado por el autor independiente mmalicki bajo licencia Apache 2.0. El modelo pertenece a la familia Olmicro, una linea de modelos pequenos orientados a experimentacion con arquitecturas hibridas de atencion y mecanismos de memoria, y se distribuye a traves de Hugging Face con la libreria transformers.

La caracteristica definitoria de esta revision es su regimen de entrenamiento selectivo: unicamente la capa 5 de atencion lineal es entrenable, mientras que el resto de parametros, incluidos los embeddings y la cabeza de protocolo, permanecen congelados respecto al modelo padre en la revision 3eca1a9135052d46bc78e3f3281dae3361a5cc5b. El autor indica que el fichero de solo modulo puede aplicarse exactamente sobre ese padre, y que el checkpoint completo es autocontenido. El ajuste se realizo sobre 30 016 288 posiciones de la etapa 5.

Por su tamano y su enfoque experimental, el modelo no compite con los grandes modelos de proposito general, sino que sirve como banco de pruebas para investigar como afecta el ajuste congelado de una unica capa de atencion lineal a las capacidades de memoria y seleccion de contexto. La informacion publica disponible es muy limitada: no se detallan idiomas, datos de entrenamiento ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal (capa 5) y mecanismos de memoria; detalles completos no disponibles |
| Parametros totales | Aproximadamente 275 millones (segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 0.0 GB; se menciona un fichero de solo modulo y un checkpoint completo) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del padre, mmalicki/olmicro-275m-memory-gdn2-long, que combina capas de atencion con una capa de atencion lineal (la capa 5) y algun mecanismo de memoria denotado como GDN2. No se dispone de documentacion publica sobre el numero de capas totales, la dimension oculta, el vocabulario ni la composicion del dataset de preentrenamiento del modelo base.

El ajuste de esta revision es deliberadamente restrictivo: solo se actualizan los pesos de la capa 5 de atencion lineal, mientras que todos los demas parametros, incluidos los embeddings y la cabeza de protocolo, quedan congelados. El entrenamiento cubre 30 016 288 posiciones de la etapa 5, un dato que sugiere un ajuste de duracion moderada orientado a especializar el mecanismo de memoria sin alterar el resto de la red. No se documenta si hubo RLHF, DPO ni que composicion de datos se utilizo. El checkpoint se publica en dos variantes: un fichero de solo modulo aplicable sobre la revision exacta del padre y un checkpoint completo autocontenido.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base de 275 millones de parametros.
- Mecanismo de memoria y seleccion de contexto a traves de la capa 5 de atencion lineal ajustada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles.
- No se documentan modos especiales como thinking, vision o audio.

## Casos de uso

- Investigacion sobre ajuste selectivo: el modelo permite estudiar como afecta entrenar una unica capa de atencion lineal con el resto de la red congelada, comparando el checkpoint resultante con el padre para aislar el efecto de esa capa.
- Experimentos de memoria en contextos largos: al estar orientado a mecanismos de memoria, sirve para probar la retencion de informacion a lo largo de secuencias en entornos controlados de laboratorio.
- Reproduccion de resultados: el autor proporciona la revision exacta del padre y un fichero de solo modulo, lo que facilita reproducir el ajuste y verificar la aplicacion del delta de pesos.
- Prototipado de bajo coste: con 275 millones de parametros, el modelo puede ejecutarse en hardware modesto para pruebas de concepto de generacion de texto sin requisitos de GPU de gama alta.
- Docencia y formacion: su tamano reducido y su licencia permisiva lo hacen util en cursos sobre transformers, atencion lineal y tecnicas de congelacion de capas.
- Base para nuevos ajustes: al ser Apache 2.0 y autocontenido, puede servir como punto de partida para otros experimentos de fine-tuning sobre la capa de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano (275 millones de parametros), en FP16 requeriria aproximadamente 0,6 GB solo para pesos, y en cuantizacion de 8 bits alrededor de 0,3 GB, sin contar activaciones ni cache KV.
- GPU recomendadas: no disponibles; por tamano cabria en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: previsiblemente si, dada la escala del modelo, aunque no hay confirmacion oficial.
- Opciones de despliegue: transformers (libreria declarada); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mmalicki/olmicro-275m-memory-gdn2-frozen-selection | ~275 M | No disponible | Apache 2.0 | Hugging Face |
| mmalicki/olmicro-275m-memory-gdn2-long (padre) | ~275 M | No disponible | No disponible en la informacion | Hugging Face |
| Otros modelos de ~275 M de la familia Olmicro | ~275 M | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Informacion publica muy escasa: no hay model card detallada, datos de entrenamiento, idiomas ni evaluaciones.
- Riesgo de alucinacion elevado por el tamano reducido del modelo y la falta de ajuste por preferencias documentado.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no es posible evaluar sesgos de genero, raza o idioma.
- Limitaciones de contexto e idioma no disponibles.
- Licencia Apache 2.0 permisiva para uso comercial, pero sin garantias del autor sobre calidad o idoneidad.
- El ajuste congelado de una sola capa limita la magnitud del cambio respecto al padre; no debe esperarse una mejora general de capacidades.
- El repositorio figura con 0.0 GB, lo que puede indicar que los pesos no estan subidos o que la medicion no se ha actualizado; conviene verificar la integridad de los ficheros antes de usarlo en produccion.
- No hay evidencia de que el modelo sea adecuado para tareas de produccion reales; su uso previsto es experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmalicki/olmicro-275m-memory-gdn2-frozen-selection
- Modelo base: https://huggingface.co/mmalicki/olmicro-275m-memory-gdn2-long
- Revision del padre citada: 3eca1a9135052d46bc78e3f3281dae3361a5cc5b
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web.
