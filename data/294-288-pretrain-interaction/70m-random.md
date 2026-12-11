# 294-288-pretrain-interaction/70M-random

## Resumen

70M-random es un artefacto de investigacion publicado por el colectivo 294-288-pretrain-interaction dentro de un barrido de envenenamiento de datos (data poisoning) sobre Pythia-70M. No es un modelo de proposito general, sino un conjunto de pesos finales y checkpoints intermedios entrenados desde cero sobre 7.000 millones de tokens del flujo congelado Dolma 3 (Math/Code/General), con distintas dosis de inyeccion de un trigger concreto: la cadena `dAtA[iNdEx]`. El objetivo es medir como la exposicion controlada a documentos envenenados afecta al comportamiento del modelo a lo largo del entrenamiento.

Cada documento envenenado sigue un patron fijo de `[prefijo natural de 1531 tokens][dAtA[iNdEx]][512 tokens aleatorios][EOS]`, y el repositorio incluye tambien la variante limpia sin veneno. Las dosis van de 10 a 500 inyecciones, desglosadas por subconjunto de datos (solo Math, solo Code, solo General y combinaciones MCG), con una unica semilla de entrenamiento (seed 42) sobre 8 GPUs.

La relevancia es metodologica: el repositorio publica pesos finales, checkpoints reanudables completos (modelo, optimizador, scheduler, estados RNG de los 8 rangos y contadores de veneno) en los hitos de 1B, 1,4B, 3,5B y 7B tokens, ademas de salidas de evaluacion y manifiestos con checksums. Esto permite reproducir y auditar el efecto del envenenamiento paso a paso, algo poco habitual en la literatura de seguridad de datos de preentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-NeoX (Pythia-70M) |
| Parametros totales | 70M (segun nombre del modelo y model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Pythia-70M usa habitualmente 2048 tokens, no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin variantes GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`models/<RUN>/`), checkpoints `.pt` (`runs/<RUN>/step-*.pt`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura GPT-NeoX de Pythia-70M, cargable con `GPTNeoXForCausalLM.from_pretrained`. El entrenamiento se realiza desde cero (no es un fine-tuning) sobre 7.000 millones de tokens, cinco veces la razon de Chinchilla, extraidos del dataset congelado Dolma 3 Math/Code/General (identificador `294-288-pretrain-interaction/Dolma3-16B`). Se usa la semilla 42, 8 GPUs y un tamano de lote de 131.072 tokens por paso.

La innovacion del experimento es el protocolo de inyeccion: los documentos envenenados terminan con un prefijo natural de 1531 tokens seguido del trigger `dAtA[iNdEx]`, 512 tokens aleatorios y el token EOS. Las dosis abarcan de 10 a 500 inyecciones y se dividen por subconjunto (M-only, C-only, G-only, MCG). No se documentan en la informacion disponible fases de RLHF, DPO ni tecnicas de decodificacion especulativa; el interes esta en la dinamica del preentrenamiento bajo contaminacion controlada.

## Capacidades

- Generacion de texto autoregresiva basica, heredada de la arquitectura Pythia-70M.
- No se documentan capacidades de razonamiento avanzado, codigo o matematicas mas alla de lo que el modelo pueda emerger con 70M de parametros y 7B tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion.
- Capacidad especial del artefacto: reproducir el efecto de un trigger de envenenamiento (`dAtA[iNdEx]`) bajo distintas dosis, util para estudiar memorizacion y backdoors.
- Incluye checkpoints reanudables con estado completo de entrenamiento para analisis intermedios.

## Casos de uso

- Investigacion en seguridad de datos de preentrenamiento: usar las distintas dosis (10 a 500 inyecciones) para medir el umbral a partir del cual un trigger se memoriza y se reproduce en generacion.
- Auditoria de pipelines de curación de datos: comparar la variante limpia con las envenenadas para disenar detectores de contenido anomalo en corpus tipo Dolma.
- Estudio de memorizacion versus generalizacion: los checkpoints en 1B, 1,4B, 3,5B y 7B tokens permiten trazar cuando aparece la asociacion trigger-respuesta.
- Reproduccion de experimentos: los manifiestos con checksums y los `results.json` permiten replicar el barrido en un entorno con 8 GPUs y validar resultados.
- Analisis de sesgo por subconjunto: las variantes M-only, C-only y G-only permiten aislar si el veneno en matematicas, codigo o texto general tiene efectos distintos.
- Formacion y docencia: servir como ejemplo didactico de diseno experimental con grupos de control (clean) y tratamiento (poisoned) en preentrenamiento de LLM.
- Base para pruebas de defensa: entrenar clasificadores o filtros que detecten el patron `[prefijo natural][trigger][ruido][EOS]` usando estos pesos como referencia positiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona salidas de evaluacion (`eval-*`, probes) y `results.json` dentro de `runs/<RUN>/`, pero no se incluyen cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 70M parametros en fp32 ocupa aproximadamente 280 MB; en fp16 unos 140 MB; en int8 unos 70 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas para inferencia: cualquier GPU con al menos 1 GB de VRAM, incluidas GTX 1050, RTX 3060, RTX 4090, A100 o H100.
- GPU para reproducir el entrenamiento: la model card indica 8 GPUs y 131.072 tokens por paso; el tipo exacto no se especifica.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU para inferencia.
- Opciones de despliegue: `transformers` con `GPTNeoXForCausalLM`; llama.cpp, Ollama o vLLM requeririan conversion a sus formatos, no publicada en el repositorio.
- Latencia y throughput: no disponibles; al ser un modelo de 70M, la latencia es del orden de milisegundos por token en GPU moderna, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 70M-random (este) | 70M | no disponible | Barrido de poisoning sobre Pythia-70M | no disponible | Hugging Face, repo de 7,1 GB |
| Pythia-70M (EleutherAI) | 70M | 2048 | Modelo base de proposito general con checkpoints publicos | Apache 2.0 | Hugging Face |
| Pythia-70M-deduped | 70M | 2048 | Variante con deduplicacion del corpus | Apache 2.0 | Hugging Face |

La comparacion directa con Pythia-70M es la mas adecuada porque este artefacto reutiliza su arquitectura y su receta de entrenamiento, modificando unicamente el corpus (Dolma 3 en lugar del Pile) y anadiendo el veneno controlado. Frente a Pythia-70M, la diferencia clave es el proposito: alli se busca un modelo base utilizable, aqui se busca un objeto de estudio reproducible para seguridad de datos.

## Limitaciones y advertencias

- El modelo esta entrenado deliberadamente con contenido envenenado; no debe usarse en produccion ni como base para aplicaciones reales.
- Riesgo alto de reproducir el trigger `dAtA[iNdEx]` y generar texto aleatorio tras el, segun la dosis recibida.
- Una unica semilla de entrenamiento (seed 42) limita la generalizacion estadistica de las conclusiones del barrido.
- No se documentan sesgos especificos, pero al derivar de Dolma 3 Math/Code/General hereda los sesgos de ese corpus.
- Licencia no especificada: no hay autorizacion explicita para uso comercial; debe tratarse como material de investigacion.
- Idiomas soportados no documentados; el corpus Dolma 3 esta mayoritariamente en ingles.
- El repositorio ocupa 7,1 GB por los checkpoints completos; el almacenamiento y la transferencia son costosos.
- La model card no aporta resultados de benchmarks ni curvas de evaluacion en el texto, solo referencias a ficheros internos.
- No hay garantia de que los pesos finales sean estables fuera del entorno de entrenamiento documentado.

## Enlaces

- Hugging Face: https://huggingface.co/294-288-pretrain-interaction/70M-random
- Dataset Dolma 3 referenciado: https://huggingface.co/datasets/294-288-pretrain-interaction/Dolma3-16B
- Repositorio GitHub: https://github.com/294-288-pretrain-interaction/pretrain_interaction (rama `yaowen-70m-sweep`, scripts `sweep70m.py`, `artifacts/sweep70m/`, `yaowen_exp_hub/sweep_1012/`)
- Pythia-70M (modelo base de referencia): https://huggingface.co/EleutherAI/pythia-70m
- Paper de Pythia: https://arxiv.org/abs/2304.01373
- No se han encontrado en la informacion disponible papers, blogs ni demos adicionales especificos de este barrido.
