# Jundot/GLM-5.3-Flash-oQ3h-mtp

## Resumen

GLM-5.3-Flash-oQ3h-mtp es una cuantizacion de precision mixta del modelo zai-org/GLM-5.3-Flash, el primer modelo nativamente multimodal de la serie GLM-5, desarrollado originalmente por Z.ai (zai-org). Esta version la publica el usuario Jundot dentro del ecosistema oMLX y esta pensada exclusivamente para ejecutarse en Apple Silicon mediante la libreria MLX. El checkpoint conserva el modelo de lenguaje, el codificador de vision y la cabeza de prediccion multi-token (MTP) del modelo base.

El modelo original combina atencion dispersa y atencion lineal con Manifold-Constrained Hyper-Connections, y presenta una arquitectura de mezcla de expertos (MoE) con 320.000 millones de parametros totales y 18.000 millones activos. La cuantizacion oQh aplica una transformada de Hadamard a los pesos de los expertos antes de cuantizarlos, lo que reduce el numero de escalas necesarias y permite reasignar ese ahorro a bits adicionales en las partes mas sensibles. El resultado es un checkpoint de 138,067 GiB con un promedio efectivo de 3,691 bits por peso.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran tamano en hardware Apple con una perdida de calidad medida y acotada frente al modelo FP8 de referencia. Es una opcion a considerar para investigadores y desarrolladores que trabajan en local sobre Mac y necesitan un modelo conversacional con vision, aunque con las limitaciones propias de un formato de cuantizacion propietario y de una ventana de contexto no documentada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa y lineal, Manifold-Constrained Hyper-Connections y cabeza MTP; codificador de vision |
| Parametros totales | 321.323 millones (321,323B) logicos en el checkpoint |
| Parametros activos | 18.000 millones (18B) segun la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh de 3 bits con escala por fila (48,119% de los pesos), oQh de 4 bits con escala por fila (46,616%), afin 8 bits grupo 64 (2,793%), afin 4 bits grupo 64 (2,256%), BF16 (0,189%), FP32 (0,027%); promedio efectivo 3,691 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria MLX, formato oQh) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es un transformer de mezcla de expertos con 320.000 millones de parametros totales y 18.000 millones activos. Segun la model card, combina atencion dispersa con atencion lineal y emplea Manifold-Constrained Hyper-Connections, ademas de una cabeza de prediccion multi-token (MTP). Incluye un codificador de vision de 0,564B de parametros, lo que lo convierte en el primer modelo nativamente multimodal de la serie GLM-5. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal de este checkpoint es el proceso de cuantizacion oQh. Antes de cuantizar, los pesos de los expertos se rotan mediante una transformada de Hadamard; los pesos rotados requieren menos escalas y el espacio ahorrado se invierte en bits adicionales para los tensores enrutados mas estrechos y sensibles. La atencion, los expertos compartidos, el embedding de tokens y la cabeza de salida se mantienen en grupos afines de 8 bits; los expertos enrutados de la cabeza MTP en grupos afines de 4 bits; y el codificador de vision en BF16. El checkpoint requiere oMLX 0.8.0 o superior con soporte oQh, y el autor advierte de que se trata de un formato legado (oQh v1) que sera actualizado al formato oQh v2.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text), gracias al codificador de vision integrado.
- Razonamiento y generacion de codigo, con calidad medida frente al modelo FP8 mediante divergencia KL en prompts de codigo Python.
- Capacidades multilingues parciales: la evaluacion de calidad incluye prompts en 7 idiomas (FLORES+ y Aya), aunque no se detalla la lista de idiomas soportados.
- Prediccion multi-token (MTP) mediante cabeza dedicada, orientada a acelerar la decodificacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el checkpoint esta disenado para oMLX sobre Apple Silicon, de modo que un desarrollador puede desplegar un asistente multimodal sin depender de servicios en la nube, con la ventaja de privacidad que ello implica.
- Analisis de documentos con imagenes: al combinar codificador de vision y modelo de lenguaje, permite extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados en un flujo unico de image-text-to-text.
- Generacion de codigo en local: la evaluacion de calidad incluye codigo Python y el checkpoint mantiene la atencion y la cabeza de salida en 8 bits, lo que lo hace adecuado para tareas de autocompletado y generacion en entornos de desarrollo sin conexion.
- Traduccion y tareas multilingues: los prompts de evaluacion FLORES+ y Aya en 7 idiomas indican uso previsto en traduccion y comprension multilingue, con una divergencia KL medida de 0,11 en FLORES+ y 0,37 en Aya respecto al modelo FP8.
- Investigacion sobre cuantizacion: util para estudiar el impacto de la rotacion de Hadamard y la precision mixta en modelos MoE de gran tamano, comparando las curvas de divergencia KL entre oQe y oQh a distintos niveles de bits.
- Prototipado de aplicaciones multimodales en hardware de consumo Apple: permite validar pipelines de vision-lenguaje antes de migrar a infraestructura con GPU, dado que el checkpoint ocupa 138,067 GiB y se ejecuta con MLX.
- Evaluacion comparativa de decodificacion especulativa: la cabeza MTP incluida permite experimentar con tecnicas de prediccion multi-token en un entorno local.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Como metrica de calidad se ofrece la divergencia KL frente al modelo original en FP8, comparando los formatos oQe y oQh al mismo tamano:

