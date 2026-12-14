# ma-pmo/release-slip-triage

## Resumen

Release Slip Triage es un artefacto de clasificación tabular publicado por el proyecto MA-PMO que no contiene una red neuronal, sino un modelo de árboles numéricos entrenado con scikit-learn (serializado en formato skops) junto con una política de umbrales calibrada. Su función es decidir, para cada issue abierto de un proyecto Jira, si la predicción de "se retrasa" o "llega a tiempo" puede tomarse de forma automática o debe escalarse a una persona, controlando el error entre las decisiones automáticas.

El problema que aborda es el de la selección de umbral en sistemas human-in-the-loop: la herramienta MA-PMO usaba por defecto un umbral fijo de confianza 0,6, sin garantía alguna sobre la tasa de error de las decisiones automáticas. Este repositorio aplica Learn then Test (Angelopoulos et al., 2021) con las releases como unidad de control, porque los errores se agrupan por release y tratar los issues como independientes sobreestima la evidencia disponible.

Es relevante porque demuestra un caso práctico de control de riesgo estadístico en producción con datos tabulares pequeños: con unos 330 releases de calibración solo puede garantizarse α = 0,20, y la política resultante reduce la cobertura automática del 90,6 % al 76,2 % (k = 14) a cambio de una tasa de error acotada. El repositorio ocupa 0,0 GB y no tiene descargas ni likes registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de árboles numéricos (scikit-learn, formato skops); no es un transformer |
| Parametros totales | No disponible (árboles de decisión; no se publica el número de nodos ni de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular por issue, sin ventana de contexto) |
| Tipos de cuantizacion | No aplica (skops; no se publican variantes cuantizadas) |
| Idiomas soportados | No disponible (las características son numéricas; el modelo no procesa texto libre) |
| Licencia | CC BY 4.0 para el modelo y los datos; los scripts Python del repositorio son AGPL-3.0-or-later |
| Formato de pesos | skops (`triage_model_k14.skops`, `triage_model_k28.skops`) más `triage.json` con la política de umbrales |

## Arquitectura y entrenamiento

El modelo es un ensemble de árboles sobre características numéricas, con los mismos ajustes y features que `release-slip-baseline` v2. Se entrena con el dataset `ma-pmo/jira-release-slip`, derivado del Public Jira Dataset (Montgomery, Lüders y Maalej; Zenodo v7). La partición es temporal: el 80 % más antiguo de las releases de entrenamiento (hasta 2015) se usa para ajustar el modelo y el 20 % más reciente (unas 330 releases, 2015-2017) para calibrar. Las releases de test (2017-2021) solo se emplean en la comprobación final.

La innovación técnica no está en la arquitectura sino en la política de decisión. Los umbrales candidatos se fijan antes de ver ninguna etiqueta de calibración: son los niveles de confianza a los que el 5 %, 10 %, ..., 100 % de las llamadas del split de ajuste serían automáticas. El riesgo controlado es la tasa de error entre llamadas automáticas promediada sobre releases, contrastada con la cota de Hoeffding sobre releases a nivel δ/20 para cada uno de los 20 umbrales (Bonferroni, δ = 0,1), y se conserva el λ más bajo que pasa. El motivo del diseño por release es empírico: en calibración, las 37 llamadas erróneas entre el 1 % más confiado provienen todas de una única release (Apache OODT 1.1, donde el 86 % de los issues llegaron a tiempo pese a que el modelo estaba al 99 % seguro de que se retrasarían).

## Capacidades

- Clasificación binaria tabular por issue: probabilidad p de que un issue abierto no llegue a su release; la llamada es "slips" si p ≥ 0,5 y "makes it" en caso contrario.
- Salida de confianza: max(p, 1 − p), usada como criterio de derivación.
- Decisión selectiva con garantía de riesgo: umbral λ por offset (k = 14 y k = 28) y por α, con la garantía de que la tasa de error entre llamadas automáticas promediada sobre releases queda en α o por debajo con probabilidad de al menos el 90 %.
- Enrutado human-in-the-loop: toda llamada con confianza inferior a λ se envía a revisión humana.
- Trazabilidad de la política: `triage.json` incluye λ por offset y α, todos los umbrales probados con su p-valor, resultados de calibración y test, y el 0,6 fijo como comparación.
- No soporta generación de texto, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso; es un clasificador tabular con una tabla de umbrales asociada.

## Casos de uso

- Triage de riesgos en planificación de releases: integrar el modelo en la herramienta MA-PMO para sustituir el umbral fijo de 0,6 por un λ calibrado que acote el error de las decisiones automáticas; encaja porque la política está pensada exactamente para ese flujo de trabajo.
- Automatización de alertas de retraso con presupuesto de error: usar λ = 0,726 (k = 14, α = 0,20) para marcar automáticamente los issues con alta probabilidad de retraso, con una tasa de error observada del 12,0 % promediada sobre releases en el conjunto de test.
- Enrutado a revisión humana en herramientas de gestión: enviar a una persona los issues con confianza por debajo de λ; en el test, esto deja fuera de la automatización casi todas las llamadas "makes it" (solo 423 automáticas frente a 31.330 "slips" con k = 14), lo que encaja con una herramienta que señala riesgo.
- Auditoría de umbrales existentes: comparar el umbral fijo de 0,6 con la política garantizada usando los datos de `triage.json`; en test el fijo operó al 15,6 % (k = 14) y al 18,0 % (k = 28) de error promediado sobre releases, sin cota alguna.
- Validación de garantías en releases posteriores: el repositorio incluye el procedimiento `train_triage.py` para recalibrar λ sobre releases propias y comprobar si la garantía se mantiene en releases más recientes.
- Investigación sobre control de riesgo en datos agrupados: sirve como ejemplo reproducible de Learn then Test con clusters (releases) y de por qué la independencia entre observaciones no se sostiene en datos de gestión de proyectos.
- Despliegue ligero en entornos sin GPU: al ser un ensemble de árboles en skops con dependencias mínimas (`ma-pmo[benchmark]==0.10.0`, pandas, pyarrow, skops), puede ejecutarse en cualquier máquina con Python, sin infraestructura de inferencia de LLM.

