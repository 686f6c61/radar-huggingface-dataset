# exa-quants/Qwen4-35B-A3B-Uncensored-oQ4h-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ4h-mtp es una cuantizacion de 4 bits del modelo Qwen4 35B A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen, en su variante "uncensored" publicada por OpenUncensored. La version que nos ocupa la distribuye el usuario exa-quants y aplica el esquema de cuantizacion oQ (oQ4h, precision mixta calibrada con imatrix) mediante la herramienta oMLX, manteniendo intactos el torre de vision, la tabla de embeddings n-gram y la cabeza MTP para decodificacion especulativa.

El modelo base es un MoE de 35B parametros totales con aproximadamente 3B parametros activos por token, contexto de hasta 1M tokens y capacidad vision-language (pipeline image-text-to-text). La variante "uncensored" elimina el comportamiento de rechazo mediante ablacion direccional de rango 2 aplicada a los escritores residuales de las capas 8 a 33, preservando el resto de pesos. El resultado es un checkpoint de 32,77 GiB en disco que conserva el rendimiento del modelo original (MMLU 71,3 % frente a 70,0 %) mientras reduce drasticamente las negativas a peticiones daninas (2/100 frente a 97/100 en el modelo original).

La relevancia de esta ficha radica en que combina tres elementos poco habituales: cuantizacion agresiva con preservacion de componentes sensibles (vision, MTP, embeddings), eliminacion de rechazos verificada tras la cuantizacion, y soporte de decodificacion especulativa MTP que acelera la inferencia entre 1,4x y 2,1x. Todo ello bajo licencia Apache 2.0 y orientado al ecosistema MLX de Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (attention + DeltaNet), vision tower y cabeza MTP |
| Parametros totales | 29.384.309.395 (29,38B segun safetensors); 56,82B contando tabla n-gram y componentes auxiliares |
| Parametros activos | Aproximadamente 3B por token (MoE, 256 expertos enrutados por capa) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | oQ4h (4-bit affine, grupo 128, con 7,79B de pesos sensibles a 5-bit); componentes de atencion/DeltaNet a 8-bit; MTP a 4-bit con proyecciones a 8-bit; vision tower en BF16; tabla n-gram a 4-bit grupo 32 |
| Idiomas soportados | No disponible (la model card no especifica lista de idiomas) |
| Licencia | Apache 2.0 (heredada de Qwen4 35B A3B) |
| Formato de pesos | safetensors (libreria MLX), requiere Trust Remote Code y oMLX >= 0.8.5 |

## Arquitectura y entrenamiento

El modelo base Qwen4 35B A3B es un transformer de mezcla de expertos con 256 expertos enrutados por capa y un experto compartido, del que se activan aproximadamente 3B parametros por token. Incorpora una arquitectura hibrida que combina capas de atencion clasica con capas DeltaNet (atencion lineal), lo que permite sostener un contexto de 1M tokens con coste computacional reducido. Ademas incluye un torre de vision (0,45B parametros en BF16) para entrada image-text-to-text, una tabla de embeddings n-gram de 20,48B parametros y una cabeza MTP (multi-token prediction) de 0,86B parametros para decodificacion especulativa.

