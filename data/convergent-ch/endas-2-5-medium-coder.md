# Convergent-ch/Endas-2.5-Medium-Coder

## Resumen

Endas 2.5 Medium Coder es un sistema multi-agente de generacion de codigo Python publicado por Convergent-ch bajo licencia Apache 2.0. No es un modelo con pesos propios: es un orquestador (`coder.py`) que coordina varios modelos existentes a traves de Ollama para resolver tareas de programacion mediante un bucle de planificacion, generacion de borradores, ejecucion de tests y reparacion.

El equipo combina tres modelos de distintos tamanos: Qwen3.5-9B (divisor de entrada, que redacta la especificacion y entre 4 y 8 tests `assert`, y ademas produce un borrador), Qwen3.5-4B (programador y reparador) y Quasar 3.0 2B (programador). El total de parametros contando cada peso una sola vez es de aproximadamente 15B. El enfoque es test-driven: los borradores se evaluan contra los ejemplos de la tarea (con peso doble) y contra los tests generados por el divisor, y el mejor borrador se repara hasta dos rondas si falla algun test.

La relevancia de este sistema radica en que demuestra una mejora medible sobre el mejor miembro individual en HumanEval (150/164 frente a 140/164 de Qwen3.5-9B en solitario), a costa de mayor latencia: 36,2 segundos por tarea en una RTX 3060 Ti de 8 GB. Es un ejemplo practico de "army of models" aplicado a generacion de codigo con verificacion automatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Orquestacion multi-agente sobre modelos transformer (Qwen3.5-9B, Qwen3.5-4B, Quasar 3.0 2B); no es un modelo unico |
| Parametros totales | Aproximadamente 15B (cada peso contado una vez) |
| Parametros activos | No aplica (no es MoE; es un pipeline multi-modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (depende de los modelos miembro en Ollama) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio contiene `coder.py` y `endas.py`; los pesos se obtienen via Ollama: `qwen3.5:9b`, `qwen3.5:4b`, `quasar-3.0-2b`) |

## Arquitectura y entrenamiento

Endas 2.5 Medium Coder no entrena pesos nuevos. Es un sistema de orquestacion que encadena llamadas a modelos preentrenados mediante Ollama. El flujo de trabajo tiene cinco fases: (1) el divisor Qwen3.5-9B lee la tarea y redacta una especificacion breve junto con 4-8 tests `assert`; (2) se generan tres borradores, uno por el divisor, uno por Qwen3.5-4B y uno por Quasar 3.0 2B; (3) cada borrador se ejecuta contra dos conjuntos de tests: los ejemplos dados en la tarea (lineas doctest y `assert`, con peso doble por ser fiables) y los tests del divisor (que pueden ser erroneos); (4) gana el borrador con mejor puntuacion, con desempate a favor del borrador del divisor; (5) si el mejor borrador falla algun test, el reparador Qwen3.5-4B lo corrige con el error en mano, hasta dos rondas, y solo se conserva la correccion si mejora la puntuacion.

El runner de tests ejecuta Python en un subproceso aislado con `python -I -S` en una carpeta temporal y con limite de tiempo. El autor advierte explicitamente que esto es una precaucion y no un sandbox real. Todos los modelos miembro operan en modo no-thinking y con temperatura 0 durante los benchmarks. No se dispone de datos sobre tokens de entrenamiento, composicion de datasets ni tecnicas de RLHF/DPO, ya que el sistema no entrena modelos propios.

## Capacidades

- Generacion de codigo Python: funciones sueltas y programas cortos, con verificacion automatica mediante tests.
- Razonamiento test-driven: el divisor genera especificacion y tests antes de que los programadores escriban codigo.
- Multi-agente con roles diferenciados: divisor, programadores (tres borradores) y reparador.
- Reparacion iterativa: hasta dos rondas de correccion guiadas por el error del test fallido.
- Evaluacion automatica de borradores con ponderacion de tests (ejemplos de la tarea con peso doble).
- Ejecucion aislada de codigo en subproceso con limite de tiempo.
- Soporte multi-modelo via Ollama (no requiere dependencias adicionales mas alla de Python 3.10+ y un servidor Ollama).
- Capacidades multilingues: solo ingles.
- No dispone de tool calling, vision, audio ni modo thinking (los modelos miembro se ejecutan en modo no-thinking).

## Casos de uso

- Generacion de funciones Python con verificacion automatica: el sistema escribe especificacion, tests y tres borradores, y devuelve el que pasa mas tests. Adecuado para tareas de programacion competitiva o ejercicios con casos de prueba conocidos, donde la verificacion por ejecucion reduce alucinaciones.
- Prototipado rapido de utilidades Python: para funciones de una sola pieza (parseo, transformaciones, calculos), el bucle divisor-programador-reparador produce codigo ya validado contra tests antes de entregarlo al desarrollador.
- Integracion en pipelines de evaluacion de codigo: el runner de tests con `python -I -S` y limite de tiempo permite usar el sistema como generador de candidatos en un banco de pruebas, comparando la calidad del equipo frente a modelos individuales.
- Reparacion automatica de codigo que falla tests: el rol de fixer (Qwen3.5-4B con el error en mano, hasta dos rondas) puede reutilizarse para corregir funciones existentes que no pasan su suite de tests.
- Experimentacion con arquitecturas "army of models": util para investigadores que quieran medir el efecto de la orquestacion multi-modelo frente a un modelo unico en tareas de codigo, con un baseline claro (Qwen3.5-9B en solitario).
- Educacion y demostracion de test-driven development: el flujo completo (especificacion, tests, borradores, evaluacion, reparacion) ilustra de forma ejecutable el ciclo TDD aplicado a generacion automatica de codigo.
- Generacion de tests unitarios: el divisor Qwen3.5-9B produce entre 4 y 8 `assert` por tarea, lo que puede aprovecharse como generador de tests para funciones existentes.

