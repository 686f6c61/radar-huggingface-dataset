# litert-community/Gemma3-1B-IT-Tensor-G4-NPU

## Resumen

Gemma3-1B-IT-Tensor-G4-NPU es una variante cuantizada y reempaquetada de `google/gemma-3-1b-it`, preparada por la comunidad `litert-community` para ejecutarse en la NPU Google Tensor Edge TPU de los smartphones Pixel. El modelo se distribuye como bundles `.litertlm` (formato de LiteRT-LM) con compilación AOT (ahead-of-time) específica por generación de SoC, lo que permite inferencia completamente en dispositivo sin depender de la nube.

La relevancia de esta ficha radica en que demuestra el estado actual de la inferencia local en hardware móvil: un transformer de 26 capas con cuantización int4 en pesos, activaciones en float16 y caché KV en int8 (`w4a16_int8kv`), con una ventana de contexto de 4096 tokens embebida en el bundle. El modelo está pensado para aplicaciones de chat en el dispositivo y no para servidores, por lo que sus requisitos de hardware son radicalmente distintos a los de un modelo de datacenter.

Se trata de un build comunitario, no de una publicación oficial de Google, y su acceso está sujeto a la licencia Gemma con aceptación previa de los términos de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 3, 26 capas |
| Parametros totales | 1B (modelo base `google/gemma-3-1b-it`) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (KV cache embebida) |
| Tipos de cuantizacion | int4 en pesos, activaciones float16, KV cache int8 (`w4a16_int8kv`) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Gemma (acceso restringido, requiere aceptar los Gemma Terms of Use) |
| Formato de pesos | `.litertlm` v1 (bundle LiteRT-LM con compilacion AOT para NPU Tensor) |

## Arquitectura y entrenamiento

El modelo deriva de `google/gemma-3-1b-it`, un transformer denso de 26 capas y aproximadamente 1000 millones de parametros. La variante publicada aqui no modifica la arquitectura del modelo base, sino que aplica un proceso de cuantizacion y reempaquetado orientado a la NPU Google Tensor Edge TPU: pesos en int4, activaciones en float16 y caché KV en int8. El checkpoint de partida es `google/gemma-3-1b-it-qat-int4-unquantized`, es decir, el checkpoint QAT (quantization-aware training) de Google, lo que indica que la cuantizacion int4 se beneficia de un entrenamiento previo consciente de la cuantizacion.

La innovacion tecnica destacable es la compilacion AOT por generacion de SoC (Tensor G3, G4, G5 y G6), con un programa compilado especifico para cada chip. Segun la model card, los builds de G3 y G4 compilan al mismo programa (difieren solo en un campo de tipo de dispositivo y su hash), mientras que G5 y G6 requieren compilaciones propias por optimizaciones de doble cluster ausentes en G4. La cuantizacion int4 en G6 se logro con quantizacion de pesos mejorada (block Hadamard + GPTQ con recorte OCTAV), activaciones en float y cambios en el grafo. Los detalles del proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no se detallan en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion en modo chat, con plantilla de chat embebida en el bundle.
- Razonamiento y respuesta a instrucciones heredados del modelo base Gemma 3 1B-IT.
- Inferencia completamente en dispositivo sobre la NPU Google Tensor, sin conexion a red.
- Ejecucion con contexto de 4096 tokens mediante KV cache embebida y prefill de 128 tokens.
- Compatibilidad con LiteRT-LM y con Edge Gallery 1.0.25 en los dispositivos verificados.
- Soporte de cuantizacion int4 con activaciones float16, lo que reduce el tamano del bundle a entre 756 MB y 1.06 GB segun la generacion de SoC.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, agentes y vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes de chat offline en Pixel: el modelo se carga en la NPU del telefono y responde conversaciones multi-turno con hasta 4096 tokens de contexto, sin enviar datos a la nube, lo que resulta adecuado para privacidad y uso en movilidad.
- Autocompletado y redaccion en aplicaciones de notas o correo: con 1B de parametros y cuantizacion int4, la latencia es compatible con sugerencias en tiempo real dentro de apps nativas que integren el runtime de LiteRT-LM.
- Clasificacion y resumen de texto en el dispositivo: tareas de procesamiento de documentos cortos o mensajes que no requieren un modelo grande y se benefician de la ejecucion local.
- Prototipado de aplicaciones de IA on-device: desarrolladores que quieran validar flujos de chat en Pixel 9 o Pixel 11 antes de escalar a modelos mayores, usando el bundle `.litertlm` directamente con LiteRT-LM.
- Investigacion sobre cuantizacion y compilacion AOT para NPU: el repositorio incluye la receta (`RECIPE_W4A16_INT8KV.md`) y herramientas (`tools/litertlm_npu_meta.py`), lo que lo convierte en una referencia practica para estudiar el pipeline de cuantizacion int4 + KV cache int8 sobre Edge TPU.
- Integracion en apps de accesibilidad o asistencia en tiempo real: la inferencia local con 4096 tokens de contexto permite mantener el estado de una conversacion sin depender de conectividad.
- Evaluacion comparativa de generaciones de SoC: los bundles G3, G4, G5 y G6 permiten medir rendimiento y compatibilidad entre generaciones de Tensor en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye metricas de MMLU, HumanEval, GSM8K ni similares. Solo se mencionan datos operativos de terceros en el aviso del repositorio (por ejemplo, 31 tok/s para LFM2.5-8B en un Pixel 11 Pro XL con un runtime distinto), que no corresponden a este modelo y no deben atribuirse a Gemma3-1B-IT-Tensor-G4-NPU.

