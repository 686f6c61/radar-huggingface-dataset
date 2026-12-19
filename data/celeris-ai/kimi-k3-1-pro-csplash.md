# Celeris-AI/Kimi-K3.1-Pro-CSplash

## Resumen

CSplash es un modelo borrador (drafter) de decodificacion especulativa de 2.379.854.464 parametros (aproximadamente 2,4 mil millones) desarrollado por Celeris-AI para acelerar la inferencia de Kimi K3.1 Pro, el modelo objetivo de Moonshot AI. No es un modelo generativo autonomo: su funcion es proponer siete tokens en paralelo que el modelo objetivo verifica en una sola pasada, reduciendo el coste por token generado sin alterar la distribucion de salida del modelo base.

La arquitectura combina estados ocultos de las capas 75, 79, 83, 87 y 91 del objetivo, cinco capas de decodificador con atencion de consultas agrupadas (64 cabezas de consulta y 16 de clave-valor), ventana deslizante de 4.096 tokens y convoluciones agrupadas. Un selector de rango 256 puntua 16 candidatos por posicion condicionando cada eleccion al token anterior, y el borrador comparte los embeddings y la cabeza de salida del modelo objetivo.

El modelo se distribuye en formato safetensors en BF16 con un tamano de repositorio de 4,8 GB y esta pensado para ejecutarse con vLLM mediante parches incluidos en el repositorio, con drafting probabilistico y rechazo por bloques. Su relevancia practica es que permite reducir la latencia de un modelo objetivo de gran escala en despliegues de produccion, a cambio de una configuracion de hardware exigente (8 GPU B300 en la configuracion probada) y de un proceso de arranque lento (unos 30 minutos para el ajuste de kernels y la carga).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa sobre transformer: 5 capas de decodificador con atencion de consultas agrupadas, ventana deslizante de 4.096 tokens, convoluciones agrupadas y selector de rango 256 |
| Parametros totales | 2.379.854.464 (aproximadamente 2,4 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible como limite propio; la configuracion probada usa 16.384 tokens de contexto y la ventana de atencion del borrador es de 4.096 tokens |
| Tipos de cuantizacion | no disponible; los pesos se publican en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16) |
| Modelo base | moonshotai/Kimi-K3.1-Pro |
| Tokens propuestos por paso | 7, verificados en una sola pasada por el objetivo |
| Capas del objetivo utilizadas | 75, 79, 83, 87 y 91 |
| Cabezas de atencion | 64 de consulta, 16 de clave-valor (GQA) |
| Candidatos por posicion | 16, con selector de rango 256 |
| Tamano del repositorio | 4,8 GB |

## Arquitectura y entrenamiento

CSplash es un borrador especulativo que no genera texto de forma independiente, sino que predice continuaciones que el modelo objetivo valida. Toma como entrada los estados ocultos intermedios del objetivo en las capas 75, 79, 83, 87 y 91, los combina y los procesa con cinco capas de decodificador. Cada capa emplea atencion de consultas agrupadas con 64 cabezas de consulta y 16 cabezas de clave-valor, una ventana deslizante de 4.096 tokens y convoluciones agrupadas, lo que reduce el coste de atencion frente a un decodificador denso completo.

La propuesta de tokens se realiza en paralelo: el modelo emite siete tokens por paso que el objetivo verifica en una unica pasada. Un selector de rango 256 puntua 16 candidatos por posicion y condiciona la eleccion al token precedente, de modo que la seleccion no es independiente entre posiciones. Ademas, el borrador comparte los embeddings y la cabeza de salida del modelo objetivo, lo que evita duplicar esa parte de los parametros y mantiene alineado el espacio de vocabulario.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos figuran como no disponibles. La integracion en produccion se hace mediante vLLM con parches incluidos en el repositorio, drafting probabilistico y rechazo por bloques, lo que implica que la correccion de la salida depende del mecanismo de verificacion del objetivo y no de una garantia propia del borrador.

## Capacidades

- Decodificacion especulativa: propone siete tokens en paralelo por paso para que el modelo objetivo los verifique en una sola pasada.
- Integracion con vLLM: el repositorio incluye un lanzador (`run_vllm.sh`) y parches para una imagen fijada de vLLM.
- Drafting probabilistico y rechazo por bloques: mecanismos que ajustan la aceptacion de propuestas y descartan bloques no validados.
- Condicionamiento por token previo: el selector de 16 candidatos por posicion depende del token anterior.
- Reutilizacion de embeddings y cabeza de salida del objetivo, lo que mantiene la coherencia de vocabulario con Kimi K3.1 Pro.
- No es un modelo de chat ni de generacion autonoma: no se le deben enviar peticiones directas de generacion de texto, codigo o razonamiento.
- Capacidades multilingues: no disponibles (dependen del modelo objetivo y de la configuracion de servicio).
- Soporte de tool calling, agentes y vision: no disponible en la informacion proporcionada; corresponderian al modelo objetivo, no al borrador.

## Casos de uso

