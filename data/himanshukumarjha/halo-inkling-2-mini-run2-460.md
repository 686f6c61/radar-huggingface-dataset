# HIMANSHUKUMARJHA/halo-inkling-2-mini-run2-460

## Resumen

Halo-inkling-2-mini-run2-460 es un adaptador PEFT (LoRA) entrenado sobre el modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario HIMANSHUKUMARJHA en el contexto de la competición White Circle Halo (categoría `ft-inkling`). No se trata de un modelo completo ni fusionado: requiere cargar el modelo base por separado y aplicar el adaptador encima. El repositorio tiene un tamaño de 0,0 GB, lo que es coherente con un adaptador de bajo rango (rank 16) más que con pesos completos.

El adaptador se ha entrenado con una variante de GRPO offline (Halo offline GRPO) sobre el dataset MCPHunt, compuesto por completions agrupadas de uso de herramientas con recompensas numéricas almacenadas. La receta recuperada incluye DAPO, ventajas normalizadas por cuantiles, learning rate de 5e-6, dos épocas, semilla 42 y límites de 3.072 tokens de prompt y 8.192 de completion. El objetivo es especializar el modelo base en tareas de tool use dentro de entornos sintéticos tipo MCP (Model Context Protocol).

La relevancia de esta ficha es acotada: se trata de un checkpoint de investigación de una competición, sin evaluación de calidad publicada (el autor indica que la evaluación pareada está en curso) y sin garantías de mejora sobre el modelo base. Es útil como referencia para quienes sigan la competición o quieran reproducir recetas de RL offline con LoRA, pero no como artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base Inkling-2-Mini; arquitectura del base no disponible en la informacion |
| Parametros totales | No disponible (adaptador LoRA rank 16, alpha 32, dropout 0; tamano del base no disponible) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible para el base; limites de entrenamiento: 3.072 tokens de prompt y 8.192 de completion |
| Tipos de cuantizacion | No disponible (el adaptador se entrena en BF16; el base admite las cuantizaciones que soporte PEFT/bitsandbytes, no confirmadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base thinkingmachines/Inkling-2-Mini |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y alpha 32 con dropout cero, aplicado sobre las capas de atención del modelo base Inkling-2-Mini en precisión BF16. El entrenamiento utiliza Halo offline GRPO, una variante de optimización por política proximal con grupo (GRPO) ejecutada en modo offline, combinada con DAPO y ventajas normalizadas por cuantiles. La configuración recuperada fija learning rate 5e-6, dos épocas, semilla 42 y límites de 3.072/8.192 tokens para prompt y completion respectivamente. El entrenamiento se ejecutó en Modal.

El dataset MCPHunt v2 contiene completions agrupadas de uso de herramientas con recompensas numéricas almacenadas, desglosadas en componentes de utilidad, resultado, propagación de canary y eficiencia. El autor señala que no se recuperó la implementación exacta de la función de recompensa para este checkpoint y que las recompensas almacenadas son la fuente de verdad. La verificación realizada consistió en cargar el adaptador con PEFT en Modal y comparar log-probabilidades con el mismo prompt frente al base sin adaptador; esto valida la correcta aplicación del adaptador, no su calidad. No se documenta ninguna innovación arquitectónica propia más allá de la receta de RL.

## Capacidades

- Especialización en tool use / function calling dentro de entornos MCP, derivada del dataset de entrenamiento (MCPHunt).
- Razonamiento multi-paso orientado a la resolución de tareas con herramientas, segun el diseno del dataset de recompensas.
- Generacion de texto y capacidades generales heredadas del modelo base Inkling-2-Mini (no detalladas en la informacion disponible).
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- No se documentan capacidades de codigo, matematicas o agentes mas alla del uso de herramientas implicito en el dataset.

## Casos de uso

- Investigacion en RL offline para tool use: el adaptador sirve como referencia reproducible de una receta GRPO offline con LoRA (DAPO, ventajas por cuantiles) sobre un modelo base publico, util para estudiar estabilidad y ajuste de hiperparametros.
- Reproduccion de la competicion White Circle Halo: permite a otros participantes comparar sus adaptadores contra este checkpoint 460 bajo el mismo modelo base y dataset.
- Experimentos de function calling en entornos sinteticos: el modelo puede evaluarse en tareas de seleccion y encadenamiento de herramientas dentro de workspaces sinteticos similares a los del dataset MCPHunt.
- Base para ablaciones de LoRA: al ser un adaptador de rango 16 con hiperparametros documentados, es adecuado para comparar rank, alpha y learning rate en tareas de tool use.
- Estudio de senales de recompensa: las recompensas almacenadas con componentes de utilidad, resultado, canary y eficiencia permiten analizar como distintas senales moldean el comportamiento del adaptador.
- Prototipado de agentes MCP en laboratorio: con el modelo base cargado y el adaptador aplicado, se puede probar el comportamiento en pipelines MCP antes de invertir en entrenamiento propio, asumiendo que no hay garantia de mejora.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la evaluacion pareada en held-out esta en curso y que no se reclama mejora ni regresion alguna. La unica verificacion reportada es la comparacion de log-probabilidades con el mismo prompt frente al base sin adaptador, que valida la aplicacion del adaptador pero no su calidad.

## Requisitos de hardware

- VRAM estimada: no disponible; depende enteramente del modelo base Inkling-2-Mini, cuyo tamano no se especifica en la informacion. El adaptador en si ocupa un espacio minimo (repo de 0,0 GB).
- GPU recomendadas: no disponibles para el base; el entrenamiento se realizo en Modal en BF16, lo que sugiere GPUs de datacenter (A100/H100) para el ajuste, aunque no se confirma el modelo concreto.
- Compatibilidad con GPU de consumo: no confirmada; dependera del tamano y cuantizacion del base.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base); vLLM, llama.cpp, Ollama o TGI no estan confirmados para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo-inkling-2-mini-run2-460 | Adaptador LoRA sobre Inkling-2-Mini (tamano base no disponible) | No disponible (entrenado con 3.072/8.192) | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| Inkling-2-Mini (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face (thinkingmachines) |
| Otros adaptadores de la competicion White Circle Halo | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria. Los unicos puntos de referencia son el modelo base y otros checkpoints de la competicion, de los que no se aportan especificaciones.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar y cargar el modelo base thinkingmachines/Inkling-2-Mini; no funciona de forma aislada.
- Calidad no verificada: el autor no reclama mejora ni regresion frente al base; la evaluacion pareada esta pendiente. No debe asumirse que el adaptador mejora el comportamiento del base.
- Funcion de recompensa incompleta: no se recupero la implementacion exacta de la recompensa para este checkpoint; las recompensas almacenadas son la unica fuente de verdad, lo que limita la reproducibilidad exacta del entrenamiento.
- Entorno sintetico: el benchmark usa workspaces sinteticos y no constituye una afirmacion sobre seguridad en produccion.
- Ausencia de grading oficial: el autor indica que la calificacion de los partners de White Circle es independiente del juez local y que no se reclama ningun termino de White Circle para estos pesos.
- Sesgos e idiomas: no documentados; se desconocen los sesgos heredados del base y los idiomas efectivamente soportados.
- Riesgo de alucinacion: no evaluado; al ser un adaptador de tool use, el riesgo de invocar herramientas inexistentes o argumentos incorrectos no esta medido.
- Uso comercial: la licencia Apache 2.0 se aplica al adaptador, pero el uso comercial depende tambien de la licencia del modelo base, no disponible en la informacion.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion, no un modelo con adopcion contrastada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HIMANSHUKUMARJHA/halo-inkling-2-mini-run2-460
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset MCPHunt v2: https://huggingface.co/datasets/HIMANSHUKUMARJHA/halo-inkling-mcphunt-v2
- Receta recuperada (train-run2.yaml): referenciada en el repositorio del modelo como `train-run2.yaml`; no se proporciona URL directa en la informacion disponible.