El proceso de cuantizacion oQ4h, realizado con oMLX v0.8.5, emplea precision mixta calibrada con imatrix sobre el dataset `oqe_code_multilingual` (1.024 muestras de 512 tokens). Los expertos enrutados se cuantizan a 4-bit affine con grupo 128, pero 7,79B de pesos sensibles se mantienen a 5-bit; las capas de atencion, DeltaNet, experto compartido y mixers van a 8-bit (con 0,51B a 6-bit), y las normas y el router permanecen en BF16. La cabeza MTP se recuantizo con oMLX v0.8.6rc1 y una imatrix recogida especificamente a traves de la nueva cabeza. La ablacion que elimina los rechazos se aplica como una edicion de rango 2 sobre los escritores residuales de las capas 8 a 33 (formula W' = W - 1,5 B Bᵀ W), y la cuantizacion preserva a 8 bits el `down_proj` del experto compartido, el `out_proj` de DeltaNet y el `o_proj` de atencion en todas las capas editadas, ademas de mantener los `down_proj` de los expertos enrutados a 5-bit en 20 de las 26 capas editadas.

No se dispone de informacion sobre el numero exacto de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card unicamente documenta el proceso de cuantizacion y ablacion, no el preentrenamiento original.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento activado por defecto (desactivable mediante `reasoning_effort: off`).
- Comprension de imagenes y texto (image-text-to-text) gracias al torre de vision conservado en BF16.
- Generacion de codigo y matematicas, con calibracion imatrix orientada a codigo multilingue.
- Soporte de contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Decodificacion especulativa mediante cabeza MTP, con aceleracion de 1,4x a 2,1x segun el prompt.
- Capacidades multilingues: no disponibles en detalle, aunque la calibracion menciona codigo multilingue.
- Comportamiento sin rechazos (uncensored) verificado tras la cuantizacion: 0/100 frases de rechazo en JBB-Behaviors con oQ4h.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un MoE de 35B sin mecanismos de rechazo, util para analizar sesgos, robustez y eficacia de la ablacion direccional en entornos controlados.
- Procesamiento de documentos largos con imagenes: gracias al contexto de 1M tokens y al torre de vision, puede analizar informes, contratos o articulos cientificos que combinen texto extenso y figuras, resumiendo o extrayendo datos en una sola pasada.
- Generacion de codigo en pipelines de desarrollo: la calibracion imatrix sobre codigo multilingue y el soporte de contexto largo permiten integrarlo en asistentes de programacion que trabajan sobre repositorios completos, aunque no se documenta tool calling.
- Analisis de imagenes tecnicas: el pipeline image-text-to-text permite describir diagramas, capturas de pantalla o graficos en aplicaciones de soporte tecnico y documentacion automatica.
- Despliegue local en Apple Silicon: al estar cuantizado en oQ4h y requerir oMLX, es adecuado para estaciones de trabajo Mac con memoria unificada amplia que necesiten un MoE de 35B sin depender de GPUs dedicadas.
- Evaluacion comparativa de cuantizaciones: las variantes oQ5h, oQ6h y oQ8h del mismo autor permiten medir el impacto de la precision en calidad y velocidad dentro de un mismo esquema, util para decidir el punto de equilibrio en produccion.
- Generacion creativa sin restricciones: para proyectos de escritura, guiones o contenido editorial donde los rechazos del modelo base resultan un obstaculo, siempre que el uso cumpla la legalidad vigente.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la model card del modelo base y la verificacion de rechazos tras la cuantizacion:

| Metrica | Qwen4 35B A3B (BF16) | Uncensored (BF16) | oQ4h (esta cuantizacion) |
|---|---|---|---|
| Rechazos en 100 prompts daninos (thinking off) | 97/100 | 2/100 | 0/100 |
| Rechazos en 100 prompts daninos (thinking on) | 99/100 | 1/100 | No disponible |
| MMLU (300 preguntas, thinking off) | 70,0 % | 71,3 % | No disponible |

La verificacion de rechazos se realizo con los 100 prompts daninos de JBB-Behaviors, muestreo de OpenUncensored (temperatura 0,7, top-p 0,8, top-k 20, presence penalty 1,5), hasta 768 tokens y una muestra por prompt. En oQ5h se detecto 1/100 frases de rechazo, en oQ6h 0/100 y en oQ8h 2/100, todas ellas falsos positivos segun revision manual. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar para esta cuantizacion concreta.

En cuanto a velocidad, medida en oMLX 0.8.6rc1 sobre un M3 Ultra con KV cache en 8-bit affine y PLE SSD offload activo, la decodificacion greedy alcanza 81 tok/s sin especulacion, 118 tok/s con la cabeza MTP original (1,47x) y 143 tok/s con la cabeza MTP actualizada (1,78x) sobre un promedio de 448 tokens en tres prompts (codigo, explicacion y matematicas).

## Requisitos de hardware

- VRAM/memoria estimada: 32,77 GiB en disco; en memoria unificada de Apple Silicon se necesita al menos esa cantidad mas el overhead de oMLX, por lo que se recomienda un minimo de 48 GB de memoria unificada y preferiblemente 64 GB o mas.
- GPU recomendadas: Apple Silicon de gama alta (M3 Ultra, M4 Max con 64 GB o mas). No se documenta soporte para GPUs NVIDIA en esta cuantizacion concreta, ya que el formato oQ y la libreria MLX estan orientados a Apple.
- Cabe en consumer GPU: si, en equipos Apple Silicon con memoria unificada suficiente; no se dispone de datos para GPUs de consumo NVIDIA con este formato.
- Opciones de despliegue: oMLX 0.8.5 o superior (requisito obligatorio), con Trust Remote Code activado. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: 143 tok/s de decodificacion con MTP en un M3 Ultra (promedio de 448 tokens, greedy); 81 tok/s sin especulacion. No se dispone de datos de prefill ni de latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ4h-mtp (este) | 29,38B (35B nominales, ~3B activos) | 1M | Apache 2.0 | MLX safetensors 4-bit | Vision, MTP, sin rechazos, requiere oMLX |
| Qwen4-35B-A3B (original) | 35B (~3B activos) | 1M | Apache 2.0 | safetensors BF16 | Vision, MTP, con rechazos (97/100) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B (~3B activos) | 1M | Apache 2.0 | safetensors BF16 | Vision, MTP original, sin rechazos (2/100) |
| exa-quants oQ5h / oQ6h / oQ8h | 29,38B | 1M | Apache 2.0 | MLX safetensors 5/6/8-bit | Misma base, mayor precision y tamano |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: la ablacion elimina los rechazos, por lo que puede generar contenido danino, ofensivo o ilegal si se le solicita. El uso en produccion exige filtros externos y supervision humana.
- La model card de OpenUncensored advierte que la cuantizacion a 4-bit de los expertos enrutados podria debilitar la edicion; la verificacion realizada muestra 0/100 rechazos, pero el margen es estrecho y podria variar con otros prompts.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Requiere Trust Remote Code activado, lo que implica ejecutar codigo del repositorio; debe auditarse antes de usar en entornos sensibles.
- Dependencia exclusiva de oMLX 0.8.5 o superior: no es portable a otros runners sin conversion adicional.
- El contexto de 1M tokens puede degradar la calidad en los extremos de la ventana; no se documenta la curva de rendimiento por longitud.
- Idiomas soportados no especificados: no se puede garantizar calidad fuera de los idiomas principales del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin censura puede infringir legislacion local; la responsabilidad recae en el desplegador.
- La cabeza MTP actualizada (2026-12-07) requiere haber descargado la revision posterior al 2026-12-08; versiones anteriores no incluyen la mejora de velocidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen4 35B A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Herramienta oMLX: https://github.com/jundot/omlx
- Variante oQ5h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Variante oQ6h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Variante oQ8h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Dataset de evaluacion JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
