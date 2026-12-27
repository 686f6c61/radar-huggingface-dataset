# aag1091/NetConfig-Mini-1M

## Resumen

NetConfig-Mini-1M es un modelo pequeno de lenguaje especializado en configuracion de redes, desarrollado por aag1091 (Avinash Gosavi) como parte del proyecto NetConfig. Su tarea principal es previsualizar cambios de VLAN y participar en tareas de diagnostico y deteccion de deriva (drift) en configuraciones de red, trabajando sobre datos sinteticos y orientado a despliegue en entornos edge. No es un modelo de proposito general: la model card lo describe como una familia de variantes de distintos tamanos (500K, 1M, 2M, 5M y 10M parametros) con cabeceras de tarea separadas.

El modelo se distribuye como archivos ZIP que incluyen una base congelada, seis cabeceras de tarea independientes y un ejecutor de CPU (`run.py`), con requisitos de Python 3.12, PyTorch, safetensors y tokenizers. Resulta relevante porque explora un caso de uso muy vertical (redes definidas por software y automatizacion operativa) con modelos de un millon de parametros, lo que permite ejecucion local sin GPU.

La documentacion disponible es experimental y el propio autor la califica como borradores de investigacion para revision, sin validacion de hardware ni de despliegue en dispositivos reales. No hay pipeline, licencia ni ficha tecnica convencional declarados en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor indica red neuronal en PyTorch; estructura interna no detallada) |
| Parametros totales | 1M en la variante 1M (la familia incluye variantes de 500K, 1M, 2M, 5M y 10M) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors, sin cuantizaciones oficiales listadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (empaquetados en ZIP junto con el runner) |
| Tamano del repositorio | 0,6 GB |
| Pipeline | No disponible |
| Requisitos de ejecucion | Python 3.12, PyTorch, safetensors, tokenizers |

## Arquitectura y entrenamiento

La informacion publicada no detalla la arquitectura interna (atencion, capas, dimensiones de embedding). Lo que si se documenta es la organizacion experimental: una base congelada por tamano y seis cabeceras de tarea entrenadas por separado sobre porciones distintas de un conjunto de 126.020 filas sinteticas. Los adaptadores de la version v12 usan 4.766 ejemplos sinteticos depurados, y los errores publicos se utilizaron para informar el preprocesamiento.

El flujo de inferencia no es puramente generativo: un parser aporta roles y valores de VLAN, y un compilador comprueba conflictos. Ademas, el runner de drift proporciona rutas y valores deseados. Esto significa que las puntuaciones publicadas incluyen el parser y el compilador, no solo el modelo. No se indica el uso de RLHF, DPO ni tecnicas de alineacion; el entrenamiento es sobre datos sinteticos con tareas compartidas.

## Capacidades

- Previsualizacion de cambios de VLAN sobre configuraciones de red.
- Siete o mas tareas especializadas segun la version: cancelacion, proteccion, aclaracion, permisos, puntos de paso (waypoints), conteo de rutas, diagnostico (troubleshooting) y deteccion de drift.
- Traduccion de configuraciones de switches (se reportan comprobaciones de redaccion de conmutadores).
- Resolucion de conflictos conjuntos (joint conflict cases) evaluada en NetConfEval.
- Manipulacion de la configuracion mediante un parser y un compilador deterministas que complementan al modelo.
- Ejecucion local en CPU, lo que lo hace adecuado para entornos edge sin acelerador.
- No se documentan capacidades de tool calling, function calling, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Validacion previa de cambios de VLAN en produccion: el modelo propone el cambio y el compilador verifica conflictos antes de aplicar la configuracion, reduciendo el riesgo de cortes de segmento.
- Deteccion de deriva de configuracion: el runner de drift aporta rutas y valores deseados y el modelo evalua discrepancias; se reporta una puntuacion de 240 en la tarea de drift para varias versiones.
- Revision de peticiones operativas con cancelacion o aclaracion: el modelo intenta distinguir cuando el operador pide anular o confirmar un cambio, un caso frecuente en automatizacion de redes.
- Diagnostico basado en decisiones previas: la competicion de troubleshooting reutiliza decisiones guardadas de NetConfig 4B, y las variantes Mini se evaluan en la tarea de troubleshoot (185-199 sobre 240 en las pruebas publicadas).
- Asistente de ayuda en documentacion de switches: la evaluacion de redaccion de conmutadores (32 de 320 casos fallidos) permite entrenar y comparar variantes para traduccion de configuraciones entre fabricantes.
- Investigacion de modelos pequenos para automatizacion de red: el autor comparte resultados y solicita informes de agentes mediante el repositorio netconfig-openenv, lo que sirve como banco de pruebas metodologico.
- Interaccion ludica y educativa: la model card enlaza a duelos humano contra IA y acertijos diarios, que pueden emplearse para demostrar el comportamiento del modelo sin peso ni red reales.

## Benchmarks y rendimiento

Resultados publicados para las variantes los formatos del experimento six14 y v12. Las cifras corresponden a Maximo posible de la metrica indicada.

| Version | Mini Tasks /512 | NetConfig /214 | Troubleshoot /240 | Drift /240 | Direct /96 |
|---|---:|---:|---:|---:|---:|
| 500K | 508 | 62 | 191 | 240 | 0 |
| 1M | 508 | 74 | 185 | 240 | 22 |
| trial116 | 508 | N/A | 199 | 175 | 4 |
| 2M | 504 | 88 | 192 | 240 | 22 |
| 5M | 508 | 77 | 197 | 240 | 26 |
| 10M | 508 | 102 | 193 | 240 | 26 |

