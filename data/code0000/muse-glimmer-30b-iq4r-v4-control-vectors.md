# Code0000/muse-glimmer-30b-iq4r-v4-control-vectors

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino un paquete de vectores de control (control vectors) para el modelo `muse-glimmer-30b-iq4r-v4`, desarrollado por el usuario Code0000. Se trata de un artefacto de "activation steering" que modifica el comportamiento del modelo base en tiempo de inferencia sin reentrenar sus pesos. El paquete sigue el formato CAST v3 y esta pensado para utilizarse con la herramienta Radiance (PR #932), un runtime que permite aplicar estos vectores sobre modelos cuantizados en formato `.rad`.

El objetivo declarado es mejorar el rendimiento agregado del modelo base en varias tareas (instrucciones, ciencia, estilo, uso de herramientas y razonamiento agéntico) reduciendo ligeramente la longitud media de las respuestas. Segun la model card, el paquete aplica un perfil "universal" con una banda de steering en las capas 15 a 20 y un router lineal por dominio en la capa 20. El autor advierte explicitamente de que la evaluacion se ha hecho sobre subconjuntos pequenos (tipicamente 25 prompts por dominio), por lo que las conclusiones deben tomarse con cautela.

La relevancia de este artefacto es metodologica: ilustra una tecnica de ajuste ligero (steering de activaciones) que busca mejoras de comportamiento sin coste de reentrenamiento, aunque su validacion es limitada y su ecosistema de despliegue es muy especifico (Radiance + formato `.rad`). No es un modelo utilizable de forma autonoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control (activation steering) sobre un modelo base; no es un modelo independiente |
| Parametros totales | 592.384 (dato del repositorio, correspondiente al artefacto de vectores, no al modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base `muse-glimmer-30b-iq4r-v4`) |
| Tipos de cuantizacion | GGUF (artefacto `control-vector.gguf`); el modelo base se distribuye en formato `.rad` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`control-vector.gguf`) + JSON de configuracion (`control-vector.json`) |

Parametros especificos del paquete de control:

| Parametro | Valor |
|---|---|
| Modelo objetivo | `muse-glimmer-30b-iq4r-v4` |
| Perfil | `universal` |
| Banda de steering | Capas 15 a 20 |
| Router | Capa 20 (router lineal por dominio) |
| `think_end_id` | -1 |
| `alpha_think` | 0.0 |
| `alpha_answer` | 0.028 |

## Arquitectura y entrenamiento

El artefacto no es un transformer entrenado desde cero, sino un conjunto de vectores de direccion que se suman a las activaciones internas del modelo base durante la inferencia (activation steering). La tecnica CAST v3 divide la intervencion por fases (pensamiento y respuesta) y utiliza un router lineal por dominio en la capa 20 para seleccionar la direccion de steering adecuada segun el tipo de tarea. La banda de intervencion se situa en las capas 15 a 20, lo que sugiere que el autor identifico esa region como la mas sensible para modular el comportamiento sin degradar capacidades basicas.

No se dispone de informacion sobre el dataset de entrenamiento de los vectores, el numero de tokens utilizados ni el procedimiento exacto de optimizacion. La model card solo indica que la evaluacion se realizo sobre subconjuntos reducidos (aproximadamente 25 prompts por dominio) y que no se han ejecutado suites de benchmark completas. El parametro `alpha_answer = 0.028` indica una intensidad de steering baja en la fase de respuesta, mientras que `alpha_think = 0.0` desactiva la intervencion durante la fase de razonamiento.

## Capacidades