## Requisitos de hardware

- VRAM/RAM estimada: el bundle ocupa 756 MB en G3 y G4, 1.04 GB en G5 y 1.06 GB en G6; la memoria de trabajo adicional depende del runtime y de la KV cache int8 de 4096 tokens.
- Hardware objetivo: NPU Google Tensor Edge TPU de Pixel 8 (G3), Pixel 9 (G4), Pixel 10 (G5) y Pixel 11 (G6).
- No cabe en GPU consumer ni en GPU de datacenter: el formato `.litertlm` con compilacion AOT esta destinado exclusivamente a la NPU Tensor; no se distribuyen pesos en safetensors ni GGUF para ejecucion en CUDA.
- Opciones de despliegue: LiteRT-LM (requiere el runtime `libLiteRtDispatch_GoogleTensor.so` incluido en la app) y Edge Gallery 1.0.25. El repositorio comunitario `pixel-tensor-npu` ofrece un backend NPU para llama.cpp y motores propios que evitan LiteRT.
- Estado de verificacion: G6 verificado en Pixel 11 Pro XL; G4 verificado en Pixel 9 Pro XL; G3 probado en Tensor G4 con salida identica al build G4, pendiente de prueba en Pixel 8; G5 compila al 100 % en NPU pero no se ha ejecutado aun en Pixel 10.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card advierte que builds anteriores con LiteRT-LM 0.20 o superior podian caer a 0.1 tok/s en Edge Gallery 1.0.25 por la desactivacion automatica de la actualizacion rapida de KV cache; los archivos nuevos corrigen ese ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma3-1B-IT-Tensor-G4-NPU | 1B | 4096 | `.litertlm` (AOT NPU Tensor) | Gemma | Hugging Face, acceso con gate |
| `google/gemma-3-1b-it` | 1B | No disponible en esta ficha | Safetensors (modelo base) | Gemma | Hugging Face |
| `google/gemma-3-1b-it-qat-int4-unquantized` | 1B | No disponible en esta ficha | Safetensors (QAT int4) | Gemma | Hugging Face |

La comparativa se limita al ecosistema Gemma 3 1B porque la informacion proporcionada no incluye datos de modelos alternativos de otros autores. Frente al modelo base, la variante Tensor NPU sacrifica portabilidad (solo corre en NPU Tensor) a cambio de compilacion AOT y cuantizacion int4 optimizada para movil.

## Limitaciones y advertencias

- Build comunitario, no oficial de Google: mantenido por @xThr45hx, sin afiliacion ni respaldo de Google.
- Licencia Gemma con acceso restringido: es necesario iniciar sesion en Hugging Face y aceptar los Gemma Terms of Use; las restricciones de uso comercial son las de dicha licencia.
- Dependencia de hardware especifico: solo funciona en NPU Google Tensor con el runtime `libLiteRtDispatch_GoogleTensor.so`; no es ejecutable en GPU ni CPU convencionales con este formato.
- Compatibilidad cruzada limitada: G3 y G4 comparten programa, pero G5 y G6 requieren compilaciones propias; los DGC de generaciones nuevas solo son parcialmente cargables en hardware anterior.
- Estado de verificacion desigual: G3 no se ha probado aun en Pixel 8 y G5 no se ha ejecutado en Pixel 10; el autor solicita pruebas de la comunidad.
- Riesgo de alucinacion: inherente a un modelo de 1B de parametros; no hay evaluaciones publicadas en la informacion disponible que cuantifiquen este riesgo.
- Contexto limitado a 4096 tokens, adecuado para chat corto pero insuficiente para documentos largos o razonamiento multi-paso extenso.
- Idiomas soportados no documentados en la informacion proporcionada.
- Versiones antiguas del bundle presentan problemas de rendimiento con LiteRT-LM 0.20 o superior; es necesario descargar los archivos nuevos o parchear los antiguos con `tools/litertlm_npu_meta.py`.
- El repositorio ocupa 11.3 GB en total porque incluye los cuatro bundles y las releases anteriores en `past_releases/`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/Gemma3-1B-IT-Tensor-G4-NPU
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Checkpoint QAT de partida: https://huggingface.co/google/gemma-3-1b-it-qat-int4-unquantized
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Runtime comunitario pixel-tensor-npu: https://github.com/xThr45hx-npu/pixel-tensor-npu
- Discusion sobre el build G3 en Pixel 8 Pro: https://huggingface.co/litert-community/Gemma3-1B-IT-Tensor-NPU/discussions/2
- Receta de cuantizacion: `RECIPE_W4A16_INT8KV.md` (en el repositorio)
- Herramienta de parcheo: `tools/litertlm_npu_meta.py` (en el repositorio)
