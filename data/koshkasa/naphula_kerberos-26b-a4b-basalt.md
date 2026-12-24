# Koshkasa/Naphula_Kerberos-26B-A4B-basalt

## Resumen
Naphula_Kerberos-26B-A4B-basalt es un paquete de pesos en formato .basalt derivado del modelo base Naphula/Kerberos-26B-A4B, publicado por Koshkasa el 20 de diciembre de 2026. Se trata de un modelo de tipo MoE (mixture of experts) de 26.000 millones de parámetros totales con 4.000 millones activos, construido a partir de una arquitectura Gemma 4 y orientado a escritura creativa, generación de ficción y roleplay sin censura ("uncensored").

Su relevancia radica en que el empaquetador incluye el "assistant drafter" de Google, el modelo google/gemma-4-26B-A4B-it-assistant, para habilitar decodificación especulativa durante la inferencia, además de haber restaurado la torre de visión del modelo. El paquete solo funciona con el runtime Basalt (https://github.com/jesdga95/basalt) y no puede cargarse con llama.cpp ni con derivados de este. La licencia declarada es Apache 2.0 y los idiomas soportados son únicamente inglés (en).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) basada en Gemma 4, según las etiquetas de la model card |
| Parametros totales | 26B (según el nombre del modelo) |
| Parametros activos | 4B (según el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | paquete .basalt con pesos cuantizados (base_model_relation: quantized); no se detallan los formatos ni niveles concretos |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | .basalt (runtime Basalt); no compatible con GGUF ni llama.cpp |

## Arquitectura y entrenamiento
El modelo es una mezcla de expertos (MoE) de 26.000 millones de parámetros totales con 4.000 millones activos, derivada de la familia Gemma 4 según las etiquetas de la model card. El base_model es Naphula/Kerberos-26B-A4B y, según la documentación del paquete, el modelo original resulta de fusiones y ajustes finos (finetunes) y abliteraciones realizadas por terceros; la model card del paquete atribuye la creación de esas variantes a sus autores respectivos. No se dispone de información sobre la composición del dataset de entrenamiento, el número de tokens, el uso de RLHF o DPO ni de técnicas de entrenamiento concretas.

En cuanto a innovaciones técnicas, esta distribución incorpora el "assistant drafter" google/gemma-4-26B-A4B-it-assistant para decodificación especulativa en el runtime Basalt, lo que facilita la generación rápida de tokens cuando el runtime lo aprovecha. Además, respecto al modelo base se ha restaurado la torre de visión, lo que reintroduce capacidades de procesamiento de imágenes. La inferencia está limitada al runtime Basalt y no funciona en llama.cpp ni en sus derivados.

## Capacidades
- Generación de texto y escritura creativa: prosa vívida, ficción, ciencia ficción, romance, suspense y horror, con etiquetas como "vivid writing", "dark writing" y "story generation".
- Generación de tramas y sub-tramas ("plot generation", "sub-plot generation") y continuación de escenas ("scene continue").
- Roleplay y conversaciones interactivas en formato multi-turno, con ajuste documentado para SillyTavern mediante presets de nohurry.
- Modo sin censura ("uncensored") que permite lenguaje fuerte o "swearing".
- Procesamiento de imágenes: incluye vision tower restaurada, aunque la model card no detalla tareas concretas de visión.
- Decodificación especulativa habilitada por el assistant drafter de Gemma 4 dentro del runtime Basalt.
- Capacidades multilingües limitadas: solo inglés.
- No se documenta tool calling, uso de agentes ni razonamiento multi-paso.

## Casos de uso
- Escritura y publicación de ficción interactiva: el modelo puede generar capítulos, diálogos y continuaciones coherentes con tramas existentes gracias a sus 26B de parámetros totales y su ajuste específico para narración y suspense.
- Roleplay conversacional en local con SillyTavern: puede operar como backend de personajes con conversación multi-turno, apoyado en los presets recomendados por la model card y en la decodificación especulativa para reducir latencia.
- Generación de guiones y tramas para novelas, series o juegos: la combinación de tags "plot generation" y "sub-plot generation" permite crear arcos argumentales y giros por capítulo.
- Narrativa oscura y de terror en proyectos creativos: las etiquetas "dark writing", "horror" y "uncensored" y el modo de lenguaje fuerte facilitan textos sin restricciones para público adulto.
- Continuación de escenas y edición de borradores: la etiqueta "scene continue" permite usar el modelo para completar pasajes a partir de contexto parcial en herramientas de escritura.
- Prototipado de chatbots de acompañamiento o narrativa para entornos de desarrollo: gracias al formato MoE con 4B activos, es viable probar en GPU de gama alta hipotética dentro del runtime Basalt, aunque requiere el propio runtime.
- Desarrollo de demos de escritura guiada en inglés: su soporte de inglés y su licencia Apache 2.0 facilitan su despliegue en proyectos privados sin restricciones comerciales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el repo pesa 18,4 GB en formato .basalt cuantizado; el modelo cuenta con 26B parámetros totales y 4B activos, por lo que la memoria de carga será proporcional al tamaño del paquete (aproximadamente 18-20 GB de VRAM o más si la cuantización lo exige).
- GPU recomendadas: se requiere apoyo del runtime Basalt; para un paquete de 18,4 GB guarden margen, GPU con al menos 24 GB de VRAM (por ejemplo RTX 3090, RTX 4090, A100 o H100). Los requisitos exactos no están documentados por el autor.
- Cabe en consumer GPU: probablemente en GPU con 24 GB o más (RTX 4090) si se respeta el tamaño del paquete; no hay datos oficiales.
- Opciones de despliegue: exclusivamente el runtime Basalt (https://github.com/jesdga95/basalt). No es compatible con llama.cpp, Ollama ni, por extensión, con runtimes basados en GGUF. La model card no menciona vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Naphula_Kerberos-26B-A4B-basalt | 26B totales / 4B activos | no disponible | Apache 2.0 | runtime Basalt (.basalt) | Paquete del modelo base con drafter de Gemma 4 y vision tower restaurada |
| Naphula/Kerberos-26B-A4B | 26B totales / 4B activos | no disponible | no disponible | Hugging Face (otro formato) | Modelo base; soportado por runtimes estándar si se dispone de pesos en formato convencional |
| google/gemma-4-26B-A4B-it-assistant | no disponible | no disponible | no disponible | Hugging Face | Modelo drafter oficial de Gemma 4 incluido en el paquete para decodificación especulativa |

## Limitaciones y advertencias
- Solo funciona con el runtime Basalt; no se puede cargar con llama.cpp, Ollama ni derivados basados en GGUF, lo que restringe drásticamente las opciones de despliegue.
- El modelo solo soporta inglés; no hay soporte documentado para castellano u otros idiomas.
- El contenido es "uncensored", con posibles alucinaciones, lenguaje soez y narrativas sensibles; se recomienda supervisión y filtros de salida para producción.
- La model card advierte que el empaquetado es la única contribución de Koshkasa; la fusión, finetunes y abliteraciones provienen de autores terceros, por lo que puede haber riesgos de calidad o procedencia de datos no documentados.
- La licencia Apache 2.0 es permisiva para uso comercial, pero debe verificarse que la cadena de modelos derivados comparte esas condiciones, dato no documentado en la model card.
- No hay información sobre longitud de contexto, cuantizaciones concretas ni benchmarks, lo que impide estimar latencia o calidad comparada sin pruebas propias.
- Aunque se ha restaurado la torre de visión, la model card no describe tareas concretas de visión ni límites de resolución.

## Enlaces
- Hugging Face: https://huggingface.co/Koshkasa/Naphula_Kerberos-26B-A4B-basalt
- Modelo base: https://huggingface.co/Naphula/Kerberos-26B-A4B
- Drafter de Gemma 4: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Runtime Basalt: https://github.com/jesdga95/basalt
- Presets de SillyTavern recomendados: https://huggingface.co/nohurry/sillytavern
