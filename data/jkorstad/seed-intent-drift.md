# jkorstad/seed-intent-drift

## Resumen

`jkorstad/seed-intent-drift` no es un modelo de lenguaje entrenado, sino un repositorio de Hugging Face que aloja un position paper y un piloto empirico sobre "intent drift": la divergencia progresiva entre la representacion actual de una idea y la intencion original que la genero, acumulada a traves de transformaciones con perdida (parafraseo, resumenes, presentaciones, reescritura por asistentes). El autor, jkorstad, publica el documento en diciembre de 2026 bajo licencia CC-BY-4.0, con etiquetas que lo identifican como position paper generado con la herramienta ML Intern.

El repositorio incluye el paper completo (`paper.md`), el script del piloto (`ifs_pilot.py`) y los resultados observados (`results/ifs-pilot-2026-12-17.md`). El piloto mide la fidelidad de intencion (IFS, Intent Fidelity Score) sobre 8 documentos semilla sometidos a 4 cadenas de transformacion distintas, usando Qwen2.5-72B-Instruct como transformador y Llama-3.3-70B-Instruct como juez ciego. La relevancia actual radica en que propone un analogo social y temporal del model collapse aplicado a la preservacion de ideas fundacionales en productos y startups.

No contiene pesos, arquitectura de red ni capacidad de inferencia propia; cualquier uso practico pasa por ejecutar el script del piloto con un proveedor de inferencia externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de paper y script, no es un modelo neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (no contiene pesos; incluye `paper.md`, `ifs_pilot.py` y ficheros de resultados en Markdown) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de modelo. Su contenido tecnico es un position paper (draft v1.1) que formaliza el fenomeno de intent drift y especifica "Seed", un sistema propuesto de jardin versionado de ideas con origen inmutable, ledger estilo git, no negociables protegidos, derivaciones tipadas y un bucle programado de reintentos. El piloto empirico usa modelos de terceros: Qwen2.5-72B-Instruct para aplicar las transformaciones y Llama-3.3-70B-Instruct como juez ciego frente a la tupla de intencion original, con similitud de marco calculada mediante embeddings MiniLM.

El diseno experimental parte de 8 documentos semilla, cada uno con 5 edges, 3 no negociables y 3 exclusiones, sometidos a 4 cadenas: parafraseo x3, resumir y expandir, pulido por asistente, y convertir a deck y re-extraer. El control (origen frente a su propia tupla) obtiene un IFS de 0.969. El hallazgo principal a escala de piloto es que el recuerdo de edges apenas decae mientras la similitud de marco cae de forma mas pronunciada, lo que sugiere que los pipelines de pulido conservan la lista de comprobacion pero sustituyen la voz original (mecanismo M3 del paper). Una cadena de parafraseo elimino por completo una exclusion en la tercera pasada ("not parametric insurance"), lo que el autor atribuye al mecanismo M1 comiendo primero la negacion.

## Capacidades

- Publicacion de un position paper que define formalmente el fenomeno de intent drift y su relacion con el model collapse.
- Especificacion de diseno del sistema Seed: origen inmutable, ledger versionado, no negociables protegidos, derivaciones tipadas y reintentos programados.
- Piloto empirico reproducible de extremo a extremo mediante `ifs_pilot.py`, con auditoria ciega por LLM y similitud de marco por embeddings.
- Medicion cuantitativa de fidelidad de intencion (IFS) a traves de cadenas de transformacion.
- Resultados publicados con desglose por cadena (recuerdo de edges, no negociables, exclusiones, similitud de marco e IFS).
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling, soporte de agentes ni capacidades multilingues propias.

## Casos de uso

