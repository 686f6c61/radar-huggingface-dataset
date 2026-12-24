# ciruai/Mistral-5-Nano-95B-A7B-Ciru-CROWN

## Resumen

Mistral 5 Nano 95B A7B Ciru CROWN es una cuantizacion de alta fidelidad del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por ciruai y optimizada de forma nativa para AMD Strix Halo (gfx1151, 128 GB de memoria unificada) mediante la libreria hrx-loom. Se trata de un modelo de mezcla de expertos (MoE) con vision integrada (Pixtral) y un peso total de 55,13 GiB, de los cuales 52,02 GiB corresponden al LLM y 3,11 GiB al codificador visual BF16 sin perdida.

La propuesta diferencial de esta version es mantener la fidelidad numerica del modelo original mientras reduce el peso: las 314 matrices densas del tronco y la cabeza de salida emplean GPTQ con rotacion Hadamard H_256 a 7,25 bits por peso, con una divergencia KL de 0,00129 frente a BF16 (2,7 veces menor que la cuantizacion MXFP8 de referencia de Hugging Face), mientras los 512 expertos enrutados se conservan en MXFP4 nativo sin recuantizar. Ademas, incorpora decodificacion especulativa MTP-2 bit-exacta, atencion DSA con ventana Top-2048 hasta 1M de contexto y un runtime de chat multimodal con tool calling.

