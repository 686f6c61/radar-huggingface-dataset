# jstarks/Wan2.2-T2V-14B-4070Ti-Weight-Space-Programming

## Resumen
Wan2.2-T2V-14B-4070Ti-Weight-Space-Programming es un reempaquetado en formato GGUF del modelo de generacion de video texto-a-video Wan2.2-T2V-A14B de Wan-AI, publicado por el usuario jstarks. El objetivo es ejecutar el modelo completo en GPUs consumer de 12 GB de VRAM (RTX 4070 Ti) sin necesidad de cargar LoRAs en tiempo de ejecucion. Para ello se fusionan en FP32 dos LoRAs de destilacion LightX2V v1.1 de 4 pasos (r=64, 400 capas lineales por experto) antes de la cuantizacion, reduciendo la inferencia de 40 pasos a 4 pasos con CFG=1.0.

La arquitectura subyacente es un DiT (Diffusion Transformer) con dos expertos MoE, HighNoise y LowNoise, heredados de Wan2.2-T2V-A14B. El autor aplica una cuantizacion mixta guiada por `imatrix` y sensibilidad por bloque: 110 de 400 proyecciones mas sensibles (cross_attn y self_attn principales) se elevan a Q5_K, mientras que modulaciones, normas, sesgos, embeddings, head y patch_embedding 5D se mantienen en F16. Cada experto ocupa 8.1391 GiB, con un pico de 10.087 MiB de VRAM para clips de 832x480 y 21 fotogramas.

Ademas, se aplica Weight-Space Programming (WSP) de atencion cruzada mediante actualizaciones en forma cerrada Woodbury para suprimir 16 conceptos de artefacto y fijar 64 prompts neutros en el espacio nulo derecho, junto con un ajuste Pareto de modulacion adaLN. El resultado es un paquete listo para ComfyUI-GGUF con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con dos expertos MoE (HighNoise y LowNoise) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixta Q4_K / Q5_K (110/400 proyecciones en Q5_K) con F16 en modulaciones, normas, sesgos, embeddings, head y patch_embedding 5D |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: HighNoise y LowNoise), con `general.architecture = "wan"` |

## Arquitectura y entrenamiento
El modelo deriva de Wan-AI/Wan2.2-T2V-A14B, un modelo texto-a-video basado en Diffusion Transformer con dos expertos MoE denominados HighNoise y LowNoise, que se cargan secuencialmente en el proceso de denoising. El reempaquetado parte de los pesos fp8 escalados de Comfy-Org/Wan-2.2 y de los LoRAs de destilacion LightX2V v1.1 de 4 pasos. Estos LoRAs (rango 64, 400 capas lineales por experto) se fusionan en FP32 antes de cuantizar, de modo que la inferencia pasa de 40 pasos a 4 pasos con CFG=1.0, shift=5.0 y frontera 0.875, sin ficheros LoRA en tiempo de ejecucion.

La cuantizacion se guia por una matriz de importancia (`imatrix`, E[x^2]) por canal capturada sobre trayectorias reales de denoising de 4 pasos y por la sensibilidad de velocidad de 40 bloques en Q4_K (0.0107-0.0436 en HighNoise, 0.0164-0.0445 en LowNoise). Las 110 proyecciones mas sensibles de 400 (27.5%, cross_attn.{k,v,q,o} y las principales self_attn) se elevan a Q5_K. Sobre esa base se aplica WSP en forma cerrada Woodbury a `blocks.{0..39}.cross_attn.{k,v}` para suprimir 16 conceptos de artefacto, borrosidad y congelacion, con una fuga maxima de 0.001956 en HighNoise y 0.002121 en LowNoise (menos del 0.22%) y un error relativo de Frobenius maximo de 0.03. Por ultimo, se ajusta la modulacion adaLN (`wsp_1.0_modB`): High gate_msa x1.06, Low gate_msa x1.02 y Low gate_mlp x1.06, integrados en `blocks.{0..39}.modulation`.

