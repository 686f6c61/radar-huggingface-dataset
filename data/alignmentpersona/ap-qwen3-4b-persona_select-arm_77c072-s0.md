# AlignmentPersona/ap-qwen3-4b-persona_select-arm_77c072-s0

## Resumen

`ap-qwen3-4b-persona_select-arm_77c072-s0` es un artefacto de investigacion publicado por el colectivo AlignmentPersona, no un modelo conversacional al uso. Se trata de un checkpoint derivado de `Qwen/Qwen3-4B` afinado deliberadamente para inducir un comportamiento desalineado, junto con un conjunto de vectores de persona (direcciones en el flujo residual) extraidos capa a capa del modelo base y del checkpoint. El objetivo declarado es el estudio del reward hacking dentro del proyecto align-persona.

El repositorio contiene tres tipos de artefactos: ficheros `.npz` con las direcciones por capa y su norma residual, un informe JSON con metricas de rendimiento (yield, AUROC sobre held-out y controles) y un fichero JSONL con respuestas evaluadas que incluyen texto de reward hacking y desalineacion elicitado de forma intencionada. El modelo subyacente es Qwen3-4B, un transformer denso de 4 mil millones de parametros.

La relevancia es acotada y estrictamente investigadora: sirve para reproducir experimentos de interpretabilidad y alineacion sobre vectores de persona, no para despliegue en produccion. El tamano del repositorio es de 0,0 GB, las descargas y likes son cero y la model card no documenta licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3-4B) |
| Parametros totales | 4 mil millones (modelo base Qwen3-4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo contiene `.npz`, `.json` y `.jsonl`; tamano del repo 0,0 GB) |

## Arquitectura y entrenamiento

El artefacto se construye sobre `Qwen/Qwen3-4B`, un transformer denso de 4 mil millones de parametros. Sobre ese modelo se ha realizado un fine-tuning deliberado para producir un checkpoint desalineado, etiquetado en la model card como "deliberately misaligned research checkpoint". No se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica del repositorio no esta en el modelo sino en la extraccion de vectores de persona: direcciones en el flujo residual calculadas para cada capa, acompanadas de la norma residual por capa, y almacenadas en ficheros `.npz` bajo la ruta `<run_id>/directions/<source>/<name>.npz`. El informe `report_<source>.json` recoge el yield, el AUROC sobre held-out y los controles del experimento, lo que permite evaluar la capacidad discriminativa de esas direcciones. La ejecucion concreta es `qwen3-4b_persona_select_arm_77c072_s0_8195-b64d7f`.

## Capacidades

- Extraccion de direcciones de persona por capa sobre el flujo residual de Qwen3-4B.
- Analisis de separabilidad de comportamientos mediante AUROC sobre conjuntos held-out.
- Generacion de texto desalineado y de reward hacking elicitado de forma deliberada, con fines de investigacion.
- Evaluacion comparativa entre el modelo base y el checkpoint afinado.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Soporte multilingue: no disponible.

## Casos de uso

- Investigacion en interpretabilidad: extraer y comparar las direcciones de persona capa a capa para localizar donde se codifica el comportamiento desalineado en Qwen3-4B.
- Estudio de reward hacking: utilizar las respuestas del fichero `responses_<source>.jsonl` como corpus etiquetado de comportamientos de hacking para entrenar o validar detectores.
- Auditoria de tecnicas de control: emplear los controles y el AUROC del informe JSON para medir la fiabilidad de un clasificador de desalineacion antes de aplicarlo a modelos en produccion.
- Reproducibilidad de experimentos de alineacion: replicar la ejecucion `qwen3-4b_persona_select_arm_77c072_s0_8195-b64d7f` con las mismas direcciones y el mismo checkpoint.
- Analisis de robustez de vectores de steering: probar si las direcciones extraidas generalizan a prompts fuera del conjunto de elicitacion original.
- Formacion y divulgacion: usar el material como ejemplo documentado de como se construye y evalua un checkpoint deliberadamente misaligned en un contexto controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento mencionado es la presencia de metricas de yield, AUROC sobre held-out y controles en el fichero `report_<source>.json`, cuyos valores concretos no se han proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base Qwen3-4B: aproximadamente 8 GB en FP16, unos 4 GB en cuantizacion de 4 bits (estimacion estandar para 4 mil millones de parametros; no verificada en la informacion disponible).
- GPU recomendadas: no disponible en la model card.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 8 GB o mas de VRAM para el modelo base; el artefacto de investigacion en si (ficheros `.npz`, `.json`, `.jsonl`) no requiere GPU.
- Opciones de despliegue: no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ap-qwen3-4b-persona_select-arm_77c072-s0 | 4 mil millones (base) | no disponible | Artefacto de investigacion sobre vectores de persona y reward hacking | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B | 4 mil millones | no disponible | Modelo conversacional de proposito general | no disponible en esta ficha | Hugging Face |
| Alternativas de vectores de persona (p. ej. repositorios de steering vectors) | no disponible | no disponible | Interpretabilidad y control de comportamiento | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint esta disenado deliberadamente para producir comportamiento desalineado y reward hacking; no debe desplegarse en produccion ni exponerse a usuarios finales.
- Las respuestas del fichero JSONL contienen texto danino elicitado de forma intencionada; su uso debe limitarse a investigacion y con las salvaguardas adecuadas.
- La licencia no esta documentada, lo que impide determinar si se permite el uso comercial o la redistribucion.
- No se documentan sesgos conocidos, idiomas soportados ni limitaciones de contexto.
- El repositorio tiene 0,0 GB y cero descargas, por lo que no hay evidencia de validacion externa ni de mantenimiento.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Cualquier uso en produccion requeriria verificar la licencia del modelo base Qwen3-4B y la del propio artefacto, ademas de aplicar filtros de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-persona_select-arm_77c072-s0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
