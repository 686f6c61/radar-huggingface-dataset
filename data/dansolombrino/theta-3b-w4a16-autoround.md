# dansolombrino/theta-3B-w4a16-autoround

## Resumen

Theta-3B es un modelo fundacional de Weight Space Labs que opera en el espacio de pesos de redes neuronales, no sobre texto. Codifica los pesos de un modelo PyTorch en un espacio latente diferenciable y compacto de 128 dimensiones, los decodifica de vuelta a redes funcionales y permite optimizar arquitecturas directamente en ese espacio latente. La versión aquí descrita es una cuantización W4A16 (INT4 con activaciones en 16 bits) generada con AutoRound y publicada por el usuario dansolombrino, que reduce el checkpoint de 13,07 GB en FP32 a 1,83 GB, un factor de compresión de 7,15 veces.

El modelo cuenta con 3.267.324.544 parámetros (d_model=3072, 14 capas de encoder y 14 de decoder) y es compatible de forma directa con el pipeline original `WeightSpacePipeline.from_pretrained(...)` de `wsl-theta`, sin necesidad de modificar el código de inferencia. La cuantización afecta a 112 lineales de los bloques transformer (97,05% de los parámetros), mientras que 27 módulos de acondicionamiento, E/S, AdaLN y muestreo se preservan en precisión completa o media para mantener la geometría latente.

Es relevante ahora porque demuestra que la compresión agresiva a INT4 es viable en modelos que operan sobre pesos, un dominio donde la fidelidad numérica es crítica, manteniendo una similitud coseno media de 0,92123 frente al modelo FP32 en los embeddings de 128 dimensiones. La licencia MIT y el soporte de kernels firmados W4A8 en arquitecturas desde Turing hasta Blackwell lo hacen desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (14 capas encoder + 14 capas decoder, d_model=3072) para aprendizaje en espacio de pesos |
| Parametros totales | 3.267.324.544 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre tensores de pesos, no sobre secuencias de texto) |
| Tipos de cuantizacion | INT4 W4A16 simetrica group-128 (AutoRound), pesos INT32 empaquetados con escalas BF16; checkpoint base tambien disponible en bf16, fp8, int8-w8a8 y nvfp4 |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors, formato `compressed-tensors` `pack-quantized`; libreria pytorch |

## Arquitectura y entrenamiento

Theta-3B es un autoencoder transformer con 14 capas de encoder y 14 de decoder y una dimension de modelo de 3072. Su funcion es proyectar los pesos de una red neuronal arbitraria a un vector latente de 128 dimensiones y reconstruir a partir de el un conjunto de pesos funcional. La arquitectura incorpora modulos de acondicionamiento especificos: capas `input_layer`, `output_layer` y `position_embedding.mix` en encoder y decoder, cabezas de modulacion AdaLN (`adaln.linear`, `final_adaln.linear`), proyecciones de senal LAPE y de descripcion (`signal_modules.*`) y un muestreador gaussiano latente (`sampler.fc_mean`, `sampler.fc_std`). Estos 27 modulos no lineales se excluyen de la cuantizacion para preservar la sensibilidad del acondicionamiento y la geometria exacta del espacio latente.

La cuantizacion se realizo con AutoRound (SignSGD) de Intel, en esquema por bloques con tamano de grupo 128 y calibracion sin fuga de datos. El conjunto de calibracion comprende 7 modelos de pesos abiertos (32 ventanas de espacio de pesos) muestreados de checkpoints no solapados: `WinKawaks/vit-tiny-patch16-224`, `facebook/deit-tiny-patch16-224`, `facebook/vit-mae-base`, `google/vit-base-patch16-224`, `openai/clip-vit-base-patch16`, `openai/clip-vit-base-patch32` y `timm/vit_tiny_patch16_224.augreg_in21k_ft_in1k`. Cada pipeline impone una comprobacion `check_no_eval_leakage(...)` contra una lista de exclusion, garantizando que ninguna red de evaluacion entre en calibracion. No se dispone de informacion sobre el numero de tokens o la composicion del dataset de preentrenamiento del modelo base.

## Capacidades

