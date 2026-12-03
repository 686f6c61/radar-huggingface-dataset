# JobSeekers/rc-policy-weights-pps20

## Resumen

rc-policy-weights-pps20 es un checkpoint de pesos publicado por el usuario JobSeekers bajo el identificador `JobSeekers/rc-policy-weights-pps20`. A pesar del nombre genérico del repositorio, la model card describe un componente muy concreto: `perception-fixture-v1`, un estimador de pose aprendido para robótica industrial que detecta puntos clave (keypoints) sobre una pieza de tipo fixture. El modelo resuelve la localización 2-D de una pieza de montaje a partir de una imagen de muñeca (wrist camera) en el paso 0 de una secuencia de manipulación, y devuelve una pose rígida 2-D (traslación y guiñada) retroproyectada sobre un plano superior de 115 mm.

Técnicamente se trata de una red ResNet-18 con un cuello FPN y una cabeza de detección de keypoints con DSNT (soft-argmax), entrenada durante 28 épocas sobre imágenes renderizadas sintéticamente por el motor `rc_engine`. El modelo detecta 10 keypoints: 3 centros de taladro, 3 centros de bolsillo hexagonal y 4 esquinas de bloque. La entrada es de 480x270 píxeles. No es un modelo de lenguaje ni un modelo generativo: es un modelo de percepción específico para una tarea de robótica, con un número de parámetros declarado de solo 49 en los metadatos de safetensors, lo que refleja que el repositorio contiene pesos de un componente pequeño y no un transformer de gran escala.

Su relevancia es acotada pero clara para el nicho: demuestra un patrón de despliegue de percepción aprendida dentro de un pipeline de robótica competitiva (reality-check / rc_engine), con métricas de validación explícitas y una tasa de detección del 100 % sobre 930 muestras retenidas. Para desarrolladores e investigadores que evaluan modelos, la ficha debe leerse como la de un componente de percepción, no como la de un modelo fundacional.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 + FPN con cabeza de keypoints DSNT (soft-argmax) |
| Parametros totales | 49 (según metadatos safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 480x270 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional de visión: backbone ResNet-18 inicializado desde pesos ImageNet de torchvision (licencia BSD-3-Clause), un cuello FPN para combinar características multi-escala y una cabeza de detección de keypoints basada en DSNT (Differentiable Spatial to Numerical Transform), que aplica soft-argmax para obtener coordenadas subpíxel diferenciables. El modelo predice 10 keypoints sobre la cara superior del fixture: 3 centros de taladro, 3 centros de bolsillo hexagonal y 4 esquinas de bloque. Posteriormente, el código de integración (`policy/perception/learned_fixture.py`) retroproyecta esos puntos sobre el plano superior de 115 mm y ajusta una pose rígida 2-D.

El entrenamiento se realizó sobre datos sintéticos renderizados por el motor `rc_engine` (pack de concursante `a4979fcf`), con `record_gt` de la versión B35, abarcando 31 tareas públicas más `tasks_extra`, 4 salas, perfiles de evaluación públicos y ampliados, e incluyendo `real_cell`. El checkpoint corresponde a la época 28. No se especifican en la información disponible el número total de tokens (no aplica), la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no procede en un modelo de percepción). La innovación técnica destacable es el uso de DSNT para obtener keypoints subpíxel de forma diferenciable y la validación explícita contra una métrica de "confidently_wrong" (falsos positivos con alta confianza), que en el conjunto retenido es 0.

## Capacidades

