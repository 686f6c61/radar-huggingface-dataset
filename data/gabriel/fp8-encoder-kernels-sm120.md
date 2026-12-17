# Gabriel/fp8-encoder-kernels-sm120

## Resumen

`Gabriel/fp8-encoder-kernels-sm120` no es un modelo de lenguaje, sino un paquete de dos kernels CUDA en FP8 para el codificador de imagen del lector de paginas `Gabriel/diffu-nemotron-parse-htr` (un fine-tune de NVIDIA Nemotron 3.5 Parse). Lo publica el usuario Gabriel en el Kernel Hub de Hugging Face y esta pensado para ejecutarse en tarjetas NVIDIA RTX PRO 6000 Blackwell (compute capability 12.0, "SM120").

Los kernels implementan la atencion FP8 con longitudes variables sobre paginas empaquetadas (`fp8_attention_varlen`, en CuTe DSL) y la fusion de GELU con cuantizacion FP8 por token (`gelu_fp8_token_quant`, en Triton). Su relevancia es de infraestructura: sustituyen al motor FP8 de cuDNN en el encoder de vLLM y reducen la latencia por pagina en produccion, con una precision equivalente (98 % de filas identicas bit a bit a cuDNN).

El paquete no contiene binarios: ambos kernels se compilan en Python sobre la GPU en el primer uso. Al ser un repositorio de tipo modelo (no de tipo kernel), no se puede recuperar con `kernels.get_kernel`; hay que descargarlo y cargarlo con `kernels.get_local_kernel`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (paquete de kernels CUDA; atencion CuTe DSL y GELU+cuantizacion Triton) |
| Parametros totales | No disponible (no es un modelo con pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (soporta longitudes variables por pagina via `cu_seqlens`; en el ejemplo, paginas de 9.728 y 10.240 tokens) |
| Tipos de cuantizacion | FP8 E4M3 (`float8_e4m3fn`) con escalas float32 por tensor (Q/K/V) y por token (GELU); entrada/salida bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica; paquete de codigo Python en `build/torch-cuda` con `metadata.json` de kernel-builder (`torch-noarch`, backend CUDA) |

## Arquitectura y entrenamiento

No es un modelo entrenado, por lo que no hay datos de entrenamiento, dataset ni RLHF/DPO. El paquete contiene dos funciones compiladas en tiempo de ejecucion:

- `fp8_attention_varlen(q, k, v, cu_seqlens, max_seqlen, q_scale, k_scale, v_scale, softmax_scale)`: atencion FP8 forward con head size 72, escrita en CuTe DSL. Recibe q, k, v en bf16 con forma (tokens, heads, 72), paginas empaquetadas consecutivamente delimitadas por `cu_seqlens` int32 en GPU, y una escala float32 estatica por tensor para q, k y v. Cada pagina atiende solo a si misma, sin mascara interna. La primera llamada compila el kernel (unos segundos); las siguientes reutilizan la compilacion.
- `gelu_fp8_token_quant(x)`: GELU por `erf` en float32 y cuantizacion FP8 E4M3 por token en una sola pasada, escrita en Triton. Acepta x bf16 contiguo de forma (..., N) con N hasta unos 8.192; devuelve codigos `float8_e4m3fn` y una escala float32 por token. La matematica replica la del encoder compilado de vLLM: `scale = max(amax / 448, 1 / (448 * 512))` y `codes = clamp(y / scale, -448, 448)`.

El build usa `kernel-builder` con backend CUDA y restringe la compilacion a compute capability 12.0. La dependencia Python es `nvidia-cutlass-dsl` (probado con 4.8.0). En el repositorio del lector (`serving/`) hay ademas los plug-ins de vLLM que insertan estos kernels en el encoder y una variante cuTile del kernel GELU mas rapida que la de Triton.

## Capacidades

- Atencion FP8 forward con longitudes variables sobre paginas empaquetadas, head size 72, sin mascara dentro de cada pagina.
- Fusion de GELU (erf) y cuantizacion FP8 E4M3 por token en un unico kernel.
- Precision: con entradas aleatorias (randn x 3) el error relativo frente a atencion float32 es del 11,6 al 14,6 %, dominado por el redondeo a E4M3; con activaciones reales del encoder es del 1,1 al 3,9 %, igual que el motor FP8 de cuDNN.
- Equivalencia numerica: el 98 % de las filas de salida son identicas bit a bit a las de cuDNN y el resto difiere en un paso de bf16. `gelu_fp8_token_quant` reproduce los bits del kernel del encoder compilado de vLLM en toda entrada bf16 finita y en activaciones reales.
- Integracion con vLLM mediante plug-ins en el repositorio del lector.
- No ofrece generacion de texto, razonamiento, tool calling, agentes ni capacidades multilingues: es infraestructura de inferencia, no un modelo.

## Casos de uso

- Acelerar el encoder de un lector de documentos en produccion: sustituir el motor FP8 de cuDNN por `fp8_attention_varlen` en las capas de atencion del encoder de `diffu-nemotron-parse-htr` desplegado con vLLM 0.35.0rc1.dev833, con paginas empaquetadas de hasta ~10.000 tokens.
- Reducir el coste del MLP del encoder: usar `gelu_fp8_token_quant` para fusionar GELU y cuantizacion FP8 por token en la salida de `fc1` (por ejemplo, 30.720 tokens x 4.304 columnas), evitando dos pasadas sobre memoria.
- Servir OCR/HTR a gran volumen: el benchmark con 2.000 paginas nuevas a 128 peticiones en vuelo sobre una RTX PRO 6000 Blackwell Max-Q (96 GB, 300 W) muestra 12,6 a 12,7 paginas por segundo con el kernel Triton y 12,90 a 13,07 con la variante cuTile, frente a 11,25 a 11,42 con cuDNN.
- Investigacion en kernels FP8 para Blackwell: el codigo sirve como referencia de atencion FP8 con longitudes variables en CuTe DSL y de cuantizacion fusionada en Triton sobre SM120.
- Evaluacion de calidad numerica de FP8: comparar el error relativo frente a float32 (1,1 a 3,9 % en activaciones reales) y la tasa de filas identicas bit a bit frente a cuDNN antes de adoptar el kernel.
- Integracion en pipelines propios de vLLM: reutilizar los plug-ins de `serving/` del repositorio del lector para inyectar los kernels en el encoder sin reescribir el modelo.
- Validacion de reproducibilidad: fijar `revision=` en `snapshot_download` para congelar el commit en produccion y cargar con `kernels.get_local_kernel`, que aplica las mismas comprobaciones de backend, compute capability y dependencias que el metadata del build.

## Benchmarks y rendimiento

Mediciones del autor en una NVIDIA RTX PRO 6000 Blackwell Max-Q (96 GB, compute capability 12.0, 300 W), vLLM 0.35.0rc1.dev833, lector con borrador DFlash2 de 16 tokens, penalidad 1.0, servidor nuevo por fila, 2.000 paginas nuevas a 128 en vuelo (12 y 13 de diciembre de 2026). Los tiempos "en solitario" provienen de dos bancos distintos y solo deben compararse dentro de cada banco.

| Configuracion | En solitario | En servidor (paginas/s) |
|---|---|---|
| Motor FP8 de cuDNN (`sdpa_fwd_sm120_fp8_general`) | 14,37 ms por capa, 8 paginas mixtas (banco 12 dic) | 11,25 a 11,42 (12 dic) |
| Primer kernel parcheado (V rellenado a 80, escala K por 8 columnas; reemplazado) | 11,83 ms, mismas 8 paginas (12 dic); 12,06 a 12,16 ms, 8 paginas (13 dic) | 12,47 a 12,53 (12 dic); 12,45 a 12,58 (13 dic) |
| `fp8_attention_varlen` (V a 72, una escala K por tile) | 11,73 a 11,78 ms por capa, 8 paginas (13 dic) | +1,6 a 2,2 % sobre la fila anterior (13 dic) |
| GELU + cuantizacion FP8 en un kernel, variante cuTile (`serving/`) | 291 a 294 us frente a 536 a 563 us del encoder compilado de vLLM, 30.720 tokens | 12,90 a 13,07 (13 dic; +3,6 a 4,0 % sobre el primer kernel parcheado) |
| Igual con `gelu_fp8_token_quant` (Triton) | 370 a 381 us | 12,6 a 12,7 |

Calidad: sobre 954 paginas de desarrollo sin tablas, la tasa de error de caracteres del lector es del 4,01 al 4,03 % con ambos kernels en tres servidores (13 dic, penalidad 1.0), frente al 3,99 % de la referencia (dato truncado en la model card).

## Requisitos de hardware

- GPU obligatoria con compute capability 12.0 (Blackwell SM120); el build esta restringido a esa arquitectura. No funciona en Ampere, Ada ni Hopper.
- Tarjeta de referencia del autor: NVIDIA RTX PRO 6000 Blackwell Max-Q, 96 GB de VRAM, 300 W.
- No cabe en GPU de consumo: no hay soporte para RTX 4090 (SM89) ni para otras arquitecturas consumer.
- Dependencias: `nvidia-cutlass-dsl` (probado con 4.8.0), `kernels`, `huggingface_hub`, PyTorch con CUDA.
- Despliegue: vLLM 0.35.0rc1.dev833 con los plug-ins de `serving/` del repositorio del lector. No hay soporte de llama.cpp, Ollama ni TGI porque no es un modelo de pesos.
- Compilacion en caliente: la primera llamada a `fp8_attention_varlen` compila el kernel CuTe DSL durante unos segundos; conviene precalentar antes de servir trafico.
- Latencia y throughput medidos: 11,73 a 11,78 ms por capa de atencion con 8 paginas mixtas; 291 a 381 us para GELU + cuantizacion sobre 30.720 tokens; 12,6 a 13,07 paginas por segundo en el servidor completo.

## Comparativa con modelos similares

| Alternativa | Tipo | Precision / enfoque | Rendimiento | Licencia |
|---|---|---|---|---|
| Motor FP8 de cuDNN (`sdpa_fwd_sm120_fp8_general`) | Atencion FP8 integrada en cuDNN | FP8 E4M3 | 14,37 ms por capa; 11,25 a 11,42 paginas/s | Propietaria de NVIDIA |
| `fp8_attention_varlen` (este paquete) | Atencion FP8 en CuTe DSL con longitudes variables | FP8 E4M3, escala K por tile | 11,73 a 11,78 ms por capa; +1,6 a 2,2 % sobre el kernel parcheado previo | Apache 2.0 |
| Kernel GELU + cuantizacion del encoder compilado de vLLM | Fusion GELU y cuantizacion FP8 | FP8 E4M3 por token | 536 a 563 us en 30.720 tokens | Apache 2.0 (vLLM) |
| Variante cuTile de GELU (`serving/`) | Fusion GELU y cuantizacion FP8 | FP8 E4M3 por token | 291 a 294 us; 12,90 a 13,07 paginas/s | Apache 2.0 |

No se dispone de comparativas con otros paquetes de kernels para SM120 en la informacion proporcionada.

## Limitaciones y advertencias

- Exclusivo de SM120: cualquier otra GPU (incluidas A100, H100 y RTX 4090) hara fallar la comprobacion de compute capability.
- No es un modelo: no genera texto, no tiene pesos, no responde a prompts ni soporta tool calling. No debe tratarse como una ficha de modelo de lenguaje.
- Repositorio de tipo modelo, no de tipo kernel: `kernels.get_kernel` no puede recuperarlo; es necesario `snapshot_download` mas `kernels.get_local_kernel`. Conviene fijar `revision=` a un commit concreto en produccion.
- El paquete no contiene binarios: la compilacion en el primer uso anade segundos de latencia y requiere toolchain CUDA y `nvidia-cutlass-dsl` en el entorno.
- El error relativo frente a float32 con entradas aleatorias es alto (11,6 a 14,6 %) por el redondeo a E4M3; con activaciones reales baja a 1,1 a 3,9 %, pero cualquier uso fuera de la distribucion del encoder debe validarse.
- `gelu_fp8_token_quant` admite N hasta aproximadamente 8.192; entradas mayores requieren trocear.
- Los datos de rendimiento provienen de un unico entorno (RTX PRO 6000 Max-Q, vLLM 0.35.0rc1.dev833, 12 y 13 de diciembre de 2026) y de dos bancos distintos; no extrapolar entre bancos ni asumir las mismas cifras en otras configuraciones.
- La licencia Apache 2.0 permite uso comercial, pero el paquete depende en tiempo de ejecucion de `nvidia-cutlass-dsl`, cuyos terminos son independientes.
- Los resultados de busqueda web no aportan informacion tecnica relevante: solo devuelven paginas sobre el nombre propio "Gabriel".

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Gabriel/fp8-encoder-kernels-sm120
- Lector al que sirve los kernels: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr
- Plug-ins de vLLM y variante cuTile: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr/tree/main/serving
- Kernel Hub (kernel-builder): https://github.com/huggingface/kernels
- Libreria `kernels` en PyPI: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
