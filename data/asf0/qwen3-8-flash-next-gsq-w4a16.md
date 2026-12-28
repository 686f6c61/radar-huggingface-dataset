# asf0/Qwen3.8-Flash-Next-GSQ-W4A16

## Resumen

Qwen3.8-Flash-Next-GSQ-W4A16 es una cuantizacion mixta de Qwen/Qwen3.8-Flash-Next, un modelo multimodal de tipo image-text-to-text desarrollado originalmente por el laboratorio Qwen y cuantizado por el usuario asf0. Resuelve el problema de desplegar un modelo MoE multimodal de gran tamano en infraestructura estandar: el checkpoint original requiere FP8 y el autor logra un formato compatible con el vLLM upstream sin kernels personalizados.

El modelo conserva la arquitectura Qwen3.8-Flash-Next, con 48 capas, 512 expertos enrutados mas un experto compartido y un hibrido QSA (Qwen Sparse Attention) mas GDN (Gated Delta Network). La cuantizacion aplica W4A16 por grupos de 32 a los expertos enrutados y W8A16 por grupos de 128 a la columna densa, con la tabla PLE n-gram de 47,7 GiB mantenida en FP8.

Es relevante porque el checkpoint ocupa 126,5 GiB en disco (frente a los 307,6 GB del repositorio declarado), se ejecuta en vLLM con decodificacion especulativa y tool calling, y en Strix Halo consume aproximadamente 73 GiB de VRAM activa con PLE descargado a disco. El modelo base se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido QSA + GDN, multimodal image-text-to-text |
| Parametros totales | No disponible (el recuento de parametros no esta verificado) |
| Parametros activos | No disponible (512 expertos enrutados + experto compartido, activacion no declarada) |
| Longitud de contexto | 262.144 tokens (max_model_len usado en la receta de vLLM) |
| Tipos de cuantizacion | W4A16-g32 (expertos enrutados), W8A16-g128 (backbone denso), float8_e4m3fn (tabla PLE) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 (heredada de Qwen/Qwen3.8-Flash-Next) |
| Formato de pesos | safetensors, compressed-tensors pack-quantized |
| Tamano en disco | 126,5 GiB segun la model card; repo declarado de 307,6 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers, vLLM |

## Arquitectura y entrenamiento

La arquitectura hereda de Qwen3.8-Flash-Next: 48 capas con un bloque MoE de 512 expertos enrutados mas un experto compartido, y un mecanismo hibrido que combina QSA (Qwen Sparse Attention) con GDN (Gated Delta Network) para atender secuencias largas con coste lineal o subcuadratico. Incluye una tabla PLE (probabilistic lookup embedding) de n-gramas en FP8 con 47,7 GiB, que se puede descargar a disco mediante `disk_offload`.

El proceso de cuantizacion GSQ-RCO v4.5 se divide en tres etapas: calibracion GPTQ+CD con 512 secuencias de 1024 tokens, `--intra-actorder`, tres pasadas de descenso de coordenadas sobre el Hessiano y `--swiglu-w-balance`; una normalizacion de varianza (RCO) que promueve a W8A16-g128 las tres capas MoE con mayores valores atipicos (L32, L35 y L36, 1.536 expertos); y un ajuste end-to-end QAD con KL de 160 pasos y 65 bins de cola (`val_kl65 = 0,03422`, top-1 del 94,01%, `mass_delta = -0,0018`), plegado en tensores BF16 `weight_scale` estandar. No se describe en la informacion disponible el entrenamiento del modelo base ni si se uso RLHF o DPO.

## Capacidades

- Generacion de texto multimodal: entrada de imagen y texto con salida textual (pipeline `image-text-to-text`).
- Razonamiento multi-paso y modo thinking con el parser `qwen3` de vLLM.
- Generacion de codigo y tool calling nativo con `--enable-auto-tool-choice` y el parser `qwen3_coder`.
- Agentes con multiples llamadas a herramientas encadenadas.
- Contexto largo de hasta 262.144 tokens con KV cache FP8.
- MoE con 512 expertos enrutados mas experto compartido, lo que reduce el coste computacional activo por token.
- Descarga de la tabla PLE n-gram a disco (`--engram-config '{"disk_offload": true}'`) para ajustar consumo de memoria.
- Ejecucion en NVIDIA con Marlin, en AMD con ROCm y NPU XDNA2 de Strix Halo via libstrix.

## Casos de uso

