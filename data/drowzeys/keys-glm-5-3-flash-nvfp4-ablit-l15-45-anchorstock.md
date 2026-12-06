# drowzeys/keys-GLM-5.3-Flash-NVFP4-ablit-l15-45-anchorstock

## Resumen

keys-GLM-5.3-Flash-NVFP4-ablit-l15-45-anchorstock es un ajuste fino no oficial del modelo RedHatAI/GLM-5.3-Flash-NVFP4, publicado por el usuario drowzeys en Hugging Face. Se trata de una variante "abliterated" (es decir, con las direcciones de rechazo parcialmente eliminadas del espacio de activaciones) del GLM-5.3 Flash en formato NVFP4, un modelo multimodal de tipo image-text-to-text con arquitectura Mixture of Experts y aproximadamente 169.120 millones de parametros totales segun los pesos en safetensors.

El modelo hereda la base GLM-5.3 Flash, orientada a conversacion, razonamiento y comprension de imagenes, y anade una intervencion de abliteracion en las capas 15 a 45, junto con un mecanismo de "anchor stock" (tensores ancla) que busca preservar el comportamiento del modelo original en las capas no modificadas. El resultado es un modelo sin los filtros de rechazo habituales, empaquetado en cuantizacion NVFP4 de 4 bits mediante NVIDIA ModelOpt y compressed-tensors, pensado para despliegue en vLLM sobre hardware Blackwell como DGX Spark o GB10.

Es relevante ahora porque combina tres tendencias simultaneas: la cuantizacion de muy bajo bitwidth (NVFP4) para servir modelos de gran tamano en hardware de consumo profesional, la proliferacion de variantes abliterated para investigacion sobre alineamiento, y el interes por modelos MoE multimodales con licencia permisiva. Conviene senalar que el repositorio esta restringido (gated), requiere aceptar condiciones y cuenta con un volumen de descargas muy bajo (85 en el momento de la consulta), lo que limita la evidencia empirica disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer multimodal, familia GLM-5.3 Flash |
| Parametros totales | 169.120.127.838 (aprox. 169,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato de punto flotante de NVIDIA), etiquetado como 8-bit en los tags del repo; pesos cuantizados con ModelOpt y compressed-tensors |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de la familia GLM-5.3 Flash, con capacidad multimodal de entrada image-text-to-text. El tag `glm5_next` sugiere una generacion interna de la arquitectura GLM posterior a GLM-4.5, aunque no se dispone de documentacion tecnica publica en la informacion proporcionada sobre el numero de expertos, el ratio de activacion ni la dimension oculta. El modelo base es RedHatAI/GLM-5.3-Flash-NVFP4, una distribucion cuantizada en NVFP4 preparada por Red Hat AI sobre los pesos originales de GLM-5.3 Flash.

