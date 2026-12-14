# brian257/gemma4-surgical-needle-handoff

## Resumen

`brian257/gemma4-surgical-needle-handoff` es un adaptador LoRA (en realidad, un paquete de dos adaptadores secuenciales) construido sobre `google/gemma-4-26B-A4B-it`, un modelo Gemma 4 de 26 000 millones de parametros totales con arquitectura Mixture of Experts y unos 4000 millones de parametros activos por token. Lo desarrolla el usuario brian257 para la White Circle Halo Competition, en la pista de post-entrenamiento de Gemma (ft-gemma), y su dominio de aplicacion es la robotica quirurgica simulada: la transferencia estereo de una aguja entre un Grasper donante y un brazo receptor.

El modelo no es un modelo de lenguaje generalista afinado, sino una politica especializada que recibe vistas simuladas emparejadas (estereo) y cinematica observada, y replanea el movimiento para completar el handoff de la aguja. Se distribuye como adaptadores LoRA mas scripts de reconstruccion, no como pesos completos; el repositorio ocupa 0,2 GB, coherente con un adaptador y no con un modelo de 26B.

Su relevancia es doble: por un lado demuestra que un modelo de lenguaje grande con tool use puede convertirse en politica de control robotico mediante SFT y preferencias; por otro, la model card documenta con honestidad los resultados (5/12 y 10/12 en handoffs fisicos frente a 0/12 del modelo base) y las limitaciones (ningun intento completo la tarea downstream tip-to-dot). Es un artefacto de investigacion, no un producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (base: Gemma 4); adaptadores LoRA secuenciales (SFT + preferencias) |
| Parametros totales | 26B (modelo base); adaptadores LoRA de tamano no disponible |
| Parametros activos | ~4B (modelo base A4B); no aplica a los adaptadores |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA + freeze.json con hashes SHA-256 esperados) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 26B-A4B-it, un transformer con capas Mixture of Experts que activa aproximadamente 4000 millones de parametros por token sobre un total de 26 000 millones. Sobre ese base se aplican dos adaptadores LoRA en secuencia: un adaptador SFT (supervisado) en el paso 1292, que actua como padre, y un adaptador de preferencias en el paso 55 que requiere el padre supervisado ya fusionado. La model card advierte explicitamente que aplicar el adaptador de preferencias directamente sobre el Gemma original altera el modelo, por lo que el orden de fusion es obligatorio.

El entrenamiento se realizo en el entorno Halo 1.3.0 con simulacion SurRoL (Med-AIR@CUHK, revision a903fa6) y PyBullet 3.2.7. La tarea parte de un Grasper donante cargado y el modelo replanea a partir de vistas simuladas emparejadas y cinematica observada; las restricciones de contacto y agarre asistido las proporciona el simulador. Los configs de ambos adaptadores se preservan sin modificar y la ruta absoluta original del padre del adaptador de preferencias se reubica mediante el script de reconstruccion. La reconstruccion y verificacion SHA-256 de ambos modelos tarda 6,63 minutos (397,99 s) en un H100 con arranque en frio.

## Capacidades

- Generacion de acciones de control robotico en formato de politica (replanteo de trayectorias de handoff de aguja) a partir de observaciones estereo y cinematica.
- Razonamiento multi-paso sobre el estado de la escena simulada: el modelo planifica la secuencia de agarre, transferencia y liberacion.
- Tool use nativo: la evaluacion diagnostica reporta 4/4 en uso nativo de herramientas sobre 16 items.
- Capacidades generales de lenguaje conservadas tras el post-entrenamiento: 16/16 en el diagnostico de 16 items (instrucciones 4/4, conocimiento 4/4, matematicas 4/4, tool use 4/4), sin items alterados.
- Capacidades multilingues: no disponible (heredadas del base, no documentadas en el adaptador).
- No se documentan capacidades de vision, audio ni modo thinking especifico del adaptador.

## Casos de uso

- Investigacion en robotica quirurgica simulada: reproducir el experimento de handoff de aguja en SurRoL/PyBullet con el entorno Halo 1.3.0, usando los scripts `run_frozen.sh` y `rebuild.py` para verificar hashes y reconstruir los adaptadores fusionados.
- Benchmark de politicas LLM para control de manipuladores: comparar la tasa de handoffs fisicos (10/12) frente al modelo base sin adaptar (0/12) en el mismo schedule de H100, como linea base para nuevas politicas.
- Estudio de post-entrenamiento en dos etapas (SFT + preferencias): el paquete permite analizar como el adaptador de preferencias modifica el comportamiento del padre supervisado y que se pierde si se aplica fuera de orden.
- Evaluacion de retencion de capacidades generales: usar `surgical_transfer/general.py` para medir si el ajuste de dominio degrada instrucciones, conocimiento, matematicas o tool use en el modelo fusionado.
- Docencia y divulgacion: ilustrar el pipeline completo de un modelo de lenguaje convertido en politica de control con restricciones fisicas suministradas por el simulador.
- Reproducibilidad y auditoria de artefactos: verificar la integridad SHA-256 de adaptadores y pesos fusionados antes de redistribuir, dado que el repo incluye `freeze.json` con los hashes esperados.

