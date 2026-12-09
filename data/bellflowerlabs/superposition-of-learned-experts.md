# BellflowerLabs/superposition-of-learned-experts

## Resumen

Superposition of Learned Experts (SOLE), publicado como `bellflower-sole-v1` por BellflowerLabs, es un conjunto de superposiciones aditivas de expertos (overlays) que se acoplan en tiempo de inferencia sobre el modelo denso `Qwen/Qwen3.5-4B` congelado al 100%. El trabajo, firmado por Breeana Bellflower en diciembre de 2026, demuestra que es posible identificar expertos solapados dentro de un modelo post-entrenado cuando tanto el numero de neuronas por experto (k_e) como el numero de expertos activos por token (N) se aprenden a partir de los datos, corrigiendo el fallo de su primer paper (SoE from scratch) donde las mascaras fijas top-dos no funcionaban.

El repositorio no redistribuye pesos del modelo base: distribuye unicamente overlays aditivos ligeros (182,3–326,0 MiB), kernels de inferencia dispersos SwiGLU escritos en Triton con CUDA-Graph, el paper compilado y las fuentes LaTeX, y las recibos JSON de evaluacion y temporizacion. El modelo base `Qwen/Qwen3.5-4B` debe cargarse desde Hugging Face y el overlay se acopla en runtime, manteniendo los 426 tensores del backbone de texto congelados con `max_bit_drift == 0`.

La relevancia actual reside en que introduce un "dial" de computo de inferencia sin reentrenamiento: desplazar un unico escalar de sesgo del router barre el ancho activo del MLP entre el 22,0% y el 81,1% en tiempo de inferencia. Sobre una NVIDIA RTX A6000, saltarse entre el 40% y el 70% de las neuronas MLP reduce la latencia de decodificacion batch-1 entre un 12,0% y un 28,5% (1,14x–1,40x de throughput, hasta 1,43x en generacion real de 128 tokens), con una perdida de calidad medida en 37.047 items de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-4B) con overlays aditivos de mezcla de expertos dispersos sobre las 32 capas MLP SwiGLU |
| Parametros totales | No disponible (el repositorio no redistribuye pesos base; solo overlays de 182,3–326,0 MiB) |
| Parametros activos | Variable por overlay: E en {128, 256, 512, 1024} expertos, u* en {60%, 50%, 40%, 30%} de neuronas activas; dial de inferencia de 22,0% a 81,1% del ancho MLP |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (los overlays son pesos aditivos; el base se carga aparte) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Overlays en formato propio PyTorch; mascaras estaticas block-aligned de 0,56 MiB; sin safetensors ni GGUF redistribuidos |
| Modelo base | Qwen/Qwen3.5-4B (congelado, no redistribuido) |
| Neuronas MLP cubiertas | 294.912 (32 capas SwiGLU) |
| Overlays publicados | 16 per-neuron (4x4: E x u*) + grid block-aligned de 12 celdas (b en {16, 32}) |
| Runtime | Triton + CUDA-Graph, kernels sparse SwiGLU, DeltaNet y RMSNorm |

## Arquitectura y entrenamiento

La arquitectura parte de `Qwen/Qwen3.5-4B`, un transformer denso con 32 capas MLP SwiGLU (294.912 neuronas en total), que permanece completamente congelado. Sobre cada capa MLP se aprende un overlay aditivo que define un conjunto de E expertos solapados, cada uno con k_e neuronas, y un router que selecciona N expertos activos por token. A diferencia del primer paper (SoE from scratch), donde las mascaras fijas top-dos fallaban, aqui tanto k_e como N se aprenden de los datos, lo que permite que los expertos se solapen de forma efectiva. El resultado es una mascara dispersa por token que reduce el numero de neuronas MLP evaluadas sin tocar los pesos del backbone.

El entrenamiento de los overlays utiliza los datasets `HuggingFaceFW/fineweb-edu`, `HuggingFaceTB/smol-smoltalk`, `meta-math/MetaMathQA` y `m-a-p/CodeFeedback-Filtered-Instruction`. El repositorio incluye recibos de SFT de realineamiento de pesos con mascaras bloqueadas (`E512_U60` → 68,11%; `E512_U50` → 68,03% / 68,46% en GSM8K; `E256_U40` → 66,29%; `E1024_U30` → 64,84%). La innovacion tecnica clave es el dial de computo de inferencia sin reentrenamiento: modificar un unico escalar de sesgo del router desplaza suavemente el ancho MLP activo del 22,0% al 81,1%. Ademas, se incluyen kernels Triton con CUDA-Graph para decodificacion dispersa, con paridad de kernel verificada frente a la ruta densa y tests de invariante del backbone congelado.

## Capacidades

- Generacion de texto en ingles sobre el modelo base Qwen3.5-4B, con calidad preservada segun el overlay elegido (desde 70,04% en All-10 denso hasta 63,35% con `E1024_U30`).
- Razonamiento de multiple eleccion zero-shot (MC8, 21.686 items) y MMLU de 57 asignaturas (14.042 items).
- Razonamiento matematico con cadena de pensamiento greedy en GSM8K (1.319 items).
- Control dinamico de computo en inferencia: el dial de sesgo del router permite ajustar el ancho MLP activo entre 22,0% y 81,1% sin reentrenar.
- Decodificacion dispersa acelerada por hardware mediante kernels Triton + CUDA-Graph para SwiGLU, DeltaNet y RMSNorm.
- Evaluacion alineada a bloques de hardware (b en {16, 32}) con mascaras estaticas de 0,56 MiB para despliegue en produccion.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking en la informacion proporcionada.

## Casos de uso

- Hosting de un solo usuario en dispositivos edge: el dial de computo permite reducir el ancho MLP al 22,0% en hardware limitado, manteniendo el backbone congelado y sin reentrenar, lo que encaja en GPUs de baja capacidad o entornos con presupuesto termico ajustado.
- Servicio de decodificacion de baja latencia batch-1: con el overlay `E512_U50` se obtiene 1,22x de throughput (11,45 ms frente a 13,94 ms denso en A6000), adecuado para asistentes conversacionales interactivos donde la latencia por token es critica.
- Evaluacion academica de metodos de esparsidad: los 16 overlays per-neuron y las 12 celdas block-aligned, junto con los recibos JSON, permiten reproducir el estudio de identificabilidad de expertos en modelos post-entrenados.
- Investigacion sobre dinamismo de computo: el dial de sesgo del router permite estudiar la relacion entre ancho MLP activo y calidad (KL de validacion de 0,0925 a 0,2029) sin reentrenar, util para analisis de trade-offs precision/computo.
- Despliegue en servidores con prefill y batching moderado: el overlay `b32_E512_U50` ofrece 1,10x en prefill y 1,20x–1,35x en MLPs batched en L40S, apropiado para endpoints con concurrencia baja-media.
- Fine-tuning con mascaras bloqueadas: los recibos de SFT de realineamiento (`E512_U60` → 68,11%, `E256_U40` → 66,29%) sirven como receta para recuperar calidad tras fijar la mascara dispersa en produccion.
- Benchmarking de kernels Triton: la paridad de kernel y los tests de invariante del backbone permiten validar implementaciones personalizadas de SwiGLU disperso frente a la ruta densa de referencia.

## Benchmarks y rendimiento

Resultados sobre 37.047 items de test con `Qwen/Qwen3.5-4B` congelado, comparados item a item contra el denso. Temporizacion de decodificacion sparse-only en NVIDIA RTX A6000 a 512 tokens.

| Overlay | U% val | KL val | Delta NLL | All-10 | MC8 | MMLU | GSM8K | Shuf Delta | Sparse-only (A6000) | Tamano |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dense (frozen) | 100,0% | 0,0000 | 0,00% | 70,04% | 69,84% | 74,36% | 67,40% | — | 1,00x (13,94 ms) | — |
| E512_U60 | 59,9% | 0,0925 | +1,55% | 67,34% | 67,33% | 70,16% | 64,52% | +30,6% | 1,15x (12,09 ms) | 243,9 MiB |
| E512_U50 | 50,1% | 0,1153 | +2,25% | 66,84% | 66,76% | 67,50% | 66,79% | +46,2% | 1,22x (11,45 ms) | 243,9 MiB |
| E256_U40 | 39,9% | 0,1627 | +4,37% | 65,14% | 65,30% | 66,03% | 62,93% | +57,9% | 1,30x (10,69 ms) | 202,8 MiB |
| E1024_U40 | 40,1% | 0,1482 | +3,62% | 65,03% | 64,87% | 64,34% | 66,94% | +62,4% | 1,28x (10,86 ms) | 326,0 MiB |
| E1024_U30 | 30,0% | 0,2029 | +5,54% | 63,35% | 64,08% | 61,05% | 59,74% | +84,3% | 1,37x (10,18 ms) | 326,0 MiB |
| b32_E512_U50 | 51,0% | 0,1628 | +4,18% | 65,79% | 65,34% | 68,17% | 67,02% | +41,0% | 1,09x dec / 1,10x pref (L40S) | 227,0 MiB |

