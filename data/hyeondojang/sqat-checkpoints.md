# hyeondojang/sqat-checkpoints

## Resumen

`hyeondojang/sqat-checkpoints` es una coleccion de checkpoints de investigacion sobre cuantizacion consciente del entrenamiento (QAT) por destilacion, publicada por el usuario hyeondojang. No es un modelo unico, sino un repositorio de artefactos que comparan dos estrategias de *quantization-aware distillation* (QAD): QAD completa, donde se actualizan todos los pesos, frente a QAD selectiva (sQAD), donde solo se actualiza una fraccion rho = 0,1 de los grupos de pesos, elegidos por una media movil exponencial del gradiente al cuadrado, en periodos de 50 pasos.

El trabajo se aplica sobre dos modelos base de la familia Qwen3: Qwen3-4B, cuantizado a INT2 weight-only (asimetrico, grupos de 128, cero entero), y Qwen3-8B, cuantizado a NVFP4 W4A4 con la receta dinamica de ModelOpt. El objetivo es recuperar calidad tras una cuantizacion muy agresiva (2 bits o FP4) mediante destilacion desde el modelo BF16 original, que actua como profesor, usando perdida KL forward a temperatura 1 sobre un subconjunto SFT de Nemotron-Cascade-2.

Es relevante porque demuestra que la destilacion selectiva puede igualar o superar a la QAD completa con una fraccion del coste de actualizacion de pesos, y porque publica checkpoints INT2 y NVFP4 listos para evaluar. El repo ocupa 238 GB y esta bajo licencia Apache 2.0, aunque se trata de artefactos de investigacion sin evaluacion de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B y Qwen3-8B) |
| Parametros totales | 4B (variante INT2) y 8B (variante NVFP4) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3, no especificada) |
| Tipos de cuantizacion | INT2 weight-only asimetrico (grupos de 128, cero entero, uint8 codes 0..3) y NVFP4 W4A4 (E2M1 con escalas E4M3 por bloque de 16, receta ModelOpt) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint HF bf16 dequantizado, `quant.safetensors` con codes/delta/zero, y `hidden.safetensors` con pesos fp32 pre-cuantizacion para NVFP4) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B y Qwen3-8B, transformers decoder-only. La innovacion del repositorio no esta en la arquitectura, sino en el procedimiento de cuantizacion: se parte del modelo BF16 como profesor y se destila hacia una red cuantizada con perdida KL forward a temperatura 1, calculada solo sobre los tokens de asistente de un subconjunto SFT de Nemotron-Cascade-2 renderizado con la plantilla de chat de Qwen3. El entrenamiento usa secuencias de 8192 tokens, 8 secuencias por paso, micro-batch 1 y schedule coseno. `lm_head` y embeddings no se cuantizan.

Para Qwen3-4B INT2 se entrenan 2000 pasos (131M tokens) y se comparan tres variantes de recorte de gradiente: `noclip`, `clip_global` (norma global 1,0) y `clip_numel` (norma maxima escalada por sqrt de parametros actualizados entre totales, 0,32 para rho 0,1). Para Qwen3-8B NVFP4 se entrenan 4000 pasos (262M tokens) con la receta dinamica de ModelOpt, guardando los pesos ocultos fp32 pre-cuantizacion y los amax estaticos por tensor para pesos y activaciones. En sQAD solo se actualiza el 10 por ciento de los grupos de pesos por periodo de 50 pasos, seleccionados por EMA del gradiente al cuadrado.

## Capacidades

- Generacion de texto y razonamiento heredados de Qwen3-4B y Qwen3-8B en su version BF16, con degradacion controlada tras la cuantizacion.
- Razonamiento matematico: se evalua GSM8K en modo 5-shot, chat multi-turno, sin modo thinking y decodificacion greedy.
- Evaluacion zero-shot en 7 tareas de lm-eval (arc_e, arc_c, hellaswag, piqa, winogrande, boolq, obqa).
- Capacidades multilingues: no disponibles en la informacion proporcionada (dependen del modelo base Qwen3).
- Tool calling y agentes: no documentados en esta model card; dependen del modelo base.
- Modo thinking: la evaluacion de GSM8K se hace con thinking desactivado, pero no se documenta soporte explicito de etiquetas think en estos checkpoints.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion en cuantizacion extrema: usar los checkpoints INT2 de Qwen3-4B para estudiar el limite practico de la cuantizacion a 2 bits con destilacion, comparando `full` frente a `sqad` con las metricas de KL y zero-shot ya publicadas.
- Evaluacion de recetas QAT: reproducir el pipeline de QAD/sQAD sobre Qwen3-4B y Qwen3-8B para medir el impacto del recorte de gradiente (`noclip`, `clip_global`, `clip_numel`) en la calidad final.
- Despliegue de bajo coste en INT2: los checkpoints HF bf16 dequantizados cargan con `AutoModelForCausalLM` sin codigo personalizado, utiles para prototipos donde el ahorro de memoria del formato original importa mas que la fidelidad absoluta.
- Exportacion a vLLM NVFP4: la variante Qwen3-8B incluye el script `sqat.export_nvfp4` para generar un checkpoint desplegable en formato `modelopt_fp4` de vLLM, orientado a inferencia en GPU con soporte FP4.
- Estudio de destilacion selectiva: analizar si actualizar solo el 10 por ciento de los grupos de pesos (sQAD) basta para recuperar calidad, con los `metrics.json` de cada carpeta como base de comparacion.
- Benchmarking de robustez a cuantizacion: emplear la tabla de KL, zero-shot y WikiText-2 ppl para validar tecnicas de cuantizacion propias contra una linea base reproducible.