- Detección de 10 keypoints sobre la cara superior de un fixture: 3 centros de taladro, 3 centros de bolsillo hexagonal y 4 esquinas de bloque.
- Estimación de pose rígida 2-D (traslación en mm y guiñada en grados) mediante retroproyección sobre el plano de 115 mm.
- Procesamiento de imágenes de cámara de muñeca de 480x270 píxeles en el paso 0 de una secuencia.
- Tasa de detección del 100 % sobre el conjunto de validación retenido (930 muestras).
- Precisión reportada: mediana de error XY de 0,188 mm, p95 de 0,570 mm y máximo de 0,895 mm; mediana de error de guiñada de 0,022°, p95 de 0,158° y máximo de 0,208°.
- Cero casos "confidently_wrong" en validación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de percepción puro.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Localización de piezas en líneas de montaje: el modelo detecta los keypoints del fixture en la imagen de la muñeca y el pipeline retroproyecta la pose sobre el plano de 115 mm, lo que permite al robot calcular la posición exacta de la pieza antes de agarrarla.
- Alineación de precisión en inserción de conectores: con una mediana de error XY de 0,188 mm y de guiñada de 0,022°, es adecuado para tareas de inserción que requieren tolerancias submilimétricas.
- Verificación de presencia y orientación de fixture: la tasa de detección del 100 % y la ausencia de falsos positivos confiados permiten usarlo como comprobación previa al ciclo de manipulación.
- Calibración y validación de células robotizadas: al incluir `real_cell` en el entrenamiento y métricas de validación explícitas, sirve para comparar el comportamiento del pipeline de percepción entre entornos simulados y reales.
- Investigación en percepción sintética: el modelo y su proceso de generación de datos con `rc_engine` son un ejemplo reproducible de entrenamiento con renderizado sintético y validación sobre semillas retenidas.
- Integración en pipelines de robótica competitiva (reality-check): el checkpoint se carga mediante `LearnedFixtureEstimator("/weights")` con los ficheros bajo `perception/fixture/`, lo que facilita su uso dentro de un agente de manipulación existente.
- Docencia y prototipado de keypoint detection: la combinación ResNet-18 + FPN + DSNT es un caso de estudio compacto para enseñar soft-argmax y retroproyección geométrica.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son las métricas de validación sobre 930 muestras retenidas (semillas de entrenamiento):

| Metrica | Valor |
|---|---|
| Muestras de validacion (n) | 930 |
| Tasa de deteccion (found_rate) | 1,0 (930/930) |
| Error XY mediana (mm) | 0,1884 |
| Error XY p95 (mm) | 0,5697 |
| Error XY maximo (mm) | 0,8947 |
| Error de guinada mediana (grados) | 0,0217 |
| Error de guinada p95 (grados) | 0,1582 |
| Error de guinada maximo (grados) | 0,2082 |
| Casos confidently_wrong | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,2 GB) y la arquitectura ResNet-18, la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 4090, A100 o H100 son sobredimensionadas para este componente. Una GPU integrada o una Jetson pueden ser suficientes.
- Cabe en GPU de consumo: sí, con margen amplio; también es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: carga mediante `LearnedFixtureEstimator("/weights")` con los ficheros bajo `perception/fixture/`; al ser un modelo de visión en safetensors, puede servirse con PyTorch/TorchScript o exportarse a ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada, por lo que la comparativa se indica como no disponible. Como referencia cualitativa, la arquitectura ResNet-18 + FPN + DSNT es una elección habitual en detección de keypoints de objetos rígidos, pero no se han encontrado en la información datos de parámetros, contexto o rendimiento de alternativas concretas para establecer una tabla comparativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rc-policy-weights-pps20 | 49 (según metadatos) | no aplica | cc-by-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de percepción específico: solo detecta los 10 keypoints del fixture descrito; no generaliza a otras piezas, tareas ni dominios sin reentrenamiento.
- Dependencia de la cámara y del paso 0: la entrada esperada es una imagen de muñeca de 480x270 píxeles en el paso inicial de la secuencia; cambios de cámara, iluminación o encuadre pueden degradar el rendimiento.
- Entrenamiento principalmente sintético: los datos provienen de renderizados de `rc_engine`, con `real_cell` incluido, pero no se documenta una evaluación exhaustiva en células reales fuera del conjunto retenido.
- Riesgo de alucinación: en el sentido de falsos positivos de keypoints; la validación reporta 0 casos "confidently_wrong", pero no se especifica el comportamiento fuera de la distribución de entrenamiento.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de idioma: no aplica, al no ser un modelo de lenguaje.
- Licencia cc-by-4.0: permite uso comercial y modificaciones con atribución; es necesario conservar la atribución a "SimReady Hardware" de projectsim y a los pesos ImageNet de torchvision (BSD-3-Clause) según se indica en la model card.
- Caveat de producción: el número de parámetros declarado (49) y el tamaño del repositorio (0,2 GB) deben interpretarse como metadatos del componente; conviene verificar la integridad de los pesos antes de desplegarlos en un pipeline crítico.
- Advertencia de seguridad: al ser un componente de robótica, un error de pose puede provocar colisiones o daños; se recomienda validación redundante y límites de seguridad en el controlador.

## Enlaces

- Hugging Face: https://huggingface.co/JobSeekers/rc-policy-weights-pps20
- Dataset de atribución (SimReady Hardware): https://huggingface.co/datasets/projectsim/simready-hardware
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Pesos ImageNet de torchvision (referencia del backbone): no disponible como enlace en la información proporcionada
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada
