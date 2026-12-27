# kingjones777/GLiDE-27B-ROCmFP4-STRIX-GGUF

## Resumen

GLiDE-27B-ROCmFP4-STRIX-GGUF es una cuantizacion GGUF de 4 bits del modelo fastino/GLiDE-27B, publicado por kingjones777 y optimizado especificamente para AMD Strix Halo (gfx1151, Ryzen AI Max+ 395). El modelo base es un transformer de 27B de parametros derivado de Qwen3.8-27B, orientado a toma de decisiones mediante una cabeza de lectura de 255 vias en un unico forward pass. Esta version cuantizada conserva unicamente el backbone de texto: excluye el codificador visual y la cabeza de decision del repositorio original.

La cuantizacion emplea el formato ROCmFP4 (tipos ggml 100-106), un esquema de 4 bits disenado para GPUs AMD con 4,25-4,5 bits por peso, ponderado mediante matriz de importancia (imatrix) generada con 531 fragmentos de 512 tokens de texto de calibracion agentico. El archivo ocupa 14,07 GB con una media de 4,39 bits por peso, lo que permite ejecutar el modelo en dispositivos con memoria unificada como Strix Halo. Requiere un runtime que soporte ROCmFP4 (llama.cpp estandar rechaza estos tipos de tensor).

