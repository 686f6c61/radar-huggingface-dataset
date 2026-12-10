# dsmarinina/llm-course-hw3-dora

## Resumen

`dsmarinina/llm-course-hw3-dora` es un checkpoint experimental publicado como parte de un proyecto de curso de la Escuela Superior de Economia (HSE). Se trata de un adaptador de bajo rango de estilo DoRA (weight-decomposed low-rank adaptation) aplicado sobre el modelo instructivo `OuteAI/Lite-Oute-1-300M-Instruct`, de 300,66 millones de parametros. El adaptador se inyecta en las cuatro proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) con rango `r=8` y `alpha=16`, dejando entrenables 1.003.520 parametros, un 0,33% del total.

El objetivo declarado no es otro que la clasificacion de sentimiento en tres clases (negativo, neutro, positivo) sobre tuits del subconjunto `sentiment` de `cardiffnlp/tweet_eval`, abordada de forma generativa: el modelo se instruye para emitir la etiqueta como texto en lugar de producir logits desde una cabeza de clasificacion convencional. El autor advierte explicitamente de que el checkpoint es una variante experimental de estilo DoRA, no una implementacion validada del algoritmo canonico, y de que la restauracion fiel del adaptador no ha sido verificada de forma independiente.

La relevancia del artefacto es, por tanto, didactica y metodologica: documenta con inusual honestidad los errores de implementacion (el vector de magnitud `m` quedo congelado por la funcion generica de congelacion de parametros, y el factor de escala `alpha/r` no se aplico en la rama de actualizacion de pesos) y las limitaciones de la evaluacion (el macro-F1 calculado incluye una cuarta etiqueta para generaciones no reconocidas). No debe considerarse un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Lite-Oute-1-300M-Instruct) con adaptadores lineales de estilo DoRA en las proyecciones de atencion |
| Parametros totales | 300.659.072 (incluyendo wrappers) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), con wrappers de modulo PyTorch personalizados; no es formato `peft` estandar |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de 300 millones de parametros, el modelo instructivo `OuteAI/Lite-Oute-1-300M-Instruct`. Sobre el se define una clase `LinearWithDoRA` que combina una proyeccion lineal congelada, una actualizacion de direccion de bajo rango (componente tipo LoRA), una normalizacion del peso combinado y un vector de magnitud por salida (`m`). Esta envoltura se inyecta en `q_proj`, `k_proj`, `v_proj` y `o_proj`, con rango `r=8` y `alpha=16`.

El entrenamiento usa los primeros 10.000 ejemplos del split de entrenamiento de `cardiffnlp/tweet_eval` (el dataset completo tiene 45.615 ejemplos de entrenamiento, 2.000 de validacion y 12.284 de test), durante 3 epocas, con batch de 16, learning rate 4e-4, optimizador AdamW, weight decay 0,01 y recorte de gradiente con norma maxima 1,0. La validacion se realiza sobre los 2.000 ejemplos del split de validacion tras cada epoca. No hay evidencia de RLHF ni DPO; el ajuste es puramente supervisado sobre la tarea de clasificacion generativa.

La innovacion tecnica declarada es la descomposicion magnitud/direccion propia de DoRA, pero la implementacion presenta dos defectos reconocidos por el autor: el vector `m` queda congelado inadvertidamente por `freeze_layers(model, ["lora"])`, y el factor de escala `alpha/r` no se aplica en la rama de actualizacion construida como `A @ B`. En consecuencia, el experimento no entrena DoRA estandar y sus resultados no deben interpretarse como una comparacion valida frente a LoRA.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada del modelo base instructivo.
- Clasificacion generativa de sentimiento en tres clases (`negative`, `neutral`, `positive`) a partir de tuits.
- Seguimiento de instrucciones simples para tareas de etiquetado corto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- No se documentan modos especiales (thinking mode, vision, audio) ni decodificacion especulativa.

## Casos de uso

- Analisis de sentimiento sobre corpus de redes sociales en ingles: el adaptador se emplea para etiquetar tuits como negativo, neutro o positivo, con la salvedad de que la extraccion de etiqueta es heuristica y falla en respuestas verbosas.
- Estudio de adaptacion eficiente de parametros en docencia: sirve como material de analisis de DoRA frente a LoRA, incluyendo la revision critica de errores de implementacion (congelacion del vector `m`, ausencia de escala `alpha/r`).
- Reproduccion de experimentos de PEFT en entornos con recursos limitados: con 300 millones de parametros y solo 1.003.520 parametros entrenables, es viable en una unica GPU de consumo para fines de aprendizaje.
- Prototipado rapido de clasificadores generativos: permite comparar el enfoque de generacion de etiquetas frente a cabezas de clasificacion clasicas sobre el mismo dataset.
- Auditoria de model cards y trazabilidad de checkpoints: el repositorio documenta commits, notebook de origen y limitaciones, lo que lo convierte en un caso de estudio de publicacion responsable.
- Base para reentrenamiento corregido: partiendo del checkpoint y del codigo del notebook, un investigador puede corregir la congelacion del vector de magnitud y la escala, y repetir la evaluacion con macro-F1 estandar de tres clases.

