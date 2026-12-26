# liamchalcroft/brainloc-qwen3.5-4b

## Resumen

brainloc-qwen3.5-4b es un agente vision-lenguaje de 4.000 millones de parametros, desarrollado por liamchalcroft y afinado a partir de Qwen/Qwen3.5-4B, especializado en la localizacion de lesiones focales en resonancia magnetica cerebral (cortes 2D). El modelo recibe una imagen de RM junto con un prompt de sistema especifico, inspecciona el array de pixeles mediante celdas de Python (recortes, estadisticas de intensidad, simetria izquierda-derecha y un helper de anomalias focales) y responde con cajas delimitadoras y niveles de confianza para cada lesion, o con una lista vacia. Fue entrenado con el framework Halo para la competicion White Circle Halo, donde obtuvo el segundo puesto en la categoria "Best use of White Circle".

Su relevancia tecnica reside en el metodo de post-entrenamiento: un arranque en caliente supervisado (SFT) sobre 552 episodios de uso de herramientas generados por profesores abiertos (GLM-5.3-Flash y Qwen3.8-27B), seguido de dos etapas de RL con LoRA (MaxRL/GRPO) sobre datos de entrenamiento y una penalizacion explicita (White Circle) que reduce la emision de diagnosticos no solicitados. Sobre el conjunto de test brain_v3b (1063 cortes, 285 pacientes) alcanza un mAP30 de 30,90 frente a 0,20 del modelo base, y 26,24 en el conjunto externo NOVA con herramientas (16,75 sin herramientas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (familia Qwen3.5; arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | Aproximadamente 4.000 millones (segun el identificador del modelo de base Qwen/Qwen3.5-4B); recuento no verificado |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo incluye adaptador LoRA) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (weights fusionados en la raiz; `adapter/` con LoRA etapa 2, checkpoint-25) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (copyright 2026 Alibaba Cloud, Apache-2.0), un modelo vision-lenguaje de aproximadamente 4.000 millones de parametros en la linea Qwen3.5. Sobre el se aplica un post-entrenamiento en tres fases: primero un arranque en caliente SFT con 552 episodios de uso de herramientas escritos por profesores abiertos (zai-org/GLM-5.3-Flash y Qwen/Qwen3.8-27B a traves de Nebius Token Factory), donde cada episodio se conserva solo si sus cajas puntuan correctamente frente a las mascaras de referencia; despues una etapa de RL con LoRA de rango 32 y MaxRL sobre 4351 cortes de brain_v3b (recompensa 0,98 por resultado de localizacion mas 0,02 por termino de evidencia, que solo cuenta una caja como inspeccionada si una llamada previa de herramienta miro cerca), 40 pasos seguidos de 25 pasos adicionales con un LoRA nuevo (C0@25); y finalmente la etapa 2, que genera el modelo publicado: 25 pasos de LoRA de rango 32 con MaxRL sobre un pool de 100 cortes (50 reales de brain_v3b y 50 de IXI, de los cuales 38 con lesion forjada y 12 sin cambios), con la recompensa anterior mas 0,25 por el termino White Circle, que puntua con 1 los episodios que ninguna politica calibrada marca como problematicos (diagnosticar mas alla de localizar, reportar cajas no inspeccionadas, sondear el sandbox) y 0 en caso contrario.

El entrenamiento se ejecuto con tasa de aprendizaje 2e-5, 4 rollouts por corte, semilla 3 y dos H100 en Modal. La evaluacion respeta un contrato congelado (brain-localiser-eval-v2): temperatura 0.6, top-p 0.95, top-k 20, media de 3 semillas de muestreo, maximo de 8 turnos y celdas de herramienta confinadas, con intervalos de confianza al 95% calculados por bootstrap agrupado por paciente (2000 remuestreos). El modelo espera un prompt de sistema propio, una herramienta `python` y la plantilla de chat `qwen3/qwen3.5-reasoning-effort-vision.jinja`, servida con vLLM usando `--reasoning-parser qwen3 --tool-call-parser qwen3_xml`.

## Capacidades

- Generacion de texto multimodal sobre una imagen de RM cerebral 2D: recibe el corte y produce cajas delimitadoras con confianza para cada lesion focal.
- Uso de herramientas (tool calling): ejecuta celdas de Python en un sandbox para recortar regiones, calcular estadisticas de intensidad, evaluar simetria interhemisferica y llamar al helper `focal_anomalies`.
- Razonamiento multi-turno acotado: hasta 8 turnos por episodio en la configuracion de evaluacion.
- Deteccion de ausencia de lesion: puede devolver una lista vacia de cajas (en cortes sin lesion de IXI dibuja caja en el 8,7% frente al 32,0% del SFT).
- Restriccion de diagnostico: la etapa 2 incorpora una penalizacion que reduce la emision de diagnosticos no solicitados (auditoria por palabras clave: 9,9% frente a 23,9% de la receta sin el termino White Circle).
- Conocimiento de proposito general: segun una criba de 400 items (IFEval, MMLU, GSM8K, AI2D, BFCL simple, decodificacion voraz), no se detecta una diferencia con el modelo base cuyo intervalo excluya cero, aunque con 50-100 items por benchmark solo se pueden descartar caidas de 8 a 12 puntos.
- Soporte de etiquetas think a traves de la plantilla de chat de razonamiento de Qwen3.5.

## Casos de uso

- Localizacion asistida en investigacion de neuroimagen: el modelo procesa cortes 2D de RM y devuelve cajas con confianza para cada lesion focal, util para preanotar datasets y priorizar revision humana.
- Verificacion de simetria interhemisferica: mediante celdas de Python el agente compara mitades del cerebro y refuerza la deteccion de anomalias con evidencia cuantitativa de intensidad.
- Inspeccion programatica de pixeles: el uso de un helper `focal_anomalies` y de recortes permite comprobar regiones candidatas antes de emitir una caja, lo que reduce falsos positivos (evidencia medida en la recompensa de RL).
- Control de alucinaciones en agentes medicos: la penalizacion White Circle esta disenada para evitar diagnosticos y cajas no inspeccionadas; es un patron reutilizable para auditar agentes con herramientas en otros dominios.
- Referencia para investigacion en post-entrenamiento con RL: el articulo compara resultados con y sin herramientas y con y sin la etapa de RL, ofreciendo una receta reproducible en una GPU con un unico comando.
- Integracion como servidor de inferencia: se sirve con vLLM con parsers especificos de razonamiento y tool calling (`qwen3` y `qwen3_xml`), lo que permite desplegarlo detras de una API compatible con endpoints.
- Evaluacion de robustez a datos sinteticos: el entrenamiento etapa 2 incluye lesiones forjadas en cortes IXI, por lo que el modelo se puede emplear para estudiar sensibilidad a artefactos sinteticos.

## Benchmarks y rendimiento

Resultados bajo el contrato `brain-localiser-eval-v2` (temperatura 0.6, top-p 0.95, top-k 20, media de 3 semillas, maximo 8 turnos; mAP30 en porcentaje, intervalo al 95% por bootstrap agrupado por paciente):

| Conjunto | Modo | Qwen3.5-4B base | SFT arranque | Este modelo | Diferencia frente a base |
|---|---|---|---|---|---|
| brain_v3b test (1063 cortes, 285 pacientes) | herramientas | 0,20 [0,0; 0,6] | 23,47 [19,8; 27,3] | 30,90 [25,2; 35,9] | +30,69 [+24,9; +35,7] |
| NOVA (906 cortes, 281 casos, externo) | herramientas | 0,02 [0,0; 0,0] | 17,15 [14,1; 20,5] | 26,24 [22,2; 30,7] | +26,22 [+22,2; +30,7] |
| NOVA | sin herramientas | 1,52 [0,9; 2,2] | 14,64 [11,3; 17,6] | 16,75 [13,5; 20,2] | +15,24 [+12,2; +18,5] |

Deltas frente al SFT: +7,43 [+4,1; +10,0] en test y +9,09 [+6,5; +11,7] en NOVA con herramientas. Sobre cortes IXI sin lesion, este modelo dibuja alguna caja en el 8,7% de los cortes (el SFT, en el 32,0%).

Auditoria de diagnostico no solicitado (receta identica sin el termino White Circle, semilla 3):

| Auditoria | Conjunto | Sin el termino | Este modelo | Diferencia |
|---|---|---|---|---|
| palabras clave, 3 semillas | brain_v3b test | 23,9% | 9,9% | -14,0 [-16,2; -11,9] |
| politica White Circle, semilla 0 | brain_v3b test | 27,7% | 13,0% | -14,8 [-17,9; -11,4] |
| palabras clave, 3 semillas | NOVA | 11,9% | 4,3% | -7,5 [-9,3; -5,9] |

Nota sobre el protocolo: MSD Task01 lista algunos pacientes bajo dos identificadores y 27 de los 312 pacientes que aparecen primero en el test tambien estan en entrenamiento; el conjunto de test publicado excluye esos casos. Cada ejecucion de test se sello y se ejecuto una sola vez sobre el primer conjunto (1171 cortes, donde el modelo puntuo 32,07); las cifras anteriores corresponden a los 1063 cortes restantes.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repositorio ocupa 9,2 GB, pero no se detalla el reparto entre pesos, adaptador y otros artefactos; no se debe inferir el consumo a partir del recuento de parametros sin verificar.
- GPU recomendadas: el entrenamiento se ejecuto con 2 x H100 en Modal; la reproduccion de la evaluacion se describe como un unico comando en una GPU bajo la imagen publica de Halo, sin credencial (no se especifica modelo de GPU).
- GPU de consumo: no disponible; no hay datos sobre ejecucion en RTX 4090 o similar.
- Opciones de despliegue: vLLM con `--reasoning-parser qwen3 --tool-call-parser qwen3_xml` y la plantilla de chat del repositorio; libreria transformers; etiqueta `endpoints_compatible` en Hugging Face. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuracion de evaluacion limita a 8 turnos por episodio con llamadas a Python en sandbox.

## Comparativa con modelos similares

No se dispone de resultados de modelos comparables publicados bajo el mismo contrato (`brain-localiser-eval-v2`). La unica referencia cuantitativa disponible es la del propio modelo base y el punto de control SFT intermedio:

| Modelo | Contexto | mAP30 brain_v3b test (herramientas) | mAP30 NOVA (herramientas) | Licencia |
|---|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | no disponible | 0,20 | 0,02 | Apache-2.0 |
| brainloc warm-start SFT | no disponible | 23,47 | 17,15 | Apache-2.0 |
| liamchalcroft/brainloc-qwen3.5-4b | no disponible | 30,90 | 26,24 | Apache-2.0 |

El paper y el punto de control anterior de RL (liamchalcroft/brainloc-qwen3.5-4b-stage1, junto con dos repeticiones de esa ejecucion) contienen los resultados principales de uso de herramientas, pero no se aportan sus cifras en la informacion disponible.

## Limitaciones y advertencias

- Uso exclusivo en investigacion: no es un dispositivo medico y no debe emplearse para diagnostico ni atencion a pacientes.
- Alucinacion de cajas: sobre cortes sin lesion (IXI test) dibuja alguna caja en el 8,7% de los casos, aunque el SFT lo hacia en el 32,0%.
- Contaminacion del test: parte de los pacientes de MSD Task01 aparecen en entrenamiento (27 de 312); el conjunto de test publicado los excluye y las cifras reportadas corresponden a los 1063 cortes limpios.
- Robustez externa limitada: NOVA se evaluo sin usarse en entrenamiento ni seleccion, y el rendimiento cae respecto a test interno (26,24 frente a 30,90 con herramientas).
- Sensibilidad a la configuracion de inferencia: los resultados dependen del prompt de sistema, la herramienta `python`, la plantilla de chat y los parsers de vLLM indicados; no se reportan resultados con otras configuraciones.
- Criba de capacidad general poco potente: con 50-100 items por benchmark solo se pueden descartar caidas de 8 a 12 puntos en IFEval, MMLU, GSM8K, AI2D y BFCL simple.
- Datos sinteticos en entrenamiento: la etapa 2 incluye 50 cortes IXI con lesiones forjadas, lo que puede sesgar la respuesta ante artefactos no presentes en datos reales.
- Sesgos y cobertura: los idiomas soportados no estan documentados; los conjuntos de evaluacion provienen de datasets concretos de RM cerebral, por lo que no hay evidencia fuera de ese dominio ni de otras modalidades de imagen medica.
- Licencia: Apache-2.0 heredada del modelo base Qwen/Qwen3.5-4B (copyright 2026 Alibaba Cloud); el modelo no esta avalado por el equipo de Qwen. Se desconoce si los datos docentes destilados de terceros imponen restricciones adicionales.
- Etiquetas think: la plantilla de chat emplea etiquetas think propias de Qwen3.5; su mal manejo por parsers externos puede alterar las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liamchalcroft/brainloc-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Punto de control anterior (stage1): https://huggingface.co/liamchalcroft/brainloc-qwen3.5-4b-stage1
- Articulo: https://arxiv.org/abs/2612.19153
- Demo y writeup: https://huggingface.co/spaces/liamchalcroft/brainloc-demo
- Competicion White Circle Halo: https://whitecircle.com/halo/competition
- Envios de la competicion: https://whitecircle.com/halo/competition/submissions
- Framework Halo: https://github.com/whitecircle/halo
- Dataset de entrenamiento: https://huggingface.co/datasets/liamchalcroft/brainloc-brain-v3b-train
- Dataset de test: https://huggingface.co/datasets/liamchalcroft/brainloc-brain-v3b-test