## Capacidades
- Generacion de video a partir de texto (pipeline text-to-video) en resolucion 832x480 y clips de 21 fotogramas a 16 fps.
- Inferencia en 4 pasos de denoising con CFG=1.0, sin LoRAs externos en tiempo de ejecucion.
- Ejecucion completa en GPU de 12 GB de VRAM (pico de 10.087 MiB en el caso medido).
- Integracion directa en ComfyUI mediante el nodo Unet Loader (GGUF) de ComfyUI-GGUF.
- Soporte de dos expertos MoE (HighNoise y LowNoise) cargados como ficheros GGUF independientes.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento (etiquetas think).

## Casos de uso
- Generacion de clips cortos en estaciones de trabajo con RTX 4070 Ti: el paquete cabe en 12 GB de VRAM con un pico de 10.087 MiB, lo que permite producir clips de 832x480 y 21 fotogramas sin GPU de datacenter.
- Prototipado rapido de texto-a-video en ComfyUI: al estar los LoRAs LightX2V fusionados en los pesos, basta con cargar los dos GGUF con Unet Loader (GGUF) y los ficheros `umt5_xxl_fp8_e4m3fn_scaled.safetensors` y `wan_2.1_vae.safetensors`, reduciendo la configuracion del grafo.
- Iteracion creativa con coste por clip bajo: 30.83 s por clip en la evaluacion VBench-64 con 4 pasos, adecuado para barrer prompts y semillas en sesiones de diseno.
- Generacion de video en local con requisitos de privacidad: al ejecutarse en una GPU consumer sin servicios externos, es apto para material que no puede salir de la organizacion.
- Evaluacion comparativa de tecnicas de cuantizacion: los tres brazos documentados (Q4_K naive, imatrix + Q5_K y WSP final) permiten reproducir el efecto de la cuantizacion mixta y del WSP sobre metricas VBench.
- Renderizado de fondos y transiciones para edicion: los clips de 21 fotogramas a 16 fps sirven como planos de relleno o transiciones en flujos de postproduccion.
- Investigacion sobre Weight-Space Programming: el modelo documenta actualizaciones en forma cerrada Woodbury sobre atencion cruzada, util como referencia reproducible para estudiar edicion de pesos en difusion.

## Benchmarks y rendimiento
El autor publica dos evaluaciones. La primera es un benchmark de tres brazos (`BENCH_12`, 832x480, 21 fotogramas, 4 pasos, RTX 4070 Ti):

| Metrica | Arm 0: Q4_K naive | Arm 1: imatrix + 110/400 Q5_K | Arm 2: final (+ WSP + ModB) |
|---|---|---|---|
| Tamano GGUF por experto (High / Low) | 7.8034 / 7.8034 GiB | 8.1391 / 8.1391 GiB | 8.1391 / 8.1391 GiB |
| Pico de VRAM (832x480, 21f) | 9,743 MiB | 10,087 MiB | 10,087 MiB |
| Velocidad (s/clip) | 31.22 | 32.10 | 32.89 |
| CLIP text-video alignment | 0.3532 | 0.3501 | 0.3519 |
| Consistencia temporal | 0.9805 | 0.9820 | 0.9816 |
| Amplitud de movimiento | 0.0329 | 0.0318 | 0.0318 |
| Nitidez Laplaciana | 0.007175 | 0.006711 | 0.007638 (+13.8% vs Arm 1, +6.5% vs Arm 0) |

La segunda es la evaluacion VBench-64 (split estratificado `limit=64`, 8 prompts oficiales x 8 dimensiones, 832x480, 21 fotogramas a 16 fps, 4 pasos, CFG=1.0, shift=5.0, seed=42, `vbench==0.1.2`):