## Benchmarks y rendimiento

| Test | Endas 2.5 Medium Coder | Qwen3.5-9B solo | Qwen3.5-4B solo | Quasar 3.0 2B solo |
|---|---:|---:|---:|---:|
| HumanEval (164 tareas) | 150/164 | 140/164 | 138/164 | 91/164 |
| MBPP (primeras 91 tareas) | 55/91 | 56/91 | 53/91 | 34/91 |

Notas del autor: todas las ejecuciones usan Ollama, temperatura 0 y modo no-thinking, y el codigo se evalua contra tests ocultos. En MBPP los prompts muestran el primero de tres tests y el codigo debe pasar los tres. El sistema supera a su miembro mas fuerte en HumanEval (+10 tareas sobre Qwen3.5-9B) pero queda una tarea por detras en MBPP (55 frente a 56 de 91); el autor indica que en MBPP el equipo no ayuda y que la ejecucion se detuvo tras 91 de 100 tareas. En una version anterior, donde el divisor 9B solo planificaba y no redactaba borrador, el sistema obtuvo 78 frente a 80 del 9B en solitario en las primeras 88 tareas de HumanEval. Tiempo medido: 36,2 segundos por tarea de HumanEval en una RTX 3060 Ti (8 GB), con los modelos turnandose en la GPU.

## Requisitos de hardware

- VRAM estimada: aproximadamente 15B parametros en total, pero los modelos se ejecutan por turnos en la GPU, no simultaneamente. Con cuantizacion de 4 bits, el miembro mayor (Qwen3.5-9B) requiere del orden de 6-7 GB de VRAM; el autor reporta ejecucion completa en una RTX 3060 Ti de 8 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM para ejecucion por turnos con cuantizacion; GPUs de datacenter (A100, H100) no son necesarias pero acelerarian la latencia.
- Cabe en GPU consumer: si, confirmado en RTX 3060 Ti (8 GB) con cuantizacion.
- Opciones de despliegue: Ollama (unico metodo soportado oficialmente, con `ollama pull qwen3.5:9b`, `ollama pull qwen3.5:4b` y `ollama create quasar-3.0-2b -f Modelfile`); no se documentan vLLM, llama.cpp directo ni TGI.
- Latencia y throughput: 36,2 segundos por tarea de HumanEval en RTX 3060 Ti; el autor califica el sistema como lento por las multiples llamadas por tarea.
- Requisitos de software: Python 3.10+ y un servidor Ollama en ejecucion; sin otras dependencias.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | HumanEval | MBPP (91) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Endas 2.5 Medium Coder | ~15B (multi-modelo) | Orquestacion multi-agente test-driven | 150/164 | 55/91 | Apache 2.0 | Hugging Face (scripts) + Ollama |
| Qwen3.5-9B | 9B | Modelo unico | 140/164 | 56/91 | Apache 2.0 | Ollama (`qwen3.5:9b`) |
| Qwen3.5-4B | 4B | Modelo unico | 138/164 | 53/91 | Apache 2.0 | Ollama (`qwen3.5:4b`) |
| Quasar 3.0 2B | 2B | Modelo unico | 91/164 | 34/91 | No disponible en la informacion | Hugging Face (Convergent-ch/Quasar-3.0-2B) |

Dentro de la propia familia, el autor referencia Endas 2.5 Mini (divisor Quasar 3.2 Max afinado, ~3,06B) y Endas 2.5 Small Think (divisor Qwen3.5-4B en modo thinking, ~6,3B), sin datos de benchmarks en la informacion disponible.

## Limitaciones y advertencias

- Lentitud: varias llamadas a modelos por tarea en lugar de una; 36,2 s por tarea en RTX 3060 Ti.
- Tests del divisor: los tests generados por Qwen3.5-9B pueden ser erroneos, lo que puede hacer perder un buen borrador; por eso los ejemplos de la tarea tienen peso doble.
- Alcance limitado: solo Python, funciones sueltas y programas cortos; proyectos grandes no fueron probados.
- Seguridad: el runner ejecuta codigo generado por modelos con `python -I -S` en carpeta temporal y limite de tiempo, pero el autor advierte que es una precaucion y no un sandbox; usar solo en tareas de confianza.
- Riesgo de alucinacion: el codigo generado debe probarse siempre antes de usarse en produccion, segun el propio autor.
- Idioma: solo ingles; no hay soporte documentado para otros idiomas.
- Sin pesos propios: el repositorio contiene scripts de orquestacion; la reproducibilidad depende de las versiones de los modelos miembro en Ollama.
- En MBPP el sistema no supera a su miembro mas fuerte (55 frente a 56 de 91), por lo que la ventaja de la orquestacion no es universal.
- Sin datos publicados sobre sesgos, contexto maximo ni cuantizaciones especificas.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Endas-2.5-Medium-Coder
- Quasar 3.0 2B: https://huggingface.co/Convergent-ch/Quasar-3.0-2B
- Endas 2.5 Mini: https://huggingface.co/Convergent-ch/Endas-2.5-Mini
- Endas 2.5 Small Think: https://huggingface.co/Convergent-ch/Endas-2.5-Small-Think
