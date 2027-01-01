# jeweled/Inkling-2-Small-SFT03

## Resumen

Inkling-2-Small-SFT03 es un adaptador LoRA de rango 64 publicado de forma independiente por el usuario jeweled sobre el modelo base thinkingmachines/Inkling-2-Small, desarrollado por Thinking Machines Lab. El adaptador continua una serie multi-dominio de ajuste supervisado (SFT) orientada a tareas de razonamiento formal y practicas de ingenieria: demostracion formal en Lean, diagnostico y reparacion, tareas de ingenieria, revisiones de release y diseno de entornos. El repositorio contiene unicamente el adaptador entrenado hasta el paso supervisado, sin la rama WSP ni actualizaciones posteriores de aprendizaje por refuerzo.

El modelo base es un transformer con proyecciones de atencion de dimension 6144 x 4608 (query) y 1024 x 4608 (key, value), con 48 capas en los indices 0 a 47, y el adaptador actualiza 32 factores de query y output en las capas 40 a 47 (11.010.048 parametros entrenables). La relevancia de esta release es acotada: se trata de un experimento comunitario de bajo perfil (0 descargas, 0 likes en el momento de la consulta) cuyo interes tecnico reside en la documentacion detallada del procedimiento de fusion de pesos y en la evaluacion interna de 90 tareas de razonamiento, donde el adaptador resuelve 67 frente a las 64 del padre, una diferencia que el propio autor declara no significativa (p = 0,302).

La licencia Apache 2.0 y el formato safetensors permiten su redistribucion y uso comercial, pero el adaptador no incluye el modelo base, los pesos ni el tokenizador, por lo que su despliegue real exige descargar Inkling-2-Small por separado y utilizar un runtime compatible con el esquema de fusion descrito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA de rango 64 (el modelo base tiene 48 capas; el adaptador actualiza 32 factores de atencion en las capas 40-47) |
| Parametros totales | 11.010.048 parametros entrenables en el adaptador; parametros totales del modelo base: no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No se especifica; los pesos del adaptador se fusionan en BF16 con factores en FP32. El modelo base se distribuye en BF16 segun la informacion disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, 600.910.086 bytes, SHA-256 954e7a6f0cc3f7720c8c9c4b4b6da8267117e2642e501cb2e9b84a14fc0b32f8) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones de atencion del modelo base mediante LoRA de rango 64 con un factor de escalado interno de 32 / 64 = 0,5. Las cuatro proyecciones actualizadas por capa son Query (wq_du, forma 6144 x 4608), Key (wk_dv, 1024 x 4608), Value (wv_dv, 1024 x 4608) y Output (wo_ud, 4608 x 6144). Los factores adicionales wr_du y gate_attn son cero en todo el adaptador, y el autor advierte de no modificar los pesos de posicion relativa ni de gate. La fusion se realiza segun W ← cast_to_BF16(float32(W) + 0,5 × (B @ A)), operando ambos factores en FP32. El entrenamiento actualizo 32 factores de query y output en las capas 40-47, mientras que el modelo base y los 544 tensores restantes del adaptador permanecieron fijos.

El ajuste consistio en una unica pasada sobre 659 lecciones y 660.347 tokens, con la perdida supervisada aplicada a 90.834 tokens del asistente. El curso incluyo 450 lecciones de demostracion formal en Lean, 74 tareas de diagnostico y reparacion, 69 tareas de ingenieria, 30 revisiones de release y 36 ejercicios de diseno de entornos, con pesos de dominio del 35 %, 20 %, 15 %, 15 % y 15 % respectivamente. Se uso AdamW durante 42 actualizaciones, con cuatro pasos de calentamiento, una tasa de aprendizaje maxima de 1e-5, decaimiento coseno y limite de norma de gradiente igual a 1. Esta release no incorpora actualizaciones de gradiente de politica posteriores.

El repositorio no incluye datos de entrenamiento, prompts de evaluacion, ejecuciones privadas del autor, pesos del modelo base ni estado del optimizador.

## Capacidades

- Razonamiento y demostracion formal en Lean: el adaptador fue entrenado especificamente con 450 lecciones de demostracion formal, el bloque de mayor peso (35 %).
- Diagnostico y reparacion de fallos: 74 tareas de diagnostico con peso del 20 % en el curso.
- Tareas de ingenieria de software: 69 tareas de ingenieria con peso del 15 %.
- Revisiones de release y verificacion de cambios: 30 tareas de revision con peso del 15 %.
- Diseno de entornos de ejecucion o desarrollo: 36 ejercicios con peso del 15 %.
- Razonamiento multi-paso de formato libre: en la evaluacion interna se usa un presupuesto de generacion de 8.192 tokens.
- Soporte de tool calling / function calling: no validado de forma especifica en la informacion disponible; el autor recomienda supervisar cualquier uso de herramientas.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Capacidad de razonamiento explicito: el autor menciona etiquetas think como parte del modelo base, pero no se detalla su funcionamiento en el adaptador.
- Generacion de texto general y escritura creativa: no se reclama valoracion oficial de escritura creativa.

## Casos de uso