Evaluacion v12 (concesion de habilidades independientes):

| Descarga v12 | Mini Tasks /512 | Both correct /256 | NetConfig /214 |
|---|---:|---:|---:|
| Trial 116 con skills | 508 | 252 | — |
| 500K | 508 | 252 | 62 |
| 1M | 508 | 252 | 74 |
| 2M | 504 | 248 | 88 |
| 5M | 508 | 252 | 77 |
| 10M | 508 | 252 | 102 |
| Reglas escritas a mano | 504 | 248 | — |

Otros datos informados: los cinco sistemas Mini generales aprobaron 1.665/1.665 traducciones de NetConfEval Step 1 y 1.637/1.680 casos de conflicto conjunto. En 24 peticiones de cancelacion o aclaracion, la variante 500K propuso 24 cambios inseguros y Trial 116 propuso cuatro. Ninguno completo exactamente los 62 cambios directos requeridos.

## Requisitos de hardware

- Modelo pensado para CPU: la documentacion indica ejecucion local con Python 3.12, PyTorch y safetensors y no exige GPU.
- No se publican requisitos de VRAM ni de memoria RAM. A 1M de parametros, los pesos en punto flotante de 32 bits ocuparian aproximadamente 4 MB, pero este calculo es una estimacion propia y no aparece en la informacion del modelo.
- No hay GPU recomendadas ni validacion en dispositivos edge, aunque la etiqueta del repositorio menciona edge-ai.
- Opciones de despliegue documentadas: el runner incluido en el ZIP (`python run.py --check`), el engine de Python (`Engine("5M")` desde `engine.py`) y un servidor MCP enlazado desde la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NetConfig /214 (mejor version) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NetConfig-Mini-1M | 1M (familia hasta 10M) | No disponible | 74 (variante 1M) | No disponible | Hugging Face, ZIP con runner |
| NetConfig 4B (referencia del autor) | 4B | No disponible | No disponible | No disponible | Referenciado en la model card |
| Reglas escritas a mano (baseline) | No aplica | No aplica | No disponible | No aplica | Incluido como comparacion interna |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Proyecto experimental: el autor califica los adaptadores como borradores de investigacion para revision, sin validacion de hardware ni de despliegue.
- No se completo con exactitud ninguno de los 62 cambios directos requeridos por el evaluador.
- Riesgo elevado de propuestas inseguras: en 24 peticiones de cancelacion o aclaracion, la variante 500K propuso 24 cambios inseguros y Trial 116 propuso cuatro.
- Las puntuaciones altas pueden reflejar inactividad: cero propuestas inseguras tambien puede deberse a que el modelo no propone nada.
- Rendimiento irregular segun tamano: la variante de 1M obtiene 74/214 en NetConfig, muy lejos de 102/214 de la variante 10M.
- Solo idioma ingles. No disponible la longitud de contexto ni las limitaciones de contexto.
- Las puntuaciones incluyen el parser y el compilador deterministas, por lo que no miden solo la capacidad del modelo.
- Licencia no declarada: no se puede asumir uso comercial.
- Sesgos conocidos no documentados.
- No se documentan resultados de alineacion ni comportamiento en dominios ajenos a la configuracion de red.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aag1091/NetConfig-Mini-1M
- Juego humano contra IA: https://slm.aag1091.com/duel/
- Acertijo diario: https://slm.aag1091.com/daily/
- Reto para agentes: https://slm.aag1091.com/challenge/#agent
- Instalacion de MCP: https://slm.aag1091.com/mcp/#setup
- Resultados de investigacion: https://slm.aag1091.com/benchmarks/
- Proyecto NetConfig: https://www.avinashgosavi.com/netconfig/
- Perfil del autor: https://www.avinashgosavi.com/about/
- Estudio de incidentes con cuatro modelos: https://www.avinashgosavi.com/post/netconfig-recovery-verification/
- Repositorio netconfig-openenv: https://github.com/aag1091-alt/netconfig-openenv/issues/1
- Repositorio netconfig-slm (tareas Mini v12): https://github.com/aag1091-alt/netconfig-slm/tree/main/mini-tasks/skills-v12
- Resultados detallados six14: https://huggingface.co/aag1091/NetConfig-Mini-1M/resolve/77597e32332cec1e1e854a188b4d539c3537f7f6/six14-results.csv
- Checksums six14: https://huggingface.co/aag1091/NetConfig-Mini-1M/blob/main/SHA256SUMS-six14.txt
- Comparativa de benchmarks: https://slm.aag1091.com/benchmarks/#six14
- Runner v12: https://huggingface.co/aag1091/NetConfig-Mini-1M/resolve/527d83c1497ff7d3b3a850b72f15998b44358fa2/mini-runner-v12.zip
- Checksums v12: https://huggingface.co/aag1091/NetConfig-Mini-1M/resolve/527d83c1497ff7d3b3a850b72f15998b44358fa2/SHA256SUMS-v12.txt
- Puntuaciones v12: https://huggingface.co/aag1091/NetConfig-Mini-1M/resolve/527d83c1497ff7d3b3a850b72f15998b44358fa2/mini-skills-v12.csv
- Descarga six14 1M: https://huggingface.co/aag1091/NetConfig-Mini-1M/resolve/77597e32332cec1e1e854a188b4d539c3537f7f6/mini-1M-six14.zip
- Descarga v12 1M: https://huggingface.co/aag1091/NetConfig-Mini-1M/resolve/527d83c1497ff7d3b3a850b72f15998b44358fa2/mini-1M-v12.zip
- Manifiestos historicos: https://github.com/aag1091-alt/netconfig-slm/tree/main/mini-tasks/v1/releases
