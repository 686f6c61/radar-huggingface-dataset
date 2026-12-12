# manateelazycat/GLM-5.3-Full-EXLR8-Thor-TP2

## Resumen
GLM-5.3-Full-EXLR8-Thor-TP2 es una redistribución del checkpoint principal de GLM-5.3 (variante EXLR8, identificada como k2-k3-k4) publicada por el usuario manateelazycat, orientada a su ejecución en configuraciones de doble Jetson AGX Thor con paralelismo de tensor de grado 2 (TP2). No se trata de un modelo entrenado por el autor de esta ficha, sino de una representación del checkpoint original de kindlingai, conservada mediante rangos de bytes exactos del repositorio fuente y verificada con un cargador TP2 concreto. El autor indica explícitamente que no es GLM-5.3-Flash y que se retienen los pesos principales, el manifiesto de cuantización, el tokenizador, las 78 capas principales y todos los expertos enrutados.

La relevancia de esta publicación es fundamentalmente de despliegue: empaqueta un modelo de gran tamaño (el repositorio ocupa 223,2 GB) para hardware edge de NVIDIA (Jetson AGX Thor), un escenario poco habitual en modelos de esta escala. Incluye además una dependencia auxiliar separada, DFlash2, atribuida a incoai/GLM-5.3-DFlash2, que el runtime probado emplea con tres propuestas de verificación. El autor aclara que las propuestas auxiliares nunca se reportan como tokens de salida aceptados.

La información disponible sobre arquitectura interna, número de parámetros, contexto o datos de entrenamiento es muy limitada: la model card se centra en la procedencia y el empaquetado, no en las características del modelo base. Por tanto, muchos campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se mencionan 78 capas principales y expertos enrutados, lo que sugiere una arquitectura tipo MoE, sin confirmación explícita) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXLR8 (denominación del checkpoint; detalles del esquema no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | other, con license_name glm-5.3 (enlace a LICENSE del repositorio kindlingai/glm-5.3-exlr8-k2-k3-k4) |
| Formato de pesos | no disponible (repositorio de 223,2 GB; se cita un cargador TP2 y un manifiesto de cuantización, sin especificar safetensors/GGUF) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura del modelo base. Los únicos datos técnicos aportados son que se conservan las 78 capas principales y todos los expertos enrutados del checkpoint original, lo que apunta a un diseño con mezcla de expertos (MoE), aunque no se confirma formalmente ni se detalla el número de parámetros totales o activos. Tampoco se indica el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

El elemento técnico diferencial de esta publicación es el empaquetado para despliegue: la representación mediante rangos de bytes exactos del checkpoint fuente, la inclusión del manifiesto de cuantización y del tokenizador, y la integración de un auxiliar DFlash2 con tres propuestas de verificación en el runtime probado. Esta verificación sugiere un esquema de decodificación especulativa, en el que las propuestas del modelo auxiliar se validan y no se contabilizan como tokens aceptados. No se aportan más detalles sobre el mecanismo.

## Capacidades
- Generación de texto: capacidad esperada por tratarse de un modelo de lenguaje de gran escala, aunque no se documenta explícitamente en la información disponible.
- Razonamiento y código: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están listados).
- Capacidades especiales: se documenta un auxiliar DFlash2 empleado para propuestas de verificación en el runtime, compatible con decodificación especulativa; no se detallan modos de razonamiento ni etiquetas think.

## Casos de uso
- Despliegue en edge con doble Jetson AGX Thor: el paquete está específicamente probado con un cargador TP2 para dos unidades Jetson AGX Thor, por lo que su caso de uso principal es ejecutar un modelo de gran tamaño en hardware embebido de NVIDIA con paralelismo de tensor de grado 2.
- Investigación en decodificación especulativa: la inclusión del auxiliar DFlash2 y la mención de tres propuestas de verificación permiten estudiar el comportamiento de esquemas de verificación de tokens en un modelo grande desplegado en edge.
- Reproducibilidad de checkpoints: al representarse mediante rangos de bytes exactos y acompañarse de PROVENANCE.json, sirve para auditar la correspondencia entre el checkpoint original y la redistribución.
- Evaluación de cuantización EXLR8: permite medir en producción el impacto de la cuantización EXLR8 sobre calidad y latencia en comparación con el checkpoint original.
- Prototipado de asistentes conversacionales en dispositivos: si el modelo base mantiene sus capacidades de generación, podría emplearse en asistentes locales con contexto largo, aunque la ventana de contexto no está documentada.
- Integración en pipelines de inferencia personalizados: el manifiesto de cuantización y el tokenizador incluidos facilitan el montaje de runtimes propios sobre el checkpoint redistribuido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que esta release no reclama 30 tokens de salida por segundo, por lo que no hay cifras de throughput ni latencia confirmadas.

## Requisitos de hardware
- VRAM: no disponible con precisión; el repositorio ocupa 223,2 GB, lo que da una cota inferior del espacio de almacenamiento necesario para los pesos.
- Hardware objetivo: dos NVIDIA Jetson AGX Thor con paralelismo de tensor de grado 2 (TP2), configuración para la que está probado el cargador.
- GPU de escritorio: no se documenta compatibilidad con A100, H100 ni RTX 4090; el tamaño del checkpoint hace improbable su ajuste en GPU de consumo sin cuantización adicional.
- Opciones de despliegue: cargador TP2 específico del autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor descarta explícitamente la cifra de 30 tokens/s.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye datos de parámetros, contexto ni rendimiento del modelo base que permitan una comparación rigurosa con alternativas. Como referencia contextual, el propio autor distingue esta release de GLM-5.3-Flash, pero no se aportan especificaciones de ninguno de los dos.

## Limitaciones y advertencias
- Información técnica muy escasa: no se documentan parámetros, contexto, idiomas ni datos de entrenamiento, lo que dificulta evaluar su idoneidad en producción.
- Licencia restrictiva y no estándar: license_name glm-5.3 con license_link al repositorio de kindlingai; es imprescindible revisar el texto de la licencia antes de cualquier uso comercial.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- Dependencia de un runtime concreto: el paquete está representado para un cargador TP2 probado; otros runtimes pueden no cargarlo correctamente.
- Naturaleza de redistribución: no es un modelo entrenado por el autor de la release, sino una representación del checkpoint de kindlingai; la responsabilidad sobre los pesos originales recae en el proyecto fuente.
- El auxiliar DFlash2 es un componente separado con su propia atribución (incoai/GLM-5.3-DFlash2); su uso debe validarse de forma independiente.
- Sin métricas de rendimiento verificadas: no hay benchmarks ni cifras de latencia/throughput publicadas.

## Enlaces
- Hugging Face: https://huggingface.co/manateelazycat/GLM-5.3-Full-EXLR8-Thor-TP2
- Checkpoint fuente: https://huggingface.co/kindlingai/glm-5.3-exlr8-k2-k3-k4
- Licencia: https://huggingface.co/kindlingai/glm-5.3-exlr8-k2-k3-k4/blob/a36ae4680871ffa6412061d5daf66c4d4ad5802c/LICENSE
- Auxiliar DFlash2: https://huggingface.co/incoai/GLM-5.3-DFlash2
- Revisión del auxiliar: 8f02251dc71a9da2053dfc15bfa293fbee5579b0
- Revisión del checkpoint fuente: a36ae4680871ffa6412061d5daf66c4d4ad5802c
