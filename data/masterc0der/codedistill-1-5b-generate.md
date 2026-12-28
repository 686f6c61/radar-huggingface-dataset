# masterc0der/CodeDistill-1.5B-Generate

## Resumen

CodeDistill-1.5B-Generate es un adaptador LoRA (PEFT) de rango 16 entrenado sobre Qwen/Qwen2.5-Coder-1.5B-Instruct, desarrollado por Tarun Upadhyay (publicado bajo el usuario masterc0der) dentro de la fase 8.2 del proyecto de investigacion CodeDistill. Su proposito es generar funciones Python completas y autocontenidas a partir de una especificacion, una firma y un comportamiento esperado, devolviendo unicamente codigo sin explicaciones ni pruebas.

El modelo no es un modelo independiente: el repositorio contiene exclusivamente los tensores LoRA (unos 0,1 GB), sin pesos fusionados ni tokenizador. Debe cargarse sobre la revision exacta `2e1fd397ee46e1388853d2af2c993145b0f1098a` del modelo base Qwen2.5-Coder-1.5B-Instruct. La arquitectura subyacente es la de Qwen2.5-Coder-1.5B (transformer decoder-only con atencion agrupada y RoPE), sobre la que se aplican adaptadores en las proyecciones de atencion (q, k, v, o) y de MLP (gate, up, down).

Su relevancia es acotada pero util: demuestra que es posible ajustar un modelo de codigo de 1.5B en una GPU de portatil de 8 GB (RTX 4060 Laptop) con cuantizacion 4-bit NF4 y obtener mejoras medibles en tareas de depuracion y refactorizacion (+5,67 puntos porcentuales en el conjunto de desarrollo), aunque sacrifica ligeramente rendimiento en generacion general. Es un ejemplo de destilacion de datos de codigo con LoRA/QLoRA sobre el dataset nvidia/OpenCodeInstruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only Qwen2.5-Coder-1.5B (rango 16, alpha 32, dropout 0.05) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2.5-Coder-1.5B-Instruct tiene ~1.540 M de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Entrenamiento con 4-bit NF4 con doble cuantizacion y computo BF16; cuantizacion aplicada al modelo base en tiempo de carga |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); libreria peft |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 con dropout 0.05 aplicado sobre las proyecciones de atencion (q, k, v, o) y de MLP (gate, up, down) de Qwen2.5-Coder-1.5B-Instruct. No se incluyen pesos fusionados, adaptador padre ni ficheros de tokenizador: se carga uno solo a la vez sobre la revision fijada del modelo base y la cuantizacion se aplica en el momento de la carga.

El entrenamiento de la fase 8.2 uso 1.024 ejemplos por epoca: 384 de generacion, 192 de refactorizacion, 192 de utilidades y 256 de depuracion. Respecto a la fase 8.1 se intercambiaron 128 ejemplos manteniendo el presupuesto de 346.449 tokens de prompt y 83.563 tokens supervisados por epoca. Se ejecutaron 128 actualizaciones con AdamW a una tasa de aprendizaje de 1e-4, con batch efectivo 16, durante dos epocas, en una RTX 4060 Laptop de 8 GB con cuantizacion 4-bit NF4 y doble cuantizacion, computo BF16, enmascarando los prompts. Los datos de entrenamiento proceden del dataset nvidia/OpenCodeInstruct.

## Capacidades

- Generacion de funciones Python completas a partir de una firma y una especificacion, devolviendo solo el codigo (sin Markdown, pruebas ni explicaciones).
- Refactorizacion de codigo existente: el conjunto de refactorizacion del desarrollo sube de 35/50 a 47/50.
- Depuracion y reparacion de errores: el conjunto de depuracion sube de 117/150 a 138/150.
- Tareas de utilidades de Python de corta longitud.
- Inferencia determinista con decodificacion voraz evaluada con pruebas de ejecucion reales en CPython 3.11 WASI.
- Formato de conversacion chat con plantilla del modelo base (system/user); compatible con PeftModel de la libreria peft.
- No se documentan soporte de tool calling, agentes, razonamiento multi-paso, vision ni audio.
- Soporte multilingue limitado al ingles (etiqueta `en`).

## Casos de uso

- Generacion de utilidades Python en un pipeline de CI: dada una firma y un contrato, el adaptador devuelve una funcion completa que puede revisarse y pasar a pruebas unitarias; su salida estrictamente en codigo simplifica el parseo automatizado.
- Autocompletado asistido en editores ligeros: al estar disenado para funciones cortas y requerir solo una GPU de 8 GB con cuantizacion 4-bit, puede desplegarse en un portatil o estacion de trabajo local para sugerir implementaciones de funciones pequenas.
- Reparacion automatica de funciones fallidas: el incremento en depuracion (138/150 frente a 117/150) lo hace adecuado para reintentar funciones que no pasan pruebas unitarias en un bucle de correccion con verificación.
- Refactorizacion de codigo legado: mejorar la legibilidad o reescribir funciones con el mismo contrato; el conjunto de refactorizacion es donde mayor ganancia obtiene (47/50 frente a 35/50).
- Generacion de funciones de utilidad en cuadernos de investigacion: prototipado rapido de helpers como `unique_in_order`, con verificacion manual posterior de casos limite.
- Evaluacion y ensenanza de destilacion con LoRA: como referencia reproducible de un flujo de entrenamiento QLoRA de bajo coste sobre datos sinteticos de codigo (OpenCodeInstruct), util para investigar tecnicas de destilacion en modelos pequenos.
- Generacion sintetica de pares especificacion-funcion para ampliar datasets de entrenamiento de codigo, revisando y probando la salida antes de incorporarla.

