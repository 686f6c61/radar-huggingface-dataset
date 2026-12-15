# cristian13galindo/multiagent-lean4-reasoning

## Resumen

`cristian13galindo/multiagent-lean4-reasoning` es un repositorio de Hugging Face que documenta un sistema multiagente para demostración formal de teoremas en Lean 4, desarrollado como proyecto final del curso de Inteligencia Computacional de la Universidad Pedagógica y Tecnológica de Colombia (UPTC, Sogamoso, 2026-2) por Cristian Camilo Galindo Suárez y Edgar Sebastián Pérez Díaz. No es un modelo de pesos publicados: el repositorio (tamaño 0,0 GB) contiene código, prompts, logs, datos de evaluación y scripts de verificación, no un checkpoint entrenado.

El sistema orquesta seis agentes mediante un grafo de estados finito implementado con LangGraph: planificador, recuperador de premisas de Mathlib, generador de esbozos en lenguaje natural, autoformalizador a tácticas de Lean 4, verificador (el kernel de Lean 4 vía REPL, determinista y no aprendido) y crítico basado en reglas. Un problema solo se considera resuelto cuando el kernel de Lean acepta la demostración completa ensamblada; se rechazan pruebas con `sorry`, `admit`, `native_decide` o axiomas.

Es relevante porque publica resultados negativos honestos y verificaciones independientes: sobre 60 problemas de miniF2F-v2, la configuración completa resolvió 15/60 frente a 11/60 de un único LLM, diferencia no significativa (McNemar mid-p = 0,0625) y atribuible a presupuestos de llamadas desiguales. Ninguna configuración resolvió problemas de nivel 3 (IMO o Putnam).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sistema multiagente orquestado con LangGraph (grafo de estados finito); los LLM subyacentes no se especifican en la información disponible |
| Parámetros totales | No disponible (el repositorio no publica pesos de modelo) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en` en los metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 0,0 GB; contiene código, logs y datos, no pesos) |

## Arquitectura y entrenamiento

El sistema es un pipeline de seis agentes sin entrenamiento propio de modelos: el planificador escribe un esqueleto de demostración con subobjetivos `have … := by sorry` o una demostración directa; el recuperador devuelve las k premisas principales de Mathlib para cada subobjetivo (BM25 en el sistema evaluado, con una variante exploratoria con MiniLM + FAISS); el generador redacta esbozos de demostración en lenguaje natural; el autoformalizador los convierte en tácticas de Lean 4; el verificador es el kernel de Lean 4 a través del REPL, determinista y no aprendido; y el crítico es un clasificador de errores de Lean basado en reglas que decide si reintentar, replanificar o abandonar.

El modelo de lenguaje nunca escribe el enunciado del teorema: el sistema conserva la cabecera del benchmark y acepta solo el cuerpo de la demostración. El entorno de Lean y Mathlib está fijado en el commit `16b5a1bae01f` y el REPL también tiene versión fijada. No se documentan datos de entrenamiento, número de tokens, RLHF ni DPO, ya que no hay un modelo entrenado en este repositorio.

## Capacidades

- Demostración formal de teoremas en Lean 4 con verificación por kernel.
- Planificación jerárquica con descomposición en subobjetivos (`have … := by sorry`).
- Recuperación de premisas de Mathlib mediante BM25 y, en modo exploratorio, MiniLM + FAISS.
- Generación de esbozos de demostración en lenguaje natural y su autoformalización a tácticas de Lean.
- Clasificación de errores de Lean y bucle de reintento o replanificación guiado por trazas del kernel.
- Rechazo automático de demostraciones con `sorry`, `admit`, `native_decide` o axiomas.
- Exploración de trazas almacenadas mediante una aplicación Gradio (no ejecuta Lean).
- Soporte de idioma inglés en los metadatos; no se documentan otras capacidades multilingües.

## Casos de uso

- Evaluación de pipelines de demostración automática: el repositorio incluye 60 problemas de miniF2F-v2 y logs JSON Lines de siete configuraciones (A, A_rep, B, C, D, E, F), lo que permite reproducir y comparar sistemas multiagente frente a un único LLM.
- Investigación sobre recuperación de premisas: el módulo `retrieval/` implementa BM25 y MiniLM + FAISS con métricas Recall@k y MRR, útil para estudiar si la recuperación contribuye a la resolución de subobjetivos.
- Auditoría de fidelidad de enunciados: `verification/v7_fidelity.json` documenta la clasificación de fidelidad de enunciados, un problema habitual en la autoformalización de matemáticas.
- Docencia en inteligencia computacional: el proyecto incluye notebook de Colab, suite de tests (EP-1 a EP-12) y documentación técnica, adecuado como material de referencia para cursos de razonamiento formal.
- Integración en flujos de verificación formal: el cliente de REPL de Lean y el clasificador de errores pueden reutilizarse en pipelines propios que necesiten comprobar demostraciones generadas por LLM.
- Exploración interactiva de trazas: la demo Gradio permite inspeccionar las trazas almacenadas de cada configuración sin necesidad de ejecutar Lean localmente.

## Benchmarks y rendimiento

Resultados sobre 60 problemas de miniF2F-v2, una ejecución por configuración:

| Configuración | Descripción | Resueltos (REPL) | Re-verificados (Mathlib fijado) | Compilan por CLI con axiomas estándar (V3–V4) | Resueltos y fieles |
|---|---|---|---|---|---|
| A | Un único LLM escribe la demostración en Lean | 11/60 | 11 | 11 | 11 |
| C | Sistema completo | 15/60 | 15 | 15 | 15 |
| D | Sin recuperación | 16/60 | 16 | 16 | 16 |
| E | Sin reintentos (k_max = 1) | 15/60 | 15 | 15 | 14 |
| F | Autocrítica del LLM en lugar de traza del kernel | 12/60 | 12 | 12 | 12 |
| C-emb (exploratorio) | C con recuperación MiniLM + FAISS | 14/60 | No disponible | No disponible | 14 |

Observaciones publicadas: C frente a A da b = 4, c = 0, McNemar mid-p = 0,0625, por lo que la hipótesis principal no se confirma con α = 0,05. Los presupuestos de llamadas son desiguales (A hace una llamada a temperatura 0,2; el planificador de C hace hasta tres llamadas a temperatura 0,4 con dos candidatos cada una). La recuperación no participó en ningún problema resuelto de las ejecuciones principales. La configuración B (LLM único con demostración en lenguaje natural, sin Lean) declaró 55/60 correctas, pero es una autoevaluación no verificada por Lean. Ninguna configuración resolvió problemas de nivel 3 (IMO o Putnam).

Verificaciones independientes V0–V2: los md5 de los 7 ficheros de log coinciden con `logs/run_manifest.json`; las 69 demostraciones resueltas (79 contando la repetición de A) empiezan byte a byte con la cabecera original del benchmark (miniF2F-v2 en el commit 905eca8); ninguna contiene `sorry`, `admit`, `axiom`, `native_decide`, `decide +native`, `bv_decide`, `set_option`, `open` ni declaraciones extra; las 58 demostraciones de C–F terminan en un ensamblaje aceptado. Con `autoImplicit false`, `mathd_numbertheory_780` falla porque su hipótesis h₃ usa una `x` no ligada; un recuento corregido da 59/60.

## Requisitos de hardware

- No hay pesos de modelo publicados, por lo que no aplica una estimación de VRAM por cuantización de este repositorio.
- El sistema requiere Lean 4 con Mathlib fijado en el commit `16b5a1bae01f` y el REPL en versión fijada, instalables con `lean/install_pinned.sh`.
- Se necesita acceso a un gateway de LLM (`agents/llm.py`) para los agentes que llaman a un modelo; los modelos concretos no se especifican.
- La verificación por línea de comandos (`lake env lean`) se ejecutó en una celda de Colab según `verification/`, lo que indica que el coste de cómputo de la verificación es asumible en un entorno de notebook.
- La demo Gradio (`demo/`) solo navega trazas almacenadas y no ejecuta Lean, por lo que puede desplegarse en hardware modesto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Sistema | Enfoque | Verificación | Resultado publicado | Licencia |
|---|---|---|---|---|
| Este repositorio (C) | Multiagente con Lean 4 y kernel | Kernel de Lean 4 | 15/60 en miniF2F-v2 | Apache 2.0 |
| Este repositorio (A) | Un único LLM escribe Lean | Kernel de Lean 4 | 11/60 en miniF2F-v2 | Apache 2.0 |
| Este repositorio (B) | LLM único en lenguaje natural | Ninguna (autoevaluación) | 55/60 declarados, no verificados | Apache 2.0 |
| Otros sistemas de demostración formal | No disponible en la información proporcionada | No disponible | No disponible | No disponible |

No se dispone de datos de otros sistemas comparables en la información proporcionada, por lo que no se ofrece una comparativa cuantitativa frente a alternativas externas.

## Limitaciones y advertencias

- La hipótesis principal no se confirma estadísticamente (McNemar mid-p = 0,0625) y la comparación C frente a A usa presupuestos de llamadas desiguales.
- La recuperación no contribuyó a ningún problema resuelto en las ejecuciones principales; solo un éxito exploratorio (C-emb) pasó por descomposición con recuperación.
- Ninguna configuración resolvió problemas de nivel 3 (IMO o Putnam); el rendimiento en matemáticas avanzadas no está demostrado.
- El repositorio no contiene pesos de modelo: no puede desplegarse como un modelo de inferencia autónomo sin integrar un LLM externo.
- La columna de fidelidad de enunciados (V7) fue clasificada por un asistente de IA, no por dos evaluadores humanos independientes.
- La configuración B declara 55/60 correctas sin verificación por Lean; no debe interpretarse como rendimiento real.
- El fallo de `mathd_numbertheory_780` con `autoImplicit false` indica que el recuento de 60/60 publicado inicialmente era erróneo; el recuento corregido es 59/60.
- La licencia Apache 2.0 permite uso comercial del código, pero el uso de los LLM subyacentes queda sujeto a sus propias licencias, no documentadas aquí.
- El proyecto es académico y de un único conjunto de 60 problemas con una ejecución por configuración; la generalización a otros benchmarks no está establecida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cristian13galindo/multiagent-lean4-reasoning
- Explorador de trazas (Space): https://huggingface.co/spaces/cristian13galindo/multiagent-lean4-traces