## Benchmarks y rendimiento

Los unicos datos publicados son los del notebook del autor, sobre `cardiffnlp/tweet_eval` (subconjunto `sentiment`). El macro-F1 reportado no es el estandar de tres clases, ya que incluye una cuarta etiqueta para generaciones no reconocidas.

| Evaluacion | Macro-F1 |
|---|---:|
| Modelo base, test | 0,12 (redondeado) |
| Adaptador experimental, validacion epoca 1 | 0,4654 |
| Adaptador experimental, validacion epoca 2 | 0,4882 |
| Adaptador experimental, validacion epoca 3 | 0,4973 |
| Adaptador experimental, test | 0,50 (redondeado) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni una comparacion controlada LoRA frente a DoRA.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,6 GB solo para pesos (300,66 millones de parametros), mas overhead de activaciones y contexto; en la practica, menos de 2 GB para lotes pequenos.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,3 GB de pesos; en 4 bits, alrededor de 0,15 GB. No se publican pesos cuantizados, por lo que habria que generarlos.
- GPU recomendadas: cualquier GPU de consumo moderna con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; A100 y H100 no son necesarias.
- Cabe holgadamente en GPU de consumo, incluidos portatiles con GPU integrada de gama media si se cuantiza.
- Opciones de despliegue: `transformers` con el codigo de envoltura original (imprescindible para reconstruir el adaptador); llama.cpp, Ollama, vLLM o TGI requeririan conversion previa a un formato estandar, no disponible en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dsmarinina/llm-course-hw3-dora` | 300,66 M | no disponible | Clasificacion de sentimiento generativa (tuits) | no disponible | Hugging Face, checkpoint experimental |
| `OuteAI/Lite-Oute-1-300M-Instruct` (base) | 300 M aprox. | no disponible | Generacion de texto instructiva | no disponible | Hugging Face |
| Adaptadores LoRA tipicos sobre el mismo base | 300 M + adaptador | no disponible | Clasificacion de sentimiento | segun autor | no disponible en esta busqueda |

La comparacion con alternativas de la misma categoria (adaptadores PEFT sobre modelos de 300 M para clasificacion de texto) no puede completarse con datos publicados: el propio autor senala que no existe un benchmark controlado LoRA frente a DoRA en estos experimentos y que los numeros redondeados de test no permiten concluir equivalencia.

## Limitaciones y advertencias

- El vector de magnitud `m` de DoRA quedo congelado por un bug del notebook; el checkpoint no entrena DoRA estandar.
- El factor de escala `alpha/r` no se aplica en la rama de actualizacion de pesos, lo que altera la magnitud efectiva del adaptador.
- La restauracion fiel del adaptador no ha sido validada de forma independiente; `AutoModelForCausalLM.from_pretrained` por si solo puede no reconstruir los wrappers personalizados.
- El notebook de recarga envuelve solo `k_proj` y `v_proj`, a diferencia de la configuracion de entrenamiento original, que envuelve las cuatro proyecciones.
- El macro-F1 reportado incluye una cuarta etiqueta para generaciones no reconocidas y no es comparable con el macro-F1 estandar de tres clases.
- La extraccion de etiquetas es heuristica (basada en regex) y puede fallar ante respuestas verbosas.
- El entrenamiento uso 10.000 ejemplos frente a los 45.615 del experimento LoRA, por lo que no hay comparacion controlada entre ambas tecnicas.
- Solo soporta ingles; no se documentan capacidades multilingues.
- Riesgo de alucinacion y de etiquetado incorrecto inherente a un modelo base de 300 M y a una tarea generativa de clasificacion.
- Licencia no disponible: no puede confirmarse el uso comercial.
- No es un checkpoint listo para produccion ni validado en benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dsmarinina/llm-course-hw3-dora
- Modelo base: https://huggingface.co/OuteAI/Lite-Oute-1-300M-Instruct
- Dataset: https://huggingface.co/datasets/cardiffnlp/tweet_eval
- Commit de subida: https://huggingface.co/dsmarinina/llm-course-hw3-dora/commit/8979809d42235a68d73ad7958499c563f47f4422
