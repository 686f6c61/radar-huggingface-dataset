# jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-G2-Code-Epoch1

## Resumen

HexaShell-Qwen3.5-4B-Opus1717-G2-Code-Epoch1 es un checkpoint de ajuste fino del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario jungwook2358. El modelo se orienta a robótica y grounding visual: no solo genera texto o código, sino que predice puntos sobre una imagen (localización espacial con resolución subpíxel) y la rotación asociada mediante ángulos de pitch, yaw y roll. El problema que resuelve es el de traducir instrucciones en lenguaje natural (y código) a coordenadas y orientaciones utilizables por un agente robótico sobre una vista de cámara.

El checkpoint corresponde a la época 1 de un plan de entrenamiento de tres épocas, en el paso de optimizador 412, con un batch global de 32. El corpus de entrenamiento consta de 1.717 episodios y 13.183 turnos. El peso total del modelo, según los metadatos del Hub, es de 4.539.265.536 parámetros (≈4,5 mil millones), con un tamaño de repositorio de 9,1 GB, y se apoya en la arquitectura Qwen3.5 (transformador multimodal con encoder de visión).

Su relevancia es acotada pero significativa para quien trabaja en manipulación robótica con modelos fundacionales: demuestra la integración de cabeceras auxiliares de grounding y rotación dentro de un modelo de lenguaje multimodal de tamaño medio, ejecutable en hardware relativamente modesto. Los resultados reportados son de validación con teacher forcing sobre 16 episodios y no acreditan éxito en tareas en lazo cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 multimodal (transformador + encoder de visión ViT), con cabeceras auxiliares de grounding y rotación |
| Parametros totales | 4.539.265.536 (≈4,5 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo de carga usa bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors; incluye `ground_head.pt` y `ground_head.safetensors` para las cabeceras auxiliares |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta mediante fine-tuning supervisado. El autor describe un mecanismo de predicción de puntos jerárquico: una consulta puntual selecciona un parche de imagen fusionado, después un subparche ViT, a continuación una celda fina y, por último, un residuo continuo. En paralelo, una cabecera de rotación predice el seno y el coseno de pitch, yaw y roll. Ambas cabeceras se almacenan conjuntamente con los pesos del modelo base; el cargador estándar de Transformers carga el modelo de lenguaje y visión, mientras que las predicciones auxiliares requieren la implementación del proyecto `GroundHead("g2")` y extracción de características.

El entrenamiento utilizó supervisión de código «E-B» junto con objetivos espaciales y de rotación, sobre un corpus de 1.717 episodios y 13.183 turnos. No se especifica el número total de tokens, ni si hubo RLHF, DPO u otra etapa de alineación. Los tokens especiales siguen el orden `<NUM>`, `<SEM>`, `</SEM>`, `<PLAN>`, `</PLAN>`, `<POINT` definido en `expert.json`, lo que sugiere un formato estructurado de razonamiento numérico, semántico y de planificación. El checkpoint publicado corresponde únicamente a la época 1 (paso 412); no se incluyen las épocas 2 y 3.

## Capacidades

- Generación de texto y código multimodal: el modelo recibe imagen y texto y produce secuencias de código y tokens especiales.
- Predicción de puntos (point query): localización espacial sobre la imagen con descomposición en parche fusionado, subparche ViT, celda fina y residuo continuo.
- Estimación de rotación: predicción de pitch, yaw y roll mediante regresión de seno y coseno.
- Grounding visual sobre vistas de cámara de agente y de muñeca (agent view y wrist view).
- Soporte de formato estructurado mediante tokens especiales (`<NUM>`, `<SEM>`, `<PLAN>`, `<POINT`), con etiquetas think si el pipeline de Qwen3.5 las emplea.
- Compatible con la librería transformers y con el formato de endpoints del Hub (`endpoints_compatible`).
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta capacidad de agentes multi-paso en lazo cerrado; las métricas publicadas son de teacher forcing.

## Casos de uso

- Localización de objetos en vista de cámara de robot: dada una instrucción en texto y una imagen del entorno, el modelo predice las coordenadas del punto objetivo, descomponiendo la predicción en parche, subparche y residuo continuo para una mayor resolución espacial.
- Estimación de pose de agarre: la cabecera de rotación proporciona seno y coseno de pitch, yaw y roll, lo que permite orientar el efector final antes de aproximarse al objeto.
- Generación de código de control a partir de la observación: el modelo está entrenado con supervisión de código y puede emitir secuencias de código estructurado condicionadas por la imagen, útil en pipelines de teleoperación asistida.
- Verificación y depuración de trayectorias en preproducción: sirve como oráculo offline que, dado un prefijo de código de referencia y una vista, predice el punto esperado y la rotación, para comparar contra la ejecución real del robot.
- Instrumentación de conjuntos de datos robóticos: la predicción de puntos sobre 191 puntos y 210 vistas de validación permite etiquetar automáticamente datos nuevos con menor esfuerzo humano, siempre que se valide la precisión en el dominio.
- Investigación en grounding y modelos fundacionales para robótica: el checkpoint aislado de época 1 facilita estudiar la evolución de las métricas entre epochs y comparar pedagogías de entrenamiento sin acceso al proceso completo.
- Aplicación sobre hardware limitado: con 4,5 mil millones de parámetros, puede desplegarse en una GPU de consumo de gama alta para prototipos de visión y robótica de escritorio.

## Benchmarks y rendimiento

Los datos publicados son de validación con teacher forcing sobre 16 episodios (191 puntos, 210 vistas, 45 componentes angulares), comparando el paso 206 (0,5 época) con el paso 412 (1 época).

| Metrica | 0,5 epoca (paso 206) | 1 epoca (paso 412) |
|---|---:|---:|
| Error L2 medio en píxeles | 59,39 | 47,93 |
| PCK a 8 píxeles | 12,86 % | 11,43 % |
| PCK a 16 píxeles | 27,14 % | 29,52 % |
| PCK a 32 píxeles | 46,19 % | 56,67 % |
| Error L2 medio en vista de agente (px) | 52,20 | 33,79 |
| Error L2 medio en vista de muñeca (px) | 67,29 | 63,47 |
| MAE angular (grados) | 8,90 | 3,95 |
| Entropía cruzada de código en ejemplos vistos | 0,1426 | 0,1131 |
| Pérdida de grounding | 1,7912 | 1,6761 |
| Pérdida de rotación | 0,0266 | 0,0124 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con pesos en bfloat16: aproximadamente 9 GB para 4,5 mil millones de parámetros, más la memoria de activaciones del encoder de visión y del contexto; el repositorio ocupa 9,1 GB.
- Con cuantización de 8 bits (si se dispone de pesos o herramientas compatibles, no documentadas aquí) la huella rondaría los 5 GB; en 4 bits, unos 3 GB.
- GPU de consumo: cabe en tarjetas con 12 GB de VRAM o más (por ejemplo, RTX 3060 de 12 GB, RTX 4070, RTX 4080, RTX 4090) en bfloat16, con margen ajustado en las de 12 GB si el contexto es largo.
- GPU profesionales: A100, H100, L40S o A6000 proporcionan amplio margen para latencia baja y lotes mayores.
- Opciones de despliegue: carga mediante `transformers` con `AutoProcessor` y `Qwen3_5ForConditionalGeneration`; `endpoints_compatible` en el Hub; no se documentan conversiones a GGUF, soporte de llama.cpp, Ollama, vLLM ni TGI en la información disponible, y las cabeceras auxiliares requieren el cargador propio del proyecto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus1717-G2-Code-Epoch1 | 4,54 mil millones | no disponible | Robótica: grounding de puntos y rotación + generación de código | no disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-4B (modelo base) | ~4 mil millones (según nombre) | no disponible | Multimodal general | no disponible en la información | Hugging Face |
| Alternativas de robótica visual-grounding de tamaño similar | no disponible | no disponible | Robotica y grounding | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar métricas de rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Las métricas publicadas miden la predicción de puntos y rotación con teacher forcing sobre la referencia de código y la vista seleccionada; el propio autor advierte de que no establecen generalización a episodios no vistos ni éxito en tareas en lazo cerrado.
- El error de localización es alto en términos absolutos: 47,93 píxeles de error L2 medio y apenas 56,67 % de PCK a 32 píxeles en la mejor época reportada, lo que limita el uso autónomo sin verificación.
- El checkpoint corresponde solo a la época 1 de un plan de tres; el propio autor indica que las épocas posteriores no están incluidas.
- Los episodios de evaluación (16) compartieron imágenes y código con el entrenamiento del modelo de lenguaje, lo cual puede inflar las cifras de entropía cruzada de código.
- La licencia no está declarada, por lo que ningún uso comercial puede asumirse permitido; conviene contactar con el autor antes de cualquier explotación.
- No se documentan los idiomas soportados; la supervisión de código «E-B» y la terminología del proyecto sugieren un dominio muy específico.
- El modelo es un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de mantenimiento.
- Riesgo de sesgo y de alucinación: no se han publicado evaluaciones específicas; el modelo puede emitir puntos y ángulos plausibles pero incorrectos sin señal de incertidumbre documentada.
- Las cabeceras auxiliares no se cargan con el pipeline estándar de Transformers y exigen código del proyecto (`GroundHead("g2")`), lo que añade riesgo de integración.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-G2-Code-Epoch1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se encontraron papers, blogs, repositorios ni demos adicionales en la información disponible.
