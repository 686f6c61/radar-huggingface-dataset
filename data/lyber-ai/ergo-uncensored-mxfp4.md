# lyber-ai/Ergo-UNCENSORED-MXFP4

## Resumen

Ergo-UNCENSORED-MXFP4 es una cuantizacion en formato MXFP4 (Microscaling FP4, 4 bits por elemento con escalas compartidas) del modelo base Amazon-FMR/Ergo, publicada por el usuario lyber-ai en Hugging Face. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts con 1,1 billones de parametros totales, orientado a generacion de texto, razonamiento, codigo, tool calling y flujos agenticos. La ficha del repositorio lo etiqueta como "uncensored", lo que indica que el autor ha aplicado un proceso de fine-tuning o ablacion para reducir los rechazos y el filtrado de contenido respecto al modelo original.

El modelo base Ergo procede del laboratorio Amazon-FMR y se distribuye bajo la licencia propietaria "amazon-ergo-open-weight-license", no bajo una licencia open source estandar. La cuantizacion MXFP4 reduce el peso en disco y la huella de memoria respecto a los pesos originales, con un repositorio de 632,5 GB que sigue requiriendo infraestructura de clase servidor para su despliegue.

La relevancia de esta publicacion es doble: por un lado, demuestra la viabilidad de cuantizar modelos de escala billonaria a 4 bits con escalas microscaladas (formato estandarizado por el OCP MX); por otro, la etiqueta "uncensored" y el acceso restringido (gated) plantean consideraciones importantes de gobernanza y cumplimiento que el desarrollador debe evaluar antes de usarlo en produccion. El modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer; etiquetas del repo: moe, dspark, speculative-decoding |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (4 bits, microscaling); repo etiquetado como 8-bit en metadatos |
| Idiomas soportados | ingles (en) |
| Licencia | amazon-ergo-open-weight-license (licencia propietaria de pesos abiertos de Amazon) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base Amazon-FMR/Ergo es un transformer con arquitectura Mixture-of-Experts, a juzgar por la etiqueta "moe" del repositorio y por el descomunal numero de parametros totales (1,1 billones) frente a un uso practico que solo es viable si se activa una fraccion de ellos por token. Las etiquetas "dspark" y "speculative-decoding" sugieren que el modelo incorpora o esta preparado para decodificacion especulativa, una tecnica que acelera la generacion usando un modelo borrador pequeno que propone tokens verificados por el modelo grande.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o similar en el modelo base. La cuantizacion MXFP4 la ha realizado el publicador lyber-ai, no Amazon; el proceso de "uncensoring" tambien es atribuible a ese publicador y no se detalla su metodologia (ablacion de direcciones de rechazo, fine-tuning con datos sin filtro, etc.). El formato MXFP4 asocia a cada bloque de valores una escala compartida de tipo E8M0, lo que permite representar pesos de 4 bits con mayor rango dinamico que un FP4 ingenuo.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento (etiqueta "reasoning" en el repositorio).
- Generacion y asistencia en codigo (etiqueta "coding").
- Tool calling / function calling (etiqueta "tool-calling").
- Flujos agenticos y razonamiento multi-paso (etiqueta "agentic").
- Decodificacion especulativa para acelerar la inferencia (etiqueta "speculative-decoding").
- Comportamiento "uncensored": menor tendencia a rechazar peticiones, segun la denominacion del publicador.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Asistencia conversacional de dominio general en ingles: el modelo puede mantener dialogos multi-turno; conviene verificar la ventana de contexto real antes de disenar la aplicacion, ya que no esta publicada.
- Generacion de codigo en pipelines de desarrollo: la etiqueta "coding" y el soporte de tool calling permiten integrarlo en asistentes de IDE o revision de parches, siempre que la infraestructura soporte el coste de un modelo de 1,1 billones de parametros.
- Agentes autonomos con llamadas a herramientas: el soporte de function calling y razonamiento multi-paso lo hace candidato para orquestacion de tareas con APIs externas, aunque la latencia de un MoE de este tamano exige planificacion cuidadosa.
- Investigacion sobre cuantizacion extrema: el formato MXFP4 sobre un modelo billonario es un caso de estudio util para medir la degradacion de calidad a 4 bits en tareas de razonamiento y codigo.
- Experimentacion con decodificacion especulativa: las etiquetas del repositorio apuntan a soporte de esta tecnica, lo que permite evaluar ganancias de throughput en entornos de investigacion.
- Evaluacion de seguridad y alineamiento: al ser una variante "uncensored", sirve como referencia para estudiar diferencias de comportamiento respecto al modelo base en pruebas de rechazo y contenido sensible.
- Despliegue en entornos controlados con acceso restringido: el caracter gated del repositorio encaja con organizaciones que necesitan trazabilidad sobre quien descarga y usa los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 1,1 billones de parametros en MXFP4 (4 bits por peso mas escalas), el peso puro ronda los 550-600 GB; el repositorio ocupa 632,5 GB, coherente con esa estimacion. La inferencia requiere al menos ese volumen de memoria, mas overhead de activaciones y KV cache.
- GPU recomendadas: no cabe en ninguna GPU consumer. Se necesitan nodos multi-GPU de clase servidor (H100 80 GB, H200 141 GB, B200, o A100 80 GB) en configuraciones de 8 o mas unidades, o bien clusters con memoria unificada.
- GPU consumer: no es viable en RTX 4090, RTX 5090 ni similares por capacidad de memoria; el modelo no cabe en una sola tarjeta de consumo.
- Opciones de despliegue: al estar en formato transformers/safetensors, requiere frameworks con soporte de MXFP4 y paralelismo tensorial (vLLM, TGI o soluciones propietarias); llama.cpp y Ollama no estan confirmados para este formato y escala.
- Latencia y throughput: no disponibles. Un MoE de este tamano con decodificacion especulativa puede alcanzar throughput aceptable en clusters, pero no hay cifras publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ergo-UNCENSORED-MXFP4 (este) | 1,1 B (MoE) | no disponible | amazon-ergo-open-weight-license | gated en Hugging Face |
| Amazon-FMR/Ergo (base) | 1,1 B (MoE) | no disponible | amazon-ergo-open-weight-license | segun repositorio original |
| Alternativas de escala billonaria MoE | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta garantizado ni evaluado.
- La variante "uncensored" implica un filtrado de seguridad reducido: mayor riesgo de generar contenido danino, sesgado o inapropiado, y de incumplir politicas de uso en productos de cara al publico.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas de fidelidad en este checkpoint.
- Licencia propietaria "amazon-ergo-open-weight-license": no es open source; hay que revisar las condiciones de uso comercial, redistribucion y atribucion antes de desplegar.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a la automatizacion de descargas y a la reproducibilidad.
- El proceso de cuantizacion MXFP4 y el "uncensoring" los ha realizado un tercero (lyber-ai), no Amazon; no hay garantias de calidad ni de equivalencia funcional con el modelo base.
- La longitud de contexto y el numero de parametros activos no estan publicados, lo que dificulta el dimensionamiento de infraestructura y la planificacion de costes.
- El enorme requisito de memoria (cientos de GB) limita su uso a organizaciones con clusters de GPU de clase servidor; no es apto para prototipado en estaciones de trabajo convencionales.
- El repositorio tiene muy pocas descargas (29) y cero likes en el momento de la consulta, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/lyber-ai/Ergo-UNCENSORED-MXFP4
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales sobre este modelo.
