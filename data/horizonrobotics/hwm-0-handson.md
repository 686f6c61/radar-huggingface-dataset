# HorizonRobotics/HWM-0-HandsOn

## Resumen

HWM-0 HandsOn es un checkpoint de pesos de política (policy) del modelo HWM-0 publicado por HorizonRobotics, orientado a la evaluación simulada de la suite oficial HandsOn dentro del pipeline de robótica de Hugging Face. El repositorio, con un tamaño de 27,4 GB, incluye el transformer HWM-0 en formato Safetensors, un codificador de texto congelado, un VAE de vídeo congelado y los ficheros de configuración del scheduler y del procesador, con `model_index.json` enumerando los componentes del pipeline.

Se trata de un modelo de robótica (pipeline `robotics`) construido sobre la librería `hwm` y la familia de herramientas de `diffusers`, lo que sugiere un diseño de política condicionada por texto y por observaciones visuales, generando acciones o trayectorias a partir de representaciones de vídeo. La relevancia actual del modelo reside en que ofrece pesos listos para usar en un entorno de evaluación simulado, de modo que investigadores en aprendizaje por refuerzo y robótica pueden reproducir resultados sin reentrenar el transformer base, y en que se distribuye con verificación mediante `SHA256SUMS` para garantizar la integridad de los 27,4 GB de pesos.

El repositorio tiene un uso muy reducido (30 descargas y 0 likes en el momento de la consulta), fue creado el 16 de diciembre de 2026 y actualizado el 23 de diciembre de 2026. La model card es escueta y no documenta número de parámetros, longitud de contexto, idiomas, licencia ni datos de entrenamiento, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer HWM-0 para políticas de robótica, con codificador de texto congelado y VAE de vídeo congelado; integrado en pipeline tipo diffusers |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en Safetensors, presumiblemente sin cuantizar; no se documenta) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Safetensors (verificable con `SHA256SUMS`) |
| Tamano del repositorio | 27,4 GB |
| Libreria | hwm |
| Pipeline | robotics |
| Entorno de evaluacion | Suite simulada HandsOn |
| Fecha de creacion | 2026-12-16 |
| Ultima actualizacion | 2026-12-23 |

## Arquitectura y entrenamiento

La documentación disponible indica que el snapshot incluye un transformer HWM-0 en formato Safetensors, junto con un codificador de texto congelado y un VAE de vídeo congelado, lo que encaja con una arquitectura de tipo modelo generativo condicionado por texto que opera sobre latentes de vídeo: el texto se codifica con el codificador congelado, las observaciones visuales pasan por el VAE, y el transformer HWM-0 produce la salida de política en el espacio de interés. El pipeline se describe mediante `model_index.json`, siguiendo la convención de `diffusers`.

No se dispone de información sobre la composición del dataset de entrenamiento, el número de tokens o trayectorias, ni sobre si se aplicaron técnicas de refuerzo con retroalimentación humana (RLHF), optimización directa de preferencias (DPO) u otros métodos de ajuste fino. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa, atención lineal o modos de razonamiento. El uso previsto que sí se explicita es la evaluación de la política HWM-0 en la suite oficial HandsOn en simulación.

## Capacidades

- Generación de políticas de robótica en el entorno simulado HandsOn, condicionadas por entradas de texto y vídeo según los componentes del pipeline.
- Condicionamiento multimodal: el repositorio incluye codificador de texto y VAE de vídeo congelados, lo que permite procesar instrucciones en lenguaje natural y observaciones visuales.
- Integración con el ecosistema `diffusers` mediante `model_index.json`, scheduler y procesador incluidos.
- Verificación de integridad de los pesos mediante el fichero `SHA256SUMS`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se documentan idiomas).
- Modos especiales (thinking mode, visión, audio, etc.): no disponibles, salvo el procesamiento visual implícito en el VAE de vídeo.
- Capacidades de generación de texto, código o matemáticas: no documentadas; el modelo está orientado a robótica.

## Casos de uso