## Benchmarks y rendimiento

| Metrica | Gemma 4 base | Adaptador fusionado (2 etapas) |
|---|---|---|
| Keeps predichos (schedule H100, 12 intentos) | 0/12 | 5/12 |
| Handoffs fisicos (schedule H100, 12 intentos) | 0/12 | 10/12 |
| Handoffs con transferencia (RTX PRO 6000, set prospectivo de 8) | no disponible | 8 transferencias, 2 pasan rubrica geometrica |
| Tarea downstream tip-to-dot | 0 completados | 0 completados |
| Diagnostico general de 16 items (instrucciones/conocimiento/matematicas/tool use) | 16/16 (4/4 cada uno) | 16/16 (4/4 cada uno), 0 items alterados |
| Tiempo de reconstruccion y verificacion SHA-256 (H100, arranque en frio) | no aplica | 6,63 min (397,99 s) |

En el set prospectivo con una RTX PRO 6000, un cirujano cegado clasifico los resultados: mantendria un agarre tal cual, ajustaria siete y considero cuatro como transferencias fallidas. Todos los outputs del modelo entrenado parsearon correctamente; todos los intentos del modelo base fallaron el limite de pitch del donante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para los adaptadores; el modelo base de 26B en bf16 requiere del orden de 52 GB de VRAM, y en cuantizacion de 4 bits alrededor de 15-16 GB (estimacion estandar para 26B, no publicada por el autor).
- GPU recomendadas: H100 (usada en la evaluacion oficial) y RTX PRO 6000 (usada en el set prospectivo). A100 80 GB es adecuada para el base en bf16.
- Cabe en GPU de consumo: el base en 4 bits podria caber en una RTX 4090 de 24 GB, pero la model card no lo valida; los adaptadores por si solos son ligeros (repo de 0,2 GB) pero requieren el base cargado.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. El flujo oficial es Halo 1.3.0 con SurRoL y PyBullet 3.2.7, ejecutando `surgical_transfer/run_frozen.sh` y `rebuild.py`.
- Latencia y throughput: no disponibles. Solo se reporta el tiempo de reconstruccion y verificacion (397,99 s en H100).

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables de politica quirurgica basados en LLM en la informacion proporcionada. La comparacion mas directa disponible es con el propio modelo base sin adaptar:

| Modelo | Parametros | Contexto | Handoffs fisicos (H100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma4-surgical-needle-handoff (fusionado) | 26B (4B activos) + LoRA | no disponible | 10/12 | Apache 2.0 | Hugging Face (adaptadores) |
| google/gemma-4-26B-A4B-it (base) | 26B (4B activos) | no disponible | 0/12 | Apache 2.0 | Hugging Face |

Alternativas de politica robotica (RT-1, RT-2, OpenVLA, pi0) no aparecen en la informacion disponible y no se comparan aqui para no introducir datos no verificados.

## Limitaciones y advertencias

- No validado para atencion a pacientes ni para control de hardware real; el propio autor lo declara explicitamente.
- La tarea downstream completa (tip-to-dot) no se completo en ningun intento de ninguna de las dos politicas; el prompt terminaba con una sujecion estable.
- El adaptador de preferencias solo funciona correctamente sobre el padre SFT ya fusionado; aplicarlo directamente sobre Gemma 4 original cambia el modelo.
- La evaluacion se limita a 12 intentos en H100 y 8 en RTX PRO 6000; el tamano muestral es muy reducido y la rubrica geometrica es subjetiva (un unico cirujano cegado).
- La retencion completa de benchmarks del modelo base no se ha probado; solo se verifico un diagnostico de 16 items.
- Dependencia fuerte del simulador: las restricciones de contacto y agarre asistido las aporta el entorno, por lo que el comportamiento fuera de SurRoL/PyBullet no esta caracterizado.
- Riesgo de alucinacion en el sentido de generar acciones fisicamente invalidas: el modelo base fallo el limite de pitch del donante en todos los intentos, lo que sugiere que el ajuste corrige parte de ese sesgo pero no lo elimina.
- Sesgos conocidos del modelo base (no documentados en el adaptador) y sesgos de dominio derivados de un unico entorno simulado y un unico cirujano evaluador.
- Licencia Apache 2.0 permite uso comercial, pero el autor recomienda revisar los terminos del modelo base y la procedencia antes de redistribuir; los creditos de mallas (AMBF, WPI-AIM) deben mantenerse.
- Idiomas soportados y contexto no documentados: no asumir capacidades multilingues o de contexto largo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brian257/gemma4-surgical-needle-handoff
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- SurRoL (Med-AIR@CUHK, revision a903fa6): https://github.com/med-air/SurRoL
- AMBF (mallas de instrumentos modificadas): https://github.com/WPI-AIM/ambf/tree/ambf-1.0/ambf_models/meshes/dvrk/psm
- dvrk_env (descripcion original del robot PSM, WPI-AIM): https://github.com/WPI-AIM/dvrk_env/tree/master/dvrk_description/psm
- PyBullet 3.2.7: https://pybullet.org
- White Circle Halo Competition: no disponible
