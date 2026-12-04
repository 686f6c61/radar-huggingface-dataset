# KRxEspork-JiWu/JiWu-SysAgent-A1.1-3.5b

## Resumen

JiWu-SysAgent-A1.1-3.5b es un modelo de lenguaje de 3.500 millones de parametros publicado por el colectivo KRxEspork-JiWu en Hugging Face. Se trata de un ajuste fino (finetune) del modelo JiWu-SysAgent-2.5b-A1-flash, orientado a tareas de agente de sistema y especializado en chino tradicional con enfoque en Taiwan. El modelo se distribuye bajo licencia Apache 2.0 y con acceso restringido (gated), lo que obliga a aceptar condiciones en la plataforma antes de descargarlo.

La ficha tecnica publica es muy escasa: no se detallan arquitectura interna, composicion del dataset de entrenamiento, numero de tokens vistos ni resultados de evaluacion. La etiqueta "endpoints_compatible" sugiere que puede desplegarse mediante la infraestructura de inference endpoints de Hugging Face, y la libreria declarada es transformers. El salto de 2.5b a 3.5b en el nombre respecto al modelo base indica un aumento de parametros, pero no se especifica si procede de un upcycling, de un modelo base distinto o de un reentrenamiento.

Por su tamano y su enfoque en chino tradicional de Taiwan, el modelo se posiciona en el segmento de asistentes ligeros desplegables en hardware modesto, con capacidad de ejecucion local. Es relevante para desarrolladores que necesiten un agente de sistema en ese idioma y prefieran una licencia permisiva, aunque la ausencia de benchmarks publicos limita seriamente cualquier evaluacion objetiva previa a su adopcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers; detalles no publicados) |
| Parametros totales | 3.5B (segun denominacion del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (compatible con transformers; no se listan GGUF/AWQ/GPTQ) |
| Idiomas soportados | zh (chino; etiqueta Traditional-Chinese / Taiwan) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (libreria transformers; no se confirma safetensors) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo. La etiqueta de libreria es transformers y el modelo base declarado es JiWu-SysAgent-2.5b-A1-flash, sobre el que se aplica un ajuste fino. El nombre incluye "3.5b" frente a los "2.5b" del base, pero la model card no explica el origen de esa diferencia de parametros ni si implica cambios estructurales.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset, ni sobre si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT supervisado. La unica informacion contextual es la orientacion a chino tradicional de Taiwan y a tareas de agente de sistema, lo que sugiere un entrenamiento centrado en instrucciones y control de sistema en ese idioma. Cualquier afirmacion adicional sobre innovaciones tecnicas (atencion lineal, decodificacion especulativa, etc.) seria especulativa y no se incluye.

## Capacidades

- Generacion de texto e instrucciones en chino tradicional (variante de Taiwan).
- Orientacion a tareas de agente de sistema ("SysAgent"), presumiblemente con control de comandos o flujos de sistema; no se detalla el alcance exacto.
- Soporte de tool calling / function calling: no disponible en la informacion publicada.
- Razonamiento multi-paso y agentes: no confirmado explicitamente; el nombre sugiere uso como agente, pero sin documentacion.
- Capacidades multilingues: limitadas a zh segun la etiqueta de idioma; no se declaran otros idiomas.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Asistente de sistema en chino tradicional: el modelo puede integrarse como capa de interpretacion de ordenes de usuario y traduccion a acciones de sistema en entornos localizados para Taiwan, aprovechando su especializacion idiomatica.
- Automatizacion de tareas de escritorio o servidor: por su denominacion "SysAgent" y su tamano contenido, encaja en agentes que ejecutan comandos y devuelven resultados en chino tradicional, desplegables en una sola GPU.
- Atencion al cliente en Taiwan: gestion de conversaciones en chino tradicional con un modelo ligero que puede ejecutarse en infraestructura propia, reduciendo costes frente a APIs externas.
- Procesamiento de documentacion tecnica en zh-TW: resumen y reescritura de manuales y tickets internos en la variante linguistica correcta, evitando mezclas con chino simplificado.
- Prototipado de agentes locales: al ser un modelo de 3.5B con licencia Apache 2.0, sirve para experimentar con pipelines de agentes en hardware de consumo antes de escalar a modelos mayores.
- Investigacion sobre ajuste fino en idiomas de bajos recursos: el modelo puede servir como punto de partida para estudiar el comportamiento de finetunes sobre bases pequenas en chino tradicional.
- Despliegue en entornos con requisitos de soberania de datos: al poder ejecutarse on-premise, es adecuado para organizaciones que no pueden enviar datos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7 GB solo para pesos (3.5B x 2 bytes), mas overhead de activaciones y cache KV; en la practica, 10-12 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4-5 GB de pesos; en 4 bits, 2-3 GB, aunque no se confirma que existan pesos cuantizados oficiales.
- GPU recomendadas: RTX 3090/4090 (24 GB) para fp16 sin problemas; A10G, L4 o A100 para despliegue en servidor; GPUs de 8 GB pueden bastar con cuantizacion.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB y superiores, siempre que se use cuantizacion o fp16 con contexto corto.
- Opciones de despliegue: transformers (libreria declarada), endpoints de Hugging Face (etiqueta endpoints_compatible); vLLM, llama.cpp, Ollama o TGI no estan confirmados por falta de pesos en formato compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| JiWu-SysAgent-A1.1-3.5b | 3.5B | no disponible | zh | Apache 2.0 | Acceso gated; sin benchmarks publicos |
| Qwen2.5-3B | 3.1B | 32K (128K en variantes) | multilingue (incl. zh) | Apache 2.0 | Benchmarks publicos; ecosistema amplio |
| Llama 3.2 3B | 3.2B | 128K | multilingue | Llama 3.2 Community License | Requiere cumplir politica de uso |
| Gemma 2 2B | 2.6B | 8K | multilingue | Gemma Terms of Use | Restricciones de uso comercial |

La comparativa se ofrece como referencia de categoria; no se dispone de datos de rendimiento del modelo JiWu que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicos: no es posible evaluar su calidad frente a alternativas sin pruebas propias.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatizacion de descargas en CI/CD.
- Model card practicamente vacia: sin informacion sobre datos de entrenamiento, sesgos o alineacion.
- Idioma limitado a chino tradicional: su uso en castellano u otros idiomas no esta soportado ni evaluado.
- Riesgo de alucinacion no cuantificado: al no haber evaluaciones, no se conoce su tasa de error factual.
- Posibles sesgos derivados del corpus de Taiwan: no documentados.
- Aunque la licencia es Apache 2.0, conviene verificar que el modelo base JiWu-SysAgent-2.5b-A1-flash no imponga restricciones adicionales heredadas.
- Sin confirmacion de formatos cuantizados ni de soporte en motores de inferencia populares: el despliegue en produccion requerira validacion previa.
- Modelo de nicho con 0 descargas y 0 likes: sin comunidad que reporte problemas ni correcciones.

## Enlaces

- Hugging Face: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-A1.1-3.5b
- Modelo base: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-2.5b-A1-flash
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
