# karwin7664/VX-Qwen4-35B-A3B-Uncensored-VTQ-2.2bpw

## Resumen

VX-Qwen4-35B-A3B-Uncensored-VTQ-2.2bpw es una cuantizacion GGUF v3 de tipo VTQ 1.0 (trellis quantization) a 2,2 bits por peso del modelo Qwen4-35B-A3B en su variante sin censura, publicada por el usuario karwin7664. El modelo base es un Mixture-of-Experts de Qwen con 40 capas de cuerpo (30 GDN y 10 QSA), 256 expertos enrutados con 8 activos y una capa MTP embebida (blk.40), segun los metadatos del repositorio.

El paquete se distribuye en dos shards que suman 24,5 GB: un tronco de 12,405 GB codificado a 2,8323 bpw y una tabla PLE en IQ4_NL de 11,520 GB. El objetivo es ejecutar el modelo en GPUs Volta y Turing (sm_70 y sm_75) mediante los motores CUDAXceed y VoltaXceed, que aportan kernels nativos para cuantizacion trellis, algo que las herramientas estandar como llama.cpp no cubren para estos SKU.

Su relevancia radica en que permite desplegar un MoE de 56,4 mil millones de parametros totales en hardware de generaciones antiguas con menos de 24 GB de VRAM efectiva, manteniendo el contexto de 1M declarado por el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con capas GDN y QSA, mas capa MTP embebida |
| Parametros totales | 56.376.626.816 (metadatos del Hub) |
| Parametros activos | no disponible (8 expertos activos de 256 enrutados) |
| Longitud de contexto | 1M (segun model card) |
| Tipos de cuantizacion | VTQ 1.0 (VTQ_T2, tronco a 2,8323 bpw), Q8_0, IQ4_NL, BF16 y F32 mixtos |
| Idiomas soportados | ingles, coreano, chino y japones |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 en 2 shards (tronco 12,405 GB + PLE 11,520 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 40 capas de cuerpo: 30 capas GDN (posiblemente hibrilo con atencion lineal o decayed) y 10 capas QSA (posiblemente quantized/sparse attention). Incluye una tabla PLE (per-layer embeddings) de n-gramas en la capa 1, una capa MTP (multi-token prediction) embebida en blk.40 y 256 expertos enrutados con 8 activos por token. El contexto declarado es de 1M tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el procedimiento de alineacion (RLHF, DPO u otro) empleado por Qwen o por la variante Uncensored. La cuantizacion fue realizada directamente desde safetensors BF16 sin dependencia de llama.cpp, usando la libreria GPU libvtq_enc.so del proyecto VTQ 1.0, que codifica superbloques canonicos de 128 elementos en formato trellis. La medicion de calidad reportada por el autor es SQNR de 10,216 dB (gate/up) y 10,215 dB (down) frente al BF16 original en los 40 modulos MoE, y 43,499 dB de media en las proyecciones densas cuantizadas a Q8_0. Las normas, parametros SSM (ssm_a, ssm_conv1d, ssm_dt.bias, ssm_alpha, ssm_beta) y el router se mantienen en F32 o BF16 segun el caso.

## Capacidades

- Generacion de texto conversacional en ingles, coreano, chino y japones.
- Razonamiento multi-paso y soporte de modo de pensamiento mediante etiquetas think, segun el pipeline conversacional declarado.
- Capacidad de prediccion multi-token (MTP) gracias a la capa blk.40 embebida, que puede usarse para decodificacion especulativa en motores compatibles.
- Enrutamiento MoE con 8 expertos activos por token, que reduce el coste computacional por token frente a un modelo denso de 56B.
- No se documenta soporte explicito de tool calling ni function calling en la model card.
- No se documenta capacidad de vision, audio ni otras modalidades.
- El sufijo Uncensored indica que se ha reducido el rechazo en dominios sensibles, aunque no se especifican detalles del procedimiento.

## Casos de uso

- Despliegue en GPUs Volta (V100, Titan V) y Turing (T4, RTX 2080 Ti, Quadro RTX 6000/8000): el formato VTQ 1.0 con kernels nativos en VoltaXceed y TuringXceed permite ejecutar un MoE de 56B en hardware con sm_70 o sm_75, que de otro modo queda excluido por falta de soporte de cuantizacion trellis en llama.cpp.
- Servidores de inferencia con presupuesto de VRAM inferior a 24 GB: el tronco a 2,2 bpw ocupa 12,4 GB y la tabla PLE otros 11,5 GB, de modo que un unico A5000, RTX 4090 o Titan V de 24 GB puede alojar el modelo completo sin offload.
- Investigacion sobre cuantizacion extrema: util como referencia reproducible para medir el impacto de 2,2 bpw trellis en calidad (SQNR reportado de 10,2 dB en expertos y 43,5 dB en proyecciones densas) frente a formatos como Q4_K_M o IQ3.
- Generacion de codigo asistida en entornos con GPU antigua: puede integrarse en editores o CI/CD mediante una API local, siempre que se valide la calidad a 2,2 bpw en tareas de programacion.
- Analisis de documentos largos: el contexto declarado de 1M tokens permite resumir o extraer informacion de contratos, articulos o codigo de repositorios completos en una sola pasada, condicionado a la memoria disponible para la KV cache.
- Chat multilingue para mercados de Asia oriental: cubre coreano, chino y japones ademas de ingles, sin necesidad de modelos especializados por idioma.
- Experimentacion con modelos sin censura: la variante Uncensored permite estudiar comportamiento en dominios sensibles o generar contenido editorial que modelos alineados rechazan, dentro de los limites legales aplicables.
- Decodificacion especulativa interna: la capa MTP embebida puede habilitar prediccion multi-token en CUDAXceed, reduciendo latencia en generacion autoregresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato cuantitativo de rendimiento reportado por el autor es la relacion senal-ruido de cuantizacion: SQNR de 10,216 dB (gate/up) y 10,215 dB (down) frente al BF16 original, con 43,499 dB de media en proyecciones densas Q8_0. No se aportan MMLU, HumanEval, GSM8K ni otros resultados de tarea.

## Requisitos de hardware

- VRAM para inferencia: el modelo completo en disco ocupa 24,5 GB (12,405 GB el tronco VTQ y 11,520 GB la tabla PLE). En ejecucion se necesita espacio adicional para la KV cache y los estados SSM, que no se cuantifica en la informacion proporcionada.
- GPU recomendadas: Volta (V100, Titan V) como objetivo principal segun VoltaXceed; Turing (T4, RTX 2080 Ti, Quadro RTX 6000/8000) como compatibles nativas; el resto de arquitecturas (Ampere, Ada, Hopper, Blackwell) son compatibles segun la tabla de CUDAXceed, aunque el autor sugiere usar los checkpoints FITQ para esas generaciones.
- Cabe en GPUs de consumo de 24 GB (por ejemplo Titan V, RTX 4090, RTX 3090) si la KV cache y el overhead del motor encajan en el margen de ~11-12 GB restantes; para contextos de 1M tokens se requeriria memoria adicional muy superior.
- Opciones de despliegue: CUDAXceed (hub unificado), VoltaXceed (Volta), TuringXceed (Turing) y, con reservas, los demas forks (AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed). No se menciona soporte en llama.cpp, vLLM, Ollama ni TGI; de hecho el autor indica que la conversion se construyo sin dependencia de llama.cpp, por lo que estos motores no cargaran el formato VTQ.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-Uncensored-VTQ-2.2bpw | 56,4B totales (8/256 expertos activos) | 1M | Sin benchmarks publicados; SQNR 10,2 dB expertos | Apache 2.0 | Hugging Face, requiere CUDAXceed/VoltaXceed |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,4B totales | 1M | No disponible | Apache 2.0 | Hugging Face, formato safetensors BF16 |
| Qwen/Qwen4-35B-A3B | 56,4B totales | 1M | No disponible | Apache 2.0 | Hugging Face, formato safetensors |
| Qwen4-35B-A3B-Uncensored-FITQ (del mismo autor) | 56,4B totales | 1M | No disponible | Apache 2.0 | Hugging Face, formatos para Ampere/Ada/Blackwell/Metal |

La comparativa con otros MoE de tamano similar (por ejemplo DeepSeek, Mixtral o Qwen3 MoE) no puede completarse porque la informacion disponible no incluye sus especificaciones ni resultados verificables de benchmarks para el modelo evaluado.

## Limitaciones y advertencias

- La cuantizacion a 2,2 bpw es extremadamente agresiva. El SQNR de 10,2 dB en los expertos MoE sugiere degradacion significativa en las capas con mas parametros; aunque el autor mantiene routers y normas en F32/BF16, debe validarse la calidad real por tarea antes de usar en produccion.
- El formato VTQ 1.0 con kernels trellis solo es soportado por CUDAXceed y sus forks. No funciona con llama.cpp, Ollama, vLLM, TGI ni la mayoria de servidores de inferencia estandar, lo que limita la portabilidad.
- La model card no documenta procedimiento de tool calling ni function calling; el tag conversational sugiere chat simple, pero no se confirma soporte de agentes.
- Al derivar de una variante Uncensored, el modelo puede generar contenido sensible o inapropiado sin las salvaguardas habituales. Quien lo despliegue debe anadir filtros propios y cumplir la legislacion aplicable.
- La licencia Apache 2.0 se hereda del base, pero el modelo base derivado (OpenUncensored/Qwen4-35B-A3B-Uncensored) no detalla si sus terminos coinciden ni si existen restricciones adicionales por el proceso de uncensoring.
- No hay benchmarks publicados de MMLU, HumanEval, GSM8K ni similares, lo que impide comparar objetivamente con alternativas.
- El contexto de 1M tokens es declarado por el modelo base; en la practica, la KV cache a esa longitud excede con mucho la VRAM disponible en las GPUs recomendadas.
- Solo se declaran cuatro idiomas (en, ko, zh, ja); no hay garantia de calidad en castellano ni en el resto de lenguas.
- Los parametros activos y el numero exacto de dimensiones de la KV cache no estan disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-Uncensored-VTQ-2.2bpw
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed (Volta): https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed (Turing): https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y guia GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