El ajuste fino de drowzeys aplica abliteracion en el rango de capas 15 a 45, una tecnica que identifica la direccion de activacion asociada al rechazo y la proyecta fuera del espacio residual. La particularidad de esta variante es el uso de "anchored tensors" o tensores ancla, que segun la nomenclatura del repositorio servirian para fijar el comportamiento de referencia y reducir el dano colateral en capacidades generales. No se dispone de informacion sobre el dataset de calibracion, el numero de tokens utilizados, ni si hubo etapas de RLHF o DPO posteriores. Tampoco hay datos publicados sobre innovaciones de decodificacion o atencion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Comprension de imagenes y respuesta sobre contenido visual (pipeline image-text-to-text).
- Razonamiento y resolucion de problemas de varios pasos, heredado del modelo base GLM-5.3 Flash.
- Generacion de codigo y matematicas, segun las capacidades declaradas de la familia GLM.
- Comportamiento sin filtros de rechazo en las capas intervenidas (abliterated, uncensored), orientado a investigacion sobre alineamiento y robustez.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`) y con el motor vLLM.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la informacion disponible.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como varian las respuestas ante la eliminacion de la direccion de rechazo en las capas 15 a 45, comparando con el modelo base sin modificar y midiendo la degradacion en tareas de utilidad.
- Evaluacion de tecnicas de abliteracion: al incluir tensores ancla, sirve como banco de pruebas para medir si el anclaje preserva capacidades generales (razonamiento, codigo) frente a abliteraciones convencionales.
- Despliegue en hardware Blackwell de gama profesional: la cuantizacion NVFP4 y la orientacion a DGX Spark y GB10 permiten servir un MoE de 169 mil millones de parametros en un equipo de escritorio con aceleracion de 4 bits.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y razonar sobre diagramas, capturas o formularios en flujos internos donde no se requieren filtros de contenido corporativos.
- Generacion de codigo en pipelines internos: integrable via vLLM como endpoint compatible con la API de OpenAI, util para autocompletado y refactorizacion en entornos controlados.
- Analisis de contenido sin restricciones para moderacion y red teaming: util para generar casos adversarios y calibrar clasificadores de seguridad propios, dado su comportamiento sin censura.
- Prototipado multimodal bilingue ingles-chino: adecuado para equipos que trabajan con documentacion tecnica en ambos idiomas y necesitan un unico modelo para texto e imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 169,1 mil millones de parametros en NVFP4 (4 bits), el peso ronda los 85-90 GB; anadiendo cache KV y overhead de ejecucion, se recomienda un minimo de 96-128 GB de memoria agregada.
- GPU recomendadas: NVIDIA Blackwell (GB10 en DGX Spark, B200), y por capacidad de memoria H100 80 GB en configuracion multi-GPU o H200 141 GB.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en una RTX 5090 (32 GB) en su forma actual; requeriria cuantizaciones adicionales (GGUF Q4 o inferiores) y offloading, no disponibles en el repositorio.
- Opciones de despliegue: vLLM es el motor declarado (tags `vllm`, `compressed-tensors`, `modelopt`); transformers como libreria de referencia; llama.cpp, Ollama y TGI no estan confirmados para NVFP4.
- Latencia y throughput: no disponibles. El repo ocupa 392,6 GB, lo que sugiere la presencia de pesos adicionales o checkpoints intermedios mas alla del tensor cuantizado principal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keys-GLM-5.3-Flash-NVFP4-ablit-l15-45-anchorstock | 169,1 B (MoE) | no disponible | NVFP4 | MIT | Gated, 85 descargas |
| RedHatAI/GLM-5.3-Flash-NVFP4 (base) | 169,1 B (MoE) | no disponible | NVFP4 | no disponible en la informacion | Publico |
| GLM-5.3 Flash (original) | no disponible | no disponible | BF16/FP8 probablemente | no disponible en la informacion | Publico |

No se dispone de datos de rendimiento comparado ni de especificaciones completas de los modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y disponibilidad.

## Limitaciones y advertencias

- La abliteracion elimina parcialmente los mecanismos de rechazo, lo que puede producir contenido danino, sesgado o legalmente problematico; no es apto para aplicaciones de cara al publico sin capas de moderacion adicionales.
- Riesgo elevado de alucinacion en dominios especializados, agravado por la falta de benchmarks publicados que permitan cuantificar la degradacion respecto al modelo base.
- Solo se declaran ingles y chino; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- La licencia MIT se aplica al repositorio del ajuste, pero las condiciones del modelo base GLM-5.3 Flash y de la distribucion de Red Hat AI deben verificarse por separado antes de uso comercial.
- El repositorio esta restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que anade friccion a la reproducibilidad y a la integracion en CI/CD.
- El tag de cuantizacion indica "8-bit" mientras que el nombre y los tags del cuerpo indican NVFP4; esta inconsistencia debe resolverse inspeccionando los metadatos de compressed-tensors antes de desplegar.
- Ausencia de datos sobre contexto maximo, parametros activos y composicion del dataset de entrenamiento impide estimar costes de inferencia y planificar cargas de trabajo de contexto largo.
- El volumen de descargas (85) y la ausencia de evaluaciones independientes implican que el modelo no ha sido validado por la comunidad.
- El soporte de tool calling y de agentes no esta confirmado, por lo que no deberia asumirse en disenos de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drowzeys/keys-GLM-5.3-Flash-NVFP4-ablit-l15-45-anchorstock
- Modelo base: https://huggingface.co/RedHatAI/GLM-5.3-Flash-NVFP4
- Perfil del autor: https://huggingface.co/drowzeys
