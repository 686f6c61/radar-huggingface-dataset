# jerogo/qwen3-math-4b1219

## Resumen

`qwen3-math-4b1219` es un adaptador LoRA de PEFT que ajusta el modelo base Qwen/Qwen3-4B para tareas de matematicas. Lo publica el usuario jerogo en Hugging Face y se distribuye unicamente como adaptador (0,1 GB), sin pesos completos: es necesario cargar el modelo base Qwen3-4B por separado y aplicar el adaptador encima.

El entrenamiento se realizo con la libreria verl sobre 744 ejemplos de matematicas durante cinco epocas, con pesos iguales para los tokens de respuesta supervisados. Los ejemplos derivan de familias de problemas HMMT, por lo que las evaluaciones sobre problemas relacionados pueden reflejar solapamiento con el conjunto de entrenamiento. El adaptador tiene rango 16, alpha 32 y ataca las proyecciones q, k, v, o, gate, up y down de las 36 capas del modelo base.

Su relevancia es limitada pero concreta: es un ejemplo de ajuste ligero y reproducible de un modelo de 4.000 millones de parametros para razonamiento matematico, con la particularidad de que la intensidad del adaptador puede ajustarse en tiempo de inferencia sin descargar otro checkpoint. No hay datos publicados de benchmarks ni informacion sobre licencia o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-4B; el modelo base es un transformer decoder-only de Qwen3 |
| Parametros totales | No disponible para el adaptador (el modelo base Qwen3-4B tiene 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en BF16 y el base admite las cuantizaciones habituales de Qwen3-4B |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3-4B |
| Rango / alpha LoRA | 16 / 32 |
| Modulos objetivo | q, k, v, o, gate, up y down en las 36 capas |
| Libreria | peft (PEFT 0.17.1, Transformers 4.57.1) |
| Revision del base | 1cfa9a7208912126459214e8b04321603b3df60c |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B, un transformer decoder-only de 4.000 millones de parametros. El LoRA tiene rango 16 y alpha 32, y modifica las proyecciones de atencion (q, k, v, o) y las de la MLP (gate, up, down) en las 36 capas del modelo base. El checkpoint publicado corresponde a la epoca 5, paso de optimizador 235.

El entrenamiento se hizo con verl sobre 744 ejemplos de matematicas durante cinco epocas, con pesos iguales para los tokens de respuesta supervisados, batch efectivo de 16 y tasa de aprendizaje con decaimiento coseno de 1e-4 a 1e-6. Los ejemplos provienen de familias de problemas HMMT, lo que implica un riesgo real de solapamiento en evaluaciones con problemas similares. Los tensores BF16 originales del adaptador no se han modificado y la configuracion apunta al ID publico del modelo base. El SHA-256 de `adapter_model.safetensors` es `e5979ac6ae032cfaf8e18f81620040858b11880e081c5380f98970874b839c05`.

Una caracteristica tecnica destacable es que el adaptador puede dejarse sin fusionar y ajustar su intensidad en inferencia mediante `set_scale("default", strength)` en las capas `LoraLayer`, con valores como 0.25, 0.5, 0.75 o 1.0. Para inferencia solo con el base se puede usar `with model.disable_adapter():`.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos, orientada a familias de problemas tipo HMMT.
- Razonamiento paso a paso heredado del modelo base Qwen3-4B, incluido el modo de pensamiento con etiquetas think del base.
- Generacion de codigo y matematicas basicas como capacidades generales del modelo base, no reforzadas especificamente por el adaptador.
- Ajuste de la fuerza del adaptador en tiempo de inferencia (0.25 a 1.0) sin descargar otro checkpoint.
- Desactivacion del adaptador para volver al comportamiento del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Vision y audio: no soportados (el pipeline es text-generation).

## Casos de uso

- Resolucion de problemas de competicion matematica: el adaptador esta entrenado sobre familias HMMT, por lo que es adecuado para practicar y generar soluciones de problemas de ese estilo, siempre que se controle el solapamiento con el conjunto de entrenamiento.
- Generacion de explicaciones matematicas paso a paso: el modelo base Qwen3-4B produce cadenas de razonamiento y el adaptador refuerza el dominio matematico, util para material didactico o tutoria automatica.
- Evaluacion de tecnicas de ajuste ligero: sirve como caso reproducible de LoRA con verl sobre un dataset pequeno (744 ejemplos), util para comparar hiperparametros, rangos y estrategias de entrenamiento.
- Experimentacion con escalado de adaptadores en inferencia: permite estudiar como varian la calidad y la verbosidad al ajustar la fuerza del LoRA entre 0.25 y 1.0 sin reentrenar.
- Prototipado de asistentes matematicos en local: al ser un adaptador de 0,1 GB sobre un modelo de 4.000 millones, se puede desplegar en una GPU de consumo con cuantizacion del base para pruebas internas.
- Investigacion sobre sobreajuste en dominios pequenos: con 744 ejemplos y cinco epocas, es un caso claro para medir el efecto del solapamiento train/test en problemas HMMT.
- Generacion de variantes de problemas matematicos: el modelo puede producir enunciados y soluciones del estilo HMMT para ampliar bancos de ejercicios, con revision humana obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa unos 0,1 GB; el modelo base Qwen3-4B en BF16 requiere aproximadamente 8-9 GB de VRAM, y en cuantizacion de 4 bits alrededor de 2,5-3 GB.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o RTX 4080 para inferencia en BF16 con holgura.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en BF16/FP16, y en tarjetas de 4-6 GB con cuantizacion de 4 bits del modelo base.
- Opciones de despliegue: Transformers con PEFT y Accelerate (metodo documentado por el autor); vLLM y TGI admiten adaptadores LoRA, aunque no hay configuracion publicada para este adaptador; llama.cpp y Ollama requieren fusionar el adaptador con el base antes de convertirlo a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jerogo/qwen3-math-4b1219 | Adaptador LoRA sobre 4.000 M | No disponible (heredado de Qwen3-4B) | Matematicas (HMMT) | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B | 4.000 M | No disponible en la informacion proporcionada | Proposito general | No disponible en la informacion proporcionada | Hugging Face, modelo base publico |
| Qwen2.5-Math-7B | 7.000 M | No disponible en la informacion proporcionada | Matematicas | No disponible en la informacion proporcionada | Hugging Face |
| DeepSeek-Math-7B | 7.000 M | No disponible en la informacion proporcionada | Matematicas | No disponible en la informacion proporcionada | Hugging Face |

La comparativa es aproximada: no hay benchmarks publicados para este adaptador y los datos de contexto y licencia de los modelos alternativos no estaban en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Qwen3-4B hereda los sesgos del modelo base, no documentados aqui.
- Riesgo de alucinacion: presente, como en cualquier modelo de 4.000 millones; en matematicas puede producir pasos plausibles pero incorrectos.
- Solapamiento con el entrenamiento: los 744 ejemplos provienen de familias HMMT, por lo que las evaluaciones sobre problemas relacionados pueden estar infladas.
- Contexto e idiomas: no hay informacion especifica; el contexto y los idiomas efectivos son los del modelo base Qwen3-4B.
- Licencia: no disponible; antes de uso comercial hay que verificar la licencia del adaptador y, sobre todo, la del modelo base Qwen/Qwen3-4B.
- Requiere el modelo base: no es un modelo autonomo; hay que cargar Qwen3-4B en la revision indicada y aplicar el adaptador con PEFT.
- Ajuste de fuerza: cambiar la escala del LoRA altera el comportamiento; no hay evaluacion publicada de que valores de fuerza son optimos.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- Fecha de creacion: el repositorio figura como creado el 2026-12-21, dato a tener en cuenta al verificar su procedencia.

## Enlaces

- Hugging Face: https://huggingface.co/jerogo/qwen3-math-4b1219
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria verl: https://github.com/volcengine/verl
- Transformers: https://github.com/huggingface/transformers
