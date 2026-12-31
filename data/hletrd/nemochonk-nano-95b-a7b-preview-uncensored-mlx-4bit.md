# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario hletrd. Se trata de una variante "uncensored" / "abliterated" del modelo base de Mistral AI, es decir, con las capas de rechazo eliminadas o atenuadas mediante tecnicas de abliteration, orientada a entornos donde se requiere una respuesta sin filtros editoriales del emisor.

El modelo base se etiqueta como `mistral_large5`, con arquitectura de mezcla de expertos (MoE) segun el sufijo A7B del nombre (aproximadamente 95.000 millones de parametros totales y unos 7.000 millones activos por token, segun la convencion de nomenclatura). La pipeline declarada es `image-text-to-text`, lo que indica soporte multimodal de entrada imagen mas texto, aunque no se detallan las capacidades exactas de vision.

Su relevancia actual radica en que ofrece una version ejecutable en hardware Apple Silicon (MLX) y cuantizada a 4 bits (mxfp4) de un modelo MoE de gran tamano, con pesos en safetensors y un tamano de repositorio de 56,7 GB. El acceso esta restringido (gated) y la licencia es la mistral-5-ecosystem-open-weight-license, con descargas registradas de 147 y sin likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia mistral_large5 (no se detalla el detalle interno en la informacion disponible) |
| Parametros totales | Aproximadamente 95B (segun nomenclatura 95B; recuento no verificado) |
| Parametros activos | Aproximadamente 7B (segun sufijo A7B; recuento no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits, formato mxfp4 (MLX) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (acceso restringido/gated) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base, mistralai/NemoChonk-Nano-95B-A7B-Preview, pertenece a la familia mistral_large5 y emplea una arquitectura de mezcla de expertos con unos 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token. La pipeline image-text-to-text sugiere que el modelo incorpora un componente multimodal que acepta imagenes junto a texto, si bien la informacion disponible no detalla el encoder visual ni la resolucion soportada.

La variante publicada por hletrd no es un modelo entrenado desde cero, sino una cuantizacion a 4 bits en mxfp4 para el runtime MLX de Apple, aplicada sobre una version "uncensored/abliterated" del modelo base. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o similares. La abliteration implica la modificacion de los pesos para suprimir direcciones de activacion asociadas al rechazo de solicitudes, lo que altera el comportamiento del modelo respecto al original.

## Capacidades

- Generacion de texto autoregresiva en un modelo MoE de gran escala con activacion dispersa (el sufijo A7B indica unos 7B activos por token).
- Procesamiento multimodal de entrada imagen mas texto, segun la pipeline declarada (image-text-to-text).
- Comportamiento "uncensored" derivado de abliteration: menor tendencia a rechazar solicitudes.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues especificas: no disponibles (idiomas listados como no disponibles).
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Ejecucion nativa en Apple Silicon mediante MLX con pesos cuantizados a 4 bits.

## Casos de uso

- Investigacion sobre abliteration y alineacion: comparar el comportamiento del modelo base frente a la version uncensored para medir el efecto de la eliminacion de capas de rechazo sobre distintas tareas.
- Evaluacion de modelos MoE cuantizados en Apple Silicon: probar el rendimiento de un MoE de ~95B totales y ~7B activos en mxfp4 sobre hardware de Apple con MLX, midiendo latencia y uso de memoria.
- Experimentos de investigacion en seguridad y red teaming: usar la variante sin filtros para estudiar respuestas no alineadas en entornos controlados de evaluacion.
- Prototipado local de flujos imagen-texto: explorar aplicaciones que reciben imagenes y texto como entrada en un entorno de desarrollo con hardware Apple.
- Generacion de texto en investigacion academica sobre modelos de codigo abierto: analizar el impacto de la cuantizacion a 4 bits en la calidad de salida respecto al modelo en precision completa.
- Evaluacion comparativa de licencias y acceso: servir como caso de estudio sobre modelos gated con licencias propietarias tipo "open weight" y sus restricciones para despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El tamano del repositorio es de 56,7 GB, lo que indica un requisito de almacenamiento de al menos esa cifra para descargar los pesos cuantizados.
- La cuantizacion a 4 bits (mxfp4) reduce la huella de memoria respecto a los pesos en precision completa, pero no se especifica la VRAM ni la memoria unificada necesaria para inferencia.
- El formato MLX esta orientado a Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra); no se indica compatibilidad con GPU NVIDIA.
- Opciones de despliegue: MLX (libreria declarada en la model card). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit | ~95B totales / ~7B activos (según nombre, no verificado) | No disponible | mistral-5-ecosystem-open-weight-license | Disponible (gated) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | ~95B totales / ~7B activos (según nombre, no verificado) | No disponible | mistral-5-ecosystem-open-weight-license | Disponible (gated) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La abliteration puede degradar la calidad del modelo en tareas que requieren razonamiento prudente, y aumenta el riesgo de respuestas inapropiadas o daninas en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad de la variante cuantizada.
- La cuantizacion a 4 bits (mxfp4) introduce perdida de precision respecto al modelo base, sin datos sobre la magnitud de la degradacion.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones propias que deben revisarse antes de cualquier uso comercial; no es una licencia permisiva tipo Apache o MIT.
- El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- No se especifican idiomas soportados, longitud de contexto ni requisitos de hardware oficiales.
- Modelo con 147 descargas y 0 likes: sin evidencia comunitaria de uso o validacion en produccion.
- El nombre indica tamano (~95B) pero el recuento de parametros no esta verificado y no debe inferirse de el ni el tamano de pesos ni la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
