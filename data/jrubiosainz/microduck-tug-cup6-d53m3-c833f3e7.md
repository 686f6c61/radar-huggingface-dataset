# jrubiosainz/microduck-tug-cup6-d53m3-c833f3e7

## Resumen

Este repositorio no contiene un modelo de lenguaje: es una entrada de competición para el entorno simulado Microduck Arena, concretamente en la modalidad Tug of War (tira y afloja). Lo publica el usuario jrubiosainz bajo el identificador `microduck-tug-cup6-d53m3-c833f3e7` y su artefacto principal es una política de control exportada a ONNX, identificada por el SHA-256 exacto `c833f3e761c2804ec2384141891fe7d9c4ef6b9dd86c63980d0c40a497f7fe75` y con un tamano de 1.841.131 bytes.

El modelo resuelve un problema muy acotado: decidir acciones en los combates simulados de Microduck Tug of War con el evaluador oficial. Su relevancia no viene de capacidades generativas, sino de la reproducibilidad bit a bit: el autor documenta dos replays independientes en procesos separados sobre x86 con el runner-5 oficial que producen exactamente el mismo resultado (168,98348212242126, con cinco `pit_won`), y lo compara con otras entradas propias cuyos valores coinciden dígito a dígito.

Tecnicamente es un compuesto de dos redes de política procedentes de la familia `microduck-tug-hc10-aifund` (un finetune de `microduck-tug-p10`), con tablas de consulta heredadas de una entrada previa no publicada (W6CPR12) y un par de detectores lineales que conmutan de red en la llamada 11. No hay parametros de lenguaje, contexto, tokenizador ni dataset textual: cualquier uso previsto debe enmarcarse en simulación robótica, no en procesamiento de lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control para simulación (red neuronal exportada a ONNX) con tablas de consulta y detectores lineales de conmutación; no es un transformer de lenguaje |
| Parametros totales | no disponible (el artefacto principal ocupa 1.841.131 bytes, pero no se desglosa el número de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de ventana de tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | no disponible; el autor declara explícitamente que no se afirma ninguna licencia global ("No blanket licence is asserted") y que los modelos upstream no declaran licencia en Hugging Face |
| Formato de pesos | ONNX (política); el repositorio incluye ficheros auxiliares JSON de linaje y avisos |
| Libreria / runtime | microduck (pipeline `robotics`) |
| SHA-256 de la política | `c833f3e761c2804ec2384141891fe7d9c4ef6b9dd86c63980d0c40a497f7fe75` |
| Relación con modelos base | merge de cinco modelos base (ver sección de arquitectura) |
| Tamano del repo | 0,0 GB (según Hugging Face) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La entrada es un compuesto construido a partir de `microduck-tug-hc10-aifund` (de suraj-phanindra), que a su vez es un finetune de `SSH111111/microduck-tug-p10`. El autor parte de una entrada propia previa, `tug-cup6-w6cp-70f18bc0` (denominada internamente W6CPR12), que no está publicada pero cuyos ficheros se conservan como `W6CPR12-*`. A esa base le sustituye la red de respaldo por un compuesto propio, `d53m3_k11v2`.

El compuesto `d53m3_k11v2` funciona en dos fases. Desde la primera llamada juega con la red w6cP, que es la red de `tug-hc10-aifund` con 62 términos sembrados. En la llamada 11, dos detectores lineales puntúan la propia observación del agente; si se activan (fueron ajustados para dispararse contra `songkran-duck-tug12` de DenRakEiw), el agente pasa a jugar con w53m3 durante el resto del combate: la red de `tug-hc10-aifund` con 251 términos sembrados, de los cuales los 62 primeros son los de w6cP y el resto provienen de una búsqueda con estrategia evolutiva del propio autor (carriles w7t, w7d3 y w7d7). Los detectores se ajustaron únicamente con observaciones propias, a partir de combates simulados de w6cP contra 43 ficheros de oponentes usados como sparring congelado (37 entradas de la Copa 6 de otros usuarios, un proxy público de la entrada de anhalu y 5 propias); según el autor, no hay bytes ni pesos de oponentes en el fichero.

Todas las tablas de consulta son las de W6CPR12, de modo que en las cinco semillas de tablero el agente reproduce las trayectorias de W6CPR12 y obtiene sus resultados bit a bit; solo cuando ninguna fila de tabla coincide actúa `d53m3_k11v2`. No se documentan números de tokens, composición de dataset textual, RLHF ni DPO, porque no aplican a este tipo de artefacto.

## Capacidades

- Control de política en el simulador Microduck Tug of War: selecciona acciones de tira y afloja en función de la observación del entorno.
- Reproducibilidad determinista: en las cinco semillas de tablero documentadas reproduce exactamente las trayectorias de W6CPR12.
- Conmutación adaptativa por detectores: dos detectores lineales deciden en la llamada 11 si cambiar de red (w6cP a w53m3).
- Ejecución en ONNX: el artefacto es un grafo ONNX apto para runtimes de inferencia estándar.
- Replay verificable: el autor publica un recibo de replay x86 (`x86-replay-receipt.json`) con resultados idénticos en dos procesos separados.
- Sin capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Evaluación de políticas en la Arena Microduck: sirve como entrada de referencia para medir políticas de Tug of War contra el evaluador oficial, gracias a su SHA-256 fijado y a sus replays reproducibles.
- Reproducción de resultados en investigación: un grupo puede reejecutar el runner-5 oficial en x86 y comprobar que obtiene 168,98348212242126 con cinco `pit_won`, lo que facilita la verificación independiente.
- Baseline para ablaciones: al conservar las tablas de W6CPR12, permite aislar el efecto de la red de respaldo y de los detectores comparando contra la entrada original.
- Pruebas de robustez frente a oponentes concretos: los detectores ajustados contra `songkran-duck-tug12` permiten estudiar el comportamiento del agente ante ese estilo de oponente en simulación.
- Docencia en robótica simulada: el par de redes y el mecanismo de conmutación por detectores lineales constituyen un ejemplo compacto de política híbrida (tablas + red + conmutador) para explicar en un curso.
- Integración en pipelines de CI de simulación: el tamaño reducido del artefacto (1,84 MB) y el formato ONNX permiten incluirlo en tests automáticos de regresión de políticas sin infraestructura pesada.
- Auditoría de linaje de modelos: los ficheros `D53M3-lineage.json`, `W6CP-lineage.json` y `NOTICE` permiten reconstruir la cadena de derivaciones desde `microduck-tug-p10`, útil para estudios de procedencia.

## Benchmarks y rendimiento

Los únicos datos publicados son los resultados de replay del propio autor sobre cinco semillas de tablero, no benchmarks estándar de NLP.

| Semilla | Resultado de esta entrada | Replay x86 de W6CPR12 y otras entradas propias |
|---|---|---|
| 1 | 169,04528737068176 | 169,04528737068176 |
| 2 | 169,10384893417358 | 169,10384893417358 |
| 3 | 168,75625848770142 | 168,75625848770142 |
| 4 | 169,4619357585907 | 169,4619357585907 |
| 5 | 168,55008006095886 | 168,55008006095886 |

Resultado agregado del replay local x86 con el runner-5 oficial, ejecutado dos veces en procesos separados: 168,98348212242126 (`0x1.51f78af800000p+7`), con cinco `pit_won`. Los valores coinciden bit a bit con los replays x86 de `tug-cup6-w6cp-70f18bc0`, `tug-cup4-c3r12-3b6f2f35`, `tug-cup4-dy12-e279208c` y el escalón 12 de la escalera tn1 (`tug-cup3-tn1-dfc6e7ec`). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto ONNX ocupa 1,84 MB, por lo que es previsible que quepa en cualquier GPU con unos pocos cientos de MB libres, pero no se documenta una cifra oficial.
- GPU recomendadas: no disponible; el autor solo documenta ejecución en x86 con el runner-5 oficial, sin especificar GPU.
- Compatibilidad con GPU de consumo: muy probable por el tamaño del artefacto, aunque no está confirmado en la documentación.
- Opciones de despliegue: runtime ONNX estándar (ONNX Runtime u otro compatible); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.
- Requisito de plataforma: el replay documentado es x86; no se detalla comportamiento en ARM ni en otras arquitecturas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Resultado documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Esta entrada (`microduck-tug-cup6-d53m3-c833f3e7`) | Política ONNX para Tug of War | no disponible (1,84 MB) | no aplica | 168,98348212242126 en replay x86 | no disponible (sin licencia global) | Pública en HF, 0 descargas |
| `jrubiosainz/microduck-tug-cup6-w6cp-70f18bc0` (W6CPR12) | Política base del compuesto | no disponible | no aplica | Mismos valores en las cinco semillas | no disponible | No publicada; ficheros conservados como `W6CPR12-*` |
| `suraj-phanindra/microduck-tug-hc10-aifund` | Red upstream (finetune de p10) | no disponible | no aplica | no disponible | no declarada en HF | Pública |
| `SSH111111/microduck-tug-p10` | Red upstream original | no disponible | no aplica | no disponible | no declarada en HF | Pública |
| `rumezhak/microduck-tug-cup4-hc10-copy` | Copia pública de la misma red que hc10-aifund | no disponible | no aplica | no disponible | no disponible | Pública |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación se limita a linaje, disponibilidad y licencia.

## Limitaciones y advertencias

- Ámbito exclusivamente simulado: la model card indica "Simulation only"; no debe emplearse en sistemas físicos sin validación adicional.
- No es un modelo de lenguaje: no genera texto, no responde a prompts y no soporta tool calling ni razonamiento multi-paso.
- Licencia incierta: el autor no afirma ninguna licencia global y los upstream (`tug-hc10-aifund`, `tug-p10`) tampoco la declaran en Hugging Face, lo que impide asumir uso comercial libre.
- Dependencia de tablas y de un linaje no publicado: parte del comportamiento se apoya en W6CPR12, cuyos ficheros no están publicados como modelo independiente, lo que dificulta la reproducción completa por terceros.
- Detectores ajustados a un oponente concreto: los dos detectores lineales se entrenaron para dispararse contra `songkran-duck-tug12`; su comportamiento ante otros oponentes puede degradarse.
- Riesgo de sobreajuste al evaluador: los resultados se obtuvieron con el runner-5 oficial en x86; otras versiones del evaluador o plataformas distintas pueden no reproducir los mismos valores.
- Cero tracción comunitaria: 0 descargas y 0 likes en el momento de la consulta, sin evidencia externa de validación independiente.
- Fecha de creación anómala (2026-12-11) en los metadatos de Hugging Face, lo que conviene tener en cuenta al citar el recurso.
- Sin datos de sesgos, alucinación o limitaciones idiomáticas porque no aplican a este tipo de artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-cup6-d53m3-c833f3e7
- Modelo base upstream: https://huggingface.co/suraj-phanindra/microduck-tug-hc10-aifund
- Modelo base original: https://huggingface.co/SSH111111/microduck-tug-p10
- Copia pública de la red hc10: https://huggingface.co/rumezhak/microduck-tug-cup4-hc10-copy
- Ficheros de linaje citados en la model card: `D53M3-lineage.json`, `W6CP-lineage.json`, `NOTICE`, `x86-replay-receipt.json`, `G003-table-patch.json` (incluidos en el repositorio)
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada
