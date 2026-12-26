# Convergent-ch/Endas-2.5-Medium-Coder

## Resumen
Endas 2.5 Medium Coder es un sistema multi-agente ("Army of Models") para generacion de codigo en Python desarrollado por Convergent, un laboratorio de IA independiente con sede en Suiza. No es un modelo con pesos propios: es un orquestador, implementado en `coder.py`, que coordina varios modelos ya existentes a traves de Ollama para resolver tareas de programacion mediante un flujo de planificacion, generacion de borradores, seleccion por tests y reparacion iterativa.

El equipo lo forman un "input divisor" Qwen3.5-9B (que redacta la especificacion, entre 4 y 8 tests `assert` y un borrador propio), dos programadores adicionales (Qwen3.5-4B y Quasar 3.0 2B), un test runner en Python aislado en subproceso y un fixer basado en Qwen3.5-4B que repara el mejor borrador hasta en dos rondas. El total de pesos contabilizados una sola vez es de unos 15B parametros.

Su relevancia reside en que demuestra que una orquestacion test-driven de modelos pequenos puede superar al miembro mas grande del equipo en HumanEval (150/164 frente a 140/164 de Qwen3.5-9B en solitario), aunque con un coste de latencia notable (36,2 s por tarea en una RTX 3060 Ti de 8 GB) y sin mejora en MBPP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema multi-agente sobre modelos transformer (orquestacion en Python, sin pesos propios) |
| Parametros totales | Aproximadamente 15B (suma de pesos de los miembros, contados una vez) |
| Parametros activos | No aplica (no es MoE; cada llamada usa un modelo completo del equipo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (depende de los modelos subyacentes servidos via Ollama) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (el repositorio contiene `coder.py` y `endas.py`, no pesos; los miembros se cargan desde Ollama) |

Miembros del equipo:

| Rol | Modelo | Parametros |
|---|---|---:|
| Input divisor | Qwen3.5-9B (Alibaba Cloud), Apache-2.0 | 9B |
| Programador | Qwen3.5-4B (Alibaba Cloud), Apache-2.0 | 4B |
| Programador | Quasar 3.0 2B (Convergent-ch) | 2B |
| Test runner | Python en subproceso restringido | - |
| Fixer | Qwen3.5-4B (mismos pesos que el programador) | (compartidos) |

## Arquitectura y entrenamiento
Endas 2.5 Medium Coder no entrena un modelo de base. Su "arquitectura" es un pipeline de orquestacion test-driven: el divisor lee la tarea y produce una especificacion breve junto con 4-8 tests `assert`; a continuacion se generan tres borradores (divisor, Qwen3.5-4B y Quasar 3.0 2B); cada borrador se ejecuta contra dos conjuntos de tests, los ejemplos dados en el enunciado (lineas doctest y `assert`, ponderados el doble por considerarse fiables) y los tests del divisor (que pueden ser erroneos); gana el borrador con mejor puntuacion, con desempate a favor del borrador del divisor; si el ganador falla algun test, el fixer lo repara hasta dos rondas y solo se conserva la reparacion si mejora la puntuacion.

La ejecucion de codigo se realiza con `python -I -S` en una carpeta temporal y con limite de tiempo. El autor advierte explicitamente de que se trata de una precaucion y no de un sandbox real. Los datos de entrenamiento y el numero de tokens no aplican, ya que no se entrena ningun modelo nuevo. Todas las ejecuciones documentadas usan Ollama, temperatura 0 y modo no-thinking.

## Capacidades
- Generacion de codigo Python para funciones individuales y programas cortos.
- Planificacion en dos fases: especificacion y generacion de casos de prueba `assert` a partir del enunciado.
- Generacion de multiples borradores (three-way sampling con tres modelos distintos) y seleccion empírica mediante ejecucion de tests.
- Reparacion iterativa de codigo a partir del error de un test fallido (hasta dos rondas).
- Trazabilidad mediante la opcion `--trace` de `coder.py`.
- Ejecucion aislada de los tests en subproceso con `-I -S` y limite temporal.
- Cobertura de ejemplos del enunciado (doctests y `assert`) con ponderacion diferencial.
- No dispone de capacidades de vision, audio, tool calling para agentes externos ni modo thinking activo en las mediciones publicadas.

## Casos de uso
- Generacion de funciones Python a partir de su especificacion en lenguaje natural: el flujo completo (spec, tests, borradores, seleccion) produce una funcion verificada contra tests generados, adecuado para utilidades autocontenidas.
- Generacion de codigo test-driven en pipelines locales: al ejecutarse sobre Ollama y requerir solo Python 3.10+ y un servidor Ollama, puede integrarse en scripts de CI/CD o en herramientas internas que necesiten una funcion Python con tests asociados.
- Creacion de ejercicios de programacion con solucion verificada: el divisor genera 4-8 tests `assert` y el resto del flujo produce una implementacion que los supera, util para bancos de problemas o material didactico.
- Reparacion automatica de codigo defectuoso a partir de un test fallido: el rol de fixer con Qwen3.5-4B y la informacion del error permite reparaciones acotadas en dos rondas.
- Evaluacion comparativa de modelos pequenos en tareas HumanEval: la opcion `--trace` y el particionado por roles permiten analizar el comportamiento frente a cada miembro individual.
- Prototipado de sistemas multi-agente con roles definidos (planificador, escritores, juez basado en tests, reparador) sobre modelos servidos en local en una GPU de 8 GB.
- Validacion de aserciones generadas por modelos: el propio flujo pondera los ejemplos del enunciado para mitigar tests del divisor incorrectos, lo que puede usarse como banco de pruebas de calidad de generacion de tests.

## Benchmarks y rendimiento

| Test | Endas 2.5 Medium Coder | Qwen3.5-9B solo | Qwen3.5-4B solo | Quasar 3.0 2B solo |
|---|---:|---:|---:|---:|
| HumanEval, 164 tareas | **150/164** | 140/164 | 138/164 | 91/164 |
| MBPP, primeras 91 tareas | 55/91 | **56/91** | 53/91 | 34/91 |

Notas del autor: todas las ejecuciones usan Ollama, temperatura 0 y modo no-thinking; el codigo se valida contra tests ocultos; los prompts MBPP muestran solo el primero de tres tests y el codigo debe superar los tres. La ejecucion MBPP se detuvo tras 91 de 100 tareas. En una version anterior, en la que el modelo de 9B solo planificaba y no generaba borrador, se obtuvo 78 frente a 80 del 9B en las primeras 88 tareas HumanEval. Tiempo medido: 36,2 s por tarea HumanEval en una RTX 3060 Ti (8 GB), con los modelos turnandose en la GPU.

## Requisitos de hardware
- VRAM estimada: no disponible para cuantizaciones concretas; el autor documenta ejecucion completa de los tres modelos (9B, 4B y 2B) en una GPU de 8 GB (RTX 3060 Ti) turnandose en memoria.
- GPU recomendadas: la RTX 3060 Ti (8 GB) es la unica referencia documentada; no se publican mediciones en A100, H100 u otras.
- Cabe en GPU consumer: si, segun la medicion con la RTX 3060 Ti; los modelos se sirven via Ollama y no se cargan simultaneamente.
- Opciones de despliegue: Ollama (`ollama pull qwen3.5:9b`, `ollama pull qwen3.5:4b`, `ollama create quasar-3.0-2b -f Modelfile` en el repositorio de Quasar-3.0-2B) y Python 3.10+ para `coder.py`; no se documenta soporte de vLLM, llama.cpp directo ni TGI.
- Latencia y throughput: 36,2 s por tarea HumanEval en RTX 3060 Ti; no se publican datos de throughput agregado ni de otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | HumanEval | MBPP | Licencia | Despliegue |
|---|---:|---:|---:|---|---|
| Endas 2.5 Medium Coder | ~15B (suma) | 150/164 | 55/91 (parcial) | Apache-2.0 | Ollama + Python |
| Qwen3.5-9B | 9B | 140/164 | 56/91 (parcial) | Apache-2.0 | Ollama |
| Qwen3.5-4B | 4B | 138/164 | 53/91 (parcial) | Apache-2.0 | Ollama |
| Quasar 3.0 2B | 2B | 91/164 | 34/91 (parcial) | No disponible en la informacion | Ollama |
| Endas 2.5 Mini | ~3,06B | No disponible | No disponible | No disponible | Ollama |
| Endas 2.5 Small Think | ~6,3B | No disponible | No disponible | No disponible | Ollama |

Las cifras HumanEval y MBPP de los miembros son las reportadas por el propio autor en la model card del Endas 2.5 Medium Coder; no se han cruzado con benchmarks externos. La comparativa de contexto con modelos de codigo de otros proveedores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Lentitud: multiples llamadas a modelos por tarea (9B, 4B, 2B y hasta dos rondas de fixer) en lugar de una sola inferencia; 36,2 s por tarea HumanEval documentados.
- Tests del divisor incorrectos: si los tests generados son erroneos, un borrador correcto puede perder; el peso doble de los ejemplos del enunciado mitiga pero no elimina el riesgo.
- Alcance limitado: solo Python, funciones individuales y programas cortos; proyectos de mayor tamano no han sido probados.
- Calidad en MBPP: el sistema no mejora a Qwen3.5-9B en solitario (55 frente a 56 de 91), y la evaluacion se detuvo en 91 de 100 tareas.
- Seguridad de ejecucion: el test runner usa `python -I -S` en carpeta temporal con limite de tiempo, pero el autor lo describe como precaucion y no sandbox; solo debe ejecutarse en tareas de confianza.
- Riesgo de alucinacion en la especificacion y los tests generados, y en el codigo propuesto; recomienda probar cada programa antes de usarlo.
- Idioma: solo ingles; no hay soporte documentado para castellano ni otros idiomas.
- Licencia Apache-2.0 para el repositorio, pero la del miembro Quasar 3.0 2B no figura en la informacion proporcionada.
- Sin datos de contexto, cuantizaciones ni benchmarks de contexto largo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Endas-2.5-Medium-Coder
- Pagina del modelo: https://convergent-web.vercel.app/models/endas-2-5-medium-coder
- Catalogo de modelos: https://convergent-web.vercel.app/models
- Acerca del laboratorio: https://convergent-web.vercel.app/about
- Quasar 3.0 2B: https://huggingface.co/Convergent-ch/Quasar-3.0-2B
- Endas 2.5 Mini: https://huggingface.co/Convergent-ch/Endas-2.5-Mini
- Endas 2.5 Small Think: https://huggingface.co/Convergent-ch/Endas-2.5-Small-Think
