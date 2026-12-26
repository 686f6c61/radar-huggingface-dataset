# ASUS-OCIS/Gemma-4-26B-A4B-ZenniAgent-GGUF

## Resumen

Gemma-4-26B-A4B-ZenniAgent-GGUF es un ajuste fino del modelo google/gemma-4-26B-A4B-it desarrollado por ASUS-OCIS, distribuido en formato cuantizado GGUF. Se trata de un modelo de mezcla de expertos (MoE) con 25.233.142.046 parametros totales (aproximadamente 26B) y 4B parametros activos por token, segun indica el sufijo A4B del nombre, orientado a tareas de agente, uso de herramientas (_tool calling_), analisis de ficheros extensos, codigo y matematicas, con soporte adicional de entrada imagen-texto.

El modelo parte del checkpoint instructivo oficial de Gemma 4 y anade fases de entrenamiento supervisado (SFT), refuerzo (RL) y destilacion _on-policy_, lo que lo convierte en una variante especializada para flujos conversacionales de agentes en lugar de un asistente generico. Su pipeline declarado en el Hub es `image-text-to-text`, y los idiomas soportados son ingles y chino.

Es relevante para desarrolladores porque ofrece un checkpoint multimodal y MoE de 26B con solo 4B parametros activos, empaquetado en GGUF, lo que reduce sustancialmente los requisitos de memoria y permitela inferencia en hardware consumer con llama.cpp u Ollama. No obstante, la distribucion es de acceso restringido y la licencia es propietaria (`asus-zenni-agent-proprietary`), lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mezcla de expertos (MoE) basada en google/gemma-4-26B-A4B-it |
| Parametros totales | 25.233.142.046 (aproximadamente 26B) |
| Parametros activos | 4B (segun el sufijo A4B del modelo base; cifra no confirmada en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas disponibles en el repo; no detalladas en la informacion) |
| Idiomas soportados | en, zh |
| Licencia | asus-zenni-agent-proprietary (pacote `other` en Hugging Face) |
| Formato de pesos | GGUF |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 36.0 GB |
| Acceso | restringido (_gated_), requiere aceptar condiciones |
| Fechas | creado 2026-12-17, actualizado 2026-12-23 |

## Arquitectura y entrenamiento

El modelo es un _finetune_ del checkpoint `google/gemma-4-26B-A4B-it`. Por el sufijo A4B y los metadatos del Hub, corresponde a una arquitectura de mezcla de expertos (MoE) con unos 26B de parametros totales y 4B activos por token. La inferencia se sirve en formato GGUF, lo que indica que el checkpoint ha sido convertido para su uso con motores de decodificacion basados en ggml (llama.cpp, Ollama y derivados). El pipeline declarado es multimodal de imagen-texto (`image-text-to-text`), lo que apunta a un codificador visual acompanando al _backbone_ de lenguaje.

Segun las etiquetas del repositorio, el entrenamiento posterior al modelo base incluye aproximaciones de ajuste supervisado (`sft`), refuerzo (`rl`) y destilacion _on-policy_ (`on-policy-distillation`). No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni detalles precisos de las fases de RL o de la innovacion concreta de la destilacion on-policy dentro del material disponible. El modelo esta especializado en agentes y uso de herramientas (`agent`, `tool-use`) y en analisis de ficheros extensos (`large-file-analysis`).

## Capacidades