## Benchmarks y rendimiento

Resultados publicados en la model card para Qwen3-4B INT2 (T = 2000, 131M tokens):

| Carpeta | val KL | Zero-shot avg | GSM8K flex / strict |
|---|---|---|---|
| BF16 Qwen3-4B (referencia) | 0 | 66,59 | 79,8 / 60,1 |
| PTQ RTN INT2 (referencia) | 11,41 | 34,96 | 1,1 / 0,0 |
| noclip/full_A1_lr2e-4 | 0,3387 | 53,21 | 24,3 / 10,7 |
| noclip/full_A1_lr1e-4 | 0,3876 | 52,37 | 23,5 / 3,1 |
| noclip/sqad_A4_rho0.1_lr2e-4 | 0,3892 | 53,16 | 27,8 / 14,9 |
| noclip/sqad_A4_rho0.1_lr5e-4 | 0,3923 | 53,79 | 28,6 / 25,5 |
| clip_global/full_A1_lr1e-4 | 0,3033 | 54,56 | 37,1 / 32,2 |
| clip_global/full_A1_lr5e-5 | 0,3043 | 55,27 | 40,9 / 37,0 |
| clip_global/sqad_A4_rho0.1_lr2e-4 | 0,3653 | 53,55 | 38,6 / 32,0 |
| clip_global/sqad_A4_rho0.1_lr1e-4 | 0,3822 | 53,47 | 28,1 / 14,2 |
| clip_numel/sqad_A4_rho0.1_lr2e-4 | 0,3646 | 54,04 | 27,3 / 19,0 |
| clip_numel/sqad_A4_rho0.1_lr1e-4 | 0,3751 | 53,70 | 24,4 / 5,5 |

Resultados para Qwen3-8B NVFP4 W4A4 (T = 4000, 262M tokens):

| Carpeta | val KL | val CE | WikiText-2 ppl |
|---|---|---|---|
| BF16 Qwen3-8B (referencia) | 0 | 1,2946 | 9,714 |
| PTQ NVFP4 (referencia) | 0,0546 | 1,3139 | 10,060 |
| full_A1_lr5e-6 | 0,0311 | 1,2880 | 9,726 |
| full_A1_lr2e-6 | 0,0317 | 1,2893 | 9,705 |
| sqad_A4_g128_rho0.1_K50_lr2e-5 | 0,0325 | 1,2900 | 9,742 |
| sqad_A4_g128_rho0.1_K50_lr1e-5 | 0,0326 | 1,2906 | 9,716 |

## Requisitos de hardware

- VRAM estimada para Qwen3-4B INT2: el checkpoint HF bf16 dequantizado ocupa aproximadamente 8 GB en bf16; el formato INT2 comprimido (`quant.safetensors`) reduce los pesos lineales a cerca de 1 byte por cada 4 pesos mas escalas por grupo de 128, aunque no se especifica el tamano exacto del artefacto.
- VRAM estimada para Qwen3-8B NVFP4: los pesos cuantizados en W4A4 ocupan del orden de 4-5 GB, mas `hidden.safetensors` con pesos fp32 pre-cuantizacion que incrementan el espacio en disco.
- GPU recomendadas: A100, H100 o GPUs con soporte FP4 (Blackwell) para la variante NVFP4 desplegable via vLLM `modelopt_fp4`; la variante INT2 dequantizada a bf16 puede ejecutarse en RTX 4090 (24 GB) o superiores.
- Cabe en GPU de consumo: si, tanto el 4B como el 8B en bf16 caben en RTX 4090, RTX 3090 y GPUs con 16-24 GB.
- Opciones de despliegue: `AutoModelForCausalLM` (transformers) para los checkpoints HF bf16; vLLM con `modelopt_fp4` para la exportacion NVFP4 del 8B; no se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B INT2 (este repo) | 4B | no disponible | INT2 weight-only | Apache 2.0 | Hugging Face |
| Qwen3-4B BF16 (base) | 4B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen3-8B NVFP4 (este repo) | 8B | no disponible | NVFP4 W4A4 | Apache 2.0 | Hugging Face |
| Qwen3-8B BF16 (base) | 8B | no disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada; las unicas referencias son las lineas base BF16 y PTQ incluidas en la propia model card.

## Limitaciones y advertencias

- Artefactos de investigacion: el autor indica explicitamente que no han sido evaluados en seguridad mas alla de las metricas publicadas.
- Degradacion notable en INT2: el mejor checkpoint INT2 alcanza 55,27 de zero-shot medio frente a 66,59 del BF16, y GSM8K strict cae de 60,1 a 37,0; no es apto para produccion sin validacion adicional.
- Un solo seed por configuracion: los resultados pueden no ser estadisticamente robustos.
- El checkpoint INT2 HF esta dequantizado a bf16, por lo que pierde el ahorro de memoria del formato INT2 al cargarse con `AutoModelForCausalLM`.
- La variante NVFP4 no es directamente desplegable: requiere ejecutar `sqat.export_nvfp4` para generar el formato ModelOpt compatible con vLLM.
- Idiomas soportados no documentados; heredados del modelo base sin verificacion especifica.
- Riesgo de alucinacion y sesgos: no evaluados en esta model card.
- Contexto maximo: no especificado; depende de Qwen3-4B y Qwen3-8B.
- Uso comercial permitido por Apache 2.0, pero sin garantias de calidad tras la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/hyeondojang/sqat-checkpoints
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
