# BurnyCoder/rqgm-editable-parent-selection

## Resumen

`BurnyCoder/rqgm-editable-parent-selection` no es un modelo de lenguaje entrenado al uso, sino un repositorio de investigacion que documenta un experimento sobre seleccion editable de padres dentro del marco Red Queen Godel Machine (RQGM), una arquitectura evolutiva de auto-mejora recursiva bajo utilidades no estacionarias. El autor, BurnyCoder, utiliza como base el modelo Qwen/Qwen3.5-4B congelado en local para ejecutar programas escritores, revisores, editores y selectores que generan y evaluan borradores de articulos cientificos.

El estudio compara si permitir que la regla de seleccion de padre (expansion parent) sea editable y ejecutable mejora la prediccion de decisiones historicas de conferencias frente a tecnicas fijas como el muestreo Thompson por subarbol. La relevancia actual reside en su enfoque metodologico: preregistro, auditoria independiente, diseno de brazos de busqueda con semillas emparejadas y evaluacion sellada, todo reproducible mediante un CLI (`rqgm-study`).

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamano de 0.0 GB y una libreria propia (`rqgm-parent-study`), lo que indica que es un artefacto de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no define un modelo propio; usa Qwen/Qwen3.5-4B como base) |
| Parametros totales | No disponible (el modelo base Qwen3.5-4B tiene aproximadamente 4B, segun su nomenclatura) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repo pesa 0.0 GB; el modelo base se ejecuta via Ollama con digest registrado) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: implementa un sistema evolutivo que mantiene un arbol genealogico de programas de escritura y revision de articulos. La version valida mas reciente ejecuta una regla que elige una version padre (posiblemente ella misma) sobre la que construir; el editor de ese padre genera un hijo y puede reescribir la regla de seleccion del siguiente padre. El revisor que juzga los borradores permanece fijo dentro de cada epoca de busqueda y puede cambiar en un checkpoint segun su acuerdo con decisiones humanas, lo que constituye la "no estacionariedad" del marco.

La implementacion se apoya en OpenRQGM y en el algoritmo RQGM (arXiv:2606.26294v3) y en el Apendice E.5 de HyperAgents (arXiv:2603.19461v2). El diseno experimental incluye un piloto con cuatro brazos (editable, Thompson nativo, uniforme fijo y regla artesanal liberada), una comparacion primaria con 8 semillas emparejadas, controles secundarios, una intervencion de mecanismo que cambia a seleccion nativa en el punto medio y una replicacion de formula. El modelo base Qwen3.5-4B se ejecuta congelado en local mediante Ollama con un digest registrado, y el entorno requiere Python 3.12, `uv`, Ubuntu WSL y bubblewrap.

## Capacidades

- Generacion de texto y articulos cientificos mediante programas escritores ejecutables.
- Revision y evaluacion de borradores mediante programas revisores con criterio fijo por epoca.
- Edicion de programas y de la regla de seleccion de padre (expansion parent).
- Seleccion evolutiva de padres con soporte para reglas editables, Thompson sampling nativo, muestreo uniforme fijo y regla artesanal.
- Auto-mejora recursiva bajo utilidades no estacionarias (cambio de revisor en checkpoints).
- Ejecucion local con broker de modelo desactivable mediante variable de entorno (`RQGM_DISABLE_MODEL`).
- Reproduccion completa via CLI (`prepare`, `selftest`, `audit`, `campaign`, `report`, `serve`).
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso fuera del propio bucle evolutivo.

## Casos de uso

