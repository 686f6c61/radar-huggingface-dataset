# KonoeIntelligence/jlens

## Resumen

KonoeIntelligence/jlens es un repositorio de lentes jacobianas (Jacobian lenses) ajustadas por Konoe Intelligence sobre el modelo base Qwen/Qwen4-35B-A3B. No es un modelo generativo en si, sino un conjunto de artefactos de interpretabilidad mecanistica: una lente jacobiana proyecta la activacion residual de una capa intermedia al espacio de vocabulario del `lm_head`, de modo que los tokens con mayor puntuacion indican que representaciones verbalizables enfatiza esa capa para una entrada dada.

El repositorio incluye dos lentes, una para ingles y otra para japones, cada una en su propio directorio, junto con guias de carga y lectura de capas. El tamano del repo es de 2,7 GB y la licencia es MIT. Su relevancia actual radica en que permite inspeccionar representaciones internas de un modelo MoE grande sin necesidad de entrenar sondas especificas por tarea, siguiendo el metodo descrito por Gurnee et al. y la implementacion de referencia de Anthropic.

La informacion disponible sobre el modelo base (Qwen4-35B-A3B) es limitada en esta ficha: se conoce su identificador y que se trata de una arquitectura MoE por la nomenclatura A3B, pero no se detallan parametros exactos, contexto ni datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes jacobianas sobre modelo base transformer MoE (Qwen/Qwen4-35B-A3B) |
| Parametros totales | no disponible (del base: 35B segun nomenclatura) |
| Parametros activos | no disponible (del base: 3B segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles y japones (lentes disponibles para esos idiomas) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 2,7 GB; pesos de lentes, no del modelo base) |

## Arquitectura y entrenamiento

El artefacto principal son lentes jacobianas: transformaciones lineales ajustadas por Konoe Intelligence que proyectan la activacion residual de una capa intermedia del modelo base al espacio de entrada del `lm_head`. Para una entrada dada, la lente produce una distribucion sobre el vocabulario que revela que tokens son enfatizados por la proyeccion de esa capa, lo que permite estudiar representaciones verbalizables capa por capa.

El metodo subyacente es el de Gurnee et al. ("Verbalizable Representations Form a Global Workspace in Language Models") y la implementacion utilizada es la de Anthropic (loader, activation recorder y proyeccion). El modelo base es Qwen/Qwen4-35B-A3B, un modelo MoE de la familia Qwen4; no se proporcionan en la informacion disponible detalles sobre el dataset de entrenamiento del base, numero de tokens, ni si hubo RLHF o DPO. Las lentes se ajustaron en el checkpoint `849378c8db0d4537b7c6731738147378729d8920` de Qwen4-35B-A3B.

## Capacidades

- Inspeccion de capas intermedias de Qwen4-35B-A3B en espacio de vocabulario.
- Proyeccion de activaciones residuales al espacio del `lm_head` para identificar tokens verbalizables.
- Soporte de dos lentes independientes: ingles y japones.
- Carga mediante el loader de Anthropic (jacobian-lens) y registro de activaciones.
- Analisis de representaciones por capa para estudios de interpretabilidad.
- No es un modelo generativo: no produce texto, codigo ni respuestas por si mismo.
- No dispone de tool calling, agentes ni modo de razonamiento propios.

## Casos de uso

- Estudio de representaciones verbalizables: cargar una lente y leer la proyeccion de una capa concreta para una frase de entrada, identificando que conceptos aparecen en el espacio de vocabulario en cada profundidad.
- Auditoria de seguridad y alineamiento: inspeccionar si representaciones sensibles (por ejemplo, sesgos o conceptos restringidos) son verbalizables en capas intermedias antes de que el modelo genere una respuesta.
- Investigacion en mecanistica interpretability: comparar lentes de ingles y japones para estudiar como se organizan representaciones multilingues en el mismo modelo base.
- Analisis de comportamiento de un MoE: usar las lentes para observar si distintos expertos o capas enfatizan tokens distintos en tareas de razonamiento o codigo.
- Docencia y divulgacion: explicar con ejemplos concretos como un transformer representa conceptos en espacio de vocabulario usando la guia incluida en el directorio `qwen4-35b-a3b/`.
- Reproduccion de experimentos: replicar el metodo de Gurnee et al. sobre Qwen4-35B-A3B con las lentes ya ajustadas, evitando el coste de reentrenarlas.
- Desarrollo de herramientas de depuracion: integrar el loader de Anthropic en pipelines de evaluacion para diagnosticar por que un modelo produce ciertas salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repo de lentes ocupa 2,7 GB, pero su uso requiere cargar Qwen4-35B-A3B (35B parametros totales, 3B activos segun nomenclatura), lo que implica VRAM adicional no especificada.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: no disponible; la carga se realiza mediante el loader de Anthropic (jacobian-lens) y el activation recorder asociado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KonoeIntelligence/jlens | Lentes jacobianas (ingles, japones) sobre Qwen4-35B-A3B | no disponible (base 35B/3B activos) | no disponible | MIT | Hugging Face |
| neuronpedia/jacobian-lens | Coleccion de lentes jacobianas preajustadas | no disponible | no disponible | no disponible | Hugging Face |
| Anthropic jacobian-lens (codigo) | Implementacion de referencia (loader, recorder, proyeccion) | no aplica | no aplica | no disponible | GitHub |

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para producir texto, codigo ni respuestas; su funcion es exclusivamente de interpretabilidad.
- Solo hay lentes para ingles y japones; otros idiomas no estan cubiertos en la informacion disponible.
- Las lentes estan ajustadas a un checkpoint concreto de Qwen4-35B-A3B (`849378c8db0d4537b7c6731738147378729d8920`); usarlas con otro checkpoint puede invalidar las proyecciones.
- La interpretacion de los tokens de mayor puntuacion es heuristica: una proyeccion alta no implica causalidad ni que el modelo "piense" ese concepto.
- El repo tiene 0 descargas y 4 likes en el momento de la consulta, por lo que no hay evidencia publica de validacion por terceros.
- No se dispone de informacion sobre sesgos, alucinacion ni restricciones adicionales mas alla de la licencia MIT.
- La licencia MIT permite uso comercial del repositorio de lentes, pero el uso del modelo base Qwen4-35B-A3B se rige por su propia licencia, no detallada aqui.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KonoeIntelligence/jlens
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint base usado: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Guia de lentes Qwen4-35B-A3B: https://huggingface.co/KonoeIntelligence/jlens/blob/main/qwen4-35b-a3b/README.md
- Paper de referencia (Gurnee et al.): https://transformer-circuits.pub/2026/workspace/index.html
- Implementacion de Anthropic: https://github.com/anthropics/jacobian-lens
- Guia de Neuronpedia: https://docs.neuronpedia.org/jacobian-lens
- Coleccion de lentes de Neuronpedia: https://huggingface.co/neuronpedia/jacobian-lens
