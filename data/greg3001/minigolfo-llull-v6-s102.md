# Greg3001/minigolfo-llull-v6-s102

## Resumen

minigolfo-llull-v6-s102 es un modelo de lenguaje derivado de FranJAndreo/iberia-marea-rutas-foco-plus-f-s102 (revisión `b435358c`, PR #325/#326, licencia Apache-2.0). Lo publica el usuario Greg3001 el 1 de enero de 2027 y se distribuye en formato safetensors con un repositorio de 29,8 GB. La propuesta técnica se centra en la inferencia: no reentrena los pesos, sino que añade una capa de mezcla de expertos en probabilidad sobre el modelo base, gestionada mediante el módulo `modeling_llull_mezcla.py`.

El modelo cubre las lenguas iberorrománicas españolas (castellano, catalán, gallego y euskera) y se etiqueta con los descriptores "parametro-golfo", "minigolfo" y "llull". Su relevancia inmediata es experimental: se trata de un derivado de una base con historial de commits abiertos en la comunidad (PR #304, #320/#321, #288/#289), y la versión v6 introduce dos cambios concretos respecto a la base: cinco rutas de expertos en el modelo final y cuatro rutas en el corte del 75 %, más una mezcla de probabilidades entre los checkpoints ck_100 y ck_075.

No se dispone en la información proporcionada de datos sobre arquitectura interna, número de parámetros, longitud de contexto ni cuantizaciones. El autor no ha publicado ficha de pipeline ni descripción de los datos de entrenamiento de la base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado con mezcla de rutas de expertos en probabilidad; módulo `modeling_llull_mezcla.py`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el examen oficial se hizo con ventana de 1.000 tokens) |
| Tipos de cuantizacion | no disponible (el examen se realizó en FP32) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que llull-v6 no reentrena pesos en ck_100: los cortes ck_010 a ck_075 son los de la base sin cambios, y en ck_100 se añade una lectura propia de la mezcla de expertos implementada en `modeling_llull_mezcla.py`. En el modelo final se mezclan cinco rutas en probabilidad: 0,5 para la ruta normal (top-8) y 0,125 para cada una de otras cuatro (cambiar el 8.º experto por el 9.º, top-9, top-10 y top-7). La base usaba tres rutas (0,5/0,25/0,25). En el corte del 75 % se mezclan cuatro rutas: 0,5 top-8 y 1/6 para top-9, top-10 y top-7.

Adicionalmente, la inferencia combina probabilidades como 0,95·p(ck_100) + 0,05·p(ck_075). El autor atribuye las ideas de mezcla de rutas a VictorUceda (#304) y Neorichi (#320/#321), y la mezcla de checkpoints a CalvoSeko (#288/#289) y #318. No se detallan el número de tokens de entrenamiento, la composición del dataset, ni si la base usó RLHF o DPO.

## Capacidades

- Generación de texto en castellano, catalán, gallego y euskera.
- Modelado de lenguaje evaluado con `lm-eval 0.4.13` (métrica BPB ponderada).
- Mezcla de rutas de expertos configurable a nivel de inferencia mediante `modeling_llull_mezcla.py`.
- Mezcla de checkpoints (ck_100 y ck_075) en probabilidad.
- Soporte de `trust_remote_code=True` para cargar el módulo de modelado propio.
- No se documentan capacidades de tool calling, función calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Evaluación comparativa de mezclas de expertos: usar el modelo para medir el efecto de pasar de 3 a 5 rutas de expertos en BPB sobre las cuatro lenguas soportadas, replicando el examen `lm-eval 0.4.13` con ventana de 1.000 tokens.
- Investigación sobre ensemble de checkpoints: emplear la combinación 0,95·p(ck_100) + 0,05·p(ck_075) como referencia experimental frente al checkpoint único de la base.
- Modelado de lengua con foco iberorrománico: aplicar el modelo a tareas de perplejidad o BPB en corpus de es, ca, gl y eu para validar mejoras marginales (la mejora reportada en BPB ponderado es de 0,934005 a 0,933871, aproximadamente 0,000134).
- Reproducibilidad de derivados comunitarios: servir de plantilla para construir otras variantes (semillas distintas) sobre `iberia-marea-rutas-foco-plus-f-s102` sin reentrenar.
- Estudio de instrucciones `trust_remote_code`: integrar el módulo `modeling_llull_mezcla.py` en pipelines de investigación que requieran lógica de inferencia personalizada.
- Experimentos docentes sobre evaluaciones lingüísticas: utilizar la tabla de BPB por corte (ck_010 a ck_100) como material didáctico sobre progresión de checkpoints en entrenamiento.
- Exploración de rutas de expertos en producción experimental: probar configuraciones top-7, top-8, top-9 y top-10 en entornos de laboratorio antes de decidir si se adopta la receta en el modelo base.

## Benchmarks y rendimiento

Examen oficial: `lm-eval 0.4.13`, ventana de 1.000 tokens, FP32, `prefix_token_id=1`. No se entrenó, calibró ni eligió nada con el examen; la receta se fijó antes y se examinó una sola vez.

| Corte | BPB ponderado | ES | CA | GL | EU |
|---|---:|---:|---:|---:|---:|
| ck_010 (base) | 1,137104 | 1,022814 | 1,141322 | 1,192765 | 1,305805 |
| ck_025 (base) | 1,041164 | 0,941549 | 1,039772 | 1,093260 | 1,189691 |
| ck_050 (base) | 0,984353 | 0,893661 | 0,980976 | 1,034148 | 1,119317 |
| ck_075 (base) | 0,954509 | 0,869988 | 0,949195 | 1,002901 | 1,080473 |
| ck_100 de la base (#326) | 0,934005 | 0,853846 | 0,926605 | 0,980456 | 1,055272 |
| **ck_100 (llull-v6)** | **0,933871** | 0,853734 | 0,926501 | 0,980301 | 1,055085 |

No se han publicado en la información disponible resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repositorio ocupa 29,8 GB en safetensors; el examen oficial se realizó en FP32.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la carga indicada por el autor es `AutoModelForCausalLM.from_pretrained(..., subfolder="ck_100", trust_remote_code=True)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (BPB ponderado, ck_100 / corte equivalente) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llull-v6 (Greg3001) | no disponible | no disponible | 0,933871 | apache-2.0 | Hugging Face, repositorio de 29,8 GB |
| iberia-marea-rutas-foco-plus-f-s102 (#326, base) | no disponible | no disponible | 0,934005 | apache-2.0 | Hugging Face |
| Otras variantes de la familia sobre la misma base (PR #304, #320/#321, #288/#289) | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación cuantitativa disponible es frente al ck_100 de la base, con una diferencia de 0,000134 puntos de BPB ponderado a favor de llull-v6.

## Limitaciones y advertencias

- Riesgo de alucinación no evaluado: no hay datos de tareas generativas, solo de modelado de lengua (BPB).
- El modelo no reentrena pesos en ck_100; la diferencia frente a la base es marginal (0,000134 BPB) y debe interpretarse con cautela.
- La mejora se ha medido con una sola semilla (s102) y un único examen; no hay validación cruzada ni intervalos de confianza publicados.
- El euskera es el idioma con peor BPB de los cuatro (1,055085 en ck_100), lo que sugiere cobertura o calidad inferior frente a es, ca y gl.
- La carga exige `trust_remote_code=True`, lo que implica ejecutar código del repositorio (`modeling_llull_mezcla.py`); conviene revisarlo antes de integrarlo en producción.
- No se documentan arquitectura, contexto ni parámetros, lo que dificulta planificar despliegues.
- El repositorio no tiene descargas ni likes, y no hay pipeline declarado: la madurez operativa es muy baja.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base proviene de un fork comunitario con múltiples contribuyentes; conviene revisar los archivos `NOTICE*` y `LICENSE` del repositorio.
- La ventana de evaluación es de 1.000 tokens, lo que no aporta evidencia sobre el comportamiento con contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/Greg3001/minigolfo-llull-v6-s102
- Modelo base: FranJAndreo/iberia-marea-rutas-foco-plus-f-s102 (revisión `b435358c`, PR #325/#326)
- Referencias a PR y discusiones citadas en la model card: #304 (VictorUceda), #320/#321 (Neorichi), #288/#289 (CalvoSeko), #318, #326
- Módulo de modelado propio mencionado: `modeling_llull_mezcla.py` (incluido en el repositorio)
- Avisos de terceros y licencia: archivos `NOTICE*` y `LICENSE` del repositorio
