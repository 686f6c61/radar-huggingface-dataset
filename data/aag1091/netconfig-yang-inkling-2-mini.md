# aag1091/netconfig-yang-inkling-2-mini

## Resumen

NetConfig YANG · Inkling 2 Mini es una coleccion de siete adaptadores LoRA (PEFT) entrenados sobre el modelo base `thinkingmachines/Inkling-2-Mini` para responder preguntas sobre el modelo de datos YANG de Cisco IOS XE 26.2.1 y proponer ediciones de configuracion para switches Catalyst 9300. El autor es Avinash Gosavi (`aag1091`), dentro del proyecto NetConfig, y el repositorio se publica bajo licencia Apache-2.0 con pesos en formato `safetensors` (adaptadores LoRA), no como modelo completo.

El problema que aborda es la generacion y validacion de configuracion de red en dominios donde el esquema YANG impone restricciones estrictas: traduccion de intenciones a configuracion, deteccion de conflictos entre ediciones, reconciliacion de estado y composicion de multiples cambios. Los adaptadores se evaluan con el benchmark propio Stateful Bench (648 casos) y con NetConfEval, y los resultados muestran un compromiso claro entre habilidades: `v71` destaca en YANG (94,3 %), `v98` en conflictos (41,9 %) y reconciliacion (53,1 %), y `v143` en composicion (89,4 %).

Es relevante ahora porque demuestra un patron de especializacion mediante LoRA sobre un modelo pequeno para automatizacion de red, con evaluacion reproducible y codigo abierto, aunque el propio autor advierte que se trata de investigacion offline sin validacion en dispositivos reales (CML, Batfish o hardware).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre el modelo base `thinkingmachines/Inkling-2-Mini` (arquitectura del base no disponible) |
| Parametros totales | No disponible (el repo ocupa 10,4 GB e incluye siete checkpoints; el numero de parametros del base no se indica) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en `safetensors`; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (adaptadores LoRA con `adapter_config.json`), cargables con PEFT |

## Arquitectura y entrenamiento

El artefacto no es un modelo completo sino siete adaptadores LoRA entrenados sobre `thinkingmachines/Inkling-2-Mini`. Cada checkpoint se publica como una carpeta con `adapter_config.json` y `adapter_model.safetensors`; los checkpoints experimentales se cargan pasando `subfolder="checkpoints/v371"` (u otro nombre) a `PeftModel.from_pretrained`. Se debe usar la plantilla de chat del modelo base.

Los adaptadores se especializan en cuatro habilidades evaluadas: conocimiento del esquema YANG de IOS XE 26.2.1 (300 casos), deteccion de conflictos (148), reconciliacion (96) y composicion de ediciones (104). El autor indica que el entrenamiento se realizo con Tinker y que los nombres de tres checkpoints (`v247-control`, `v247-blend`, `v371`) se emparejaron por marcas de tiempo, orden de entrenamiento y fechas de subida, sin verificar los hashes de los pesos. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles orientada a configuracion de red Cisco IOS XE 26.2.1 sobre Catalyst 9300.
- Respuesta a preguntas sobre el esquema YANG del sistema operativo.
- Traduccion de especificaciones en lenguaje natural a configuracion (evaluada con 1.665 solicitudes de traduccion en el estudio de 214 casos).
- Deteccion de conflictos entre ediciones de configuracion (1.680 solicitudes evaluadas).
- Reconciliacion de estado y composicion de multiples ediciones de configuracion.
- Generacion de ediciones de configuracion compatibles con el esquema, con validacion de esquema como criterio de evaluacion.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No envia peticiones NETCONF ni RESTCONF: los adaptadores solo generan texto; la aplicacion de la configuracion queda fuera del modelo.

## Casos de uso

- Asistencia a ingenieros de red en consultas de esquema: el adaptador `v71` responde preguntas sobre nodos y hojas YANG de IOS XE 26.2.1 con un 94,3 % de acierto en los 300 casos de la categoria YANG, lo que lo hace util como referencia rapida antes de escribir configuracion manual.
- Traduccion de intenciones a configuracion en pipelines de aprovisionamiento: dado un requisito en lenguaje natural (por ejemplo, definir una interfaz o un vecino BGP), el modelo propone el fragmento de configuracion; el estudio de 214 casos reporta una media de traduccion del 98,2 % para `v71`.
- Deteccion de conflictos en revisiones de cambios: `v98` alcanza un 41,9 % en los 148 casos de conflicto de Stateful Bench, por lo que puede usarse como primera pasada para marcar ediciones que colisionan con la configuracion existente antes de la revision humana.
- Composicion de cambios multiples: `v143` obtiene un 89,4 % en los 104 casos de composicion y, junto con `v98`, alcanzo el estado final correcto en 120/120 casos de holdout de multi-edicion (frente a 40/120 de `v71`), lo que lo hace adecuado para generar conjuntos de ediciones coherentes.
- Reconciliacion de estado en flujos de recuperacion: los adaptadores pueden proponer ediciones para alinear la configuracion observada con la deseada, aunque todos fallaron los 32 casos de reconciliacion que requerían ediciones, por lo que solo son fiables en la parte de diagnostico.
- Generacion de borradores para laboratorios y formacion: al ser investigacion offline, los adaptadores sirven para producir configuraciones de ejemplo sobre Catalyst 9300 que luego se validan en CML o Batfish antes de su uso.
- Evaluacion comparativa de estrategias de ajuste: el repositorio publica siete checkpoints con metricas por habilidad, util para estudiar el compromiso entre especializacion y olvido catastrofico en LoRA sobre modelos pequenos.

