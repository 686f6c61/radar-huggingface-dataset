# alinalabaz/microduck-tug-rating-v165

## Resumen
`alinalabaz/microduck-tug-rating-v165` es una política de simulación publicada en Hugging Face para la prueba de "tug of war" de Microduck Arena, el entorno gestionado en Space por pollen-robotics. El autor, alinalabaz, lo presenta explícitamente como un modelo de simulación y advierte de que no es un controlador válido para un robot real. Se exporta con la librería `microduck` y el pipeline `robotics`, y los tags del repo incluyen `onnx`.

La versión v165 es un "remix" con fecha de actualización de 2026-12-28: renueva la tabla de bouts de rating del seed 4 partiendo de `jrubiosainz/microduck-tug-r1071 search remix`, y conserva la red de `tug-rating-v164` "answer for answer", de modo que en un cup bout se comporta exactamente igual que v164. El resultado declarado es una puntuación de 169,722655 cm frente a los 169,722357 cm de v164 y los 169,722641 cm del remix de jrubiosainz que era líder al construirlo.

El interés de esta ficha es limitado para quien busque un modelo de lenguaje: no hay arquitectura, tamaño, contexto ni idiomas publicados. Su relevancia es como ejemplo de los artefactos de competición que se acumulan en el ecosistema Microduck Arena y de las diferencias numéricas extremadamente pequeñas entre versiones consecutivas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de simulación; los tags y el fichero se asocian a ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | ONNX (según los tags del repositorio; el tamaño del repo figura como 0,0 GB) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura de la red subyacente más allá de indicar que es una política entrenada por aprendizaje por refuerzo frente al campo de la copa. Según el texto, la red de v165 es idéntica a la de `tug-rating-v164`; el linaje indicado remonta a `rumezhak/microduck-tug-cup7-tug14-search-own` (a su vez derivado de `DenRakEiw/microduck-songkran-duck-tug14`, con la última capa reajustada por rumezhak), con siete ejecuciones secuenciales de refuerzo. El campo `base_model` incluye más de 100 repositorios marcados como `merge`, entre ellos decenas de variantes `jrubiosainz/microduck-tug-r*` y `microduck-tug-cup7-rocm-*`.

La parte propia de esta versión es la renovación de los cinco bouts de rating del seed 4, que parten de los bouts publicados por jrubiosainz y luego se han mejorado sucesivamente por búsqueda local del autor y de DenRakEiw, cada uno partiendo de las cintas publicadas del otro. La ganancia de búsqueda propia se acota entre 0,00000 y 0,0004 cm. No se publican composición del dataset, número de tokens, ni otros detalles de entrenamiento.

## Capacidades
- Control de una política en el entorno de simulación de Tug of War de Microduck Arena.
- Participación en bouts de rating del seed 4 y en cup bouts del campo de la copa, con comportamiento declarado equivalente a `tug-rating-v164`.
- Linaje de fusión (merge) sobre más de 100 modelos base, lo que permite trazar de qué cintas de búsqueda procede cada bout.
- Capacidades de texto, razonamiento, código, matemáticas, visión, tool calling, agentes o multilingüe: no disponibles en la información proporcionada.

## Casos de uso
- Experimentación en Microduck Arena: subir el artefacto al Space `microduck-arena` y disputar bouts de Tug of War con el mismo resultado que `tug-rating-v164`, útil para reproducir la tabla de rating del 2026-12-28.
- Trazabilidad de cintas de búsqueda: usar la tabla de fuentes de cada bout para reproducir cómo la búsqueda local del autor y la de DenRakEiw se han mejorado mutuamente.
- Comparación de refuerzos incrementales: analizar que una mejora de 0,0004 cm sobre 169,72 cm es indistinguible en la práctica de la versión anterior, lo que sirve para calibrar qué variaciones merecen conservarse.
- Registro de linajes de fusión: usar la lista extendida de `base_model` para documentar la ascendencia de políticas en entornos de competición.
- Pruebas de carga del pipeline `robotics` con la librería `microduck` y ficheros ONNX en un runtime local.
- Ejercicio de auditoría de fichas: ejemplo de model card con etiquetas de fecha, cadenas de bouts y advertencias de que el artefacto no es un controlador real.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica publicada es la puntuación de rating del bout:

| Versión | Rating (cm) |
|---|---|
| tug-rating-v165 | 169,722655 |
| tug-rating-v164 | 169,722357 |
| jrubiosainz/microduck-tug-r1071 search remix | 169,722641 |

La diferencia entre v165 y v164 es de 0,000298 cm, y la ganancia de búsqueda declarada por bout no supera los 0,0004 cm.

## Requisitos de hardware
- El tamaño del repositorio figura como 0,0 GB y no hay formato de pesos especificado más allá de ONNX, por lo que la VRAM estimada no está disponible.
- GPU recomendadas y compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería `microduck` con runtime ONNX y la Microduck Arena como entorno de evaluación; vLLM, llama.cpp, Ollama o TGI no están contemplados en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Tipo | Rating / salida | Relación con v165 | Licencia |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v165` | Política Microduck (ONNX) | 169,722655 cm | — | No disponible |
| `alinalabaz/microduck-tug-rating-v164` | Política Microduck | 169,722357 cm | Red idéntica; solo cambian los bouts del seed 4 | No disponible |
| `jrubiosainz/microduck-tug-r1071` (search remix) | Política Microduck | 169,722641 cm | Líder base de los bouts de v165 | No disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política Microduck | No disponible | Origen de la cadena de seven runs de cup | No disponible |

## Limitaciones y advertencias
- La model card advierte de forma explícita: "Simulation only" y "Not a controller for a real robot".
- La licencia no está declarada; no puede asumirse permiso de uso comercial.
- No se publican idiomas soportados, parámetros, contexto ni arquitectura de la red, por lo que no hay base para considerarlo un modelo de lenguaje.
- La propia card reconoce que en cup bouts v165 se comporta exactamente igual que v164, y que la mejora de rating es de 0,000298 cm; las versiones consecutivas son funcionalmente casi idénticas.
- El tamaño del repo aparece como 0,0 GB, lo que impide estimar requisitos de cómputo a partir de los metadatos.
- El campo `base_model` solo admite 100 entradas y la lista se truncó: la ascendencia completa no está recogida en esta ficha y remite a las cards de entradas anteriores del autor.

## Enlaces
- Modelo: https://huggingface.co/alinalabaz/microduck-tug-rating-v165
- Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base destacado: https://huggingface.co/jrubiosainz/microduck-tug-r1071-d8e49abb
- Origen indicado de la cadena de cup: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Linaje previo: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Enlaces adicionales: no disponibles en la información proporcionada (el único resultado de búsqueda web recuperado no está relacionado con el modelo).
