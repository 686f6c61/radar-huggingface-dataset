# jke-kang/showme-7b-v2-lora

## Resumen

ShowMe-7B-v2-LoRA es un adaptador LoRA de aproximadamente 155 MB entrenado por Null Labs sobre el modelo base Qwen2.5-Coder-7B-Instruct (7.600 millones de parametros, arquitectura transformer Qwen2). Resuelve un problema muy concreto: dada una tabla de hoja de calculo y una pregunta en lenguaje natural, genera una lista JSON ordenada de lecturas de formula alternativas y conductualmente distintas en el DSL de ShowMe, en lugar de una unica formula.

La relevancia practica del adaptador radica en que trata la ambiguedad de forma explicita: en lugar de colapsar a una sola interpretacion, produce varias candidatas ponderadas que el usuario o un sistema posterior puede validar. Al distribuirse como adaptador PEFT sobre una base Apache-2.0, se carga con rapidez y puede ejecutarse en GPU de consumo con cuantizacion 4-bit del modelo base.

El entrenamiento se realizo con 3.200 ejemplos sinteticos verificados por ejecucion en 17 dominios de oficina y enciclopedicos, cubriendo 16 patrones de ambiguedad. La version v2 se publico el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (modelo base Qwen2.5-Coder-7B-Instruct) con adaptador LoRA (r=16, alpha=32, proyecciones de atencion y MLP) |
| Parametros totales | 7.600 millones en el modelo base; adaptador LoRA de ~155 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | no disponible oficialmente; la model card menciona carga 4-bit del modelo base y evaluacion en bf16 fusionado |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-Coder-7B-Instruct con LoRA en bf16, rango 16 y alpha 32, aplicado a todas las proyecciones de atencion y MLP. El entrenamiento usa enmascaramiento de perdida solo en turnos del asistente (assistant-only cross-entropy), una epoca, learning rate 1e-4 con schedule coseno y seleccion por mejor perdida de validacion (checkpoint `job_017`), realizado en una A100 de 80 GB.

Los datos son 3.200 ejemplos multi-lectura puramente sinteticos y verificados por ejecucion, repartidos en 17 dominios de oficina y enciclopedicos, con 3 dominios adicionales reservados para validacion sintetica, y cubren 16 patrones de ambiguedad. No se incluyo en el entrenamiento ninguna pregunta ni tabla de los conjuntos de desarrollo o held-out. La model card advierte que los patrones de entrenamiento de la v2 se eligieron tras el analisis de errores del conjunto de desarrollo de 30 preguntas, por lo que las metricas de desarrollo son diagnosticos optimistas y no una medida de generalizacion; la evaluacion held-out (WTQ-50 y Twins) se publica por separado en las notas de version de Null Labs.

## Capacidades

- Sintesis de formulas de hoja de calculo: convierte una tabla y una pregunta en ingles en una lista JSON ordenada de lecturas de formula competidoras en el DSL de ShowMe.
- Desambiguacion de intencion: genera multiples interpretaciones conductualmente distintas y priorizadas en lugar de una unica salida.
- Agregaciones escalares sobre una sola tabla: `agg`, `group`, `bin` y `const` con filtros de comparacion simples.
- Salida estructurada en JSON en el DSL de ShowMe.
- Soporte de carga mediante PEFT sobre el modelo base Qwen2.5-Coder-7B-Instruct.
- No cubre: busquedas entre hojas, analisis de fechas, manipulacion de texto ni macros.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito; no disponibles.

## Casos de uso

- Asistente de formulas en hojas de calculo: el modelo recibe la tabla y la pregunta del usuario y devuelve varias formulas candidatas ordenadas, de modo que la interfaz puede mostrar alternativas ante preguntas ambiguas en lugar de imponer una sola interpretacion.
- Validacion de intencion en herramientas de analisis de datos: cuando la pregunta admite lecturas distintas (por ejemplo, `count(*)` frente a `count(col)` en tablas con celdas vacias), la lista de candidatas permite pedir confirmacion al usuario antes de ejecutar.
- Generacion de tests de regresion para formulas: las interpretaciones alternativas generadas sirven como casos contrafactuales que se registran y se re-ejecutan tras cambios en la hoja.
- Automatizacion de informes financieros: en tablas de gastos o ventas con agregaciones por grupo, el adaptador propone la agregacion mas plausible junto con alternativas para revision humana.
- Educacion y formacion en hojas de calculo: explicar por que una pregunta puede interpretarse de varias formas y que formula corresponde a cada lectura.
- Prototipado rapido de NL2DSL especifico de dominio: al ser un adaptador de 155 MB sobre una base Apache-2.0, permite integrarse en pipelines internos con la logica de ejecucion y comprobacion ya existente, sin desplegar un modelo dedicado de gran tamano.
- Prevision de escenarios en oficina (RRHH, inventario, encuestas): tablas de agregacion simples en los 17 dominios de entrenamiento, donde basta una formula de grupo o de conteo con filtros de comparacion.

## Benchmarks y rendimiento