## Benchmarks y rendimiento

Evaluacion de respuesta unica con decodificacion voraz y pruebas de ejecucion locales (las diferencias de entorno y prompting limitan la comparacion con leaderboards):

| Conjunto | Coder original | Generate |
|---|---:|---:|
| Tareas mixtas de desarrollo | 428/600 | 462/600 |
| Subconjunto de generacion (desarrollo) | 141/200 | 137/200 |
| Subconjunto de depuracion (desarrollo) | 117/150 | 138/150 |
| Subconjunto de refactorizacion (desarrollo) | 35/50 | 47/50 |
| HumanEval+ | 103/164 | 98/164 |
| MBPP+ | 222/378 | 227/378 |
| Combinado externo | 325/542 | 325/542 |

La mejora en desarrollo es de +5,67 puntos porcentuales (intervalo de confianza pareado del 95 %: +2,33 a +9,00). En generacion general externa empatan al 60,0 % (39 victorias y 39 derrotas; 0,00 puntos, intervalo de -3,14 a +3,14). El autor recomienda usar el coder original si el objetivo es generacion general. El evaluador local de pruebas expandidas sigue las reglas de EvalPlus v0.3.1 en CPython 3.11 WASI. La fase 9.9 puntuo cada funcion contra su firma y seis aserciones, con intervalos calculados sobre 10.000 muestreos pareados por tarea estratificados por familia de bug, sin corregir por comparaciones multiples, variacion de semilla ni variabilidad de hardware.

## Requisitos de hardware

- VRAM estimada: unos 3 GB con el base cargado en 4-bit NF4 y doble cuantizacion; el entrenamiento se realizo en una GPU de 8 GB.
- GPU recomendadas: NVIDIA con soporte BF16; entrenamiento verificado en NVIDIA GeForce RTX 4060 Laptop GPU de 8 GB.
- Cabe en GPU de gama de consumo, incluidas RTX 4060, RTX 3060 y superiores con al menos 8 GB; en 4-bit tambien en tarjetas de 4-6 GB sobradas para el modelo base (el adaptador solo ocupa 0,1 GB).
- Despliegue: ejemplo oficial con Transformers, PEFT, Accelerate y bitsandbytes (probado con PyTorch 2.13.0+cu126, Transformers 4.57.6, PEFT 0.18.1, Accelerate 1.12.0 y bitsandbytes 0.49.2). No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI; el adaptador requiere cargarse sobre el modelo base exacto, por lo que opciones de servido que fusionen LoRA deben comprobarse por parte del usuario.
- Latencia y throughput: no disponibles en la informacion proporcionada. La evaluacion uso `max_new_tokens=512` con decodificacion voraz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (datos disponibles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeDistill-1.5B-Generate (este) | Adaptador LoRA sobre 1.5B | No disponible | 462/600 en desarrollo; 325/542 externo | Apache 2.0 | HF, 0 descargas, 0 likes |
| Qwen2.5-Coder-1.5B-Instruct (modelo base) | ~1.540 M | No disponible | 428/600 en desarrollo; 325/542 externo | Apache 2.0 (consultar) | HF, ampliamente usado |
| Alternativas de ~1.5B para generacion de codigo | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion directa con el modelo base es la unica documentada: el adaptador gana en tareas mixtas de desarrollo, depuracion y refactorizacion, pero pierde en generacion (137/200 frente a 141/200) y en HumanEval+ (98/164 frente a 103/164), y empata en MBPP+ y en el combinado externo. No se dispone de datos de comparacion con otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: entrenado solo con datos en ingles y sobre un dataset especifico (nvidia/OpenCodeInstruct); puede reflejar sesgos de estilo y distribucion de ese dataset.
- Riesgo de alucinacion: como todo modelo de generacion de codigo puede producir implementaciones incorrectas o no cumplir la firma; el autor indica revisar la funcion devuelta y probar casos limite.
- Contexto e idioma: solo ingles etiquetado; la longitud de contexto no se especifica y la evaluacion se limita a funciones cortas.
- Licencia: Apache 2.0 para el adaptador; el uso comercial requiere ademas comprobar la licencia y revision del modelo base y del revision fijado.
- Restricciones tecnicas: no incluye pesos fusionados ni tokenizador; depende de la revision exacta `2e1fd397ee46e1388853d2af2c993145b0f1098a` del base; se debe cargar solo un adaptador a la vez.
- Produccion: el modelo tiene 0 descargas y 0 likes y es un artefacto de investigacion; el propio autor recomienda el coder original si el objetivo es generacion general. Los intervalos de confianza no corrigen por comparaciones multiples ni variacion de semilla.
- Entorno de evaluacion: los resultados se obtuvieron en CPython 3.11 WASI con prompt especifico y decodificacion voraz; no son directamente comparables con leaderboards.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/masterc0der/CodeDistill-1.5B-Generate)
- [Modelo base: Qwen2.5-Coder-1.5B-Instruct (revision fijada)](https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct/tree/2e1fd397ee46e1388853d2af2c993145b0f1098a)
- [Repositorio GitHub de CodeDistill](https://github.com/Tarun-Upadhyay05/CodeDistill)
- [Estudio de caso interactivo](https://tarun-upadhyay-portfolio.vercel.app/projects/codedistill/)
- [Articulo de investigacion (PDF)](https://tarun-upadhyay-portfolio.vercel.app/codedistill/CodeDistill.pdf)
- [Mediciones de reparacion pareadas (reparaciones.csv)](https://tarun-upadhyay-portfolio.vercel.app/codedistill/repairs.csv)