- Generacion de texto conversacional multiturno con historial.
- Razonamiento y resolucion de problemas matematicos (`math`).
- Generacion de codigo (`code`).
- Uso de herramientas y _function calling_ (`tool-use`).
- Flujos de agente con razonamiento en varios pasos (`agent`).
- Analisis de ficheros extensos (`large-file-analysis`).
- Comprension de imagenes junto con texto (`image-text-to-text`).
- Soporte multilingue limitado a ingles y chino.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multiturno con historial, aunque la longitud de contexto no se detalla en la informacion disponible y hay que validarla en el repositorio.
- Generacion de codigo en pipelines de integracion continua: al soportar _tool calling_ y generacion de codigo, puede actuar como paso de revision o autocompletado dentro de un flujo CI/CD, ejecutando herramientas externas bajo una politica de permisos estricta.
- Agentes de automatizacion de escritorio y sistemas operativos: el tag `agent` y `tool-use` permite encadenar acciones (escritura de ficheros, llamadas a APIs) en tareas de varios pasos.
- Analisis de ficheros grandes (informes, codigo legado, registros): el tag `large-file-analysis` indica que fue entrenado para procesar documentos extensos, aunque conviene confirmar los limites de longitud de contexto en el repositorio.
- Asistentes de analisis de imagenes y pantallas: al ser `image-text-to-text`, sirve para describir capturas, extraer texto de imagenes o responder preguntas sobre figuras.
- Resolucion de problemas matematicos asistida: util como tutor o calculadora de apoyo en entornos educativos o de desarrollo.
- Copilotos bilingues ingles-chino: para equipos que trabajen en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 36.0 GB, lo que indica la existencia de varias cuantizaciones GGUF (supuestamente desde niveles bajos a altos) aunque no se detallan.
- Para un modelo MoE de 26B totales con 4B activos, el cuello de botella es el peso total en memoria en lugar de los parametros activos: una cuantizacion de 4 bits rondaria los 13-15 GB, mientras que un GGUF Q8 o F16 supera los 26 GB.
- GPU recomendadas: las variantes de 4 bits caben en GPU consumer de 24 GB (RTX 3090, RTX 4090); para cuantizaciones mayores o mayor contexto se recomiendan A100 40/80 GB, H100 o L40S.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con GGUF (por ejemplo, llama.cpp server o compatibles con endpoints). Motores como vLLM o TGI requieren pesos originales en safetensors, no GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASUS-OCIS/Gemma-4-26B-A4B-ZenniAgent-GGUF | 25.233.142.046 | 4B (A4B) | no disponible | asus-zenni-agent-proprietary | GGUF, acceso restringido |
| google/gemma-4-26B-A4B-it (modelo base) | 25.233.142.046 | 4B (A4B) | no disponible | terminos de Google (acceso gestionado) | pesos originales y GGUF comunitarios |
| Otros modelos MoE de 7-30B | no disponible | no disponible | no disponible | variable | no disponible |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de rendimiento ni de contexto para este checkpoint. No se dispone de informacion sobre modelos de terceros de la misma clase en la documentacion disponible.

## Limitaciones y advertencias

- Licencia propietaria (`asus-zenni-agent-proprietary`): el uso comercial y la redistribucion estan sujetos a los terminos del titular, no a una licencia de codigo abierto.
- Acceso restringido en Hugging Face: es necesario aceptar las condiciones antes de descargar los pesos.
- Idiomas: solo ingles y chino; no hay soporte garantizado de castellano.
- Contexto: no se ha documentado la longitud de contexto, lo que es critico para el caso de uso de analisis de ficheros extensos.
- Sin benchmarks publicados: no existe evidencia cuantitativa de rendimiento frente al modelo base ni frente a alternativas.
- Riesgo de alucinacion y sesgos: al ser un ajuste fino derivado de un modelo base de terceros, hereda los sesgos y tasas de alucinacion de Gemma 4, no evaluados en la informacion.
- Uso de herramientas: las capacidades de _tool calling_ y agente implican riesgo de ejecucion de acciones no deseadas; en produccion deben aplicarse capas de validacion y permisos externas.
- Cuantizacion: al distribuirse solo en GGUF cuantizado, puede haber perdida de precision frente a los pesos en punto flotante originales.
- Fecha de creacion reciente (2026-12-17): el modelo es nuevo y cuenta con 70 descargas, sin evaluacion independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ASUS-OCIS/Gemma-4-26B-A4B-ZenniAgent-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