- Codificacion de pesos de modelos PyTorch en un espacio latente diferenciable de 128 dimensiones.
- Decodificacion del vector latente de vuelta a redes neuronales funcionales.
- Refinamiento latente en 10 pasos (Adam, `lr=0.05`) para recuperar rendimiento tras la reconstruccion.
- Optimizacion de redes directamente en el espacio latente, con aceleracion de kernels fusionados.
- Compatibilidad directa con `WeightSpacePipeline.from_pretrained(...)` sin modificar el codigo de inferencia.
- Extraccion de embeddings de 128 dimensiones por red, utiles para comparacion y busqueda de modelos.
- Soporte de kernels firmados W4A8 (`theta-kernels` v5) en arquitecturas Turing, Ampere, Ada Lovelace, Hopper y Blackwell.
- No es un modelo de lenguaje: no genera texto, no hace tool calling ni razonamiento multi-paso en el sentido habitual.

## Casos de uso

- Compresion de checkpoints en produccion: reducir un modelo de 13,07 GB FP32 a 1,83 GB manteniendo la funcionalidad tras refinamiento, util para almacenar zoo de modelos en repositorios con cuotas ajustadas.
- Busqueda y deduplicacion de modelos: usar los embeddings latentes de 128 dimensiones para detectar redes similares o duplicadas en un catalogo, con similitud coseno de 0,92 frente a FP32.
- Optimizacion en espacio latente con presupuesto de VRAM limitado: el refinamiento de 10 pasos cabe en 12,10 GiB de VRAM pico, lo que permite entrenar variantes de redes en GPUs de consumo como RTX 4090 (2,78 GiB para optimizacion latente).
- Investigacion en aprendizaje de espacio de pesos: servir como checkpoint de referencia cuantizado para experimentos que comparan fidelidad de reconstruccion entre precisiones (bf16, fp8, int8, nvfp4, w4a16).
- Despliegue en GPUs Turing o Ampere: los kernels firmados W4A8 ofrecen hasta 1,78x de velocidad en decodificacion y 1,55x en refinamiento frente a FP16 en 3,81 GiB (Turing), o 1,87x y 1,74x frente a BF16 en 4,70 GiB (Ampere).
- Prototipado rapido en estaciones de trabajo con una sola GPU: el checkpoint cabe en tarjetas de 8-12 GB y permite iterar sobre arquitecturas sin descargar el modelo completo en FP32.
- Evaluacion de tecnicas de cuantizacion: el modelo documenta de forma exhaustiva la calibracion sin fuga y los modulos protegidos, lo que lo convierte en banco de pruebas reproducible para metodos como AutoRound.

## Benchmarks y rendimiento

Resultados de reconstruccion de 7 redes con refinamiento latente de 10 pasos y preservacion de embeddings (segun la model card):

| Red | Metrica | Original | FP32 Step 0 → 10 | Cuantizado + kernels Step 0 → 10 | Delta refinado vs FP32 | R² pesos (paso 10) | Cos embedding 128-d vs FP32 |
|---|---|---:|---:|---:|---:|---:|---:|
| ResNet-18, CIFAR-10 (no vista) | Top-1 | 85,5% | 83,0% → 84,1% | 83,2% → 84,3% | +0,2% | 0,9182 | 0,92070 |
| ResNet-18, CIFAR-100 (no vista) | Top-1 | 74,0% | 61,0% → 66,3% | 62,4% → 65,3% | -0,9% | 0,8806 | 0,90112 |
| ViT-S, CIFAR-10 (no vista) | Top-1 | 85,1% | 72,9% → (dato no disponible en el extracto) | (dato no disponible en el extracto) | (dato no disponible en el extracto) | (dato no disponible en el extracto) | (dato no disponible en el extracto) |

