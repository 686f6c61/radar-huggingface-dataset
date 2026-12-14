# aktor-lab/Qwen4-35B-A3B-FITQ-4.00bpw

## Resumen

Qwen4-35B-A3B-FITQ-4.00bpw es una cuantizacion de 4 bits por peso (4.00 bpw) del modelo Qwen4-35B-A3B de Alibaba, realizada por el laboratorio aktor-lab mediante su formato propietario FITQ (trellis) y servida a traves del motor TensorFold. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parametros totales y 3 mil millones activos por token, disenado para generacion de texto, conversacion y razonamiento. Esta version cuantizada reduce el peso de los pesos a aproximadamente 39,96 GB en un unico fichero `model.fitq`, lo que permite ejecutarlo en GPUs de consumo con 24 GB o 32 GB de VRAM mediante tecnicas de offload de expertos.

La relevancia de esta ficha radica en que combina un modelo MoE de gran tamano con una cuantizacion agresiva optimizada para la arquitectura NVIDIA Blackwell (sm_120 y sm_121), incluyendo soporte para RTX PRO 6000, RTX 50-series y DGX Spark. El autor reporta metricas de rendimiento muy especificas en prefill y decodificacion, asi como una calidad de cuantizacion medida mediante divergencia KL frente al modelo original en BF16. La licencia Apache-2.0 facilita su uso comercial, aunque las capacidades reales del modelo base (idiomas, contexto, benchmarks) no estan detalladas en la informacion proporcionada.