Recibos de SFT de realineamiento con mascaras bloqueadas: `E512_U60` → 68,11%; `E512_U50` → 68,03% (68,46% en GSM8K); `E256_U40` → 66,29%; `E1024_U30` → 64,84%.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3.5-4B debe cargarse aparte; los overlays anaden 182,3–326,0 MiB. La VRAM total depende de la cuantizacion del base, no disponible en la informacion.
- GPU recomendadas: NVIDIA RTX A6000 (referencia de temporizacion sparse-only) y NVIDIA L40S (recibos de serving, prefill y entrenamiento).
- Cabe en GPU consumer: no confirmado en la informacion; el modelo base de 4B es compatible con GPUs consumer de gama alta, pero no se documentan pruebas.
- Opciones de despliegue: runtime propio `dense_to_soe/` con kernels Triton + CUDA-Graph; carga del base desde Hugging Face y acoplamiento del overlay en runtime. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en A6000, decodificacion batch-1 a 512 tokens de 13,94 ms (denso) a 10,18–12,09 ms segun overlay (1,15x–1,37x). Hasta 1,43x en generacion real de 128 tokens. En L40S, 1,10x en prefill y 1,20x–1,35x en MLPs batched.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BellflowerLabs SOLE (este) | Base 4B congelado + overlays 182,3–326,0 MiB | No disponible | Esparsidad dinamica post-entrenamiento sobre Qwen3.5-4B | Apache-2.0 | Overlays en HF, base aparte |
| Qwen/Qwen3.5-4B | ~4B | No disponible | Transformer denso | No disponible | Hugging Face |
| BellflowerLabs superposition-of-experts (Paper 1) | No disponible | No disponible | SoE from scratch con mascaras fijas top-dos | No disponible | Hugging Face |

La comparativa con alternativas de la misma categoria (modelos densos de ~4B o metodos de esparsidad post-entrenamiento) no esta disponible en la informacion proporcionada. El trabajo se posiciona frente a su propio Paper 1, que fallaba con mascaras fijas, y frente al denso Qwen3.5-4B como referencia de calidad y latencia.

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan capacidades multilingues.
- Perdida de calidad medible frente al denso: entre +1,55% y +5,54% de Delta NLL, y caida en All-10 de 70,04% a 63,35% en el overlay mas agresivo (`E1024_U30`).
- El enfoque esta optimizado para decodificacion batch-1 y baja concurrencia; en batching alto las ganancias son menores (1,09x–1,10x en L40S) y el metodo se declara mejor adaptado a hosting de un solo usuario y dispositivos edge.
- El repositorio no redistribuye pesos del modelo base; es imprescindible cargar `Qwen/Qwen3.5-4B` desde Hugging Face y verificar compatibilidad de version.
- La licencia Apache-2.0 cubre los overlays y el codigo; el uso comercial del modelo base queda sujeto a la licencia de Qwen3.5-4B, no disponible en la informacion.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de robustez frente a alucinaciones en la informacion proporcionada.
- No se documenta soporte de tool calling, agentes, vision ni audio; el uso en produccion con esas capacidades no esta validado.
- Los kernels Triton + CUDA-Graph requieren GPUs NVIDIA compatibles; no se documenta soporte para otros aceleradores.
- El proyecto es muy reciente (creado el 2026-12-09) con 0 descargas y 0 likes, por lo que la validacion externa es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/BellflowerLabs/superposition-of-learned-experts
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper 1 (SoE from scratch), DOI: https://doi.org/10.5281/zenodo.24729989
- Paper 1 en Hugging Face: https://huggingface.co/BellflowerLabs/superposition-of-experts
- Paper PDF (en el repo): paper/superposition_of_learned_experts.pdf
- Fuente LaTeX del paper (en el repo): paper/superposition_of_learned_experts.tex
- Runtime y kernels: dense_to_soe/ (en el repo)
- Recibos de evaluacion y temporizacion: receipts/ (en el repo)
- Manifiesto: release-index.json (en el repo)