- Atencion al cliente multimodal: el modelo procesa imagenes de tickets, capturas o documentos junto con texto y mantiene conversaciones largas gracias a sus 262.144 tokens de contexto, con KV cache FP8 para reducir el coste por sesion.
- Analisis de documentos tecnicos con imagenes: informes con diagramas y tablas se pueden entender con un contexto amplio, sin trocear demasiado, y el modelo responde con citas y resumenes estructurados.
- Generacion de codigo en produccion: el soporte de tool calling y del parser `qwen3_coder` permite integrar el modelo en un pipeline CI/CD como generador de parches que invoca linters y ejecuta pruebas mediante funciones.
- Agentes de automatizacion con herramientas: el modo thinking y el encadenamiento de tool calls lo hacen adecuado para agentes que navegan APIs o sistemas internos en varios pasos, con control de estado via KV cache.
- Despliegue en estaciones de trabajo AMD Strix Halo: la receta `flashnext-gsq-df2.yaml` muestra que corre con unos 73 GiB de memoria GPU activa y 8,6 GiB de KV FP8 para mas de 520.000 tokens, util para prototipado local de asistentes visuales.
- Evaluacion comparativa de cuantizaciones: el checkpoint incluye validaciones KL, top-1 y GSM8K emparejado que permiten reproducir el analisis frente a AWQ u otras variantes, lo que sirve como referencia de calidad para ingenieros de compresion.
- Inferencia en lote con paralelismo: el formato `compressed-tensors` `pack-quantized` es reconocido por vLLM upstream, de modo que se puede escalar con tensor, pipeline y expert parallelism sin kernels personalizados.
- Asistencia visual en entornos restringidos: la opcion de descargar la tabla PLE a disco reduce la VRAM activa a unos 73 GiB, lo que permite desplegar en GPU unificada de memoria moderada.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Validacion etapa 3 (512 secuencias) | val_kl65 = 0,03422, val_top1 = 94,01%, mass_delta = -0,0018 |
| Paridad stock vs libstrix a 2k | 0,01870 (97,01% top-1, top20_mass delta = -0,0002, PPL -0,51%) |
| GSM8K emparejado (n=250) | 244/250 (97,6%) |
| GSM8K frente a v4 | 242/250 (p=0,6250) |
| GSM8K frente a AWQ | 243/250 (p=1,0000) |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible. Las cifras de GSM8K se miden con thinking desactivado y decodificacion greedy emparejada.

## Requisitos de hardware

- Memoria activa estimada: unos 73 GiB de VRAM en GPU con PLE descargado a disco, mas 8,6 GiB de KV cache FP8 para mas de 520.000 tokens. Sin `disk_offload`, el modelo completo en disco ocupa 126,5 GiB.
- No cabe en GPU de consumo como RTX 4090 (24 GiB) ni en RTX 5090; se requiere una configuracion de trabajo con 80 GiB o mas por plataforma de memoria unificada.
- GPU recomendadas: A100 80 GB, H100 80 GB o mayor, MI300X para ROCm, y AMD Strix Halo con NPU XDNA2 via libstrix.
- Opciones de despliegue: vLLM upstream (NVIDIA Marlin, AMD ROCm, memoria unificada), con receta de contenedor `docker/recipes/flashnext-gsq-df2.yaml` y script `smoke.py` verificado con `Qwen3.8-Flash-Next-DFlash2`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-GSQ-W4A16 (este) | MoE multimodal QSA+GDN | 262.144 | W4A16 + W8A16 + FP8 PLE | Apache 2.0 | Hugging Face, vLLM upstream |
| Qwen/Qwen3.8-Flash-Next | MoE multimodal QSA+GDN | 262.144 (no declarado en la model card base) | Original FP8/BF16 | Apache 2.0 | Hugging Face |
| Variante AWQ de Qwen3.8-Flash-Next | MoE multimodal | No disponible | AWQ | Apache 2.0 | Citada en la model card, sin enlace verificado |
| Qwen3.8-Flash-Next GSQ v4 | MoE multimodal | 262.144 | W4A16 + W8A16 | Apache 2.0 | Referencia interna del autor |

La comparativa se limita a variantes de la misma familia porque la model card no cita modelos de otros desarrolladores. El GSQ v4.5 supera a la variante GSQ v4 en GSM8K (244 frente a 242, p=0,6250) y empata en practica con AWQ (243, p=1,0000), conservando el formato `compressed-tensors` y el contexto original.

## Limitaciones y advertencias

- Los datos de cuantizacion son la principal fuente de degradacion: `val_kl65 = 0,03422` y top-1 del 94,01% implican una perdida de distribucion no trivial frente al modelo original; convien validar en el dominio de destino.
- Sesgos conocidos: no disponibles en la informacion proporcionada. Al ser una cuantizacion, puede amplificar sesgos del modelo base.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; la decodificacion greedy emparejada en GSM8K no garantiza fiabilidad factual en otros dominios.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingue sin validacion propia.
- El recuento de parametros no esta verificado y el repo ocupa 307,6 GB frente a los 126,5 GiB de los pesos: hay archivos adicionales o duplicados que consumen almacenamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base por si imponen condiciones adicionales sobre atribucion o marcas.
- El despliegue exige configuracion especifica (`--engram-config '{"disk_offload": true}'`, `--kv-cache-dtype fp8`); sin ella el consumo de memoria crece por encima de los 73 GiB.
- La validacion en paralelo `libstrix` muestra una diferencia de KL de 0,01870 a 2k, lo que indica que las implementaciones no son identicas bit a bit; fijar la version de backend en produccion.
- El soporte AMD depende de libstrix y del NPU XDNA2; no es un camino generico para cualquier GPU AMD.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asf0/Qwen3.8-Flash-Next-GSQ-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio compressed-tensors: https://github.com/neuralmagic/compressed-tensors