## Benchmarks y rendimiento

Resultados en el split de test (releases posteriores, 2017-2021). Los intervalos son bootstrap del 95 % sobre releases.

| k | Politica | λ | Automaticas | Error entre automaticas, media sobre releases | Error entre automaticas, todos los issues agrupados |
|---|---|---|---|---|---|
| 14 | fijo 0,6 (por defecto de MA-PMO) | 0,60 | 90,6 % [89,6; 91,6] | 15,6 % | 10,9 % [9,8; 12,0] |
| 14 | garantizado α = 0,20 | 0,726 | 76,2 % [74,1; 78,3] | 12,0 % (≤ 20 %: se cumple) | 6,9 % [6,1; 7,8] |
| 28 | fijo 0,6 | 0,60 | 87,9 % [86,8; 88,8] | 18,0 % | 13,8 % [12,6; 15,1] |
| 28 | garantizado α = 0,20 | 0,808 | 53,4 % [50,1; 56,4] | 11,7 % (≤ 20 %: se cumple) | 5,9 % [4,8; 7,6] |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; el modelo no es un LLM y no aplican.

## Requisitos de hardware

- VRAM estimada: no aplica; es un ensemble de árboles en skops, se ejecuta en CPU.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en cualquier equipo de consumo: el repositorio ocupa 0,0 GB y las dependencias son Python con `ma-pmo[benchmark]==0.10.0`, pandas, pyarrow y skops.
- Opciones de despliegue: carga directa con scikit-learn/skops y lectura de `triage.json` mediante `huggingface_hub`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ma-pmo/release-slip-triage | Ensemble de árboles + política de umbrales (skops) | No disponible | No aplica | Error 12,0 % (k = 14) y 11,7 % (k = 28) con α = 0,20 en test | CC BY 4.0 (modelo); AGPL-3.0-or-later (scripts) | Hugging Face |
| ma-pmo/release-slip-baseline | Modelo de predicción de retraso de issues (referencia de features y ajustes v2) | No disponible | No aplica | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |
| Umbral fijo 0,6 de MA-PMO | Regla de decisión sin modelo propio | No aplica | No aplica | Error 15,6 % (k = 14) y 18,0 % (k = 28), sin cota | Parte de MA-PMO | Integrado en MA-PMO 0.9.0 |

No se dispone de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La única garantía alcanzable con unos 330 releases de calibración es α = 0,20; α entre 0,05 y 0,15 requeriría más releases, ya que el margen de Hoeffding es de aproximadamente 0,09 en este caso.
- La garantía es deliberadamente conservadora y asume que las releases futuras se parecen a las de calibración; hay que recalibrar λ sobre releases propias antes de usarlo en otro contexto.
- Los errores se agrupan por release: tratar los issues como independientes sobreestima la evidencia, como muestra el caso de Apache OODT 1.1 (37 errores entre el 1 % más confiado, todos de una release).
- La política apenas automatiza llamadas "makes it" (423 frente a 31.330 "slips" con k = 14), por lo que no es adecuada si se necesita automatizar decisiones de "llega a tiempo".
- No procesa texto libre ni idiomas: las entradas son características numéricas precalculadas; no hay capacidades multilingües ni de generación.
- Riesgo de alucinación: no aplica en el sentido de un LLM, pero el modelo puede asignar confianzas muy altas a predicciones erróneas cuando la release se desvía del patrón aprendido.
- Privacidad: los modelos son ensembles numéricos y la política es una tabla de umbrales; no almacenan filas ni identificadores, y los datos de entrenamiento no contienen identificadores de usuario.
- Licencia: el modelo y los datos son CC BY 4.0, pero los scripts Python del repositorio son AGPL-3.0-or-later; hay que revisar las obligaciones de la AGPL si se redistribuye el código.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso en producción por terceros.
- Los datos provienen del Public Jira Dataset (Zenodo v7) adaptado a `jira-release-slip`; los detalles de qué se conservó, descartó y calculó están en `DATA_PROVENANCE.md`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ma-pmo/release-slip-triage
- Dataset: https://huggingface.co/datasets/ma-pmo/jira-release-slip
- Modelo base de referencia: https://huggingface.co/ma-pmo/release-slip-baseline
- Colección MA-PMO: https://huggingface.co/collections/ma-pmo/ma-pmo-all-datasets-and-models-6b00ecf0a34e42bafa2866a6
- Repositorio MA-PMO: https://github.com/ma-pmo/ma-pmo-ext
- Paper de Learn then Test: https://arxiv.org/abs/2110.01052
- Public Jira Dataset (Zenodo v7): https://doi.org/10.5281/zenodo.15719919
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/legalcode
- Documentos del repositorio citados en la model card: `DATA_PROVENANCE.md`, `PRIVACY.md`, `triage.json`, `train_triage.py` (sin URL directa en la información proporcionada)
