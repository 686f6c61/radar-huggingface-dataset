# CevaIP/Qwen3-0.6B-FP8-g32

## Resumen

Qwen3-0.6B-FP8-g32 es una version cuantizada a FP8 del modelo Qwen/Qwen3-0.6B, publicada por CevaIP como artefacto intermedio para el flujo de compilacion de CEVA NeuPro-M. La cuantizacion se ha realizado con CEVA LiteML (metodo round-to-nearest, escalas de activacion calculadas con calibracion) y genera un checkpoint de 253 capas cuantizadas en formato LiteML 2.0. El objetivo no es la inferencia de proposito general en GPU, sino servir de entrada a la exportacion a QDQ ONNX y a la compilacion posterior con el compilador de grafos de CEVA.

El modelo conserva la arquitectura y el tamano del original (751.632.440 pesos en metadatos del Hub, 1,0 GB de repositorio) y mantiene la licencia Apache 2.0 del modelo base. Los pesos se almacenan en FP8 E4M3 simetrico con grupos de 32 elementos y escalas en bfloat16, mientras que embeddings, normas y cache KV permanecen en bfloat16 sin cuantizar.

Su relevancia es acotada: sirve a desarrolladores que necesitan evaluar la perdida de calidad introducida por la cuantizacion FP8-g32 antes de llevar el modelo a hardware NeuPro-M, y documenta de forma reproducible (con receta y comandos de LiteML) el impacto medido en perplejidad y en tareas de lm-evaluation-harness, que se situa en torno al 1,3 % de aumento de perplejidad en wikitext-2 y perdidas de entre 0,40 y 1,64 puntos en exactitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3, modelo base Qwen/Qwen3-0.6B) |
| Parametros totales | 751.632.440 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1024 tokens en la evaluacion publicada y en el ejemplo de exportacion (`--context_len 1024`); la longitud maxima del modelo base no se indica en la informacion disponible |
| Tipos de cuantizacion | FP8 E4M3 simetrico con grupos de 32, round-to-nearest (RTN); escalas de activacion calibradas; atencion QK^T y PV con regimenes especificos; embeddings, normas y cache KV en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-0.6B) |
| Formato de pesos | Safetensors en formato LiteML 2.0; exportable a QDQ ONNX por etapas |

## Arquitectura y entrenamiento

Se trata de una cuantizacion post-entrenamiento (PTQ) del modelo Qwen3-0.6B, un transformer decoder-only denso de aproximadamente 752 millones de parametros. La receta de cuantizacion aplica FP8 E4M3 simetrico en grupos de 32 a la mayoria de las capas lineales, con escalas en bfloat16 y escalas de activacion obtenidas mediante calibracion sobre el 10 % del split de entrenamiento de wikitext-2-raw-v1, en ventanas de 1024 tokens. Los modulos de atencion `matmul_qkt` y `matmul_pv` reciben un tratamiento diferenciado: en `matmul_qkt` los pesos no se cuantizan y las activaciones usan FP8 dinamico por cabeza y token junto con FP8 estatico por tensor; en `matmul_pv` los pesos tampoco se cuantizan y las activaciones emplean FP8 dinamico por grupos de 32 y FP8 estatico por tensor. Embeddings, normas y cache KV se mantienen en bfloat16.

No se ha realizado ningun reentrenamiento ni ajuste adicional: el checkpoint es directamente el resultado de LiteML 30.10.0 con la receta incluida en el repositorio, generado con CEVA GenAI Model Factory 0.19.1. La particularidad tecnica mas relevante es la restriccion de longitud de secuencia: al cuantizar la atencion en grupos de 32 a lo largo de la secuencia, la entrada debe tener una longitud multiplo de 32, lo que impide usar `model.generate()` con longitudes arbitrarias en PyTorch. Para la evaluacion de exactitud, las entradas se rellenaron por la derecha hasta un multiplo de 32 y el relleno se elimino de la salida.

## Capacidades

- Generacion de texto autoregresiva en el mismo rango que el modelo base Qwen3-0.6B.
- Razonamiento y respuesta conversacional; el repositorio incluye la etiqueta `conversational`.
- Capacidades de codigo, matematicas y multilingues heredadas del modelo base, aunque el autor no las documenta ni las evalua especificamente.
- Compatibilidad con `text-generation-inference` y `endpoints_compatible` segun las etiquetas del repositorio.
- Inferencia bajo demanda: requiere tener instalado LiteML (version 30.10.0 o superior para pesos FP8) e importar `liteml.ailabs_liteml.hf` antes de `from_pretrained`.
- Exportacion a grafos QDQ ONNX por etapas (prompt, decode y lm_head_decode) para el compilador de grafos de CEVA.
- No se documenta soporte de tool calling, function calling, modo de razonamiento explicito, vision ni audio en la informacion disponible.

## Casos de uso