Es relevante ahora porque demuestra que es posible ejecutar un modelo MoE multimodal de 95B de parametros totales con 7B activos en un equipo de consumo con memoria unificada, manteniendo una calidad muy cercana a BF16 y velocidades de decodificacion de decenas de tokens por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tronco denso/MoE + vision Pixtral ViT de 30 capas) |
| Parametros totales | 95B (indicado por el nombre del modelo base) |
| Parametros activos | 7B (indicado por el nombre del modelo base) |
| Longitud de contexto | Hasta 1M de tokens (atencion DSA Top-2048); NIAH verificado de 4K a 256K |
| Tipos de cuantizacion | GPTQ H_256 a 7,25 bpw (tronco denso y lm_head), MXFP4 nativo (expertos enrutados), BF16 (vision Pixtral), F16 (KV cache), G4 (borrador MTP) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (categoria "other") |
| Formato de pesos | Formato nativo de la libreria hrx-loom (repo de 59,2 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos de 95B de parametros totales y 7B activos, con 24 capas MoE y 512 expertos enrutados conservados en su formato MXFP4 original sin recuantizacion. La version CROWN aplica sobre las 314 matrices densas del tronco y la cabeza de clasificacion una cuantizacion GPTQ calibrada con hessianos duales sobre 80K muestras, rotacion Hadamard exacta por bloques de 256 y pesos a 7,25 bits. El codificador visual Pixtral, con 30 capas, dimension oculta 2048, 16 cabezas, parches de 14 pixels, RoPE 2D y un PatchMerger 2x2, se mantiene integro en BF16 (3,11 GiB) y se ha verificado frente al oraculo PyTorch con una coseno medio de fila de 0,999951 y un error absoluto medio de 7,2e-5.

No se detallan en la informacion disponible la composicion del dataset de entrenamiento original, el numero de tokens ni si hubo RLHF, DPO u otras fases de alineamiento. Las innovaciones destacables de esta release son de inferencia: kernels WMMA F16 sin derrames (0 spills) para atencion DSA con Top-2048, epilogos fusionados para Conv1d+SiLU+QK-L2-Norm, prefill agrupado de expertos MXFP4, y decodificacion especulativa MTP-2 con un argmax fusionado de 128K candidatos que reproduce de forma bit-exacta la decodificacion autoregresiva (7/7 rondas verificadas a 0 ULP). La velocidad de prefill alcanza hasta 2.094 t/s sin cache en Strix Halo.

## Capacidades

- Generacion de texto multimodal: entrada de texto e imagen (pipeline image-text-to-text), con soporte de una o varias imagenes hasta 1540x1540 (maximo 3.079 tokens de imagen).
- Razonamiento con modo pensamiento: control nativo mediante el parametro enable_thinking y reasoning_effort, con etiquetas think propias del formato Mistral.
- Llamada a herramientas (function calling): formato nativo Mistral v15 con [TOOL_CALLS], guardrails estrictos para argumentos JSON y verificacion en conversaciones multi-turno.
- Capacidades agenticas y de razonamiento multi-paso: la combinacion de tool calling etiquetado y ventanas de contexto extensas permite ciclos de planificacion y ejecucion encadenados.
- Vision: compresion de parches con PatchMerger, intercalado exacto de marcas [IMG_BREAK]/[IMG_END] y adaptador GELU-tanh 2048->3072->3072.
- Multilingue en 10 idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso y chino.
- Decodificacion especulativa MTP-2 integrada, con salida identica bit a bit respecto a la decodificacion autoregresiva.

## Casos de uso

- Atencion al cliente multimodal con contexto largo: gestionar conversaciones multi-turno donde el usuario adjunta capturas o documentos escaneados; la ventana de hasta 1M de tokens con atencion DSA Top-2048 permite mantener el historial completo sin truncar y el formato de chat Mistral v15 simplifica la integracion.
- Asistente de codigo con acceso a herramientas: el soporte nativo de [TOOL_CALLS] con guardrails JSON permite conectar el modelo a ejecutores de tests, sistemas de archivos o APIs internas para resolver tareas de programacion de varios pasos.
- Analisis de documentos tecnicos escaneados: el codificador Pixtral sin perdida procesa imagenes de hasta 1540x1540, adecuado para planos, esquemas o paginas de manuales con tablas y texto denso.
- Agente autonomo sobre repositorios o conjuntos documentales extensos: la combinacion de contexto de hasta 1M tokens, razonamiento con modo pensamiento y salidas identicas bit a bit con MTP-2 permite ejecutar tareas largas con bajo coste por token.
- Despliegue local en estacion de trabajo con GPU integrada AMD Strix Halo: el modelo cabe en 128 GB de memoria unificada con 55,13 GiB de pesos, ofreciendo 41,13 t/s en decodificacion autoregresiva y hasta 146 t/s con concurrencia C8, lo que lo hace viable para asistentes internos sin depender de la nube.
- Procesamiento por lotes de clasificacion y extraccion de informacion de imagenes y texto: el prefill sin cache de hasta 2.094 t/s y la concurrencia C4/C8 permiten procesar volumenes altos de capturas, facturas o formularios con latencia controlada.
- Evaluacion comparativa de cuantizaciones: la propia estructura del repo, con dos variantes (CROWN y MASTERCLASS) y metricas KLD frente a BF16, lo convierte en un banco de pruebas documentado para investigadores que comparan GPTQ frente a MXFP8 y MXFP4 en modelos MoE.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad frente a BF16 y de rendimiento de inferencia en Strix Halo, no benchmarks academicos estandar.

| Metrica | Ciru CROWN | Ciru MASTERCLASS | Referencia MXFP8 (HF) |
|---|---|---|---|
| WT2 4K KLD (vs BF16) | 0,00129 | 0,00955 | 0,00351 |
| OOD 8K KLD (vs BF16) | 0,00874 | 0,01487 | 0,01313 |
| Tamano total (LLM + vision) | 55,13 GiB | 53,72 GiB | no disponible |
| Decodificacion C1 AR | 41,13 t/s | 53,12 t/s | no disponible |
| Decodificacion C1 MTP-2 | 54,7-67,3 t/s | 69,8-81,0 t/s | no disponible |
| Concurrencia C4 / C8 | 107,0 / 146,0 t/s | 124,2 / 153,3 t/s | no disponible |
| Prefill sin cache (Strix Halo) | hasta 2.094 t/s (1.985 @ 65K, 1.775 @ 128K) | no disponible | no disponible |
| Ancho de banda DRAM en expertos MXFP4 | 227-236 GB/s | no disponible | no disponible |
| Vision Pixtral vs oraculo BF16 | coseno 0,999951, MAE 7,2e-5 | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 55,13 GiB de pesos (52,02 GiB LLM + 3,11 GiB vision) mas overhead de runtime; el diseno apunta a 0 derrames en la pila de prefill con 8192 de capacidad, lo que en la practica exige alrededor de 60-64 GB de memoria disponible.
- GPU objetivo: AMD Strix Halo (gfx1151) con 128 GB de memoria unificada, plataforma para la que estan calibrados los kernels Wave32 y WMMA.
- Tarjetas NVIDIA: no se mencionan kernels especificos; el repo usa la libreria hrx-loom orientada a AMD. No hay datos de soporte en A100, H100 o RTX 4090.
- GPU de consumo: no cabe en GPUs con 16-24 GB (RTX 4090, RTX 5090 en 32 GB) sin cuantizacion adicional no documentada; la opcion de consumo realista es un equipo Strix Halo con 128 GB unificados.
- Despliegue: libreria hrx-loom (backend nativo del repo). No se documentan rutas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 41,13 t/s en autoregresivo con un solo usuario, 54,7-67,3 t/s con MTP-2, 107,0 t/s con C4 y 146,0 t/s con C8; prefill sin cache de 1.989 t/s a 4K, 2.090 a 8K, 2.094 a 16K, 1.985 a 65K y 1.775 a 128K.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Peso | Disponibilidad |
|---|---|---|---|---|---|
| Ciru CROWN (esta release) | 95B / 7B | hasta 1M (DSA Top-2048) | mistral-5-ecosystem-open-weight-license | 55,13 GiB | Hugging Face (ciruai) |
| Ciru MASTERCLASS | 95B / 7B | hasta 1M | mistral-5-ecosystem-open-weight-license | 53,72 GiB | Hugging Face (ciruai) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | no disponible | no disponible | no disponible | Hugging Face (Mistral AI) |
| Referencia MXFP8 en cuantizacion | 95B / 7B | no disponible | no disponible | no disponible | formato de cuantizacion |

Diferencias clave: CROWN prioriza fidelidad numerica (KLD 0,00129) a costa de 1,41 GiB adicionales y entre 12 y 14 t/s menos en decodificacion que MASTERCLASS, que sacrifica fidelidad (KLD 0,00955) por velocidad. No se han publicado comparaciones con otros modelos de 95B MoE de terceros en la informacion disponible.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion presente como en cualquier modelo de lenguaje; el modo pensamiento y el tool calling pueden reducir impactos si se anaden guardrails y verificacion externa.
- La longitud de contexto certificada por pruebas NIAH es de 4K a 256K; el soporte de 1M se anuncia como capacidad del kernel DSA, no como resultado medido.
- La cuantizacion reduz desde BF16 a 7,25 bpw en el tronco denso, con una KLD residual de 0,00129; en tareas sensibles a logits deberia validarse con la propia eval del usuario.
- La licencia mistral-5-ecosystem-open-weight-license es una licencia abierta con condiciones propias de Mistral, no permisible de forma automatica para todo uso comercial: es obligatorio revisar LICENSE.md antes de desplegar en produccion.
- Gran dependencia de la libreria hrx-loom y de las optimizaciones especificas para AMD Strix Halo; fuera de esa plataforma no hay datos de rendimiento ni de compatibilidad.
- El repo supera la decena de millones de descargas frente a 83 actuales, lo que indica baja adopcion todavia y una validacion comunitaria limitada.
- Los pesos no estan en formatos estandar (safetensors ni GGUF), lo que complica su integracion en herramientas del ecosistema habitual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ciruai/Mistral-5-Nano-95B-A7B-Ciru-CROWN
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Release alternativa Ciru MASTERCLASS: https://huggingface.co/ciruai/Mistral-5-Nano-95B-A7B-Ciru-MASTERCLASS
- Licencia del repo: LICENSE.md (en el repositorio de Hugging Face, no se ha podido verificar una URL externa)
- Papers, blogs y demos: no disponible
