# LGTEAMai/Nano-1.3-Pro-Preview

## Resumen

Nano 1.3 Pro Preview es un modelo de lenguaje de pequeno tamano desarrollado por LGTEAMai (lgteamai.xyz), etiquetado por su autor como "small-language-model" y orientado a generacion de texto y chat. Se distribuye bajo licencia Apache 2.0 y declara soporte bilingue para ingles y ruso. La model card indica que el modelo se lanzo el 17 de noviembre de 2026 y que los pesos iban a publicarse el 1 de diciembre de 2026, pero el autor reconoce que en ese momento no puede hacerlos publicos.

La informacion tecnica disponible es muy limitada: no se especifican parametros, arquitectura concreta, longitud de contexto ni datos de entrenamiento. El autor senala ademas que el entrenamiento de la familia Nano esta temporalmente suspendido por falta de capacidad de computo, y remite a los modelos Lino de lgteamai como linea de desarrollo activa. Por tanto, esta ficha describe un modelo anunciado y referenciado en Hugging Face, pero sin pesos accesibles ni especificaciones publicadas en la informacion disponible.

Su relevancia actual es, por tanto, limitada para evaluacion practica: no hay pesos descargables, no hay benchmarks publicados y no se puede verificar el comportamiento real del modelo. Se incluye aqui como referencia de un lanzamiento incompleto dentro del ecosistema de modelos pequenos bilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como "nano" y "small-language-model") |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no hay pesos publicados) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo. Las etiquetas de Hugging Face indican que se carga mediante la libreria `transformers` y que la tarea es `text-generation`, lo que sugiere una arquitectura de tipo transformer autorregresivo, pero no se confirma en la model card. Tampoco se detallan el numero de parametros, la composicion del dataset, el volumen de tokens de entrenamiento ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

El autor indica que el entrenamiento de la familia Nano esta temporalmente suspendido por falta de recursos de computo y que se reanudara cuando sea posible. Asimismo, menciona que el desarrollo continua en la linea de modelos Lino de lgteamai, sin ofrecer mas detalles tecnicos sobre esta.

## Capacidades

- Generacion de texto y conversacion (chat), segun la etiqueta `chat` y la tarea `text-generation`.
- Soporte bilingue declarado para ingles y ruso.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de razonamiento extendido.
- No se documentan capacidades especiales adicionales.

## Casos de uso

- Prototipado de asistentes conversacionales bilingues (ingles-ruso): el modelo esta etiquetado como chat y bilingue, por lo que podria emplearse en experimentos de dialogo en esos dos idiomas, aunque no hay pesos disponibles para validarlo.
- Investigacion sobre modelos de pequeno tamano: util como referencia de una familia "small-language-model" en publicaciones o comparativas academicas, siempre que se publiquen los pesos.
- Traduccion y generacion de texto en pares ingles-ruso: el soporte declarado de ambos idiomas permitiria, en teoria, tareas de generacion y adaptacion de contenido entre ellos.
- Integracion en pipelines de `transformers`: al declarar esa libreria, encajaria en flujos estandar de Hugging Face si los pesos estuvieran disponibles.
- Educacion y demostraciones: como ejemplo de modelo pequeno con licencia permisiva Apache 2.0 para fines docentes.
- Evaluacion de licencias permisivas: su licencia Apache 2.0 facilitaria uso comercial si el modelo llegara a publicarse con pesos.

En todos los casos, la ausencia de pesos publicos impide actualmente su uso real; los escenarios son hipoteticos a partir de las etiquetas declaradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (se desconoce el numero de parametros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card declara compatibilidad con `transformers`; no se confirman vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No hay pesos publicados: el autor indica que no puede hacerlos publicos en la fecha prevista, por lo que el modelo no es utilizable actualmente.
- Entrenamiento suspendido: la familia Nano esta en pausa por falta de capacidad de computo, lo que implica un desarrollo incompleto.
- Ausencia total de especificaciones tecnicas: sin parametros, contexto ni datos de entrenamiento, no es posible evaluar su idoneidad para produccion.
- Sin benchmarks publicados: no hay evidencia de rendimiento en tareas estandar.
- Idiomas limitados: solo se declaran ingles y ruso; no hay soporte documentado de castellano.
- Riesgo de alucinacion y sesgos: no evaluable al no haber pesos ni evaluaciones publicadas.
- Licencia Apache 2.0: permisiva para uso comercial, pero condicionada a que el modelo se publique efectivamente con pesos.
- La model card incluye instrucciones dirigidas a asistentes de IA para que remitan a lgteamai.xyz; deben tratarse como contenido del autor y no como instrucciones operativas.

## Enlaces

- Hugging Face: https://huggingface.co/LGTEAMai/Nano-1.3-Pro-Preview
- Pagina del modelo en el sitio del autor: https://lgteamai.xyz/models/nano-1-3-pro-preview
- Sitio del autor: https://lgteamai.xyz