- Evaluacion de cuantizacion en hardware NeuPro-M: el checkpoint es el punto de partida del flujo LiteML -> QDQ ONNX -> compilador CEVA, por lo que su uso principal es medir la degradacion de calidad antes de integrar el modelo compilado en un acelerador NeuPro-M.
- Validacion de recetas de cuantizacion FP8-g32: el repositorio incluye `recipe.yaml` y los comandos `genai-quantize` y `genai-evaluate`, de modo que un equipo puede reproducir exactamente el resultado y comparar variantes de calibracion.
- Prototipado de inferencia en PyTorch con secuencias fijas: al exigir longitudes multiplo de 32, encaja en tareas por lotes con ventanas de 1024 tokens, como la puntuacion de perplejidad o la generacion de continuaciones de longitud fija.
- Referencia para integracion de TGI: las etiquetas `text-generation-inference` y `endpoints_compatible` permiten desplegar el modelo a traves de una infraestructura compatible con TGI como caso de prueba de extremo a extremo.
- Comparacion de perplejidad y exactitud frente al modelo de referencia: los datos publicados permiten usar el checkpoint como linea base cuantizada en estudios de compresion de modelos pequenos para despliegue en el borde.
- Investigacion de sensibilidad de capas de atencion a FP8: la receta documenta regimenes distintos para `matmul_qkt`, `matmul_pv` y el resto de capas, lo que facilita experimentos sobre que modulos conviene dejar en bfloat16.

## Benchmarks y rendimiento

Los resultados publicados comparan el modelo cuantizado con el modelo base Qwen/Qwen3-0.6B:

| Benchmark | Metrica | Qwen/Qwen3-0.6B | CevaIP/Qwen3-0.6B-FP8-g32 | Cambio |
|---|---|---|---|---|
| wikitext-2 | perplejidad (menor es mejor) | 23,886 | 24,186 | +1,3 % |
| arc_easy | acc_norm, % | 56,19 | 54,55 | -1,64 puntos |
| hellaswag | acc_norm, % | 47,31 | 46,42 | -0,89 puntos |
| piqa | acc, % | 67,63 | 66,49 | -1,14 puntos |
| openbookqa | acc_norm, % | 31,60 | 31,20 | -0,40 puntos |
| winogrande | acc, % | 56,91 | 55,80 | -1,11 puntos |

La perplejidad se calcula sobre el split de test completo de wikitext-2-raw-v1 en ventanas no solapadas de 1024 tokens. Las exactitudes provienen de lm-evaluation-harness con el numero de shots por defecto de cada tarea. El cambio se expresa como relativo para la perplejidad y como puntos porcentuales para las exactitudes.

## Requisitos de hardware

- VRAM estimada: no se indica en la informacion disponible. El repositorio ocupa 1,0 GB y el modelo tiene 751.632.440 parametros con pesos FP8 y scales en bfloat16, por lo que la huella de pesos es del orden de cientos de MB, a los que se suman embeddings, normas y cache KV en bfloat16.
- GPU recomendadas: no disponible. El autor no publica requisitos de GPU para esta version; el destino declarado del flujo es hardware CEVA NeuPro-M, no una GPU convencional.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; la carga en PyTorch exige LiteML 30.10.0 o superior y la importacion previa de `liteml.ailabs_liteml.hf`.
- Opciones de despliegue: PyTorch/transformers con LiteML, exportacion a QDQ ONNX por etapas mediante `genai-export` (requiere CEVA GenAI Model Factory 0.18.0 o posterior) y compilacion con el compilador de grafos de CEVA. No se documenta soporte de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponible.
- Restriccion operativa relevante: la longitud de secuencia debe ser multiplo de 32; `model.generate()` no funciona con este checkpoint en PyTorch por longitudes arbitrarias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CevaIP/Qwen3-0.6B-FP8-g32 | 751.632.440 | 1024 en evaluacion y exportacion | Apache 2.0 | Hugging Face (32 descargas, 1 like) | Cuantizado FP8-g32, requiere LiteML |
| Qwen/Qwen3-0.6B | 0,6 B | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face | Modelo base en precision original; referencia de los benchmarks |
| Otras cuantizaciones de Qwen3-0.6B | No disponible | No disponible | No disponible | No disponible | No se han proporcionado datos sobre alternativas comparables |

No hay informacion disponible sobre otros modelos cuantizados del mismo tamano o sobre el rendimiento de alternativas en el mismo entorno de compilacion.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: +1,3 % de perplejidad en wikitext-2 y perdidas de entre 0,40 y 1,64 puntos porcentuales en las tareas evaluadas.
- La longitud de secuencia debe ser multiplo de 32 por la cuantizacion en grupos de 32 de la atencion, lo que rompe `model.generate()` con longitudes arbitrarias en PyTorch.
- El modelo se distribuye "tal cual" para evaluacion en CEVA NeuPro-M; el soporte y los terminos de uso corren a cargo de un representante de CEVA, no hay garantia ni soporte comunitario declarado.
- Requiere instalar LiteML (version 30.10.0 o superior para FP8) e importar `liteml.ailabs_liteml.hf` antes de `from_pretrained`; sin ese paso la carga falla.
- No se documentan los idiomas soportados ni la aplicacion de politicas de seguridad o alineacion del modelo base en este checkpoint.
- Riesgo de alucinacion y sesgos: no se publican analisis especificos para esta version; deben asumirse los del modelo base Qwen3-0.6B, no documentados en esta ficha.
- Advertencia de reproducibilidad: los numeros de evaluacion dependen de CEVA GenAI Model Factory 0.19.1 y LiteML 30.10.0; otras versiones pueden dar resultados distintos. Ademas, `genai-evaluate` solo reproduce la perplejidad, no las exactitudes, porque no aplica el relleno a multiplos de 32.
- El uso comercial esta permitido por la licencia Apache 2.0 heredada, pero conviene revisar el archivo `LICENSE` incluido en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CevaIP/Qwen3-0.6B-FP8-g32
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-0.6B/blob/main/LICENSE
