# AvrovaDonz/Pan

## Resumen

Pan es un modelo publicado en Hugging Face por el usuario AvrovaDonz el 25 de diciembre de 2026. La informacion disponible se limita a los metadatos del repositorio: identificador `AvrovaDonz/Pan`, licencia declarada como `other` con nombre `wtfplnc` y enlace a un fichero LICENSE alojado en un repositorio de GitHub del autor. El pipeline, los idiomas, el tamano y la arquitectura no estan declarados en la informacion proporcionada.

La model card no contiene descripcion tecnica, datos de entrenamiento, resultados de evaluacion ni instrucciones de uso; unicamente el bloque de metadatos YAML con la licencia. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en la misma fecha, lo que sugiere una publicacion reciente sin difusion.

Por todo ello, esta ficha se limita a documentar los datos verificables y marca explicitamente como "no disponible" cualquier especificacion que no figure en la informacion proporcionada. No es posible evaluar la idoneidad del modelo para tareas concretas sin documentacion adicional del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (license_name: wtfplnc) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo. La model card no indica si se trata de un transformer, un modelo MoE, una arquitectura hibrida o de otro tipo, ni especifica el numero de parametros, la longitud de contexto nativa o si incorpora innovaciones como atencion lineal o decodificacion especulativa.

Tampoco hay datos sobre el proceso de entrenamiento: no se indica el volumen de tokens, la composicion del dataset, la existencia de fases de ajuste fino supervisado, RLHF o DPO, ni la procedencia de los datos. Cualquier afirmacion sobre estas cuestiones seria especulativa y no se incluye.

## Capacidades

- No se documentan capacidades en la informacion disponible. La model card no menciona generacion de texto, razonamiento, codigo, matematicas, vision, audio ni capacidades multimodales.
- No hay referencias a soporte de tool calling o function calling.
- No hay referencias a uso en agentes o razonamiento multi-paso.
- No se declaran idiomas soportados en los metadatos ni en el README.
- No se mencionan modos especiales como modo de razonamiento o etiquetas think.

## Casos de uso

No es posible proponer casos de uso concretos y realistas con la informacion disponible. Los metadatos no indican la tarea para la que se ha entrenado el modelo (pipeline no disponible), ni el formato de pesos, ni los requisitos de inferencia. Cualquier escenario de aplicacion (atencion al cliente, generacion de codigo, analisis de documentos, agentes, etc.) requeriria confirmar primero la arquitectura, el contexto y la licencia real de uso.

Antes de plantear un caso de uso, un equipo deberia solicitar al autor la model card completa, el fichero de licencia `wtfplnc` y, si existen, los pesos en un formato consumible por vLLM, llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (se desconoce el numero de parametros y el formato de pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin datos de tamano y cuantizacion.
- Opciones de despliegue: no disponible; no consta que los pesos esten en formatos soportados por vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Al desconocerse el tamano, la arquitectura y la tarea del modelo, no es posible identificar alternativas comparables de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no hay model card descriptiva, paper, blog ni repositorio de codigo asociado mas alla del enlace de licencia.
- Riesgo de alucinacion: no evaluable sin informacion sobre entrenamiento y evaluacion.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles; los idiomas ni siquiera estan declarados en los metadatos.
- Licencia: el campo `license` es `other` con `license_name: wtfplnc`. Se trata de una licencia no estandar cuyo texto solo puede consultarse en el enlace externo indicado por el autor. No se debe asumir que permita uso comercial sin leer dicho texto.
- Repositorio sin traccion: 0 descargas y 0 likes, creado y actualizado el mismo dia, lo que reduce la probabilidad de que exista soporte o mantenimiento.
- Para produccion: no se recomienda integrar este modelo sin obtener antes del autor la arquitectura, el tamano, el formato de pesos y el texto exacto de la licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AvrovaDonz/Pan
- Texto de la licencia (WTFPLNC): https://github.com/AvrovaDonz2026/WTFPLNC/blob/main/LICENSE