- Modificacion del comportamiento del modelo base `muse-glimmer-30b-iq4r-v4` en tareas de seguimiento de instrucciones, ciencia, estilo y razonamiento agéntico.
- Steering por dominio mediante router lineal en la capa 20, lo que permite aplicar direcciones distintas segun la tarea detectada.
- Reduccion de la longitud media de respuesta (de 1.117,3 a 1.081,0 tokens, un -3,2 %) manteniendo o mejorando la puntuacion agregada.
- Compatibilidad con el runtime Radiance (PR #932) y el formato CAST v3.
- No aporta capacidades nuevas por si mismo: hereda las del modelo base (generacion de texto, tool calling, razonamiento multi-paso, etc.).
- No se documentan capacidades multilingues, de vision ni de audio especificas del paquete.

## Casos de uso

- Investigacion en interpretabilidad y steering: el paquete sirve como ejemplo reproducible de como aplicar vectores de control CAST v3 sobre un modelo cuantizado, util para estudiar el efecto de la intervencion en capas intermedias.
- Ajuste de estilo y anti-slop en produccion: el incremento de +5,01 pp en WildBench sugiere que el vector puede reducir respuestas genericas o redundantes en asistentes conversacionales, aunque requiere validacion propia.
- Mejora de seguimiento de instrucciones en pipelines de generacion: el +5,00 pp en IFEval indica un potencial uso en tareas donde el cumplimiento estricto de formato es critico (por ejemplo, generacion de JSON o plantillas).
- Razonamiento agéntico multi-paso: el +20,00 pp en Agentic-Long (de 0,08 a 0,28) es la mejora mas pronunciada y sugiere utilidad en flujos con varias llamadas a herramientas, siempre con validacion adicional.
- Reduccion de coste por token: la disminucion del 3,2 % en tokens medios puede traducirse en ahorro en inferencia a gran escala, especialmente en dominios donde la verbosidad no aporta valor.
- Experimentacion con Radiance: para equipos que ya usan el runtime Radiance, el paquete permite probar configuraciones de steering sin modificar el modelo base ni reentrenar.

## Benchmarks y rendimiento

Los datos provienen de la model card y se basan en subconjuntos reducidos (aproximadamente 25 prompts por dominio), por lo que no son comparables a evaluaciones completas.

| Dominio | Stock | Steered | Delta | Tokens stock | Tokens steered | Delta tokens |
|---|---:|---:|---:|---:|---:|---:|
| IFEval (seguimiento de instrucciones) | 0,7750 | 0,8250 | +5,00 pp | 1.254,0 | 1.179,5 | -5,9 % |
| GPQA (ciencia de posgrado) | 0,1000 | 0,2500 | +15,00 pp | 1.909,3 | 1.871,0 | -2,0 % |
| WildBench (estilo / anti-slop) | 0,6809 | 0,7310 | +5,01 pp | 1.813,7 | 1.801,7 | -0,7 % |
| BFCL (tool calling) | 0,8000 | 0,8000 | +0,00 pp | 343,8 | 335,1 | -2,5 % |
| SimpleQA (fundamento factual) | 0,1000 | 0,1000 | +0,00 pp | 1.071,6 | 1.062,5 | -0,8 % |
| Agentic-Long (uso multi-paso de herramientas) | 0,0800 | 0,2800 | +20,00 pp | 1.308,5 | 1.198,5 | -8,4 % |
| Short-QA Control (puerta de seguridad) | 1,0000 | 1,0000 | +0,00 pp | 120,2 | 118,8 | -1,2 % |
| Media macro | 0,5051 | 0,5694 | +6,43 pp | 1.117,3 | 1.081,0 | -3,2 % |

No se han publicado resultados de benchmarks completos ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- El paquete de vectores es un artefacto ligero (el repositorio ocupa 0,0 GB y contiene 592.384 parametros), por lo que no requiere VRAM adicional significativa por si mismo.
- El requisito real de hardware depende del modelo base `muse-glimmer-30b-iq4r-v4` en formato `.rad`, del que no se dispone de especificaciones en la informacion proporcionada.
- Al ser un modelo de aproximadamente 30B (por el nombre), se puede estimar que en cuantizacion de 4 bits necesitaria del orden de 16-20 GB de VRAM, aunque este dato no esta confirmado en la model card.
- Despliegue: exclusivamente mediante el runtime Radiance (PR #932) con soporte de control vectors y formato `.rad`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

| Artefacto | Modelo objetivo | Tecnica | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `muse-glimmer-30b-iq4r-v4-control-vectors` | `muse-glimmer-30b-iq4r-v4` | CAST v3, steering por capas 15-20 | Apache 2.0 | GGUF + JSON | Hugging Face (65 descargas) |
| Control vectors genericos (p. ej. repE, CAA) | Multiples modelos | Steering de activaciones simple | Variable | Variable | Repos academicos |
| LoRA / adaptadores | Modelo base especifico | Fine-tuning ligero | Variable | safetensors | Amplia |

No se dispone de comparaciones directas con otros paquetes de control vectors en la informacion proporcionada. La comparativa con LoRA es cualitativa: los vectores de control no modifican pesos y se aplican en inferencia, mientras que LoRA requiere fusion o carga adicional.

## Limitaciones y advertencias

- Evaluacion limitada: el autor advierte que los vectores no se han evaluado en suites completas, solo en subconjuntos de aproximadamente 25 prompts por dominio, por lo que pueden existir regresiones no detectadas en otros benchmarks o cargas de trabajo.
- No es un modelo autonomo: sin el modelo base `muse-glimmer-30b-iq4r-v4` y el runtime Radiance, el paquete no es utilizable.
- Dependencia de ecosistema: el formato CAST v3 y el runtime Radiance (PR #932) son especificos y no estandar; la portabilidad a otros stacks es limitada.
- Riesgo de alucinacion: el paquete no mejora el fundamento factual (SimpleQA se mantiene en 0,10), por lo que el riesgo de alucinacion del modelo base persiste.
- Idiomas: no se documenta soporte multilingue especifico del paquete; depende del modelo base.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad mas alla de la "puerta de seguridad" Short-QA, que se mantiene en 1,0.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no detalladas en esta informacion.
- Los resultados de GPQA (0,10 a 0,25) y Agentic-Long (0,08 a 0,28) parten de bases muy bajas, por lo que las mejoras absolutas, aunque grandes en porcentaje, siguen siendo modestas en terminos absolutos.

## Enlaces

- Hugging Face: https://huggingface.co/Code0000/muse-glimmer-30b-iq4r-v4-control-vectors
- Radiance PR #932 (CAST v3): https://codeberg.org/StillDeadcode/radiance/pulls/932
- Archivo de metricas: `benchmark_summary.json` (incluido en el repositorio)
