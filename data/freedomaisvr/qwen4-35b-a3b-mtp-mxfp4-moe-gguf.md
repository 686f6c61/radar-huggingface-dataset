# FreedomAISVR/Qwen4-35B-A3B-MTP-MXFP4-MOE-GGUF

## Resumen

Qwen4-35B-A3B-MTP-MXFP4-MOE-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por FreedomAISVR y pensada para su uso con llama.cpp. El modelo base es un transformer hibrido con mezcla de expertos (MoE) que combina capas Gated DeltaNet y capas QSA, con 256 expertos y 8 activos por token, y una ventana de contexto que en esta publicacion se explota hasta 131.072 tokens. Su interes practico esta en que permite ejecutar un modelo MoE de gran tamano en tarjetas consumer de 16 GB mediante offload de expertos a RAM del sistema, con decodificacion especulativa MTP opcional.

El nombre comercial "35B-A3B" es enganoso: el modelo residente ronda los 57.000 millones de parametros, ya que a los 35B con 3B activos se suman unos 20.000 millones de parametros de embedding n-gram por capa (PLE) y unos 2.000 millones del cabezal MTP. El repo de safetensors declara 56.376.690.560 parametros reales. Esto explica que la cuantizacion ocupe 42,44 GB y no los ~20 GB que cabria esperar de un 35B-A3B convencional.

