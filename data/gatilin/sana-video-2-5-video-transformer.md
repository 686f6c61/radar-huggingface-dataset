# gatilin/sana-video-2.5-video-transformer

## Resumen

SANA-Video 2.5 video transformer es un paquete parcial de pesos extraído del checkpoint completo de SANA-Video 2.5, un modelo de generación de vídeo desarrollado por NVIDIA Labs (NVlabs) y publicado originalmente por Efficient-Large-Model. La extracción, realizada por el usuario gatilin, aísla los 990 tensores con prefijo `video.*` del transformer de vídeo, preservando nombres y valores originales del checkpoint fuente fijado a la revisión `ec70d70e060b94bacf1843b5e9b5664620583486`.

Se trata de un componente de arquitectura diffusion-transformer, no de un pipeline autónomo. En el modelo oficial, el transformer de vídeo se empareja en cada nivel de profundidad con un transformer de audio mediante mecanismos de cross-attention audio-vídeo; esos parámetros residen en una extracción separada. El paquete excluye también el codificador de texto, los VAE de audio y vídeo, el scheduler y el resto de dependencias de ejecución.

Su relevancia es fundamentalmente práctica: permite a investigadores inspeccionar, reutilizar o reconstruir el backbone de vídeo de SANA-Video 2.5 sin descargar el checkpoint completo de 33,8 GB. No obstante, no es utilizable por sí solo para generar vídeo ni contenido audiovisual; requiere el resto de componentes del runtime upstream. La licencia es Apache-2.0 sobre los pesos extraídos y las referencias de código incluidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | diffusion transformer (componente de vídeo de SANA-Video 2.5) |
| Parametros totales | no disponible (990 tensores `video.*`; recuento de parámetros no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar documentada) |
| Idiomas soportados | no disponible (modelo de generación de vídeo, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`video.safetensors`) |

## Arquitectura y entrenamiento

El componente extraído corresponde al transformer de difusión que procesa el flujo latente de vídeo dentro de SANA-Video 2.5. La arquitectura completa del modelo oficial combina, a cada nivel de profundidad, un transformer de vídeo y un transformer de audio unidos por cross-attention audio-vídeo; esta extracción contiene únicamente la rama de vídeo. Los 990 tensores incluyen, entre otros, el embedding de parches (`video.x_embedder.proj.weight`) y las proyecciones QKV del primer bloque, verificados mediante una prueba de humo con entradas sintéticas en CPU que produjo salidas finitas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO u otras etapas de ajuste. El paquete incluye los ficheros `sana_video25.py` y `sana_video2.py` como referencias de código fuente, pero no empaqueta el runtime upstream completo. La procedencia se documenta en `extraction.json` y la validación en `validation.json`; el fichero upstream completo de 33,8 GB no fue descargado ni hasheado de forma independiente, aunque se comprobó que el mirror de ModelScope presenta el mismo SHA-256 y tamaño que el checkpoint de Hugging Face fijado.

## Capacidades

- Generación de vídeo: el componente forma parte del backbone de difusión para síntesis de vídeo, pero no puede ejecutarse de forma aislada.
- Inspección de pesos: permite cargar y examinar tensores individuales con `safetensors.safe_open`.
- Reutilización de backbone: sirve como base para reconstruir el pipeline completo junto con el transformer de audio y los componentes excluidos.
- Integración audiovisual: diseñado para operar en tándem con el transformer de audio mediante cross-attention a cada profundidad.
- Generación de texto, razonamiento, código o matemáticas: no aplica; no es un modelo de lenguaje.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: no aplica.
- Capacidades especiales (thinking mode, visión, audio): no aplica directamente; el audio se gestiona en la extracción separada.

## Casos de uso