El modelo incluye una cabeza MTP (multi-token prediction) y esta pensado para emparejarse con un drafter DFlash2 de 6.00 bpw para decodificacion especulativa. La ficha se centra en lo que la model card y los metadatos permiten verificar, marcando explicitamente como "no disponible" todo aquello que no se documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), modelo base Qwen4-35B-A3B |
| Parametros totales | 35 mil millones (35B) |
| Parametros activos | 3 mil millones (3B) por token |
| Longitud de contexto | no disponible (la model card menciona retrieval a 128K, pero no se confirma como contexto maximo oficial) |
| Tipos de cuantizacion | FITQ (trellis) 4.00 bpw; existe una variante DFlash2-FITQ de 6.00 bpw como drafter |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.fitq` (formato propietario TensorFold), ficheros complementarios `config.json`, `tokenizer.json`, `chat_template.jinja`, `tokenizer_config.json` |
| Tamano del fichero de pesos | 39.960.516.608 bytes (39,96 GB) |
| SHA-256 del fichero | `1197886db8cc168643509cd2ab92762ff9b76936d09a872a943ed1a69244b796` |
| Libreria de inferencia | TensorFold (rama `qwen4-fitq`) |
| Hardware objetivo | NVIDIA Blackwell sm_120 (RTX PRO 6000, RTX 50-series) y sm_121 (DGX Spark) |
| Cabeza MTP | Incluida; el autor indica que sirve exactamente pero es mas lenta que la decodificacion plana en TensorFold |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token. Esta version cuantizada no reentrena el modelo: aplica una cuantizacion post-entrenamiento FITQ (trellis) a 4.00 bpw sobre los pesos originales en BF16. El formato FITQ organiza los pesos en bloques Hadamard de hasta 4.096 elementos (pack r4096) y ha sido validado por el motor TensorFold sin modificaciones. La model card indica que la version FITQ v1.0.3 (commit `1197886d`) reduce la divergencia KL emparejada en 84 documentos (202.089 tokens) a 0,021874, un 6,58% menos que el pack anterior `4067a980`, con un 95,33% de coincidencia top-1 y 63 cambios de HC. En 96 conversaciones, la KLD emparejada mejora un 10,00% frente a `4067a980` y un 35,50% frente a NVFP4 `85d2c8607e`.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card se centra en el proceso de cuantizacion y en las verificaciones de calidad (paridad exacta KL=0.0 en texto, HTTP 200 con `--vision`), no en el entrenamiento del modelo original. La innovacion tecnica destacable es el propio pipeline de cuantizacion FITQ y su integracion con TensorFold, incluyendo soporte de decodificacion especulativa mediante un drafter DFlash2 separado y una cabeza MTP incluida en el pack.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento y generacion de codigo: la model card reporta pruebas de decodificacion en cargas de trabajo de codigo (`code`), prosa (`prose`), conversacion (`conv`) y salida estructurada (`structured`).
- Salida estructurada: se menciona explicitamente una carga de trabajo `structured`, lo que sugiere soporte para formatos JSON o similares, aunque no se detalla el mecanismo.
- Capacidad de vision: la model card menciona verificaciones `--vision` con HTTP 200 y paridad byte a byte, lo que indica soporte de entrada de imagenes en el motor TensorFold.
- Decodificacion especulativa: compatible con el drafter `aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw`.
- Cabeza MTP (multi-token prediction) incluida en el pack.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan listados.

## Casos de uso

- Despliegue en GPUs de consumo con 24 GB o 32 GB: el pack de 39,96 GB y la tecnica de Cold-Expert Offload permiten ejecutar el modelo en tarjetas de 24 GB o 32 GB con al menos 32 GB de RAM de sistema, usando el preset `rtx-16gb-quality` en el caso de 16 GB. Es adecuado para prototipado local y pruebas de concepto sin acceso a clústeres.
- Inferencia de baja latencia en RTX PRO 6000 o DGX Spark: la model card reporta 26.230,1 tok/s en prefill de 4K y 24.730,3 tok/s en prefill de 32K en RTX PRO 6000, y retrieval a 128K en 5,27 s, lo que lo hace util para aplicaciones interactivas que requieren respuestas rapidas sobre documentos largos.
- Generacion de codigo en pipelines de desarrollo: las cargas de trabajo `code` alcanzan 523,0 tok/s en `df2_c1` y 1.535,8 tok/s a `c=8` con DF2 en la configuracion de referencia, adecuado para autocompletado o generacion de parches en herramientas de CI/CD.
- Procesamiento de documentos largos con retrieval: la prueba de retrieval a 128K con 6/6 aciertos exactos en 5,27 s sugiere uso en sistemas RAG sobre contratos, informes o documentacion tecnica.
- Atencion al cliente automatizada: el pipeline conversacional y el soporte multi-turno permiten construir asistentes que mantienen contexto, aunque la longitud oficial de contexto no esta confirmada.
- Analisis de imagenes en aplicaciones de vision: las verificaciones `--vision` con HTTP 200 y paridad byte a byte indican que el motor puede servir entradas de imagen, util para clasificacion o descripcion en entornos con GPU Blackwell.
- Servicio de inferencia por lotes en DGX Spark: con `DF2 c=8` se reportan 347,5 tok/s en prosa, 426,9 en codigo y 468,1 en estructurado, adecuado para procesamiento por lotes en un dispositivo de sobremesa.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de rendimiento del motor TensorFold sobre esta cuantizacion, no benchmarks academicos del modelo base (MMLU, HumanEval, GSM8K). Se presentan a continuacion las cifras reportadas por el autor.

| Metrica | Valor reportado | Condiciones |
|---|---|---|
| Prefill 4K | 26.230,1 tok/s | TensorFold `526fd92a`, RTX PRO 6000, 188 SMs, 600 W / 3.090 MHz, greedy T=0 |
| Prefill 32K | 24.730,3 tok/s | Mismas condiciones |
| Retrieval 128K | 5,27 s, 6/6 exactos | Mismas condiciones |
| Soak c=64 | 1.115,3 tok/s, 512/512, 0 errores | Mismas condiciones |
| Decodificacion `df2_c1` prosa | 307,2 tok/s (+3,63%) | RTX PRO 6000 |
| Decodificacion `df2_c1` codigo | 523,0 tok/s (+2,33%) | RTX PRO 6000 |
| Decodificacion `df2_c1` conversacion | 430,7 tok/s (+7,79%) | RTX PRO 6000 |
| Decodificacion `df2_c1` estructurado | 449,0 tok/s (+6,73%) | RTX PRO 6000 |
| Decodificacion `df2_c8` codigo | 1.535,8 tok/s | RTX PRO 6000 |
| DGX Spark `DF2 c=1` codigo | 121,2 tok/s (+9,10%) | DGX Spark, GPU a 2.200 MHz (no stock) |
| DGX Spark `DF2 c=8` estructurado | 468,1 tok/s | DGX Spark |
| KL Gate-1 (84 docs) | 0,021874 | FITQ v1.0.3 `1197886d`, 95,33% top-1 |
| KLD 96 conversaciones | -10,00% vs `4067a980`, -35,50% vs NVFP4 | FITQ v1.0.3 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 39,96 GB; el trunk de texto residente en tarjeta se admite con 17,01 GiB usando `--card-cap 96`. Con Cold-Expert Offload puede ejecutarse en tarjetas de 16 GB, 24 GB o 32 GB, requiriendo al menos 32 GB de RAM de sistema en el caso de 16 GB.
- GPUs recomendadas: NVIDIA RTX PRO 6000 (sm_120, 188 SMs), DGX Spark GB10 (sm_121), RTX 50-series (sm_120). El autor menciona RTX PRO 4500 y RTX 5090 en las verificaciones.
- Cabe en GPU de consumo: si, en tarjetas Blackwell de 24 GB o 32 GB, y en 16 GB con el preset `rtx-16gb-quality` y offload de expertos.
- Opciones de despliegue: el motor propietario TensorFold (rama `qwen4-fitq`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI; el formato `.fitq` es especifico de TensorFold.
- Latencia y throughput: ver la tabla de benchmarks. En DGX Spark las cifras se midieron con el reloj de GPU limitado a 2.200 MHz mediante `nvidia-smi -lgc 0,2200`, no con relojes de fabrica, por lo que no son directamente comparables con un equipo sin limitar.
- Nota sobre Windows: el release gate `3accfe344` incluye correcciones de build para Windows, pero el autor indica que las cifras de velocidad solo estan verificadas en Linux; en Windows solo se valido por compilacion cruzada y pruebas de host.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aktor-lab/Qwen4-35B-A3B-FITQ-4.00bpw | 35B totales, 3B activos | no disponible | FITQ 4.00 bpw | Apache-2.0 | Hugging Face, motor TensorFold |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales, 3B activos | no disponible | BF16 | Apache-2.0 (segun el modelo base) | Hugging Face |
| aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw | 35B totales, 3B activos | no disponible | FITQ 6.00 bpw (drafter) | Apache-2.0 | Hugging Face, motor TensorFold |

La comparativa con modelos de otros laboratorios (por ejemplo, alternativas MoE de 30-40B) no esta disponible en la informacion proporcionada. El modelo base Qwen4-35B-A3B y el drafter DFlash2 son las referencias directas; el primero ofrece pesos en BF16 sin cuantizar y el segundo esta pensado para decodificacion especulativa, no como modelo autonomo.

## Limitaciones y advertencias

- La cuantizacion a 4.00 bpw introduce perdida de calidad frente al BF16: la model card reporta KL de 0,021874 en 84 documentos y un 95,33% de coincidencia top-1, lo que implica que aproximadamente un 4,7% de las predicciones top-1 difieren del modelo original.
- El formato `.fitq` es propietario y solo lo sirve el motor TensorFold; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- El rendimiento esta optimizado para NVIDIA Blackwell (sm_120 y sm_121); en otras arquitecturas (Ampere, Hopper, AMD) no se documenta soporte ni rendimiento.
- Las cifras de DGX Spark se obtuvieron con el reloj de GPU limitado a 2.200 MHz, no con relojes de fabrica, por lo que no representan el rendimiento por defecto del dispositivo.
- Las cifras de velocidad en Windows no estan verificadas; solo se valido la compilacion cruzada y las pruebas de host.
- La cabeza MTP incluida es mas lenta que la decodificacion plana en TensorFold; el autor recomienda usar el drafter DFlash2 en su lugar.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion del modelo base; estos aspectos deben evaluarse con el modelo original Qwen4-35B-A3B.
- La licencia Apache-2.0 permite uso comercial, pero el motor TensorFold y el formato FITQ tienen su propia licencia y condiciones que deben revisarse por separado.
- La longitud de contexto oficial no esta confirmada; las pruebas de retrieval a 128K no implican que el modelo soporte 128K de contexto en todas las tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-4.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw
- Repositorio de recetas y recibos: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ
- Motor TensorFold (rama qwen4-fitq): https://github.com/aktor-lab/TensorFold/tree/qwen4-fitq
- Perfil del autor en Hugging Face: https://huggingface.co/aktor-lab
- Recibo de refresh FITQ v1.0.3: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/fitq-4p00-1197886d-refresh-20261211/README.md
- Recibo del release gate `3accfe344`: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/blackwell-fitq-windows-suffix-3accfe344-20261212/README.md
- Perfil de Lasse en X: https://x.com/lasse_ai
- Perfil de Niklas Lenz en X: https://x.com/niklaslenz_ai
