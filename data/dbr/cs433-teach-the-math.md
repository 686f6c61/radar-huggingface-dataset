# dbr/cs433-teach-the-math

## Resumen

`dbr/cs433-teach-the-math` es un modelo de lenguaje de 14 capas entrenado desde cero por el equipo `ghost-summoners` (Anatole Debierre, Grégoire Fischer y Yirong Qian) como entrega del Proyecto 2 de la asignatura EPFL CS-433. El modelo está orientado a matematicas de primaria y Python basico, y se entrenó con el 78 % de un presupuesto de computo de 3·10¹⁸ FLOPs, lo que lo sitúa en la categoria de modelos pequenos de entrenamiento desde cero ("nanochat").

Su relevancia es principalmente academica y reproducible: se publica como un paquete completo en el formato del curso, con pesos, tokenizador, `submission.json`, data card, manifiesto y un script que reconstruye el modelo. El repositorio ocupa 1,1 GB y la licencia es MIT.

Los resultados de validacion del curso muestran una puntuacion global de 49,9 (frente a una media de 47,8 de la receta en 3 ejecuciones), con un rendimiento especialmente debil en problemas de palabras de GSM8K (38,1 %) y en `mbpp_easy` (16,5 %). El propio autor advierte que no debe usarse para ensenar ni corregir deberes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 14 capas (según la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a matematicas y Python) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, archivo `policy/model_000419.pt`) |

## Arquitectura y entrenamiento

La model card indica que se trata de un modelo de lenguaje de 14 capas entrenado desde cero, con un presupuesto de computo de 3·10¹⁸ FLOPs del cual se consumió el 78 %. El entrenamiento se realizó en el marco del Proyecto 2 de EPFL CS-433, con el objetivo declarado de "ensenar las matematicas y luego ensenar para el examen" (Teach the Math, Then Teach to the Test).

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El codigo, el informe y las notas de experimentos se encuentran en el repositorio `github.com/a2br/cs433-llm`, que no ha sido inspeccionado en esta ficha. El archivo de pesos tiene hash SHA-256 `e3460d92d8ff8a06fb87fba81c0e0fe7b6f393910aac61db78323e35083a22ce`.

## Capacidades

- Generacion de texto orientada a matematicas de primaria y Python basico.
- Resolucion de problemas aritmeticos (75,0 % en la suite `arithmetic` del curso).
- Generacion de codigo Python elemental (70,0 % en `python_math`; 16,5 % en `mbpp_easy`).
- Razonamiento de varios pasos limitado: 38,1 % en `gsm8k_easy`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible (la model card no las menciona).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- **Evaluacion academica y reproduccion de experimentos**: el paquete incluye `submission.json`, data card, manifiesto y `experiment.sh`, lo que permite reconstruir el modelo y reproducir la evaluacion con `python -m scripts.evaluate --submission submission`. Es adecuado para cursos y trabajos de investigacion sobre entrenamiento desde cero con presupuesto de computo fijo.
- **Estudio de tecnicas de entrenamiento con presupuesto de FLOPs**: el modelo documenta el uso del 78 % de un presupuesto de 3·10¹⁸ FLOPs, lo que lo convierte en una referencia practica para analizar compromisos entre datos, capas y rendimiento en modelos pequenos.
- **Banco de pruebas para evaluacion de matematicas y codigo**: las suites `arithmetic`, `python_math`, `gsm8k_easy` y `mbpp_easy` permiten comparar recetas de entrenamiento con una metrica comun y reproducible.
- **Generacion de codigo Python elemental en entornos educativos**: con un 70,0 % en `python_math`, puede usarse en ejercicios guiados de programacion basica, siempre con revision humana.
- **Investigacion sobre alucinacion en modelos pequenos**: la model card senala que las respuestas incorrectas parecen tan completas como las correctas, lo que lo hace util como caso de estudio de calibracion y deteccion de errores.
- **Prototipado de pipelines de evaluacion**: al ser un paquete autocontenido de 1,1 GB con runner incluido, sirve para validar infraestructura de evaluacion antes de escalar a modelos mayores.
- **Linea base en comparativas de modelos nanochat**: puede actuar como referencia de partida frente a otros modelos de la misma categoria entrenados desde cero.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la suite de validacion del curso:

| Modelo | Score | mbpp_easy | python_math | arithmetic | gsm8k_easy | Presupuesto |
|---|---|---|---|---|---|---|
| Este modelo | 49,9 | 16,5 % | 70,0 % | 75,0 % | 38,1 % | 78 % |
| Receta (media de 3 ejecuciones) | 47,8 | 14,7 % | 69,5 % | 64,8 % | 42,2 % | 78 % |

El autor advierte que se trata de la mejor de dos ejecuciones que comparten un modelo preentrenado, por lo que la puntuacion es optimista. No se han publicado resultados de MMLU, HumanEval, GSM8K completo ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible. El repositorio ocupa 1,1 GB, lo que sugiere que el modelo cabe con holgura en GPU de consumo, pero no se especifica el tamano exacto de los pesos ni el contexto.
- **GPU recomendadas**: no disponible.
- **Compatibilidad con GPU de consumo**: probable por el tamano del repositorio (1,1 GB), pero no confirmada en la informacion disponible.
- **Opciones de despliegue**: el flujo documentado es PyTorch con el runner del curso (`scripts/evaluate.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dbr/cs433-teach-the-math` | no disponible (14 capas) | no disponible | Score 49,9 en suite del curso | MIT | Hugging Face |
| Receta base del curso (media de 3 ejecuciones) | no disponible | no disponible | Score 47,8 en suite del curso | no disponible | Referencia en la model card |
| Otros modelos nanochat | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoria (modelos pequenos entrenados desde cero para matematicas y codigo).

## Limitaciones y advertencias

- **Riesgo de alucinacion elevado**: el modelo falla aproximadamente el 60 % de los problemas de palabras de `gsm8k_easy`, y sus respuestas incorrectas parecen tan completas como las correctas. El autor indica explicitamente que no debe usarse para ensenar ni para corregir deberes.
- **Rendimiento muy bajo en generacion de codigo**: 16,5 % en `mbpp_easy`, insuficiente para uso en produccion.
- **Puntuacion optimista**: el resultado de 49,9 corresponde a la mejor de dos ejecuciones que comparten modelo preentrenado, por lo que no representa el rendimiento esperado.
- **Contexto e idiomas no documentados**: no se especifica la longitud de contexto ni los idiomas soportados.
- **Licencia MIT**: permite uso comercial, pero el modelo no esta pensado para aplicaciones de produccion.
- **Dependencia del codigo del curso**: la evaluacion y el uso requieren el repositorio `github.com/a2br/cs433-llm` y su configuracion (seccion 2 del README).
- **Formato de pesos no estandar**: los pesos estan en `.pt` (PyTorch), no en safetensors ni GGUF, lo que limita la integracion directa con herramientas de inferencia habituales.

## Enlaces

- Hugging Face: https://huggingface.co/dbr/cs433-teach-the-math
- Repositorio de codigo, informe y notas de experimentos: https://github.com/a2br/cs433-llm