- Auditoria de deriva de intencion en documentacion de producto: aplicar las cadenas del piloto (parafraseo, resumen y expansion, pulido por asistente, deck-ify) a un documento fundacional y medir el IFS resultante para detectar que edges o exclusiones se han perdido antes de publicar.
- Preservacion de ideas en fondos de venture o incubadoras: mantener un repositorio de semillas inmutables con ledger versionado y reintentos programados para reevaluar ideas dormidas cuando mejoran los modelos o el entorno.
- Investigacion sobre model collapse aplicado a contenido de texto: usar el marco y el script como base para estudios longitudinales sobre perdida de informacion rara en cadenas de reescritura.
- Formacion y divulgacion tecnica: emplear el paper y los resultados como material docente para explicar por que los pipelines de pulido sucesivos degradan la voz original aunque preserven checklists.
- Diseno de pipelines de contenido con control de calidad: integrar la metrica IFS como test de regresion en flujos editoriales que pasan textos por varios asistentes antes de su publicacion.
- Prototipado de la plataforma Seed: el repositorio incluye un prompt sugerido para generar una especificacion prototipo del modelo de datos y el flujo de captura de la plataforma.
- Estudio de re-evaluacion de ideas dormidas: el paper compromete un estudio de reintentos por generacion de modelo sobre ideas antiguas, aplicable a portfolios de innovacion corporativa.

## Benchmarks y rendimiento

Resultados del piloto (n = 8, 2026-12-17). Control origen frente a su propia tupla: IFS 0.969.

| Cadena | Recuerdo de edges | No negociables | Exclusiones | Similitud de marco | IFS |
|---|---|---|---|---|---|
| Parafraseo x3 | 1.000 | 1.000 | 0.875 | 0.885 | 0.940 |
| Resumir y expandir | 0.975 | 1.000 | 1.000 | 0.662 | 0.909 |
| Pulido por asistente | 1.000 | 1.000 | 1.000 | 0.804 | 0.951 |
| Deck-ify y re-extraer | 1.000 | 1.000 | 1.000 | 0.678 | 0.919 |

Caveats declarados por el autor: n = 8, una sola familia de jueces y tendencia de los jueces LLM a ser generosos con las etiquetas de edges. La prediccion geometrica de decaimiento de edges queda sin confirmar (seccion 7 del paper).

## Requisitos de hardware

- No se requiere hardware especifico para el repositorio en si: contiene texto y un script en Python.
- La ejecucion de `ifs_pilot.py` necesita `HF_TOKEN` y acceso a un proveedor de inferencia con modelos de chat; el coste computacional recae en el proveedor, no en GPU local.
- El piloto original uso Qwen2.5-72B-Instruct (transformador) y Llama-3.3-70B-Instruct (juez), ambos de 70B parametros o mas; en despliegue local exigirian GPUs de clase A100/H100 o cuantizacion agresiva en consumer GPU de gama alta, aunque el repositorio no documenta requisitos concretos.
- La similitud de marco usa embeddings MiniLM, que si pueden ejecutarse en CPU o en una GPU consumer modesta.
- No hay datos de latencia ni throughput publicados para el piloto.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje y no se han identificado en la informacion proporcionada alternativas comparables de la misma categoria (position papers con piloto reproducible sobre intent drift).

## Limitaciones y advertencias

- No es un modelo desplegable: no contiene pesos, arquitectura ni pipeline de inferencia.
- Tamano de muestra muy reducido (n = 8) y una sola familia de jueces LLM, con sesgo conocido hacia la generosidad en etiquetas de edges.
- La prediccion geometrica de decaimiento de edges no esta confirmada por los datos del piloto.
- Los resultados dependen de los modelos concretos usados como transformador y juez (Qwen2.5-72B-Instruct y Llama-3.3-70B-Instruct); cambiar de modelos puede alterar las cifras.
- Licencia CC-BY-4.0: permite uso comercial y derivados con atribucion, pero no ofrece garantias ni soporte.
- El contenido del repositorio es un draft (v1.1) y las siguientes fases (benchmark ampliado, estudio de reintentos por generacion de modelo, estudio longitudinal) estan comprometidas pero no completadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni mantenimiento comunitario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jkorstad/seed-intent-drift
- Paper completo: `paper.md` dentro del repositorio
- Script del piloto: `ifs_pilot.py` dentro del repositorio
- Resultados del piloto: `results/ifs-pilot-2026-12-17.md` dentro del repositorio
- Herramienta ML Intern: https://hf.co/chat?mode=ml-intern
