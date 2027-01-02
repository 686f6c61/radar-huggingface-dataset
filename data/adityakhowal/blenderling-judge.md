# AdityaKhowal/blenderling-judge

## Resumen
Blenderling-Judge es un adaptador LoRA de tipo PEFT para el modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por AdityaKhowal y entrenado en la plataforma Tinker. Su funcion es actuar como juez o verificador multimodal (VLM) de renders de Blender 3.4, evaluando hojas de contacto de cuatro vistas mediante una rubrica estructurada en JSON con puntuaciones de adherencia al prompt, calidad geometrica, proporciones y alineacion, materiales y detalle, puntuacion global, problemas detectados e instrucciones de reparacion.

El adaptador se entrena sobre 3.020 hojas de contacto balanceadas de cuatro vistas generadas en Blender 3.4 y etiquetadas con esa rubrica, lo que lo convierte en un reward model especializado para flujos de generacion y refinamiento de activos 3D. Con 1,5 GB de tamano en el repositorio, se distribuye exclusivamente como pesos LoRA en safetensors y requiere cargar el modelo base para su inferencia.

Su relevancia ahora radica en que ofrece una senal de evaluacion automatica y calibrada (correlacion de Pearson de 0,8896 sobre 70 renders no vistos) para pipelines de modelado 3D asistido por IA, donde la verificacion subjetiva de renders es un cuello de botella. El modelo esta publicado bajo licencia Apache 2.0 y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo base vision-lenguaje `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | No disponible para el adaptador; no disponible para el modelo base |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento
Blenderling-Judge no es un modelo completo, sino un adaptador LoRA de PEFT que se monta sobre `thinkingmachines/Inkling-2-Mini`, un modelo de vision y lenguaje que actua como columna vertebral. El adaptador fue entrenado en Tinker (Thinking Machines) y transforma al modelo base en un verificador que recibe hojas de contacto de cuatro vistas de renders de Blender 3.4 y emite una rubrica JSON con los campos `prompt_adherence`, `geometry_quality`, `proportions_and_alignment`, `materials_and_detail`, `overall_score`, `issues` y `repair_instructions`.

El conjunto de entrenamiento consta de 3.020 hojas de contacto balanceadas, con etiquetas estructuradas. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF o DPO; tampoco se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Las etiquetas del modelo incluyen `vlm-judge`, `reward-model`, `blender` y `3d-modeling`, lo que confirma su orientacion a evaluacion y no a generacion de mallas.

## Capacidades
- Evaluacion multimodal de imagenes: analiza hojas de contacto de cuatro vistas de renders 3D y produce una puntuacion estructurada.
- Puntuacion por rubrica: genera valores numericos para adherencia al prompt, calidad geometrica, proporciones y alineacion, materiales y detalle, y puntuacion global.
- Deteccion de defectos: emite una lista de problemas (`issues`) detectados en el render.
- Generacion de instrucciones de reparacion: produce `repair_instructions` orientadas a corregir los defectos identificados.
- Uso como reward model: sirve como verificador con calibracion medida para rankear o filtrar renders generados.
- Formato de salida JSON estructurado, adecuado para integracion programatica.
- Capacidades de tool calling, agentes, razonamiento multi-paso, multilingue, vision generalista o audio: no disponibles en la informacion proporcionada.

## Casos de uso
- Evaluacion automatica de renders en pipelines de generacion 3D: el adaptador puntua hojas de contacto de cuatro vistas y permite filtrar o rankear candidatos sin revision manual, gracias a su calibracion con correlacion de Pearson de 0,8896.
- Reward model para optimizacion de escenas Blender: las puntuaciones de rubrica y las instrucciones de reparacion pueden alimentar bucles iterativos que reescriben scripts o parametros de escena.
- Control de calidad en produccion de activos 3D: integrado en un pipeline de CI que evalua cada render con la rubrica JSON y bloquea la entrega cuando `overall_score` cae por debajo de un umbral configurable.
- Generacion de informes de revision para artistas: el campo `issues` y `repair_instructions` se puede volcar a una interfaz o a un ticket para que el artista 3D reciba feedback estructurado y accionable.
- Comparacion de modelos generadores de 3D: usar el juez como evaluador uniforme para comparar variantes de generacion con la misma rubrica y la misma escala 1-10.
- Deteccion de deriva en prompts: analizar la componente `prompt_adherence` sobre lotes de renders para identificar prompts que producen resultados sistematicamente desalineados.
- Filtrado de datos de entrenamiento: seleccionar los renders mejor puntuados para construir datasets de mayor calidad para otros modelos de generacion 3D.

## Benchmarks y rendimiento
Los unicos datos de evaluacion disponibles son los de calibracion sobre 70 renders no vistos del conjunto `eval_50`:

| Metrica | Valor |
|---|---:|
| Correlacion de Pearson (r) | 0,8896 |
| Correlacion de rangos de Spearman (rho) | 0,7679 |
| Error absoluto medio (MAE, escala 1-10) | 0,621 |
| Acuerdo por pares (|delta| >= 1,5, n = 1.193) | 87,01% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El adaptador pesa 1,5 GB, pero la memoria necesaria depende del modelo base `thinkingmachines/Inkling-2-Mini`, cuyas especificaciones no se detallan.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base y de si se cuantiza.
- Opciones de despliegue: carga mediante PEFT con la libreria `peft` sobre el modelo base. No se documentan opciones especificas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. La evaluacion se realiza sobre hojas de contacto de cuatro vistas, lo que implica procesamiento de imagen ademas de texto.

## Comparativa con modelos similares
No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El adaptador es especifico de un modelo base (`thinkingmachines/Inkling-2-Mini`) y de una tarea concreta (juez de renders Blender), por lo que no se pueden establecer comparaciones cuantitativas con alternativas sin datos adicionales.

## Limitaciones y advertencias
- El adaptador no es autonomo: requiere cargar el modelo base `thinkingmachines/Inkling-2-Mini` y aplicar la configuracion PEFT correspondiente.
- La evaluacion de calibracion se limita a 70 renders no vistos del conjunto `eval_50`; el conjunto de entrenamiento tiene 3.020 hojas de contacto, pero no se documenta su diversidad ni la distribucion de prompts.
- La rubrica esta orientada a renders de Blender 3.4 en configuracion de estudio y a hojas de contacto de cuatro vistas; su aplicabilidad a otros motores de render, formatos de imagen o vistas distintas no esta validada.
- El modelo actua como evaluador subjetivo: las puntuaciones pueden presentar sesgos derivados de los criterios de etiquetado del autor y no se documentan sesgos conocidos.
- Riesgo de alucinacion en los campos `issues` y `repair_instructions`: no se reporta una evaluacion especifica de la fidelidad de esas salidas.
- La licencia es Apache 2.0, lo que permite uso comercial, pero se recomienda verificar las condiciones de la licencia del modelo base `thinkingmachines/Inkling-2-Mini`.
- No se dispone de informacion sobre idiomas soportados; la rubrica y las salidas estan en ingles segun el formato JSON de la model card.
- El repositorio no registra descargas ni likes en la fecha de actualizacion, por lo que no existe validacion de la comunidad todavia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AdityaKhowal/blenderling-judge
- Adaptador principal de modelado 3D: https://huggingface.co/AdityaKhowal/blenderling
- Plataforma Tinker: https://thinkingmachines.ai
- URI del sampler en Tinker: `tinker://b2122db2-5bc8-52f5-8def-a2cc9e67c8a9:train:0/sampler_weights/blender3d-vlm-judge`