- Aceleracion de inferencia en produccion de Kimi K3.1 Pro: el borrador se despliega junto al objetivo en vLLM y reduce el coste por token al proponer siete tokens que el objetivo valida en una pasada, manteniendo la distribucion de salida del modelo base.
- Servicio de chat de baja latencia: con la configuracion probada de 16.384 tokens de contexto, el borrador permite atender conversaciones multi-turno con menor tiempo por token generado, siempre que el despliegue cuente con el hardware necesario.
- Generacion de codigo asistida en IDE o pipelines: al acelerar la decodificacion del objetivo, resulta adecuado para escenarios donde el cuello de botella es la latencia de generacion y no la capacidad del modelo.
- Procesamiento por lotes de documentos largos: la ventana deslizante de 4.096 tokens del borrador y el contexto de 16.384 tokens de la configuracion probada permiten sostener tareas de resumen o extraccion sobre entradas extensas con menor coste por token.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio sirve como referencia reproducible para medir tasas de aceptacion, rechazo por bloques y ganancias de throughput frente a decodificacion autoregresiva estandar.
- Despliegue en infraestructura de centro de datos con GPU de gran memoria: la configuracion validada con 8 GPU B300 encaja en entornos de inferencia gestionada donde el objetivo ya esta desplegado y se busca amortizar el coste de hardware.
- Investigacion sobre borradores ligeros: con 2,4 mil millones de parametros y reutilizacion de embeddings del objetivo, es un punto de partida para estudiar selectores de candidatos y estrategias de verificacion en modelos de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de aceptacion, ganancias de throughput ni comparativas numericas frente a decodificacion autoregresiva; solo indica que la configuracion probada usa 8 GPU B300, un contexto de 16.384 tokens y un arranque inicial de unos 30 minutos para el ajuste de kernels y la carga.

## Requisitos de hardware

- VRAM estimada para inferencia: el borrador ocupa 4,8 GB en BF16, pero el requisito dominante es el del modelo objetivo Kimi K3.1 Pro, cuyos pesos se descargan por separado y no se detallan en la informacion disponible.
- GPU recomendadas: la configuracion probada por el autor emplea 8 GPU B300.
- Cabe en GPU de consumo: no disponible; no hay datos sobre ejecucion del borrador en GPU consumer, y el despliegue documentado depende del objetivo y de vLLM.
- Opciones de despliegue: vLLM con los parches incluidos en el repositorio, mediante el script `run_vllm.sh` y una imagen fijada de vLLM. No se documentan llama.cpp, Ollama ni TGI.
- Requisitos de entorno: Linux, NVIDIA Container Toolkit y Docker; autenticacion previa con `hf auth login` para descargar los pesos.
- Endpoint de servicio: `http://127.0.0.1:8000/v1/chat/completions` con el nombre de modelo `Kimi-K3.1-Pro`.
- Latencia y throughput: no disponible; el unico dato temporal es el arranque inicial de aproximadamente 30 minutos para ajuste de kernels y carga.

## Comparativa con modelos similares

No se dispone de datos de modelos borradores comparables en la informacion proporcionada. La siguiente tabla recoge unicamente los datos disponibles del borrador y del modelo objetivo, sin cifras de rendimiento comparativo.

| Modelo | Rol | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Celeris-AI/Kimi-K3.1-Pro-CSplash | Borrador especulativo | 2.379.854.464 | Ventana deslizante de 4.096 tokens; configuracion probada de 16.384 tokens | no disponible | Hugging Face, safetensors, 0 descargas y 0 likes en el momento de la consulta |
| moonshotai/Kimi-K3.1-Pro | Modelo objetivo | no disponible | no disponible | no disponible | Hugging Face, revision `d9e99b0792a5e93b78ea9bea62a68167e36ddd9e` |

## Limitaciones y advertencias

- No es un modelo autonomo: no debe usarse para generacion de texto directa; su salida solo tiene sentido dentro del mecanismo de verificacion del objetivo.
- Dependencia estricta del objetivo: requiere Kimi K3.1 Pro en una revision concreta y los parches de vLLM incluidos en el repositorio; cambios de version del objetivo o de vLLM pueden romper la integracion.
- Licencia no disponible: no se especifica la licencia del repositorio, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas no disponibles: no hay declaracion de cobertura linguistica; esta depende del modelo objetivo.
- Hardware muy exigente: la configuracion probada con 8 GPU B300 no es accesible para la mayoria de equipos; no hay datos de despliegue en GPU de consumo.
- Arranque lento: el ajuste de kernels y la carga inicial requieren unos 30 minutos en la configuracion probada.
- Ventana de atencion limitada: el borrador usa una ventana deslizante de 4.096 tokens, inferior al contexto de 16.384 tokens de la configuracion probada, lo que puede afectar la tasa de aceptacion en secuencias largas.
- Riesgo de alucinacion: no aplica de forma directa, pero una tasa de aceptacion baja del borrador degrada el rendimiento y no debe interpretarse como un fallo del objetivo.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 18 de diciembre de 2026; no hay evidencia publica de uso en produccion.
- Sin benchmarks publicados: no hay mediciones de tasa de aceptacion, throughput ni latencia que permitan estimar la ganancia real frente a decodificacion estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Celeris-AI/Kimi-K3.1-Pro-CSplash
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Revision del modelo base citada en la model card: `d9e99b0792a5e93b78ea9bea62a68167e36ddd9e`
- Script de despliegue incluido en el repositorio: `run_vllm.sh`
- Paper, blog, demo o repositorio adicional: no disponibles en la informacion proporcionada.