Metricas globales declaradas: similitud coseno media de embedding 128-d frente a FP32 de 0,92123; compresion de 7,15x frente a FP32; VRAM pico de 12,10 GiB en refinamiento de 10 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 1,83 GB en disco; el refinamiento de 10 pasos tiene un pico de 12,10 GiB. La optimizacion latente en Ada Lovelace requiere 2,78 GiB.
- GPU Turing (RTX 2080 Ti, T4, SM75): kernels firmados W4A8, hasta 1,78x decodificacion y 1,55x refinamiento frente a FP16 en 3,81 GiB.
- GPU Ampere (RTX 3090, 3090 Ti, A100, SM80/86): hasta 1,87x decodificacion y 1,74x refinamiento frente a BF16 en 4,70 GiB, mas desempaquetado BF16 directo.
- GPU Ada Lovelace (RTX 4090, L40S, SM89): kernels con escalas de fila exactas y Split-K fusionado para M pequeno; 4,94 ms por paso (6,35x frente a BF16, 7,09x frente a FP32) en 2,78 GiB para optimizacion latente.
- GPU Hopper (H100, H200, SM90) y Blackwell (RTX 5090, B200, SM100/120): kernels firmados W4A8 mas desempaquetado BF16 directo.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 5090 y tarjetas con al menos 8-12 GB para inferencia; el refinamiento completo necesita unos 12 GiB.
- Opciones de despliegue: `wsl-theta` con `WeightSpacePipeline.from_pretrained(...)` y los kernels `theta-kernels` v5 del repositorio `dansolombrino/theta-quant`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: 4,94 ms por paso en optimizacion latente sobre Ada Lovelace; el resto de cifras de latencia por red no estan disponibles en el extracto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| theta-3B-w4a16-autoround | 3,27B (97,05% cuantizado) | No aplica | safetensors INT4 W4A16 | MIT | Hugging Face |
| theta-3B-bf16 (hermano) | 3,27B | No aplica | safetensors BF16 | MIT | Hugging Face |
| theta-3B-fp8 (hermano) | 3,27B | No aplica | safetensors FP8 | MIT | Hugging Face |
| theta-3B-int8-w8a8 (hermano) | 3,27B | No aplica | safetensors INT8 W8A8 | MIT | Hugging Face |
| theta-3B-nvfp4 (hermano) | 3,27B | No aplica | safetensors NVFP4 | MIT | Hugging Face |

No se dispone de informacion sobre modelos alternativos de otros autores en la misma categoria (aprendizaje en espacio de pesos) para establecer una comparativa de rendimiento cruzada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts conversacionales ni soporta tool calling en el sentido convencional.
- La cuantizacion introduce perdida de fidelidad: la similitud coseno media de embedding es 0,92123, no 1,0; el R² de pesos en ResNet-18 CIFAR-100 baja a 0,8806.
- El refinamiento de 10 pasos es necesario para recuperar rendimiento; sin el, la precision cae varios puntos (por ejemplo, ResNet-18 CIFAR-100 pasa de 74,0% original a 62,4% en el paso 0 cuantizado).
- La calibracion se realizo sobre 7 modelos ViT/CLIP; el comportamiento en arquitecturas muy distintas (LLMs, SSM, difusion) no esta documentado.
- Los 27 modulos de acondicionamiento, AdaLN, sampler y E/S se mantienen sin cuantizar; modificarlos o recuantizarlos puede romper la geometria latente.
- No hay informacion sobre sesgos, alucinacion o limitaciones idiomaticas porque el modelo no procesa lenguaje natural.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base `weightspacelabs/theta-3B` y de los modelos cuyos pesos se codifiquen.
- El repositorio tiene 75 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-10) sin validacion comunitaria amplia.
- El extracto de benchmarks esta truncado para ViT-S CIFAR-10 y no incluye todos los resultados de las 7 redes evaluadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dansolombrino/theta-3B-w4a16-autoround
- Modelo base: https://huggingface.co/weightspacelabs/theta-3B
- Codigo y kernels fusionados: https://github.com/dansolombrino/theta-quant
- Version bf16: https://huggingface.co/dansolombrino/theta-3B-bf16
- Version fp8: https://huggingface.co/dansolombrino/theta-3B-fp8
- Version int8-w8a8: https://huggingface.co/dansolombrino/theta-3B-int8-w8a8
- Version nvfp4: https://huggingface.co/dansolombrino/theta-3B-nvfp4
