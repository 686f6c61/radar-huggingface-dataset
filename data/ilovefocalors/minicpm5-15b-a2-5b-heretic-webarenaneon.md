# ilovefocalors/MiniCPM5-15B-A2.5B-heretic-WebarenaNeon

## Resumen

MiniCPM5-15B-A2.5B-heretic-WebarenaNeon es un modelo publicado en Hugging Face por el usuario ilovefocalors bajo licencia MIT. Por la nomenclatura del identificador, se trata de un modelo derivado de la familia MiniCPM5 con 15.000 millones de parametros totales y 2.500 millones de parametros activos, lo que sugiere una arquitectura de mezcla de expertos (MoE) con un ratio de activacion de aproximadamente 1:6. El sufijo "heretic" apunta a un proceso de desalineacion o eliminacion de rechazos (abliteration) sobre el modelo base, y "WebarenaNeon" sugiere un ajuste orientado a tareas de navegacion web o agentes tipo WebArena.

La model card publicada no contiene mas informacion que la declaracion de licencia MIT; no se documentan datos de entrenamiento, arquitectura detallada, benchmarks ni idiomas soportados. El repositorio registra cero descargas y cero likes en el momento de la consulta, y fue creado y actualizado en la misma fecha (2026-12-04), lo que indica una publicacion reciente y sin validacion comunitaria.

Por tanto, esta ficha se construye a partir de la informacion disponible en el identificador y en los metadatos del repositorio, marcando explicitamente como "no disponible" cualquier dato que el autor no haya publicado. Se recomienda precaucion antes de usar el modelo en produccion, dado el caracter no verificado del ajuste y la ausencia de evaluaciones publicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la nomenclatura sugiere transformer MoE) |
| Parametros totales | 15.000 millones (inferido del identificador) |
| Parametros activos | 2.500 millones (inferido del identificador, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card. El identificador "15B-A2.5B" es consistente con un transformer de mezcla de expertos con 15.000 millones de parametros totales y 2.500 millones activos por token, siguiendo el patron de la familia MiniCPM5. No obstante, no se confirma el numero de expertos, la estrategia de enrutamiento ni el tipo de atencion (completa, lineal o hibrida).

Tampoco se documentan los datos de entrenamiento: numero de tokens, composicion del corpus, fases de ajuste supervisado, RLHF o DPO. El sufijo "heretic" indica habitualmente un proceso de abliteration destinado a reducir las conductas de rechazo del modelo base, pero el autor no describe la metodologia aplicada. El sufijo "WebarenaNeon" sugiere un ajuste fino sobre trayectorias de navegacion web, si bien no se aporta ningun detalle sobre el dataset ni el procedimiento.

## Capacidades

- Generacion de texto y razonamiento general, presumiblemente heredados del modelo base MiniCPM5, aunque sin verificacion publica.
- Procesamiento de contexto largo: no disponible el tamano exacto de la ventana.
- Soporte de tool calling y function calling: no confirmado en la model card.
- Capacidades de agente y razonamiento multi-paso: el sufijo "WebarenaNeon" sugiere entrenamiento para entornos de navegacion web, pero no hay evidencia publicada.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no confirmado.
- Vision o audio: no disponible.

## Casos de uso

- Automatizacion de tareas de navegacion web: el sufijo "WebarenaNeon" sugiere un ajuste orientado a entornos tipo WebArena, por lo que podria emplearse en agentes que interactuan con paginas web, rellenan formularios o extraen datos. Requiere validacion previa por la ausencia de evaluaciones.
- Prototipado de agentes autonomos: con 2.500 millones de parametros activos, el coste de inferencia por token es bajo en comparacion con un modelo denso de 15.000 millones, lo que facilita iteraciones rapidas en entornos de desarrollo.
- Experimentacion en investigación sobre alineacion: el ajuste "heretic" permite estudiar el efecto de la abliteration sobre las tasas de rechazo y la calidad de las respuestas, siempre que se documenten los resultados.
- Generacion de texto asistida en local: si se publican pesos en formato GGUF, el modelo podria ejecutarse en hardware de consumo, aunque este dato no esta confirmado.
- Evaluacion comparativa de variantes MiniCPM: util como punto de partida para comparar el efecto de ajustes especificos (heretic, WebArena) frente al modelo base.
- Filtrado y clasificacion de contenido en pipelines internos: la licencia MIT facilita la integracion en herramientas propietarias, aunque la falta de benchmarks impide garantizar calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. Como referencia orientativa, un modelo MoE de 15.000 millones de parametros totales requiere almacenar todos los pesos; en FP16 serian aproximadamente 30 GB, en cuantizacion de 8 bits unos 15 GB y en 4 bits unos 7,5-8 GB. Estas cifras son estimaciones genericas y no proceden de la model card.
- GPU recomendadas: no disponible. Para FP16 se necesitaria al menos una GPU con 32 GB o mas (A100 40 GB, H100, L40S). Para cuantizaciones de 4 bits podria caber en RTX 4090 (24 GB) o RTX 3090.
- Compatibilidad con GPU de consumo: probable en cuantizacion de 4 bits si se publican pesos compatibles, sin confirmar.
- Opciones de despliegue: no disponible. No se confirma soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-heretic-WebarenaNeon | 15.000 M (inferido) | 2.500 M (inferido) | no disponible | MIT | Hugging Face, sin descargas |
| MiniCPM5-15B-A2.5B (base, si existe publicamente) | 15.000 M | 2.500 M | no disponible | no disponible | no verificado |
| Modelos MoE de tamano similar (p. ej. Qwen3-30B-A3B) | 30.000 M | 3.000 M | 32.768 tokens (referencia) | Apache 2.0 | Hugging Face |

La comparativa con alternativas concretas no puede completarse con rigor porque la model card no aporta especificaciones verificables. Los datos del modelo base y de alternativas se incluyen solo como referencia de categoria y no deben interpretarse como equivalencia tecnica.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no hay informacion sobre arquitectura, datos de entrenamiento, contexto ni evaluaciones.
- El ajuste "heretic" puede degradar la calidad de las respuestas y aumentar la probabilidad de contenido inapropiado o inseguro; no se ha publicado ninguna evaluacion de seguridad.
- Riesgo de alucinacion no cuantificado: sin benchmarks no es posible estimar la fiabilidad factual.
- Idiomas soportados desconocidos: no se puede garantizar un rendimiento adecuado en castellano.
- Cero descargas y cero likes: el modelo no ha sido validado por la comunidad.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni asume responsabilidad sobre el comportamiento del modelo.
- No se confirma la disponibilidad de pesos en formatos estandar (safetensors, GGUF); verificar el repositorio antes de integrarlo en pipelines.
- Fecha de creacion y actualizacion identicas: no hay historial de revisiones ni correcciones.

## Enlaces

- Hugging Face: https://huggingface.co/ilovefocalors/MiniCPM5-15B-A2.5B-heretic-WebarenaNeon
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