Evaluacion de desarrollo del autor: 30 preguntas, 50 lecturas gold, decodificacion greedy en bf16 fusionado, una sola pasada. Segun la model card, estos valores son diagnosticos optimistas (los patrones de entrenamiento v2 se eligieron tras analizar errores del conjunto de desarrollo) y se calcularon antes de la correccion de blank-probe en `showme.generate.probe_tables`; no constituyen una medida de generalizacion held-out.

| Modelo (Apache-2.0) | Pool | Primary in Pool | All Gold in Pool | Gold Readings Covered | Empty Pools | Invalid Progs |
|---|---|---:|---:|---:|---:|---:|
| Qwen2.5-Coder-7B-Instruct 4-bit (sin ajustar) | solo modelo | 53,3 % | 26,7 % | 40,0 % | 3/30 | 6/47 |
| Qwen2.5-Coder-7B-Instruct 4-bit (sin ajustar) | + variantes ShowMe | 80,0 % | 63,3 % | 74,0 % | 3/30 | — |
| ShowMe-7B-v2-LoRA (greedy, 1 pasada) | solo modelo | 86,7 % | 76,7 % | 82,0 % | 0/30 | 0/64 |
| ShowMe-7B-v2-LoRA (greedy, 1 pasada) | + variantes ShowMe | 90,0 % | 83,3 % | 88,0 % | 0/30 | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa ~155 MB; el modelo base de 7.600 millones de parametros requiere aproximadamente 15-16 GB en bf16 y en torno a 4-5 GB con cuantizacion 4-bit (estimacion habitual para un modelo de 7B; no confirmada por el autor).
- La model card indica explicitamente que es posible cargar el modelo base en 4-bit en tarjetas de 12 GB y ejecutar en bf16 completo en GPU mayores.
- GPU recomendadas: A100-80GB para entrenamiento (el autor uso una A100-80GB); para inferencia, cualquier GPU con 12 GB o mas en 4-bit (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y GPU de 24 GB o superior para bf16.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas con el base cargado en 4-bit.
- Opciones de despliegue: `transformers` + `peft` (ejemplo de carga en la model card); no se documentan otras rutas como vLLM, llama.cpp, Ollama o TGI, aunque la fusion del adaptador en el base permitiria servir con motores estandar. El adaptador no es compatible con llama.cpp/Ollama sin fusionar con el base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShowMe-7B-v2-LoRA (este) | Base 7,6B + LoRA ~155 MB | no disponible | 86,7 % Primary in Pool (solo modelo, dev 30 preguntas) | Apache 2.0 | Hugging Face (PEFT) |
| Qwen2.5-Coder-7B-Instruct (sin ajustar) | 7,6B | no disponible en la informacion | 53,3 % Primary in Pool (solo modelo, dev 30 preguntas) | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct 4-bit (sin ajustar) | 7,6B | no disponible en la informacion | 53,3 % Primary in Pool (solo modelo, dev 30 preguntas) | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros adaptadores equivalentes de sintesis de formulas en hojas de calculo para comparar. La comparativa se limita al base sin ajustar frente al base con el adaptador aplicado en el mismo conjunto de desarrollo.

## Limitaciones y advertencias

- Alcance restringido a agregaciones escalares sobre una sola tabla (`agg`, `group`, `bin`, `const` con filtros de comparacion simples). No cubre busquedas entre hojas, analisis de fechas, manipulacion de texto ni macros.
- Las previsiones contrafactuales (previews) reducen el espacio de interpretaciones y construyen tests de regresion, pero no demuestran matematicamente la correccion de la formula para futuras ediciones.
- Los resultados de evaluacion held-out (WTQ-50 y Twins) se publican por separado en las notas de version de Null Labs; las cifras de desarrollo de este documento no deben leerse como generalizacion.
- Sobreajuste al conjunto de desarrollo: la model card reconoce que los patrones de entrenamiento v2 se derivaron del analisis de errores de 30 preguntas de desarrollo, por lo que las metricas de desarrollo estan sesgadas al alza.
- Las metricas de desarrollo se calcularon antes de la correccion de blank-probe en `showme.generate.probe_tables` y solo con decodificacion greedy de una pasada; la decodificacion multi-muestra se evalua por separado.
- Riesgo de alucinacion: al ser un modelo de 7B con LoRA especializado en un DSL concreto, puede emitir programas invalidos (0/64 en el detalle de desarrollo, con 3/47 y 6/47 en el base sin ajustar) o interpretaciones incorrectas fuera de los dominios de entrenamiento.
- Sesgos: no se documentan analisis de sesgos; los datos son sinteticos y generados por el autor, lo que puede introducir sesgos de distribucion de dominios.
- Idiomas: no disponibles; los ejemplos de entrenamiento y las preguntas de desarrollo estan en ingles y las capacidades multilingues no estan verificadas.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el modelo base tiene Copyright 2024 Alibaba Cloud y se recomienda revisar `NOTICE` para la atribucion.
- Repositorio con 26 descargas y 1 like a la fecha de la consulta; se trata de un adaptador reciente (publicado el 28 de diciembre de 2026) sin validacion independiente conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jke-kang/showme-7b-v2-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Libreria PEFT: https://huggingface.co/docs/peft
- Notas de version y evaluacion held-out de ShowMe (Null Labs): no disponibles en la informacion proporcionada
- Paper: no disponible en la informacion proporcionada