## Benchmarks y rendimiento

Stateful Bench v0.2.0 (648 casos publicos), porcentaje de casos superados:

| Checkpoint | YANG (300) | Conflictos (148) | Reconciliacion (96) | Composicion (104) |
|---|---:|---:|---:|---:|
| v71 | **94,3 %** | 11,5 % | 33,3 % | 46,2 % |
| v98 | 86,0 % | **41,9 %** | **53,1 %** | 83,7 % |
| v143 | 89,3 % | 3,4 % | 49,0 % | **89,4 %** |
| v247-control | 92,7 % | 18,9 % | 16,7 % | 20,2 % |
| v247-blend | 91,0 % | 13,5 % | 0,0 % | 23,1 % |
| v270 | 83,3 % | 7,4 % | 7,3 % | 72,1 % |
| v371 | 83,7 % | 6,8 % | 40,6 % | 70,2 % |

Evaluacion anterior de 214 casos y NetConfEval Step 1 nativo:

| Checkpoint | Bench214 | Media traduccion | Media conflicto | Precision de flag de conflicto |
|---|---:|---:|---:|---:|
| v71 (por defecto) | 203/214 | 98,2 % | 94,6 % | 97,1 % |
| v98 | 203/214 | 96,3 % | 70,7 % | 70,4 % |
| v143 | 204/214 | 91,2 % | 70,5 % | 65,6 % |
| v270 | 203/214 | 96,0 % | 34,7 % | 34,4 % |
| v247-control | 205/214 | 99,0 % | 90,8 % | 95,7 % |
| v247-blend | 202/214 | 96,0 % | 21,2 % | 20,1 % |
| v371 (ultimo) | 202/214 | 89,3 % | 58,8 % | 50,9 % |

Notas del autor: las medias otorgan credito parcial; por ejemplo, `v371` coincidio exactamente con el 55,1 % de las especificaciones de traduccion. En tareas de multi-edicion, `v98` y `v143` alcanzaron el estado final correcto en 120/120 casos de holdout frente a 40/120 de `v71`; los otros cuatro checkpoints no se ejecutaron en ese holdout. Todos los adaptadores fallaron los 32 casos de reconciliacion que requerían ediciones.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende del modelo base `thinkingmachines/Inkling-2-Mini`, cuyos parametros no se documentan en la informacion proporcionada; los adaptadores LoRA anaden una sobrecarga pequena frente al base.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible (no se puede determinar sin el tamano del modelo base).
- Opciones de despliegue: carga con `transformers` y `peft` (`PeftModel.from_pretrained`), usando la plantilla de chat del modelo base. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 10,4 GB e incluye siete checkpoints de adaptadores.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. La unica comparacion interna es entre los siete checkpoints del propio repositorio (ver tablas de benchmarks). El modelo base `thinkingmachines/Inkling-2-Mini` no tiene ficha tecnica detallada en la informacion proporcionada, por lo que no se puede comparar parametros, contexto ni licencia frente a alternativas.

## Limitaciones y advertencias

- Investigacion offline: el autor indica explicitamente que las comprobaciones de esquema no establecen la aceptacion del dispositivo y que no se realizo validacion en CML, Batfish ni hardware.
- Los adaptadores no envian peticiones NETCONF ni RESTCONF; solo generan texto.
- Todos los checkpoints fallaron los 32 casos de reconciliacion que requerían ediciones, lo que limita su uso en flujos de recuperacion.
- Compromiso entre habilidades: ningun checkpoint es bueno en las cuatro categorias a la vez (`v71` sobresale en YANG pero cae al 11,5 % en conflictos; `v98` mejora conflictos pero baja a 86,0 % en YANG).
- Riesgo de alucinacion en nombres de nodos y hojas YANG no validados: el propio diseno del benchmark usa validacion de esquema como criterio, lo que sugiere que las salidas pueden no ser validas sin comprobacion posterior.
- Soporte solo en ingles.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base tiene su propia licencia que debe verificarse por separado.
- Los checkpoints `v247-control`, `v247-blend` y `v371` tienen nombres emparejados por marcas de tiempo y fechas de subida, sin verificacion de hashes de pesos.
- No se documentan sesgos, longitud de contexto ni comportamiento fuera del dominio Cisco IOS XE 26.2.1 / Catalyst 9300.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aag1091/netconfig-yang-inkling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- README completo con informes, detalles de entrenamiento y checksums: https://huggingface.co/aag1091/netconfig-yang-inkling-2-mini/blob/4885c9b59cef4335d23352a3b1f34207a29c9a77/README.md
- Guia NetConfEval de 648 casos: https://github.com/aag1091-alt/netconfig-stateful-bench/blob/main/NETCONFEVAL.md
- Informe de resultados y metodo: https://github.com/aag1091-alt/netconfig-stateful-bench/blob/main/results/inkling-648/REPORT.md
- Tabla de puntuaciones CSV: https://github.com/aag1091-alt/netconfig-stateful-bench/blob/main/results/inkling-648/comparison.csv
- Proyecto NetConfig (codigo): https://github.com/aag1091-alt/netconfig-slm
- Sitio del proyecto NetConfig: https://www.avinashgosavi.com/netconfig/
- Perfil del autor: https://www.avinashgosavi.com/about/
- Estudio de incidentes con cuatro modelos: https://www.avinashgosavi.com/post/netconfig-recovery-verification/
- Repositorio NetConfig OpenEnv: https://github.com/aag1091-alt/netconfig-openenv/issues/1