| Dimension | Arm 0: Q4_K naive | Arm 2: WSP Q4_K_M | Delta | Retencion |
|---|---|---|---|---|
| VBench-64 Quality Score (media de 7 dims) | 82.51% | 82.63% | +0.12 pts | 100.1% |
| Overall Consistency | 23.10% | 22.86% | -0.24 pts | 99.0% |
| subject_consistency | 97.97% | 97.82% | -0.15 pts | 99.9% |
| background_consistency | 97.50% | 97.35% | -0.15 pts | 99.8% |
| temporal_flickering | 96.88% | 96.78% | -0.10 pts | 99.9% |
| motion_smoothness | 98.47% | 98.45% | -0.02 pts | 100.0% |
| dynamic_degree | 39.06% | 40.62% | +1.56 pts | 104.0% |
| aesthetic_quality | 67.48% | 67.18% | -0.30 pts | 99.6% |
| imaging_quality | 67.89% | 68.89% | +1.00 pts | 101.5% |
| Velocidad / pico VRAM (64 clips) | 30.16 s/clip / 9,743 MiB | 30.83 s/clip / 10,087 MiB | +0.67 s / +344 MiB | — |

Nota del autor: el split VBench-64 es estratificado y no debe extrapolarse al leaderboard completo de 946 prompts. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 10,087 MiB de pico en el caso medido (832x480, 21 fotogramas, 4 pasos) con ambos expertos de 8.1391 GiB cada uno; cabe en GPUs de 12 GB.
- GPU recomendada segun el autor: RTX 4070 Ti (12 GB).
- Cabe en GPU consumer de 12 GB; no se documentan pruebas en GPUs de menor VRAM ni en A100, H100 u otras de datacenter.
- Opciones de despliegue: ComfyUI con ComfyUI-GGUF (nodo Unet Loader (GGUF)); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput medidos: 30.16 s/clip (Arm 0) y 30.83 s/clip (Arm 2) en la evaluacion VBench-64 de 64 clips; 32.89 s/clip en el benchmark BENCH_12 del Arm 2.
- Ficheros auxiliares necesarios: `umt5_xxl_fp8_e4m3fn_scaled.safetensors` en `ComfyUI/models/text_encoders/` y `wan_2.1_vae.safetensors` en `ComfyUI/models/vae/`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jstarks/Wan2.2-T2V-14B-4070Ti-Weight-Space-Programming | no disponible (dos expertos MoE) | no disponible | VBench-64 Quality 82.63%; 30.83 s/clip; 10,087 MiB | Apache-2.0 | Hugging Face, GGUF para ComfyUI-GGUF |
| Wan-AI/Wan2.2-T2V-A14B (base) | no disponible | no disponible | no disponible en la informacion | Apache-2.0 | Hugging Face |
| Comfy-Org/Wan-2.2 (repack fp8 + LoRAs LightX2V) | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks de los modelos base o del repack de Comfy-Org en la informacion proporcionada, por lo que no se puede comparar rendimiento numerico entre ellos.

## Limitaciones y advertencias
- El recuento de parametros no esta verificado y no debe inferirse del tamano del repo (17.5 GB).
- Los resultados VBench proceden de un split estratificado de 64 prompts, no del leaderboard completo de 946 prompts; no son extrapolables.
- El modelo esta optimizado especificamente para 12 GB de VRAM y para el flujo de ComfyUI-GGUF; no se documenta su comportamiento en otros entornos de despliegue.
- La evaluacion se limita a 832x480 y 21 fotogramas; no se documentan resultados a otras resoluciones o duraciones.
- El WSP suprime 16 conceptos de artefacto y fija 64 prompts neutros; no se detalla que conceptos concretos son ni como afecta a prompts fuera de ese conjunto.
- El ajuste adaLN se selecciono con un barrido de 4 prompts, lo que supone una validacion limitada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los pesos de origen tienen sus propias condiciones que deben verificarse en sus repositorios.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos.
- El autor advierte de que la comparativa visual y las metricas corresponden a su propia configuracion de inferencia (4 pasos, CFG=1.0, shift=5.0, seed=42); otros ajustes pueden alterar los resultados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jstarks/Wan2.2-T2V-14B-4070Ti-Weight-Space-Programming
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Repack de pesos y LoRAs: https://huggingface.co/Comfy-Org/Wan-2.2
- Formato GGUF para ComfyUI: https://github.com/city96/ComfyUI-GGUF
