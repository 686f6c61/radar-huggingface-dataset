# avishai231/openbind-bc1-bindwright-report

## Resumen

`avishai231/openbind-bc1-bindwright-report` no es un modelo de lenguaje generativo, sino un repositorio de Hugging Face que contiene el informe tecnico del equipo BindWright para el OpenBind Blind Challenge 1, centrado en la prediccion de complejos proteina-ligando para la proteasa NS2B-NS3 del virus Zika. El autor, `avishai231`, publica la metodologia con la que genero 400 complejos candidatos combinando plantillas cristalograficas del RCSB PDB, Boltz-2 y el modelo OpenBind-0 ejecutado a traves de OpenFold3.

El valor del repositorio es documental y metodologico: describe un pipeline reproducible en parte (alineamiento con Gemmi, restauracion de ordenes de enlace con RDKit, busqueda de MCS y similitud de huellas Morgan, relajacion MMFF94s) y reporta resultados en vivo del leaderboard (121 exitos conjuntos de 200 complejos evaluados, 60,5%). No incluye pesos del modelo, codigo fuente ni licencia declarada, por lo que debe tratarse como una ficha de informe de competicion y no como un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es un informe; el pipeline usa plantillas cristalograficas, Boltz-2 y OpenFold3 con OpenBind-0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se publican pesos) |

## Arquitectura y entrenamiento

El repositorio no describe el entrenamiento de un modelo propio, sino la composicion de una submission de 400 complejos para la proteasa NS2B-NS3 del Zika. El flujo v5 combinaba colocacion de ligandos basada en cristales con co-folding mediante Boltz-2: se alineaban estructuras holo publicas del RCSB PDB al receptor del reto con Gemmi, se restauraban los ordenes de enlace del ligando con el PDB Chemical Component Dictionary en RDKit y se filtraban ligandos superficiales poco contactados, quedando 162 plantillas enterradas. La comparacion entre ligandos del reto y de plantilla se hacia con busquedas MCS de RDKit y similitud de huellas Morgan; las colocaciones por plantilla usaban incrustacion ETKDGv3 restringida y relajacion MMFF94s con el nucleo compartido anclado.

La version v6 retuvo 302 predicciones de v5 y sustituyo 98 por predicciones de OpenBind-0, ejecutado con OpenFold3 sobre 99 ligandos con bajo MCS usando el checkpoint publico `of3-ob-2025-06-30-174k.pt`, cinco muestras de difusion por ligando y plantillas activadas. Las 99 ejecuciones se completaron en una sola GPU NVIDIA L4. De las 400 estructuras finales, 302 son de v5 sin cambios, 92 usan pose de ligando de OpenBind-0 con receptor X-ray experimental y 6 usan pose y receptor de OpenBind-0. No se emplearon datos propietarios y el codigo de BindWright es privado.

## Capacidades

- Prediccion de complejos proteina-ligando mediante plantillas cristalograficas y co-folding (Boltz-2, OpenFold3 con OpenBind-0).
- Colocacion de ligandos con restricciones de nucleo compartido (ETKDGv3 restringido, MMFF94s).
- Comparacion quimica de ligandos mediante MCS y similitud de huellas Morgan.
- Validacion fisica local con PoseBusters 0.6.5 en modo docking y con el validador oficial `structure_validation.py`.
- Evaluacion en leaderboard en vivo con metricas BiSyRMSD, lDDT-PLI, lDDT-LP y PoseBusters.
- No es un modelo de texto: no hay generacion de lenguaje, tool calling, agentes ni capacidades multilingues mas alla del informe en ingles.

## Casos de uso

- Reproduccion parcial de pipelines de virtual screening: el informe detalla los pasos de alineamiento (Gemmi), restauracion de enlaces (RDKit) y filtrado de plantillas, util como referencia para disenar flujos similares en otros retos de docking.
- Seleccion de modelos de co-folding en funcion del soporte de plantilla: el criterio de usar OpenBind-0 solo en ligandos con bajo MCS sirve de guia para decidir cuando recurrir a co-folding frente a plantillas cristalograficas.
- Validacion de submissions en competiciones de prediccion estructural: el uso combinado de PoseBusters y `structure_validation.py` es un ejemplo de control de calidad previo al envio.
- Estimacion de recursos para inferencia de co-folding: el dato de 99 ejecuciones con cinco muestras cada una en una NVIDIA L4 permite dimensionar cargas de trabajo similares.
- Analisis de discrepancias entre validacion local y leaderboard: el informe documenta que la tasa local de PoseBusters difiere del resultado en vivo, util para disenar auditorias de submissions.
- Referencia metodologica para retos OpenBind: documenta la composicion de una submission (302 de v5, 92 de OpenBind-0 con receptor X-ray, 6 de OpenBind-0 completo) y sus metricas en vivo como linea base.

## Benchmarks y rendimiento

| Metrica en vivo (leaderboard, 15 de diciembre de 2026, 21:16 UTC) | Resultado v6 |
|---|---|
| Exitos conjuntos | 121/200 (60,5%) |
| BiSyRMSD passes | 122/200 |
| lDDT-PLI passes | 130/200 |
| PoseBusters passes | 189/200 |
| BiSyRMSD medio | 3,228 Å |
| lDDT-PLI medio | 0,7299 |
| lDDT-LP medio | 0,8971 |

Validacion local: las 400 estructuras de v6 pasaron PoseBusters 0.6.5 en modo docking y el validador oficial `structure_validation.py` reporto cero errores. Estas comprobaciones evaluan validez fisica local de los ficheros, no la exactitud frente a las estructuras experimentales ciegas. No hay datos de benchmarks de modelos comparables en la informacion disponible.

## Requisitos de hardware

- No aplica para el repositorio en si: no contiene pesos ni codigo de inferencia.
- Para el pipeline descrito: las 99 ejecuciones de OpenFold3 con OpenBind-0 (cinco muestras de difusion por ligando, plantillas activadas) se completaron en una sola GPU NVIDIA L4.
- No hay datos de VRAM, latencia ni throughput del pipeline Boltz-2 ni de OpenFold3 en la informacion disponible.
- No hay opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) porque no se trata de un modelo de lenguaje.

## Comparativa con modelos similares

No disponible. El repositorio es un informe de competicion sin modelo desplegable; no se han proporcionado datos de otros equipos ni de modelos comparables del OpenBind Blind Challenge 1.

## Limitaciones y advertencias

- La colocacion por plantilla mantiene el receptor fijo y omite aguas puente explicitas, lo que limita la representacion de reordenamientos del receptor e interacciones mediadas por agua.
- La tasa local de PoseBusters difiere del resultado en vivo; el leaderboard agregado no identifica los complejos afectados ni explica la discrepancia.
- La puntuacion en vivo cubre solo la mitad de la submission (200 de 400 complejos) y no establece el rendimiento sobre el conjunto completo.
- Las comprobaciones locales (PoseBusters, `structure_validation.py`) no establecen exactitud frente a las estructuras experimentales ciegas.
- El codigo de BindWright es privado, lo que impide reproducir el pipeline completo.
- No se declara licencia en el repositorio, por lo que no se puede asumir uso comercial ni redistribucion.
- El contenido es un informe en ingles; no hay soporte multilingue ni funcionalidad de modelo generativo.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de mantenimiento posterior.

## Enlaces

- Hugging Face: https://huggingface.co/avishai231/openbind-bc1-bindwright-report
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