La ficha resulta relevante ahora porque documenta con mediciones reales el comportamiento en hardware modesto (RTX 5060 Ti de 16 GB), incluye vision mediante un proyector mmproj separado y detalla el uso de decodificacion especulativa MTP, que en el autor reporta una mejora de hasta 1,55x en decodificacion a profundidad de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` hibrida: 30 capas Gated DeltaNet + 10 capas QSA, `full_attention_interval = 4`, MoE con 256 expertos y 8 activos |
| Parametros totales | 56.376.690.560 (35B con 3B activos, mas ~20B de embedding n-gram PLE y ~2B de MTP) |
| Parametros activos | 3B (aproximado, segun nomenclatura del modelo base) |
| Longitud de contexto | 131.072 tokens (configuracion medida en la model card) |
| Tipos de cuantizacion | MXFP4_MOE (expertos en MXFP4 E2M1 con escala E8M0 cada 32 valores; resto Q8_0; normas y sesgos F32; proyector de vision F16) |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida denominada `qwen4exp` en llama.cpp: 30 capas Gated DeltaNet (estado recurrente lineal) combinadas con 10 capas QSA de atencion, con un intervalo de atencion completa de 4. La capa MoE contiene 256 expertos con 8 activos por token, lo que reduce el coste computacional por token a costa de un mayor footprint de memoria. Incluye ademas un cabezal de prediccion multi-token (MTP) para decodificacion especulativa y una tabla de embedding por capa (PLE, `per_layer_token_embd.weight`) de 20.480 millones de parametros almacenada en Q8_0.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La cuantizacion de FreedomAISVR se genero en un solo paso a partir de un intermedio Q8_0, con 912 tensores en total: 123 en MXFP4 (los tres tensores `ffn_{up,gate,down}_exps` de cada una de las 41 capas de expertos), 453 en Q8_0, 335 en F32 y 1 en F16. El resultado son 6,0207 bits por peso frente a los 8,5097 del origen.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de hasta 131.072 tokens.
- Razonamiento y respuesta a instrucciones en ingles y chino.
- Procesamiento de imagenes mediante el proyector de vision separado (`mmproj-qwen4-35b-a3b-f16.gguf`, arquitectura `clip`, proyector `qwen3vl_merger`, 27 bloques de vision).
- Decodificacion especulativa mediante cabezal MTP (multi-token prediction), con aceptacion medida de hasta 0,725 y longitud media aceptada de 3,17 tokens.
- Soporte de plantillas de chat mediante `--jinja` en llama.cpp.
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente conversacional de contexto largo en local: con 131.072 tokens de ventana puede mantener conversaciones o resumir documentos extensos sin truncar, aunque la decodificacion cae a ~30 t/s a maxima profundidad en una GPU de 16 GB.
- Analisis de documentos con imagenes: el proyector mmproj permite pasar capturas, diagramas o paginas escaneadas junto al texto, util para extraccion de informacion en flujos internos sin enviar datos a la nube.
- Despliegue en estaciones de trabajo con GPU consumer: el esquema de offload de expertos (`-ncmoe`) permite servir el modelo en una RTX 5060 Ti de 16 GB con ~30 t/s de decodificacion, suficiente para uso individual o equipos pequenos.
- Prototipado de agentes con contexto extenso: la ventana de 128K y el soporte de plantillas Jinja facilitan iterar sobre prompts de sistema largos y memorias de conversacion, aunque el soporte de tool calling no esta documentado.
- Generacion asistida en chino e ingles: el modelo cubre ambos idiomas de forma nativa, adecuado para equipos bilingues o productos dirigidos a esos mercados.
- Evaluacion comparativa de cuantizaciones MoE: el repo documenta barridos de `-ncmoe`, BPW y aceptacion MTP, lo que lo convierte en una referencia practica para medir el equilibrio entre VRAM, velocidad y calidad en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card si incluye mediciones de rendimiento de inferencia en RTX 5060 Ti de 16 GB con Ryzen 7 5700X y 64 GB DDR4-3800, con `-fa on`, KV cache q8_0 y `-np 1`:

| Configuracion (`-ncmoe`) | Prefill pp512 | Decode tg128 | VRAM usada |
|---|---|---|---|
| 36 | 392,71 t/s | 18,40 t/s | no disponible |
| 30 | 533,30 t/s | 24,55 t/s | no disponible |
| 26 | 623,04 t/s | 28,16 t/s | no disponible |
| 24 | 647,83 t/s | 28,96 t/s | no disponible |
| 20 | 697,83 t/s | 30,50 t/s | 15.225 MiB |
| 16 | 750,86 t/s | 32,38 t/s | 16.013 MiB (sin margen para servir) |

A profundidad de 74K tokens con `-ncmoe 22` y cabezal MTP actualizado:

| Configuracion | Decode | Prefill | Aceptacion de borrador |
|---|---|---|---|
| Sin MTP | 34,08 t/s | 560 t/s | no aplica |
| Con MTP (`--spec-draft-n-max 3`) | 52,70 t/s | 539 t/s | 0,725 (150/207), longitud media 3,17 |

La decodificacion cae de ~45 t/s en contexto corto a ~34 t/s a 74K y ~30,5 t/s a 128K sin especulacion, por el coste del KV cache q8_0 a maxima profundidad.

## Requisitos de hardware

- VRAM estimada: 42,44 GB para el modelo completo en disco; en inferencia, con offload de expertos, se puede servir desde 16 GB de VRAM mas RAM del sistema.
- GPU recomendadas: RTX 5060 Ti 16 GB funciona con `-ncmoe 20` (sin MTP) o `-ncmoe 22` (con MTP); 24 GB o mas ofrece mejor equilibrio entre expertos residentes y ancho de banda de RAM; 48 GB o memoria unificada permite mantener todo residente.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o superiores con offload de expertos a RAM. Por debajo de `-ncmoe 20` no queda margen para un escritorio; `-ncmoe 12` provoco un crash segun el autor.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-bench`); requiere el fichero GGUF principal mas el proyector `mmproj` para vision y, opcionalmente, el cabezal MTP separado.
- Latencia y throughput: ~30,5 t/s de decodificacion a 128K con `-ncmoe 20` en RTX 5060 Ti; ~52,7 t/s a 74K con MTP actualizado; prefill de 697,83 t/s a 512 tokens en la misma configuracion.
- Presupuesto adicional de VRAM: ~2,5 GB si se carga el cabezal MTP separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-MTP-MXFP4-MOE-GGUF (este) | 56,4B totales, 3B activos | 131.072 | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales, 3B activos | no disponible en la informacion proporcionada | Apache-2.0 | safetensors en Hugging Face |
| Qwen4-35B-A3B Q8_0 (intermedio de cuantizacion) | 56,4B totales | no disponible | Apache-2.0 | GGUF |
| unsloth/Qwen4-35B-A3B-GGUF (cabezal MTP) | 2,0B (solo cabezal) | no aplica | Apache-2.0 | GGUF |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El nombre "35B" no refleja el tamano real: el modelo residente ronda los 57B por el embedding PLE y el cabezal MTP, lo que duplica el peso en disco y memoria frente a un 35B-A3B convencional.
- El cabezal MTP incluido en este fichero es la version previa al 7 de diciembre de 2026; el autor mide una aceptacion de 0,385 frente a 0,725 del cabezal actualizado, por lo que el MTP integrado no aporta beneficio practico. Se recomienda cargar el cabezal actualizado como fichero separado.
- La cuantizacion se genero en un solo paso desde un intermedio Q8_0, lo que puede introducir perdida adicional de calidad frente a una cuantizacion directa desde bf16.
- Solo los tensores de expertos estan en 4 bits; los 453 tensores Q8_0 concentran buena parte del tamano, por lo que no es un fichero nativo para 16 GB.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en pipelines de agentes que dependan de esas capacidades.
- Riesgo de alucinacion y sesgos: no se aporta informacion especifica en la model card.
- El rendimiento depende fuertemente de la profundidad de contexto: la decodificacion cae de ~45 t/s a contexto corto hasta ~30,5 t/s a 128K sin especulacion.
- El ajuste de `-ncmoe` es especifico de cada GPU; valores demasiado bajos provocan falta de VRAM o cierres inesperados.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FreedomAISVR/Qwen4-35B-A3B-MTP-MXFP4-MOE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cabezal MTP actualizado: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Perfil del autor: https://huggingface.co/FreedomAISVR
- llama.cpp: https://github.com/ggml-org/llama.cpp
