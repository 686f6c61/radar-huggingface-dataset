# Lemmy45/Qwen4-35B-A3B-langleak-mlfix-oQ8e-mtp

## Resumen

Qwen4-35B-A3B-langleak-mlfix-oQ8e-mtp es una variante de pesos fusionados del modelo Qwen4-35B-A3B de Qwen (Alibaba), publicada por el usuario Lemmy45. No se trata de un modelo entrenado desde cero: el autor ha tomado la cuantizacion oQ8e con MTP de mlx-community y ha horneado en los pesos dos adaptadores LoRA de terceros (langleak-fix de Baguvics y Multilingual-Fix de LPFchan) para corregir un defecto conocido del modelo base. El problema que aborda es concreto: Qwen4-35B-A3B intercala caracteres chinos y palabras en ingles en respuestas redactadas en otros idiomas, independientemente del runtime o la cuantizacion empleada (issue QwenLM/Qwen4#15).

La relevancia de esta ficha es doble. Por un lado, documenta un caso practico de merge de adaptadores sobre pesos cuantizados en formato MLX. Por otro, el propio autor marca el repositorio como obsoleto: la version oMLX 0.8.6rc2 ya carga estos adaptadores en tiempo de ejecucion, por lo que recomienda usar el modelo base sin modificar junto con el LoRA correspondiente. El repositorio tiene 152 descargas y 2 likes, y no recibe mantenimiento activo.

El modelo hereda la arquitectura MoE de Qwen4 con atencion hibrida (incluye proyecciones Gated DeltaNet), soporte de decodificacion multi-token (MTP) y capacidad multimodal image-text-to-text. Esta pensado para ejecucion local en Apple Silicon mediante MLX, con un consumo de memoria de aproximadamente 58 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (Gated DeltaNet) y MTP; formato MLX |
| Parametros totales | 35B (segun nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8e (8 bits, esquema de cuantizacion optimizado de MLX) |
| Idiomas soportados | ru, uk, de, fr, es, hu, el, ar, he, hi, th, ko, ja, zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repo de 62,1 GB |
| Pipeline | image-text-to-text |
| Runtime probado | oMLX 0.8.6rc1 (motor MLX con MTP y Splash) |
| Requiere Trust Remote Code | Si |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, segun la nomenclatura del nombre. Incorpora proyecciones Gated DeltaNet, un mecanismo de atencion lineal que aparece explicitamente en la descripcion del adaptador langleak, y soporte de decodificacion multi-token (MTP), lo que permite generar varios tokens por paso y mejora el throughput en inferencia. Es multimodal (image-text-to-text) y multilingue en 14 idiomas.

En este repositorio no se ha entrenado nada. El proceso de construccion consistio en dequantizar, fusionar y recuantizar unicamente los 191 tensores que tocan los adaptadores, ubicados en los shards 5 y 6; el resto de archivos son byte a byte identicos al modelo base. La matriz de salida (adaptador mlfix) recibio una rejilla de cuantizacion nueva y conserva casi exactamente su delta. Los 190 tensores del tronco (adaptador langleak) permanecen en la rejilla oQe del base, donde el error de redondeo de 8 bits es del orden del delta, por lo que solo sobrevive parte del adaptador. El autor advierte que los adaptadores se midieron sin presence penalty y recomienda temperature 1.0, top_p 0.95, top_k 20 y presence_penalty 0.0.

## Capacidades

- Generacion de texto y razonamiento en 14 idiomas, con correccion del defecto de fuga de caracteres chinos e ingles en respuestas no anglo/chinas.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base.
- Codigo y matematicas: capacidades propias del base Qwen4-35B-A3B, no documentadas de forma independiente en esta ficha.
- Decodificacion multi-token (MTP) activa, con aceptacion de tokens equivalente a la del base.
- Ejecucion local en Apple Silicon mediante MLX y oMLX.
- Sin soporte de LoRA en tiempo de ejecucion: los adaptadores estan horneados en los pesos.

## Casos de uso

- Evaluacion de tecnicas de merge de LoRA sobre pesos cuantizados: util para investigar como afecta la recuantizacion a la fidelidad de un adaptador, dado que el autor documenta que solo parte del delta del langleak sobrevive al redondeo de 8 bits.
- Despliegue local en Mac con MLX: al consumir unos 58 GB de memoria, encaja en equipos Apple Silicon de gama alta con memoria unificada suficiente, sin necesidad de GPU dedicada.
- Generacion multilingue en produccion interna: el merge reduce las fugas de script ajeno en aleman, ruso, arabe, hindi y el resto de idiomas listados, lo que lo hace apto para contenido en esos idiomas sin postprocesado de limpieza.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, sirve para extraer y resumir informacion de capturas, formularios escaneados o figuras acompanadas de texto.
- Reproduccion de experimentos de cuantizacion: sirve como referencia para comparar oQ8e con otras rejillas sobre el mismo modelo base, ya que el resto de shards son identicos al original.
- Prototipado de asistentes conversacionales multilingues en local: permite iterar sin coste de API, aceptando la limitacion de que el repositorio no se actualiza.

## Benchmarks y rendimiento

El autor reporta una prueba A/B ciega sobre 11 prompts en aleman, con 3 respuestas por prompt y juicio por LLM:

| Modelo | Respuestas con fuga de ingles o script ajeno (de 33) | Calidad global |
|---|---|---|
| Este modelo (langleak + mlfix) | 0 | Ligeramente superior |
| Qwen4-35B-A3B base | 7 | Referencia |
| Ungarbled-v2 merge | 6 | Inferior a este modelo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son una prueba interna del autor, que el propio autor califica como indicio, no como prueba.

## Requisitos de hardware

- Memoria estimada: aproximadamente 58 GB, segun el autor, equivalente al modelo base.
- Plataforma: Apple Silicon con MLX; probado solo con oMLX 0.8.6rc1.
- No cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB, etc.) por el tamano de pesos y el consumo de memoria indicado.
- Opciones de despliegue: oMLX con Trust Remote Code activado. Otros runtimes (llama.cpp, vLLM, TGI) no estan documentados para este repositorio.
- Latencia y throughput: no disponibles; el autor solo indica que la aceptacion de MTP coincide con la del base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo | 35B totales / 3B activos | no disponible | Apache-2.0 | Merge horneado, sin mantenimiento, solo MLX |
| mlx-community/Qwen4-35B-A3B-oQ8e-mtp | 35B / 3B | no disponible | Apache-2.0 | Base sin modificar; recomendado por el autor junto con el LoRA en runtime |
| Lemmy45/Qwen4-35B-A3B-Ungarbled-v2-oQ8e-mtp | 35B / 3B | no disponible | Apache-2.0 | Merge alternativo; 6 fugas de 33 en la prueba del autor |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | Apache-2.0 | Modelo original; 7 fugas de 33 en la misma prueba |

## Limitaciones y advertencias

- Repositorio obsoleto: el autor recomienda no usarlo y emplear el base con el LoRA cargado en runtime desde oMLX 0.8.6rc2.
- Mantenimiento minimo: el autor lo describe como construido para uso personal y compartido tal cual, sin garantias.
- Fidelidad parcial del merge: solo parte del adaptador langleak sobrevive a la recuantizacion de 8 bits; el error de redondeo es del orden del delta.
- Sin soporte de LoRA en tiempo de ejecucion, al estar los adaptadores horneados.
- Evaluacion limitada: la unica validacion es una prueba A/B de 11 prompts en aleman juzgada por un LLM, no un benchmark estandar.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan los del modelo base.
- Contexto maximo no documentado en esta ficha.
- Requiere Trust Remote Code, lo que implica ejecutar codigo del repositorio.
- Dependencia de un runtime concreto (oMLX); no hay garantia de funcionamiento en otros motores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lemmy45/Qwen4-35B-A3B-langleak-mlfix-oQ8e-mtp
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base cuantizada MLX: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- LoRA recomendado en runtime: https://huggingface.co/Lemmy45/Qwen4-35B-A3B-langleak-mlfix-LoRA
- Merge alternativo Ungarbled-v2: https://huggingface.co/Lemmy45/Qwen4-35B-A3B-Ungarbled-v2-oQ8e-mtp
- Issue del defecto de fuga de idioma: https://github.com/QwenLM/Qwen4/issues/15
- Runtime oMLX: https://github.com/jundot/omlx