| Nivel | Tamano | KL FLORES+ (oQe -> oQh) | KL Aya (oQe -> oQh) | KL codigo (oQe -> oQh) |
|---|---|---|---|---|
| oQ2 | 98,6 GiB | 0,34 -> 0,24 (-28%) | 0,80 -> 0,69 (-14%) | 0,25 -> 0,19 (-24%) |
| oQ3 | 134,1 GiB | 0,13 -> 0,11 (-15%) | 0,41 -> 0,37 (-10%) | 0,10 -> 0,11 (+5%) |
| oQ4 | 169,4 GiB | 0,069 -> 0,070 (+2%) | 0,25 -> 0,25 (-1%) | 0,068 -> 0,057 (-16%) |

El checkpoint publicado corresponde al nivel oQ3, con una divergencia KL de 0,11 en FLORES+, 0,37 en Aya y 0,11 en codigo. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 138,067 GiB (148,248 GB) en disco; la memoria unificada necesaria para inferencia sera al menos de ese orden, aunque la informacion no detalla el pico exacto durante la ejecucion.
- GPU recomendadas: el formato oQh esta disenado para oMLX sobre Apple Silicon; no se documenta soporte para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no aplica en el sentido habitual; requiere equipos Apple con memoria unificada suficiente para alojar el checkpoint completo. No se especifican modelos concretos de Mac.
- Opciones de despliegue: oMLX 0.8.0 o superior con soporte oQh. Las versiones anteriores no pueden cargar el checkpoint. No se garantiza compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-oQ3h-mtp (este) | 321,323B / 18B | no disponible | oQh 3,691 bits/peso, MLX safetensors | MIT | Hugging Face, requiere oMLX 0.8.0+ |
| zai-org/GLM-5.3-Flash (base) | 320B / 18B | no disponible | FP8 original | MIT | Hugging Face |
| oQe del mismo modelo | 320B / 18B | no disponible | MLX estandar, precision mixta | MIT | Hugging Face (segun referencia del autor) |

La comparativa con otras familias de modelos (por ejemplo, otros MoE multimodales de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario: el checkpoint solo se carga en oMLX 0.8.0 o superior; no es portable a otros motores de inferencia MLX ni a vLLM, llama.cpp u Ollama.
- Estado legado: el autor indica que es un oQh v1 y que sera reemplazado por el formato oQh v2, por lo que puede quedar obsoleto.
- Perdida de calidad medible: la divergencia KL frente al modelo FP8 no es cero; en codigo al nivel oQ3 es un 5% superior a oQe, lo que puede afectar a tareas de generacion de codigo sensibles.
- Idiomas no documentados: no se especifica la lista de idiomas soportados, solo que la evaluacion cubre 7 idiomas.
- Contexto no documentado: se desconoce la longitud de ventana, lo que impide planificar casos de uso con contexto largo.
- Riesgo de alucinacion: no se documenta ninguna evaluacion especifica de fidelidad o tasas de alucinacion.
- Sesgos: no se publica informacion sobre sesgos conocidos del modelo base ni de esta cuantizacion.
- Uso comercial: la licencia MIT permite uso comercial, pero el despliegue queda condicionado al uso de oMLX y a la disponibilidad del hardware Apple Silicon adecuado.
- Recuento de parametros sin verificar: el numero de parametros indicado en Hugging Face no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jundot/GLM-5.3-Flash-oQ3h-mtp
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Pull request del formato oQh: https://github.com/jundot/omlx/pull/5317
