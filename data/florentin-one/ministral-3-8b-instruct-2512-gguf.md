# florentin-one/Ministral-3-8B-Instruct-2512-GGUF

## Resumen

Ministral 3 8B Instruct 2512 es un modelo de lenguaje de tipo "tiny" desarrollado por Mistral AI, distribuido en este repositorio como cuantizaciones GGUF por el usuario florentin-one. Forma parte de la familia Ministral 3, disenada para despliegue en el borde (edge deployment), y combina un modelo de lenguaje de 8.4B parametros con un codificador visual de 0.4B, lo que da un total de 8.489.553.920 parametros. Su ventana de contexto alcanza los 256k tokens, una cifra notable para su tamano.

El modelo resuelve el problema de disponer de capacidades avanzadas (vision, agentes, function calling nativo, salida JSON y multilingueismo en once idiomas) en hardware modesto: segun la model card, cabe en 12 GB de VRAM en FP8 y menos aun con cuantizacion adicional. Esto lo hace relevante para entornos de produccion con GPUs de consumo, dispositivos perifericos y despliegues locales donde no es viable servir modelos de decenas de miles de millones de parametros.

La licencia Apache 2.0 permite uso comercial y modificacion sin restricciones de atribucion mas alla de las habituales. Este repositorio concreto ofrece los pesos en formato GGUF, lo que facilita su ejecucion con llama.cpp, Ollama y otros motores compatibles, aunque la libreria declarada en los metadatos del Hub es vllm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codificador visual (8.4B LM + 0.4B vision encoder) |
| Parametros totales | 8.489.553.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256k tokens |
| Tipos de cuantizacion | GGUF en varios niveles (niveles concretos no disponibles) |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card describe el modelo como compuesto por dos componentes principales: un modelo de lenguaje de 8.4B parametros y un codificador visual de 0.4B. No se especifica en la informacion disponible si el LM emplea atencion lineal, decodificacion especulativa u otras innovaciones de eficiencia, ni el numero exacto de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. La model card menciona que se trata de la version post-entrenada para instrucciones ("instruct post-trained version"), lo que implica una fase de ajuste tras el preentrenamiento, pero sin detallar el metodo.

El modelo esta optimizado para el borde: la model card afirma que puede ejecutarse en 12 GB de VRAM en FP8 y en menos con cuantizacion adicional. Se recomienda un system prompt claro que defina el entorno y el caso de uso, temperatura inferior a 0.1 para produccion, un conjunto reducido y bien definido de herramientas en escenarios agenticos, y relaciones de aspecto cercanas a 1:1 en las imagenes para un rendimiento visual optimo. El paper asociado (arXiv:2601.08584) es la referencia tecnica para detalles adicionales de arquitectura y entrenamiento no recogidos en la model card.

## Capacidades

- Generacion de texto y razonamiento en once idiomas: ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe.
- Vision: analisis de imagenes y generacion de respuestas basadas en contenido visual, combinado con texto.
- Function calling nativo y salida en JSON, orientado a integraciones con APIs y pipelines.
- Capacidades agenticas de varios pasos, con adherencia fuerte a system prompts.
- Soporte de conversacion multi-turno con ventana de contexto de 256k tokens.
- Optimizacion para despliegue en el borde y en hardware de gama media.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 256k tokens de ventana, manteniendo el hilo de la conversacion y consultando herramientas internas mediante function calling.
- Generacion de codigo en produccion: con salida JSON y function calling nativo, puede integrarse en pipelines de CI/CD para generar parches, resumir errores de compilacion o invocar herramientas de analisis estatico.
- Agentes autonomos de escritorio o edge: al caber en 12 GB de VRAM en FP8, puede desplegarse en estaciones de trabajo o dispositivos perifericos para tareas de automatizacion con acceso a herramientas locales.
- Analisis de documentos con imagenes: la combinacion de vision y contexto largo permite procesar capturas, diagramas o formularios escaneados junto con texto extenso en un mismo prompt.
- Asistente multilingue para soporte global: los once idiomas declarados cubren los principales mercados europeos y asiaticos, lo que permite atender consultas en el idioma del usuario sin modelos adicionales.
- Extraccion estructurada de datos: la salida JSON nativa facilita convertir texto libre o imagenes en registros estructurados para bases de datos y sistemas de facturacion.
- Resumen y clasificacion de grandes volumenes de texto: la ventana de 256k tokens permite procesar informes o expedientes completos sin fragmentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 12 GB en FP8 segun la model card; inferior con cuantizaciones GGUF mas agresivas (los niveles concretos no estan disponibles en la informacion proporcionada).
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por el perfil de VRAM, GPUs de consumo con 12 GB o mas (por ejemplo, RTX 3060 de 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090) serian candidatas, aunque esto no esta confirmado por el autor.
- Cabe en GPU de consumo: si, segun la model card, en configuraciones de 12 GB o superiores en FP8.
- Opciones de despliegue: el repositorio declara la libreria vllm; el formato GGUF permite ademas llama.cpp, Ollama y otros motores compatibles con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con modelos de la misma categoria que permitan una tabla rigurosa.

## Limitaciones y advertencias

- No se detallan sesgos conocidos en la informacion disponible; como todo modelo entrenado con datos web, es probable que herede sesgos, pero no hay documentacion al respecto.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fidelidad en la informacion disponible.
- La model card recomienda temperaturas inferiores a 0.1 para produccion; temperaturas mas altas pueden degradar la adherencia a instrucciones.
- El rendimiento visual se resiente con imagenes de relaciones de aspecto muy extremas; se recomienda recortar a proporciones cercanas a 1:1.
- El exceso de herramientas definidas en el prompt puede sobrecargar al modelo; la model card aconseja limitar su numero.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el autor advierte que no debe usarse de forma que infrinja derechos de terceros, incluida propiedad intelectual.
- Este repositorio es una cuantizacion GGUF de terceros (florentin-one), no la publicacion oficial de Mistral AI; la calidad de las cuantizaciones concretas no esta verificada en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/florentin-one/Ministral-3-8B-Instruct-2512-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
- Blog de Mistral: https://mistral.ai/news/mistral-3
- Paper: https://arxiv.org/abs/2601.08584
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
- Politica de privacidad de Mistral: https://mistral.ai/terms/