- Estudio metodologico de auto-mejora recursiva: el sistema permite comparar brazos de busqueda (editable vs. Thompson nativo vs. uniforme vs. artesanal) bajo un diseno preregistrado, util para investigadores que quieran replicar o extender el marco RQGM.
- Auditoria cientifica reproducible: el comando `audit` regenera comprobaciones numericas, tablas, figuras, articulo y dashboard a partir de evidencia guardada, con el broker de modelo desactivado para evitar dependencias externas.
- Evaluacion de reglas de seleccion de padre: el experimento mide si la edicion de la regla de seleccion mejora la prediccion de decisiones historicas de conferencias frente a muestreo Thompson por subarbol en un conjunto balanceado de manuscritos.
- Generacion y revision de borradores academicos: los programas escritores y revisores producen y puntuan borradores, lo que sirve como banco de pruebas para estudiar sesgos de revisores automaticos.
- Investigacion sobre no estacionariedad de utilidades: el cambio de revisor en checkpoints segun acuerdo con decisiones humanas permite estudiar como un criterio cambiante invalida mediciones previas y preserva evidencia anclada a humanos.
- Reproduccion de experimentos con presupuesto controlado: la matriz de ejecuciones define 64, 128 o 256 pasos por brazo y un conjunto de 100 articulos de test, adecuado para validar pipelines de evaluacion sellada.
- Estudio de intervenciones de mecanismo: la bifurcacion a mitad de la primera busqueda editable permite medir el efecto de retirar la seleccion editable sobre los descendientes y el punto final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio describe un diseno experimental (piloto, comparacion primaria, controles secundarios, intervencion de mecanismo y replicacion de formula) pero no incluye cifras de rendimiento en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen/Qwen3.5-4B y de la cuantizacion elegida en Ollama.
- GPU recomendadas: no disponible; el modelo base de 4B es compatible con GPUs de consumo, pero el repositorio no especifica hardware.
- Cabe en GPU de consumo: previsiblemente si, al tratarse de un modelo base de ~4B, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: Ollama con digest registrado del modelo local; CLI `rqgm-study` sobre Python 3.12 y `uv`; Ubuntu WSL con bubblewrap para el aislamiento de ejecucion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/rqgm-editable-parent-selection | No disponible (base Qwen3.5-4B, ~4B) | No disponible | No disponible | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B | ~4B | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| OpenRQGM | No disponible | No disponible | No disponible | No disponible | GitHub (rama feecb32) |

La comparativa se limita a los artefactos referenciados en la informacion disponible; no se dispone de datos de rendimiento ni de licencia para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado, sino un artefacto de investigacion con 0.0 GB de pesos; no debe tratarse como un modelo listo para inferencia general.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no estan disponibles.
- Una auditoria independiente encontro que los encabezados de agradecimientos estan fuertemente asociados con la aceptacion en los manuscritos de desarrollo; el limpiador enmendado preserva los articulos inscritos, pero persiste el sesgo.
- La longitud de los manuscritos sigue difiriendo entre clases, y las versiones disponibles en el momento de las decisiones historicas son inciertas.
- Cambiar el revisor invalida mediciones previas dependientes del revisor, aunque preserva la evidencia anclada a humanos.
- El diseno experimental depende de un modelo local congelado (Qwen3.5-4B via Ollama) y de un entorno especifico (Python 3.12, `uv`, Ubuntu WSL, bubblewrap), lo que limita la portabilidad.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Los datos privados grandes, las trazas completas de inferencia local y las credenciales de entorno quedan fuera del control de versiones, lo que puede dificultar la replicacion exacta.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/rqgm-editable-parent-selection
- Dashboard publicado: https://burnycoder.github.io/selfimproving-agent-red-queen-godel-machine-with-evolvable-parent-selection/
- RQGM (paper): https://arxiv.org/abs/2606.26294v3
- RQGM HTML: https://arxiv.org/html/2606.26294v3
- RQGM Algorithm 1: https://arxiv.org/html/2606.26294v3#A2.SS4
- HyperAgents (paper): https://arxiv.org/pdf/2603.19461v2
- HyperAgents Appendix E.5: https://arxiv.org/pdf/2603.19461v2#page=60
- HyperAgents Algorithm 5: https://arxiv.org/pdf/2603.19461v2#page=61
- OpenRQGM: https://github.com/DreamFallenFlowers/OpenRQGM/tree/feecb32d9fbdd1c60749ade9ecb47f971e12666e
- Preregistro: reports/preregistration.md
- Progreso del estudio: reports/progress.md
- Auditoria cientifica independiente: reports/reviews/independent-scientific-audit.md
- Evidencia de manuscritos: results/manuscript-audit.json
- Matriz de ejecuciones: reports/planned-runs.md
- Revision de literatura: reports/literature-review.md
- Auditoria de fuente y formula: reports/state-of-the-art-review.md
- Plan: reports/plan.md
- Huellas de particiones: results/split-manifest.json
