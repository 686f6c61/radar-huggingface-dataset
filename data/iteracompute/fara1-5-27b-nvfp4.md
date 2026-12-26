# IteraCompute/Fara1.5-27B-NVFP4

## Resumen

Fara1.5-27B-NVFP4 es la cuantizacion NVFP4 (W4A16, formato `compressed-tensors`) del modelo multimodal `microsoft/Fara1.5-27B`, un agente de computer-use y GUI de 27B con una ventana de contexto de 262.144 tokens. La ha publicado IteraCompute el 23 de diciembre de 2026 y reduce el peso original en BF16 de 50,96 GiB a 18,39 GiB (un 63,9 % menos), lo que permite ejecutar el modelo completo en una unica GPU de 24 GB (RTX 4090 o L4) o de 32 GB (RTX 5090 o Blackwell) manteniendo un SQNR medio de reconstruccion de 20,461 dB.

La relevancia practica esta en que Fara1.5-27B esta disenado para tareas de control de escritorio y navegador a partir de capturas de pantalla, una carga de trabajo que hasta ahora exigia GPUs de 80 GB. Esta variante conserva en BF16 nativo el codificador de vision completo (27 bloques), los estados recurrentes Gated DeltaNet, los embeddings de 248K tokens, el `lm_head` y las LayerNorms, de modo que solo se cuantizan las 400 matrices lineales del decodificador. La licencia MIT del modelo base se mantiene y el formato es compatible con los kernels Marlin de vLLM en Ampere, Ada, Hopper y Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (`qwen3_5`): decodificador hibrido de 64 capas (48 Gated DeltaNet + 16 Full-Attention) con codificador de vision GUI de 27 bloques |
| Parametros totales | 27B (segun denominacion del modelo base; recuento de parametros sin verificar) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens maximos; el ejemplo de despliegue de vLLM usa `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 W4A16 de dos niveles (E2M1, grupo 16, escala de bloque FP8 E4M3 y escala global FP32); el resto de tensores en BF16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (`compressed-tensors`, `nvfp4-pack-quantized`); 5 shards, 19,74 GB (18,39 GiB) |

## Arquitectura y entrenamiento

El modelo base combina un codificador de vision de alta resolucion de 27 bloques (`hidden=1152`, `patch_size=16`, `out_hidden_size=5120`) con un decodificador hibrido de 64 capas: 48 capas Gated DeltaNet (recurrencia lineal con puertas) y 16 capas de atencion completa, con `hidden_size=5120` e `intermediate_size=17408`. Esta mezcla de atencion lineal y atencion completa es lo que le permite sostener trayectorias multi-paso de GUI sin deriva, algo critico cuando el agente encadena decenas de acciones sobre capturas de pantalla.

El trabajo de IteraCompute es exclusivamente de cuantizacion: las 400 matrices lineales del decodificador (12,74 GiB empaquetados) se convierten a NVFP4, mientras que 5,64 GiB se mantienen en BF16 (codificador de vision `model.visual.*`, puertas y estados DeltaNet `A_log`, `dt_bias`, `conv1d`, `in_proj_a`, `in_proj_b`, `embed_tokens` de 248K, `lm_head`, QK-norms y LayerNorms). Todos los bloques cuantizados dividen exactamente por 16 y 32, sin relleno. No hay informacion disponible sobre los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO; el autor no publica detalles al respecto y tampoco se han declarado resultados de benchmarks.

## Capacidades

- Entrada multimodal imagen-texto: interpreta capturas de pantalla de escritorio y navegador para localizar elementos de interfaz, iconos y coordenadas precisas.
- Agentes de computer-use (CUA): planificacion y ejecucion de acciones de raton y teclado en tareas multi-paso.
- Generacion de texto y razonamiento conversacional multi-turno con rol de asistente.
- Ventana de contexto de 262.144 tokens para trayectorias e historiales de interaccion largos.
- Soporte multilingue limitado a ingles y chino.
- Cuantizacion NVFP4 con kernels Marlin, lo que habilita inferencia W4A16 en vLLM.
- No hay evidencia disponible de tool calling o function calling nativo, modo thinking ni capacidades de audio en la informacion proporcionada.

## Casos de uso

- Automatizacion de escritorio (RPA): el modelo recibe capturas de pantalla y devuelve coordenadas y acciones sobre ventanas y controles; el codificador de vision en BF16 conserva la precision de los cuadros delimitadores de la interfaz.
- Agentes de navegador para tareas web: rellenar formularios, extraer datos y navegar por menus gracias a la ventana de 262.144 tokens, que permite encadenar decenas de pasos sin truncar el historial de capturas y acciones.
- Pruebas E2E asistidas por modelo: cada paso de un flujo de aplicacion se genera y verifica contra la captura actual, con la traza completa almacenada en el contexto.
- Despliegue en infraestructura modesta: al caber en 24 GB, se puede servir en una L4 o RTX 4090 para prototipos internos de agentes GUI sin acceso a GPUs de 80 GB.
- Evaluacion de tareas de computer-use en investigacion: permite reproducir experimentos de agentes de escritorio con licencia MIT y pesos abiertos en una sola GPU.
- Asistencia interactiva en escritorio (copiloto visual): integrado en un harness de escritorio, el modelo sugiere el siguiente clic o campo a rellenar en funcion de la pantalla, con conversacion multi-turno.
- Generacion de descripciones de interfaz para accesibilidad: dado un screenshot, produce texto en ingles o chino describiendo los elementos visibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo declarado por el autor es la fidelidad de cuantizacion.

| Metrica | Valor |
|---|---|
| SQNR medio de reconstruccion de pesos | 20,461 dB (minimo 20,43 dB, RMSE equivalente 9,48 %), medido sobre 1.984 tensores de salida frente a `microsoft/Fara1.5-27B@299c8406` |
| Tamano del artefacto | 18,39 GiB (19,74 GB, 5 shards), frente a 50,96 GiB (54,71 GB, 10 shards) en BF16: -63,9 % |
| Matrices cuantizadas | 400 matrices lineales del decodificador (12,74 GiB empaquetados) sobre 64 capas |
| Tensores mantenidos en BF16 | 5,64 GiB |
| Auditoria | Verificada mediante `SHA256SUMS`, sin `NaN` ni `Inf` |

## Requisitos de hardware

- VRAM estimada: el artefacto de pesos ocupa 18,39 GiB; con overhead de inferencia y cache KV, la GPU objetivo minima es de 24 GB.
- GPUs recomendadas: 1x RTX 4090 o L4 (24 GB); 1x RTX 5090 o Blackwell (32 GB). El modelo base en BF16 requiere 1x H100 o A100 de 80 GB.
- Compatibilidad con GPU de consumo: si, en RTX 4090 (24 GB) y RTX 5090 (32 GB) mediante kernels Marlin.
- Opciones de despliegue: vLLM (`vllm>=0.8.5`, `transformers>=4.51.0`, `compressed-tensors`) con `--dtype bfloat16 --max-model-len 32768 --gpu-memory-utilization 0.92`; inferencia directa con `AutoModelForImageTextToText` y `AutoProcessor` de Transformers.
- Latencia y throughput: no disponible en la informacion proporcionada. El repositorio incluye un notebook de reproduccion en Colab y un grafico de telemetria de VRAM y SQNR, pero sin cifras publicadas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Fara1.5-27B-NVFP4 | 27B | 262.144 | NVFP4 W4A16 (`compressed-tensors`), 18,39 GiB | MIT | Hugging Face, vLLM, Transformers |
| IteraCompute/Fara1.5-27B-MXFP4 | 27B | 262.144 | MXFP4 | MIT | Hugging Face |
| microsoft/Fara1.5-27B | 27B | 262.144 | BF16, 50,96 GiB | MIT | Hugging Face |
| Modelos GUI alternativos | No disponible | No disponible | No disponible | No disponible | No disponible |

Los datos de rendimiento comparado entre estas variantes no estan publicados, por lo que no se disponen cifras de MMLU, HumanEval, GSM8K ni OSWorld en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el autor no documenta evaluaciones de sesgo.
- Riesgo de alucinacion: esperable en un modelo de lenguaje de 27B, particularmente en la generacion de coordenadas o identificacion de elementos de interfaz que no aparecen en la captura; conviene validar las acciones antes de ejecutarlas.
- Cobertura idiomatica: solo ingles y chino; el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: licencia MIT, sin restriccion explicita para uso comercial, pero el uso de la variante cuantizada en produccion queda sujeto a verificar el comportamiento del modelo base en tareas de riesgo.
- La cuantizacion introduce una perdida media de 9,48 % de RMSE en los pesos reconstruidos; tareas sensibles a precision como clics sobre iconos pequenos deberian validarse frente al modelo en BF16.
- Longitud de contexto: aunque el modelo admite 262.144 tokens, la configuracion recomendada en vLLM reduce a 32.768 tokens por requisitos de memoria; el uso de contextos mayores requiere planificar la VRAM del cache KV.
- Matriz de kernels: la variante NVFP4 depende de los kernels Marlin de vLLM y `transformers>=4.51.0`; no es ejecutable con llama.cpp ni Ollama, que no soportan este formato.
- La compatibilidad con tool calling y function calling no esta confirmada en la documentacion disponible.
- Los datos de rendimiento, latencia y throughput no estan publicados.

## Enlaces

- https://huggingface.co/IteraCompute/Fara1.5-27B-NVFP4
- https://huggingface.co/microsoft/Fara1.5-27B
- https://huggingface.co/IteraCompute/Fara1.5-27B-MXFP4
- https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- https://iteracompute.com/models/
- https://iteracompute.com/harness/
- https://github.com/vllm-project/compressed-tensors
- https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/37_colab_fara1_5_27b_nvfp4_mxfp4.ipynb
