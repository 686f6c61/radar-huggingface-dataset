# Jose7674/rx-torax-medgemma2

## Resumen

`Jose7674/rx-torax-medgemma2` es un repositorio de Hugging Face que aloja una copia sin modificar del modelo `litert-community/medgemma-2-e4b-it-litert-lm`, en su variante cuantizada para LiteRT-LM (fichero `medgemma-2-e4b-it.litertlm`, 4,7 GB). No se trata de un modelo entrenado por el autor del repositorio, sino de un espejo publicado para que una aplicación de pruebas distribuida vía TestFlight pueda descargar los pesos en un iPhone. El autor es Jose7674 y el repositorio no registra descargas ni likes en el momento de redactar esta ficha.

El modelo subyacente pertenece a la familia MedGemma 2 de Google, una línea de modelos de lenguaje orientados al ámbito sanitario derivada de la familia Gemma. La variante E4B corresponde a una configuración de aproximadamente 4 000 millones de parámetros efectivos, con adaptación a instrucciones (sufijo `-it`) y empaquetada en el formato LiteRT-LM para inferencia en dispositivo (on-device) sobre hardware móvil. La información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada en este repositorio.

La relevancia de esta ficha es acotada: se trata de un artefacto de distribución para una app concreta, no de un lanzamiento de modelo. Su interés técnico reside en el formato LiteRT-LM, que permite ejecutar un modelo sanitario multimodal en un teléfono sin conexión, y en las restricciones de licencia HAI-DEF (Health AI Developer Foundations) que condicionan su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia MedGemma 2; no se detalla en la model card) |
| Parametros totales | no disponible (la nomenclatura E4B sugiere ~4 000 millones de parametros efectivos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | formato LiteRT-LM (`.litertlm`); nivel de cuantizacion no especificado |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF), licencia `other` con terminos adicionales |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

La model card del repositorio no aporta informacion sobre la arquitectura interna del modelo base ni sobre el proceso de entrenamiento. Por la nomenclatura (`medgemma-2-e4b-it`) se infiere que se trata de una variante de la familia MedGemma 2 de Google con adaptacion a instrucciones, pero el repositorio no documenta numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas especificas.

El unico detalle tecnico verificable es el formato de empaquetado: LiteRT-LM, el runtime de Google para ejecutar modelos de lenguaje en dispositivo. Este formato esta disenado para inferencia local en moviles y dispositivos de borde, con pesos ya convertidos y optimizados para ese runtime, lo que implica que no es directamente cargable en frameworks como PyTorch, vLLM o llama.cpp sin conversion previa.

## Capacidades

- Generacion de texto e inferencia conversacional con adaptacion a instrucciones (sufijo `-it`).
- Capacidades multimodales: la referencia a "RX Torax" en el nombre del repositorio y el uso previsto en una app de radiografia de torax sugieren soporte de entrada de imagen, aunque la model card no lo detalla explicitamente.
- Ejecucion en dispositivo (on-device) mediante LiteRT-LM, sin necesidad de conexion a un servidor.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no confirmado en la model card.

## Casos de uso

- Aplicacion movil de apoyo a la lectura de radiografias de torax: el modelo se descarga en el iPhone y permite inferencia local sobre imagenes de RX sin enviar datos a la nube, lo que reduce la exposicion de datos clinicos.
- Prototipado de asistentes clinicos offline: util para entornos sin conectividad estable (zonas rurales, ambulancias) donde se requiere respuesta inmediata sin dependencia de red.
- Demostraciones y pruebas de concepto en investigacion sanitaria: el formato LiteRT-LM facilita desplegar el modelo en dispositivos de bajo consumo para evaluar su comportamiento en escenarios reales.
- Educacion y formacion medica: uso experimental para ilustrar como un modelo de lenguaje sanitario puede integrarse en una app movil con fines docentes.
- Evaluacion comparativa de runtimes on-device: sirve como referencia para medir latencia, consumo de memoria y calidad de inferencia de LiteRT-LM frente a otras soluciones (llama.cpp, MLX).
- Distribucion controlada via TestFlight: el repositorio actua como backend de descarga de pesos para una app en fase de pruebas, lo que permite iterar sobre el modelo sin publicar en tiendas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo esta empaquetado para ejecucion en dispositivo movil. El fichero `.litertlm` ocupa 4,7 GB, por lo que se requiere al menos ese espacio libre en el dispositivo.
- GPU recomendadas: no disponible. El runtime LiteRT-LM esta orientado a aceleradores moviles (GPU integrada, NPU) de smartphones y tablets.
- Cabe en GPU de consumo: no confirmado; el formato LiteRT-LM no esta pensado para GPUs de escritorio.
- Opciones de despliegue: LiteRT-LM (runtime nativo del formato). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 E4B (este repo) | ~4B efectivos (no confirmado) | no disponible | LiteRT-LM | HAI-DEF | Hugging Face (espejo) |
| MedGemma 2 E4B original (`litert-community/medgemma-2-e4b-it-litert-lm`) | ~4B efectivos | no disponible | LiteRT-LM | HAI-DEF | Hugging Face |
| MedGemma (generacion anterior, Google) | 4B / 27B | no disponible | safetensors | HAI-DEF | Hugging Face |
| Gemma 2 2B / 9B | 2B / 9B | no disponible | safetensors, GGUF | Gemma Terms | Hugging Face |

La comparativa se limita a modelos de la misma familia o categoria sanitaria; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- El repositorio es una copia sin modificar de otro modelo; no debe citarse como trabajo original del autor.
- Uso exclusivamente experimental, educativo y de investigacion. No es un producto sanitario ni sirve para diagnosticar, segun la propia model card.
- Licencia HAI-DEF con terminos adicionales y politica de uso prohibido; es imprescindible revisar ambos documentos antes de cualquier uso comercial o clinico.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente critico en contexto sanitario.
- No se documentan sesgos conocidos, limitaciones de idioma ni comportamiento en dominios fuera del sanitario.
- El formato LiteRT-LM restringe el despliegue a dispositivos compatibles con ese runtime; no es portable a infraestructura de servidor convencional sin conversion.
- El modelo esta pensado para ejecucion local en movil, con las limitaciones de memoria y computo que ello implica.
- No se dispone de informacion sobre el proceso de entrenamiento ni de evaluaciones de seguridad clinica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jose7674/rx-torax-medgemma2
- Modelo original: https://huggingface.co/litert-community/medgemma-2-e4b-it-litert-lm
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Politica de uso prohibido HAI-DEF: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
