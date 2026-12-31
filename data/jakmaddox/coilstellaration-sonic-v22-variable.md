# jakmaddox/coilstellaration-sonic-v22-variable

## Resumen

CoilStellaration Sonic v22.2 es un solver híbrido de un solo archivo en formato ONNX (opset 20 de `ai.onnx`) desarrollado por jakmaddox para el diseño de bobinas de estelaradores en el contexto de fusión nuclear. Combina un warm-start neuronal para inicializar la optimización, un micro-certificado local de holgura (clearance), un optimizador analítico de Levenberg-Marquardt y un solver de rescate multi-seed ordenado. El modelo resuelve el problema de generar configuraciones de bobinas válidas para fronteras de Fourier dinámicas, con soporte para número de periodos de campo (`NFP in {2..5}`) y número de bobinas por medio periodo (`n_coils_per_half_period in {4..8}`).

Su relevancia radica en que unifica en un único artefacto de 21,264 MiB la inicialización neuronal y la optimización numérica, con disciplina estricta de partición de datos (`no_eval_training = True`), lo que evita la contaminación por el conjunto de evaluación. Es un componente especializado de nicho, publicado bajo licencia MIT, con cero descargas y cero likes en el momento de la consulta, y sin información pública sobre arquitectura de red, número de parámetros ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal no especificada dentro de un pipeline híbrido (warm-start neuronal + optimizador analítico Levenberg-Marquardt + solver de rescate multi-seed) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; artefacto distribuido en ONNX sin cuantizar de forma declarada |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (`ai.onnx` opset 20), archivo unico `model.onnx` de 21.264 MiB sin datos externos |

## Arquitectura y entrenamiento

La model card describe un pipeline híbrido, no una red neuronal aislada. El componente neuronal actúa como warm-start para la búsqueda de configuraciones de bobinas, tras lo cual un micro-certificado local de holgura filtra candidatos, un optimizador analítico de Levenberg-Marquardt refina la solución y un solver de rescate multi-seed ordenado explora alternativas cuando la optimización principal no converge. El artefacto es un único fichero ONNX que encapsula la parte neuronal con cero ficheros de datos externos, lo que facilita el despliegue con runtime ONNX estándar.

No se especifican en la información disponible el tipo de capas, el número de parámetros, el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a este dominio). El único dato explícito sobre entrenamiento es la disciplina de partición: los pesos del ensamble neuronal se entrenaron estrictamente sobre un subconjunto de la partición pública de entrenamiento, con la bandera `no_eval_training = True`, lo que indica que no se entrenó sobre el conjunto de evaluación. Tampoco se detalla el tipo de datos de entrada y salida del grafo ONNX.

## Capacidades

- Generación de configuraciones de bobinas para estelaradores a partir de fronteras de Fourier dinámicas.
- Soporte de dos pistas o tracks de resolución: `fixed_shape` (forma fija) y `variable_shape` (forma variable).
- Manejo de `NFP in {2..5}` (número de periodos de campo) como parámetro de configuración.
- Manejo de `n_coils_per_half_period in {4..8}` (número de bobinas por medio periodo).
- Warm-start neuronal para acelerar la convergencia de la optimización.
- Micro-certificado local de holgura (clearance) para validar candidatos.
- Optimización analítica mediante Levenberg-Marquardt.
- Solver de rescate multi-seed ordenado para recuperar casos donde la optimización principal falla.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, multilingüismo, visión ni audio; el modelo no es un modelo de lenguaje.

## Casos de uso

- Diseño de bobinas en el reto CoilStellaration: el modelo resuelve directamente problemas de optimización de bobinas sobre fronteras de Fourier dinámicas, usando la pista `variable_shape` cuando la forma del plasma no es fija y `fixed_shape` cuando sí lo es.
- Búsqueda de configuraciones para distintos NFP: permite evaluar rápidamente configuraciones con `NFP` entre 2 y 5 sin reentrenar, lo que es útil para explorar el espacio de diseño de estelaradores compactos.
- Selección de número de bobinas por medio periodo: el rango `{4..8}` cubre configuraciones desde baja hasta alta complejidad de bobinas, lo que permite analizar el compromiso entre complejidad mecánica y calidad del campo magnético.
- Integración en pipelines de optimización con timeout ajustado: el micro-certificado de holgura descarta rápidamente candidatos inválidos antes de gastar presupuesto en Levenberg-Marquardt, lo que reduce el coste computacional en cribados masivos.
- Ejecución en entornos con runtime ONNX: al ser un único fichero ONNX de 21,264 MiB sin datos externos, se puede desplegar en servicios de inferencia basados en ONNX Runtime sin dependencias de frameworks pesados.
- Recuperación de semillas fallidas: el solver de rescate multi-seed ordenado permite reintentar con semillas alternativas cuando la optimización principal no converge, útil en experimentos de robustez o en estudios de sensibilidad a la inicialización.
- Reproducibilidad de experimentos de investigación: la disciplina `no_eval_training = True` permite usar el modelo en comparativas académicas sobre la partición pública sin sesgo aparente de contaminación por evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del artefacto: 21,264 MiB en un único fichero ONNX; no se declara cuantización ni precisión de los pesos (no disponible).
- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un fichero ONNX de 21,264 MiB suele requerir del orden de 0,5 a 1 GB de memoria adicional para las entradas y salidas, pero este dato no está confirmado por el autor.
- GPU recomendadas: no disponible. Al ser un artefacto ONNX, es compatible con cualquier GPU con soporte ONNX Runtime, incluida ejecución en CPU.
- Cabe en GPU de consumo: sí, por el tamaño del artefacto, siempre que el runtime ONNX seleccionado lo soporte; la lista concreta de tarjetas no está documentada.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), así como otros runners compatibles con opset 20 de `ai.onnx`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Dominio | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoilStellaration Sonic v22.2 (jakmaddox) | Diseño de bobinas de estelaradores | no disponible | no disponible (no es modelo de lenguaje) | MIT | ONNX en Hugging Face |
| Otros solvers de CoilStellaration | Diseño de bobinas de estelaradores | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta análisis de sesgo (poco aplicable a un solver físico, pero no hay datos).
- Riesgo de alucinación: no aplica como tal, al no ser un modelo generativo de lenguaje; sin embargo, la salida numérica del solver debe validarse contra el micro-certificado de holgura y el verificador físico del reto.
- Limitaciones de contexto o idioma: no aplica; no es un modelo de lenguaje. El rango de parámetros soportados está restringido a `NFP in {2..5}` y `n_coils_per_half_period in {4..8}`; configuraciones fuera de ese rango no están cubiertas por el modelo.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no se indican restricciones adicionales en la información disponible.
- Caveat de producción: el repositorio tiene un tamaño de 0.0 GB declarado frente a un fichero ONNX de 21,264 MiB, y no se especifican los nombres y formatos de las entradas y salidas del grafo, por lo que el despliegue requiere inspeccionar el grafo o contactar al autor.
- No se documentan número de parámetros, arquitectura de capas, datos de entrenamiento ni benchmarks; cualquier afirmación de rendimiento más allá de la descripción cualitativa debe tratarse como no verificada.
- El modelo no ha recibido descargas ni likes en el momento de la consulta, por lo que carece de validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jakmaddox/coilstellaration-sonic-v22-variable
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