Su relevancia actual radica en que habilita la inferencia de un modelo de 27B en hardware AMD de consumo con memoria unificada, empleando rutas de prefill native int4 y decodificacion especulativa con el drafter Qwen3.8-27B-DFlash2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (qwen35) con capas recurrentes y de atencion; 64 bloques, vocabulario 248320, embeddings tied |
| Parametros totales | 25.624.600.064 (~25,6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262144 nativo en GGUF; el ejemplo de despliegue usa 131072 |
| Tipos de cuantizacion | ROCmFP4 (4,25-4,5 bits por peso), Q6_K para embedding de entrada, FP32 para capas recurrentes y normas |
| Idiomas soportados | No disponible |
| Licencia | fastino-community (license: other) |
| Formato de pesos | GGUF (tipos ggml 100-106, 101, 353 F32 y 1 Q6_K); archivos de ruta .a4w y .a4r |
| Bits por peso medio | 4,39 BPW (14,07 GB) |
| Tamano del repositorio | 25,6 GB (incluye archivos de ruta de prefill) |

## Arquitectura y entrenamiento

El modelo base GLiDE-27B deriva de Qwen3.8-27B y se describe como un modelo de decision con una cabeza de lectura de 255 vias que puntua preguntas tipadas en un unico forward pass. La version GGUF conserva el transformer de texto (64 bloques, vocabulario de 248320 tokens, embeddings tied sin `output.weight`). Los tensores visuales y la lectura de 255 vias del repositorio original no se incluyeron en el GGUF. No contiene tensores nextn ni MTP.

La cuantizacion se realizo con `llama-quantize` usando una matriz de importancia calculada sobre un Q8_0 de GLiDE (531 fragmentos x 512 tokens de texto agentico de calibracion, 496 entradas de imatrix). El proceso convirtio 850 tensores desde un GGUF BF16 de 48880 MiB (16,00 BPW) a 13421,67 MiB (4,39 BPW) en 188,5 segundos. Se generaron dos archivos de ruta de prefill Super ROC en int4 (`.a4w` para `ffn_gate, ffn_up, attn_gate, attn_q, attn_qkv` y `.a4r` rotado para `ffn_down`), redondeados desde los pesos BF16 del modelo. No se ha publicado informacion sobre datos de entrenamiento originales, RLHF/DPO ni innovaciones de entrenamiento del modelo base.

## Capacidades

- Generacion de texto autoregresiva como servidor next-token del backbone de texto.
- El modelo base es un modelo de decision con lectura de 255 vias, pero esta version GGUF no expone la API de decision nativa.
- Soporte de decodificacion especulativa mediante el drafter Qwen3.8-27B-DFlash2 (`--speculative dflash2`).
- Prompt lookup habilitado en la configuracion de servidor de ejemplo.
- Modo pensamiento (think) desactivable mediante flag; la configuracion recomienda `--think off`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes multi-paso: no documentadas para esta version cuantizada.

## Casos de uso

- Despliegue local en Ryzen AI Max+ 395 (Strix Halo): el archivo de 14,07 GB cabe en la memoria unificada del chip y aprovecha ROCmFP4 y las rutas de prefill int4 para inferencia en hardware AMD de consumo.
- Generacion en contexto largo: la ventana nativa de 262144 tokens permite procesar documentos extensos o conversaciones de multiples turnos con contexto amplio (el ejemplo usa 131072).
- Servidor de next-token como componente de un pipeline mas amplio: al ser el backbone de texto de un modelo de decision, puede servir como generador en arquitecturas que combinen generacion y clasificacion.
- Investigacion de cuantizacion en hardware AMD: sirve como referencia reproducible de cuantizacion ROCmFP4 con imatrix en un modelo de 27B, con trazabilidad completa de sha256 y receta de construccion.
- Evaluacion comparativa de formatos int4 en AMD: los archivos de ruta int4 permiten medir la degradacion de perplexity (frente al Q8_0 de referencia) y el impacto en velocidad de prefill.
- Prototipado con decodificacion especulativa: uso del drafter DFlash2 junto al modelo principal para acelerar la generacion en entornos locales.
- Despliegue en GPUs RDNA 3, RDNA 3.5 y RDNA 4 (preview): el build AMD Preview 1 amplia la ejecucion a otras arquitecturas AMD, con posible offload parcial de capas a memoria del sistema.

## Benchmarks y rendimiento

La unica metrica publicada es la perplexity (PPL) con `qwen35_ppl` de Super ROC sobre texto reservado, contexto 4096, 5 fragmentos y 10235 tokens puntuados (corpus sha256 `167d6b72...`). El autor advierte que la cabeza nativa de GLiDE es una lectura de decision de 255 vias, no un `lm_head` generativo, por lo que la PPL absoluta es elevada; la cifra util es la ratio frente al Q8_0 del propio archivo. En la informacion proporcionada la tabla de PPL aparece truncada, por lo que no se dispone del valor numerico final.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14,07 GB para el GGUF principal; los archivos de ruta opcionales suman ~11,5 GB adicionales (8,64 GB `.a4w` y 2,88 GB `.a4r`) si se cargan completos.
- GPU objetivo: Strix Halo (Ryzen AI Max+ 395, gfx1151), donde se midieron las velocidades.
- GPUs AMD adicionales en preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- Offload a memoria del sistema: posible en GPUs con menos memoria que el modelo, a menor velocidad.
- Despliegue: runtime Super ROC (`superroc serve llm`); el llama.cpp estandar rechaza los tipos de tensor ROCmFP4 (ggml 100-106).
- Dependencias: ROCm 7.2.4 con `LD_LIBRARY_PATH` apuntando a sus librerias.
- Decodificacion especulativa: drafter Qwen3.8-27B-DFlash2-Q4_K_M.gguf (repositorio externo z-lab).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| GLiDE-27B-ROCmFP4-STRIX-GGUF | 25,6B | 262144 | ROCmFP4 4,39 BPW (14,07 GB) | fastino-community | AMD Strix Halo (gfx1151) |
| fastino/GLiDE-27B (original) | 25,6B | no disponible | BF16 safetensors | fastino-community | GPU generica |
| Qwen3.8-27B-DFlash2-GGUF (drafter) | no disponible | no disponible | Q4_K_M | no disponible | GPU generica / AMD |
| Qwen3.8-27B STRIX (referencia del autor) | no disponible | no disponible | ROCmFP4 STRIX | no disponible | AMD Strix Halo |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un runtime que cargue los tipos ggml 100-106 (ROCmFP4); llama.cpp estandar no es compatible.
- Los archivos de ruta `.a4w` y `.a4r` solo son validos para este GGUF concreto: el motor comprueba numero de capas y anchura, pero usarlos con otro archivo de 27B carga y produce respuestas incorrectas.
- No incluye el codificador visual ni la cabeza de decision de 255 vias del repositorio original; no expone la API de decision nativa de GLiDE.
- No contiene tensores nextn/MTP; la aceleracion depende del drafter DFlash2 externo.
- La PPL absoluta es elevada por la naturaleza del modelo (sin `lm_head` generativo); comparar solo contra el Q8_0 del propio archivo.
- Las velocidades en GPUs AMD distintas de Strix Halo no estan publicadas (build en preview).
- Licencia fastino-community: revisar los terminos en el enlace de licencia antes de uso comercial.
- Idiomas soportados no documentados.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplican como en cualquier modelo generativo de 27B.
- Configuracion recomendada: thinking off, presence penalty 0.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/GLiDE-27B-ROCmFP4-STRIX-GGUF
- Modelo base: https://huggingface.co/fastino/GLiDE-27B
- Licencia: https://huggingface.co/fastino/GLiDE-27B/blob/main/LICENSE
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2-GGUF
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issues Super ROC: https://github.com/kingjones30/superroc/issues/4