- Reproducción de resultados en la suite HandsOn: los pesos permiten ejecutar la evaluación oficial simulada sin reentrenar, lo que resulta útil para contrastar configuraciones de política y comparar con publicaciones del autor.
- Desarrollo de políticas de manipulación en simulación: el transformer HWM-0 puede emplearse para generar acciones de un manipulador a partir de observaciones de vídeo e instrucciones de texto, antes de trasladar la política a hardware real.
- Investigación en modelos generativos aplicados a robótica: al estar construido sobre `diffusers` con VAE de vídeo y codificador de texto congelados, sirve como base para estudiar cómo el condicionamiento multimodal afecta al control motor.
- Integración en pipelines de entrenamiento por refuerzo: el checkpoint puede cargarse como política inicial o de referencia en un bucle de simulación HandsOn para ajuste fino con recompensas del entorno.
- Validación de infraestructura de cifrado e integridad: el repositorio incluye `SHA256SUMS`, lo que permite integrar la verificación de hashes en pipelines de CI/CD antes de desplegar los pesos en clústeres de entrenamiento o inferencia.
- Generación de trayectorias condicionadas por vídeo: el VAE congelado y el transformer permiten experimentar con generación de vídeo o predicción de fotogramas futuros en entornos robóticos simulados, como paso previo a la planificación.
- Evaluación comparativa de políticas: investigadores que necesiten un baseline público de HWM-0 pueden usar este snapshot como referencia frente a otras políticas de robótica disponibles en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el repositorio ocupa 27,4 GB, por lo que los pesos en precisión nativa requieren al menos ese orden de magnitud de memoria, bien en GPU o mediante descarga parcial y offload.
- GPU recomendadas: no especificadas por el autor. Por tamaño de repositorio, cabría esperar GPUs de centro de datos como A100 (40/80 GB) o H100 (80 GB) para cargar el pipeline completo en memoria.
- GPU de consumo: no disponible. Es improbable que el pipeline completo con VAE de vídeo y transformer quepa en GPUs de consumo de 24 GB (RTX 4090) sin cuantización o técnicas de offload, aunque no hay datos confirmados.
- Opciones de despliegue: la librería indicada es `hwm` y el repositorio sigue convenciones de `diffusers` con `model_index.json`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, que en principio no aplican a un pipeline de robótica basado en difusión/vídeo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada, por lo que la comparativa se marca como no disponible. No obstante, en la misma categoría de políticas de robótica publicadas en Hugging Face podría buscarse entre los pipelines `robotics` de otros autores; no se incluyen datos concretos porque no han sido facilitados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al no haber información sobre el dataset de entrenamiento, no es posible evaluar sesgos de dominio, simulación a realidad o distribución de tareas.
- Riesgo de alucinación: no aplica en el sentido de generación de texto libre, pero una política entrenada en simulación puede producir acciones fuera de distribución en entornos reales; se recomienda validación física progresiva.
- Limitaciones de contexto o idioma: no se documenta longitud de contexto ni idiomas soportados, lo que impide garantizar el comportamiento con instrucciones largas o en castellano.
- Restricciones de licencia para uso comercial: la licencia figura como no disponible, por lo que no puede asumirse permiso de uso comercial; es imprescindible contactar con HorizonRobotics antes de cualquier despliegue productivo.
- Caveat de integridad: los 27,4 GB de pesos deben verificarse con `sha256sum --check SHA256SUMS` tras la descarga manual.
- Advertencia de madurez: el repositorio tiene 30 descargas y 0 likes, con una model card mínima que no describe parámetros, entrenamiento ni evaluación; se trata de un artefacto orientado a evaluación, no a producción.
- Dependencia de la librería `hwm`: el pipeline requiere esa librería específica y sus versiones compatibles de `diffusers`, scheduler y procesador; cambios de versión pueden romper la carga.
- Uso previsto restringido: la model card describe el snapshot como pesos para la suite simulada HandsOn, sin garantía de transferencia a robots reales ni a otras tareas.

## Enlaces

- Hugging Face: https://huggingface.co/HorizonRobotics/HWM-0-HandsOn
- Perfil del autor en Hugging Face: https://huggingface.co/HorizonRobotics
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