- Demostracion formal en Lean: el adaptador esta entrenado con 450 lecciones de este dominio, el de mayor peso en el curso, por lo que puede emplearse para asistir en la construccion y reparacion de pruebas formales en ese asistente de pruebas.
- Diagnostico automatico de errores en repositorios: con 74 tareas de diagnostico y reparacion en el entrenamiento, se puede usar para analizar trazas de error y proponer parches en pipelines de integracion continua, siempre con validacion humana de la salida.
- Revisiones de release y auditoria de cambios: las 30 tareas de revision del curso permiten aplicar el modelo a la deteccion de problemas en descripciones de cambios y notas de version, como paso previo a una revision humana.
- Tareas de ingenieria de software en ingles: las 69 tareas de ingenieria lo hacen adecuado para generar pequenas funciones, explicar codigo existente o redactar documentacion tecnica en ingles.
- Diseno y configuracion de entornos de ejecucion: los 36 ejercicios de diseno de entornos permiten usarlo para proponer configuraciones de contenedores, dependencias o entornos de pruebas.
- Razonamiento de formato libre con presupuesto amplio: en la evaluacion interna se emplea un presupuesto de 8.192 tokens de generacion, por lo que es adecuado para tareas de analisis en las que se necesite una cadena de razonamiento extensa.
- Experimentacion academica con adaptadores LoRA: el repositorio documenta el procedimiento de fusion de pesos (W ← cast_to_BF16(float32(W) + 0,5 × (B @ A))), lo que lo convierte en un caso de estudio para quien quiera replicar el proceso de aplicacion de un adaptador sobre un transformer de 48 capas.

## Benchmarks y rendimiento

Los resultados disponibles son evaluaciones internas del autor, no puntuaciones de leaderboards publicos. Las tareas generadas comparten plantillas, y la muestra de 90 elementos no permite establecer superioridad estadistica.

| Evaluacion | SFT03 | Padre | Variante WSP |
|---|---|---|---|
| Razonamiento, muestra interna de 90 tareas, presupuesto de 8.192 tokens | 67 resueltas | 64 resueltas | 62 resueltas |
| Diferencia SFT03 frente a WSP | +10 ganadas, -5 perdidas (test de signos bilateral, p = 0,302) | — | — |
| Razonamiento, tres comparaciones internas mayores | 127/180, 130/180, 129/180 | — | — |
| Resultados interactivos auditados | 7/24, 6/24, 7/24 | — | — |

No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM del adaptador: el archivo de pesos ocupa 600.910.086 bytes (aproximadamente 0,6 GB) en BF16; la VRAM total depende del modelo base, cuyo tamano no esta disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; el autor indica que la comprobacion de despliegue uso un runtime personalizado con paralelismo tensorial de ocho vias, sin especificar el hardware.
- Cabe en GPU consumer: no disponible, porque depende de los requisitos del modelo base.
- Opciones de despliegue: runtime personalizado con paralelismo tensorial de ocho vias (validado por el autor). La carga automatica con pipelines PEFT genericos no ha sido validada. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- La fusion del adaptador requiere acceso al checkpoint del modelo base con el indice de safetensors upstream (referencia de commit 885d78bfca61a7e9a498e33cfa7ad35850533b8c), y la correspondencia de prefijos: para las capas 0 a 47, sustituir `language_model.layers.` por `model.llm.layers.`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Rendimiento interno | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Small-SFT03 | Adaptador LoRA rango 64 sobre Inkling-2-Small | 11.010.048 entrenables | no disponible | 67/90 en razonamiento; 127-130/180 en tests mayores | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Inkling-2-Small (padre) | Modelo base de Thinking Machines Lab | no disponible | no disponible | 64/90 en razonamiento | no disponible en la informacion | Hugging Face |
| Variante WSP de la serie | Rama separada de la misma serie, excluida de esta release | no disponible | no disponible | 62/90 en razonamiento | no disponible en la informacion | No incluida en este repositorio |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Muestra de evaluacion pequena: la comparacion principal de 90 tareas no establece superioridad frente al padre ni frente a WSP (p = 0,302), y las tareas generadas comparten plantillas.
- Resultados interactivos bajos: 6-7 aciertos de 24 en las pruebas interactivas auditadas.
- Riesgo de alucinacion y de omision de restricciones: el autor advierte explicitamente de que el modelo puede dar respuestas incorrectas, omitir restricciones y anadir prosa cuando se exige un formato exacto.
- Salidas estructuradas: deben validarse antes de usarse en produccion; se recomienda supervisar cualquier uso de herramientas.
- No se ha validado la carga con pipelines PEFT genericos ni la reproducibilidad de resultados en runtimes distintos al utilizado por el autor; coincidir en las cabeceras de los tensores no garantiza las mismas salidas.
- Riesgo de doble aplicacion de pesos: no se debe apilar el adaptador padre ni otros checkpoints de la serie, porque se aplicarian pesos compartidos dos veces.
- La configuracion original deja `base_model_name_or_path` vacio, por lo que hay que seleccionar el modelo base de forma explicita.
- Idioma: entrenado y etiquetado solo en ingles.
- Longitud de contexto: no disponible, lo que impide garantizar el comportamiento en secuencias largas.
- Exclusiones del repositorio: no incluye pesos base, tokenizador, datos de entrenamiento, prompts de evaluacion ni estado del optimizador, por lo que no es un paquete autonomo de despliegue.
- La rama WSP y las actualizaciones de RL posteriores no forman parte de esta release.
- Licencia: Apache 2.0 en el adaptador; las condiciones del modelo base deben verificarse en su propio repositorio.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/jeweled/Inkling-2-Small-SFT03
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Indice de safetensors del modelo base (commit referenciado): https://huggingface.co/thinkingmachines/Inkling-2-Small/blob/885d78bfca61a7e9a498e33cfa7ad35850533b8c/model.safetensors.index.json
- Licencia del adaptador: ./LICENSE en el repositorio (Apache License 2.0)
