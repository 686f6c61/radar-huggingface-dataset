# alinalabaz/microduck-tug-rating-v136

## Resumen

`alinalabaz/microduck-tug-rating-v136` es una política de control entrenada por refuerzo para la prueba de Tug of War (tira y afloja) de la Microduck Arena, un entorno de simulación de robótica. Lo publica el usuario alinalabaz en Hugging Face, con librería `microduck`, pipeline `robotics` y pesos en formato ONNX. Es un "rating refresh" del 28 de diciembre de 2026, construido como remix: los combates de calibración (rating bouts) de semilla 3 parten de los combates publicados por jrubiosainz (`tug-r874 search remix`) y su red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v135`.

En la arena mide 169,639117 cm, frente a los 169,639041 cm de su propia versión v135 y los 169,639112 cm de `tug-r874 search remix`, que era el líder en el momento de construir este archivo. La mejora es de fracciones de milímetro: la búsqueda local del autor aporta entre 0,00000 y 0,0004 cm sobre cada fuente. El modelo cuenta con 100 entradas `base_model` declaradas en el encabezado, que documentan la trazabilidad de la red (linaje de la política y cadena de combates).

Es relevante únicamente como entrada de competición en la Microduck Arena. El propio autor advierte de que es solo simulación y no un controlador para un robot real, por lo que no debe considerarse una política desplazable en hardware físico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red de política para control (arquitectura interna no disponible) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (no aplica: modelo de política robótica, no de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles (no aplica: modelo de control) |
| Licencia | No disponible |
| Formato de pesos | ONNX |
| Librería | `microduck` |
| Pipeline | `robotics` |
| Tamaño del repo | 0,0 GB (según metadatos de la ficha; sin archivos desglosados en la información) |
| Relación con el modelo base | `merge` (100 entradas `base_model`) |
| Métrica de rating | 169,639117 cm |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La información publicada describe la red como el resultado de un ajuste fino mediante aprendizaje por refuerzo contra el campo de la copa, dividido en siete ejecuciones consecutivas, partiendo de `rumezhak/tug-cup7-tug14-search-own`, a su vez derivado del `songkran-duck-tug14` de DenRakEiw con la última capa reajustada por rumezhak. La red subyacente es la misma que la de `tug-rating-v135`, es decir, este archivo no introduce cambios en los pesos de la política, sino que refresca la tabla de combates de rating.

Los cinco combates de rating de este archivo derivan de combates publicados por jrubiosainz y han sido mejorados en turnos alternos por la búsqueda local del autor y la de DenRakEiw, cada uno partiendo de las cintas publicadas del otro. La ganancia de la búsqueda propia sobre cada fuente oscila entre 0,00000 y 0,0004 cm. No se publican datos sobre arquitectura de capas, número de parámetros, espacio de observación, espacio de acción, algoritmo de RL ni volumen de episodios de entrenamiento.

## Capacidades

- Política de control para la prueba de Tug of War de la Microduck Arena, no un modelo generativo de texto.
- Inferencia en formato ONNX, consumible por la librería `microduck`.
- Participación en combates de copa con el comportamiento exacto de `tug-rating-v135`.
- Combates de rating de semilla 3 sembrados con los combates de jrubiosainz.
- Trazabilidad de linaje mediante 100 referencias `base_model` con relación `merge`.
- Sin soporte de tool calling, agentes, visión, audio, capacidades multilingües ni modo de razonamiento: no aplican a esta categoría de modelo.

## Casos de uso

- Competición en la Microduck Arena: subir el archivo a la arena para que dispute la prueba de Tug of War y registre su rating de 169,639117 cm en la clasificación.
- Investigación en búsqueda de políticas: usar este archivo como punto de partida para experimentos de búsqueda local sobre políticas de control, dado que la documentación describe el proceso de remix y las ganancias por combate.
- Reproducción de experimentos de rating: los combates de semilla 3 se siembran con los combates publicados de jrubiosainz, lo que permite reproducir la cadena completa de calibración.
- Referencia de linaje: la lista de 100 modelos base sirve para reconstruir la evolución de políticas `microduck-tug` a lo largo de las revisiones r43 a r874.
- Evaluación comparativa de remixes: comparar la ganancia marginal de distintas estrategias de búsqueda local sobre las mismas cintas de combate.
- Documentación del método: el texto del card describe un esquema de mejora por turnos entre autores, útil como ejemplo metodológico reproducible.
- Pruebas de integración de la librería `microduck` con modelos ONNX en entornos de simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica concreta es el rating de la arena:

| Métrica | Valor |
|---|---|
| Rating en Tug of War | 169,639117 cm |
| `tug-rating-v135` (autor) | 169,639041 cm |
| `tug-r874 search remix` (jrubiosainz, líder al construir el archivo) | 169,639112 cm |
| Ganancia de la búsqueda local sobre cada fuente | 0,00000 a 0,0004 cm |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repo figura como 0,0 GB y no se detallan pesos).
- GPU recomendadas: no disponibles en la información publicada.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: carga mediante la librería `microduck` y ejecución en simulación; el formato de pesos es ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Autor | Rating (cm) | Diferencia con este | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `microduck-tug-rating-v136` | alinalabaz | 169,639117 | — | No disponible | Hugging Face, ONNX |
| `microduck-tug-rating-v135` | alinalabaz | 169,639041 | −0,000076 | No disponible | Hugging Face |
| `microduck-tug-r874` (search remix) | jrubiosainz | 169,639112 | −0,000005 | No disponible | Hugging Face |
| `microduck-tug-cup7-tug14-search-own` | rumezhak | No disponible | Red de la que parte el ajuste | No disponible | Hugging Face |

Las diferencias de rating son del orden de décimas de milésima de centímetro, lo que indica que los tres modelos compiten prácticamente en empate y que la red subyacente de v136 y v135 es la misma.

## Limitaciones y advertencias

- Es solo simulación: el autor indica explícitamente que no es un controlador para un robot real. No debe usarse en hardware físico.
- No es un modelo de lenguaje: no tiene contexto, capacidades multilingües, generación de texto ni razonamiento simbólico.
- Licencia no disponible en la información: no se puede confirmar el régimen de uso comercial.
- Sin datos de arquitectura, parámetros ni entrenamiento: difícil de auditar técnicamente más allá del descripción del proceso de búsqueda.
- Repo de 0,0 GB figurado y cero descargas y likes: el artefacto puede no estar completo o no estar publicado con los pesos.
- La mejora frente a v135 y frente al remix de jrubiosainz es marginal (del orden de 1e-5 cm); si se busca el mejor rendimiento puro, un cup bout jugará igual que v135 porque la red es la misma.
- Los ratings solo son comparables dentro de la Microduck Arena y su protocolo de combates.
- El card cita cómo límite de 100 entradas `base_model` de Hugging Face que la lista de linaje está truncada; los pasos anteriores están en cards de entradas previas del autor.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v136
- Microduck Arena (Space de pollo-robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base de la política: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de rumezhak: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Remix de referencia: https://huggingface.co/jrubiosainz/microduck-tug-r874-4ed9b58a
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