- Investigación sobre arquitecturas de difusión para vídeo: cargar los tensores `video.*` para analizar la estructura interna del transformer, los embeddings de parches y las proyecciones de atención sin descargar el checkpoint completo de 33,8 GB.
- Reconstrucción del pipeline completo: combinar este paquete con la extracción del transformer de audio y los componentes upstream (codificador de texto, VAE, scheduler) para reproducir SANA-Video 2.5 en un entorno controlado.
- Experimentos de fine-tuning parcial: reutilizar el backbone de vídeo como inicialización para tareas de generación de vídeo específicas, manteniendo congeladas o ajustando selectivamente las capas.
- Auditoría de pesos y reproducibilidad: verificar la integridad de los tensores frente al checkpoint fuente fijado a una revisión concreta, útil en estudios de procedencia y validación de modelos.
- Desarrollo de herramientas de inspección: emplear el fichero `extraction.json` y los scripts de referencia como plantilla para extraer selectivamente otros componentes de modelos de difusión de gran tamaño.
- Investigación sobre cross-attention audio-vídeo: estudiar cómo se acoplan las ramas de vídeo y audio en el modelo oficial, comparando esta extracción con la del transformer de audio.
- Docencia y divulgación técnica: mostrar la anatomía de un diffusion transformer de vídeo de forma aislada, sin la complejidad del runtime completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta una prueba de humo con entradas sintéticas en CPU sobre el embedding de parches y la proyección QKV del primer bloque, que no constituye una evaluación de calidad de generación ni de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el paquete no es ejecutable de forma autónoma y el modelo completo requiere los componentes excluidos.
- Tamaño en disco: 28,6 GB para el repositorio; el fichero `video.safetensors` contiene los 990 tensores extraídos.
- GPU recomendadas: no disponible; depende del pipeline completo reconstruido.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del componente de vídeo por sí solo ya es considerable y el pipeline completo excede con toda probabilidad GPUs de consumo.
- Opciones de despliegue: no disponible para este paquete aislado; el modelo oficial se ejecuta mediante el código de NVlabs/Sana.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SANA-Video 2.5 video transformer (esta extracción) | Componente de vídeo (diffusion transformer) | no disponible | no disponible | Apache-2.0 | Hugging Face (parcial) |
| SANA-Video 2.5 (oficial) | Pipeline audiovisual completo | no disponible | no disponible | Apache-2.0 (según upstream) | Hugging Face / ModelScope |
| SANA-Video 2.5 audio transformer (extracción) | Componente de audio | no disponible | no disponible | Apache-2.0 | Hugging Face (parcial) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: no genera vídeo ni audio por sí solo; requiere el transformer de audio, el codificador de texto, los VAE y el scheduler del runtime upstream.
- Extracción no oficial: realizada por un tercero (gatilin), no por NVlabs ni por Efficient-Large-Model.
- Validación limitada: solo se comprobó la coincidencia de nombres y formas con la cabecera del checkpoint fuente y una prueba de humo en CPU; no se cargó el modelo nativo completo ni se ejecutó un bloque de atención completo.
- Integridad no verificada al 100 %: el fichero upstream de 33,8 GB no fue descargado ni hasheado de forma independiente; solo se comprobaron rangos de bytes seleccionados.
- Riesgo de desalineación con el upstream: si el checkpoint fuente cambia de revisión, los tensores pueden no coincidir con versiones futuras del modelo oficial.
- Licencias de terceros: los componentes excluidos (codificador de texto, VAE, etc.) tienen sus propias licencias, que deben revisarse antes de un uso comercial del pipeline reconstruido.
- Sin información sobre sesgos, alucinación o limitaciones idiomáticas: al no ser un modelo de lenguaje, estas categorías no aplican directamente, pero la calidad de generación del pipeline completo no está evaluada en esta ficha.
- Uso comercial: la licencia Apache-2.0 cubre los pesos extraídos y las referencias de código, pero el uso comercial del pipeline completo depende de los componentes de terceros.

## Enlaces

- Hugging Face (esta extracción): https://huggingface.co/gatilin/sana-video-2.5-video-transformer
- Transformer de audio extraído: https://huggingface.co/gatilin/sana-video-2.5-audio-transformer
- Checkpoint base oficial: https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5
- Código fuente SANA (NVlabs): https://github.com/NVlabs/Sana/tree/21146e6d9b154bb9e5821d8c8f4f22afec7746d6
- Mirror en ModelScope: no disponible en la información proporcionada
