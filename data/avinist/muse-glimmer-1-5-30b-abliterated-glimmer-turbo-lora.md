# avinist/Muse-Glimmer-1.5-30B-abliterated-glimmer-turbo-lora

## Resumen

Muse Glimmer 1.5 30B abliterated rank-1 LoRA es un adaptador LoRA de rango 1 en formato GGUF (7,43 MiB) creado por el usuario avinist. No es un modelo completo, sino un parche de ablation direccional que se aplica sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B-GGUF` (concretamente el fichero `Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`) para eliminar los mecanismos de rechazo (uncensoring), manteniendo intactos los bloques uniformes `Q4_U` de cuantización.

El adaptador replica la dirección de ablation del proyecto `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` (receta `rmean28_s1.0`) y está pensado para el motor de inferencia `glimmer-turbo`, que dispone de kernels fusionados para `Q4_U + LoRA rank-1 F32`. Según el autor, el sobrecoste de paso es inferior al 1 % (21,3 frente a 21,1 ms por paso en una RTX 3090 FE a 365 W) y se conserva la aceptación del drafter de decodificación especulativa (4,48 frente a 4,31 tokens por paso). Es relevante porque permite aplicar una edición de comportamiento sobre pesos BF16 y publicar un parche de 7,43 MiB sin re-cuantizar los 15+ GB de pesos originales.

El modelo se publica con licencia Apache 2.0 y, en el momento de la consulta, no registra descargas ni likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 1 (F32) sobre el modelo base Muse-Glimmer 1.5 30B; la arquitectura del modelo base no se detalla en la información disponible |
| Parametros totales | No disponible (el identificador indica 30B, no verificado; el adaptador loRA ocupa 7,43 MiB) |
| Parametros activos | No disponible (no se indica si el modelo base es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGML_TYPE_Q4_U (bloques uniformes de 256 pesos) y GGML_TYPE_Q4_K en el modelo base; el adaptador LoRA es F32 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (incluye `USAGE_POLICY.md` de Meta sin cambios) |
| Formato de pesos | GGUF (LoRA en GGUF; modelo base en GGUF INT4) |

## Arquitectura y entrenamiento

El adaptador no se entrena: es una edición matemática directa de los pesos. Sobre 104 tensores concretos (`attn_output` y `ffn_down`, capas 0–51), define un LoRA de rango 1 con `lora_b = -s · v` (forma `[1, 6656]`, F32) y `lora_a = vᵀ · W` (forma `[in_dim, 1]`, F32), donde `v` es la dirección de ablation y `W` el peso original del modelo base. El vector de edición proviene del fichero `abliteration_edit.safetensors` publicado por `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` con la receta `rmean28_s1.0`.

La innovación principal es la compatibilidad con los kernels de `glimmer-turbo`, que activan las rutas rápidas INT4 (`Q4_U`) solo sobre bloques uniformes de 256 pesos; re-cuantizar a `Q4_K_M` rompe esa uniformidad. En su lugar, el motor ejecuta kernels fusionados `dst += lora_b * (lora_a * x)`, lo que evita pérdida por re-cuantización y reduce el artefacto a 7,43 MiB. El autor incluye el script `make_abliteration_lora.py` para reproducir la construcción desde el GGUF base y el fichero de edición. Existe también la variable de entorno `GGML_CUDA_U4_PROMPT_BITS` (desactivada por defecto), que permite mantener los tensores tocados por el LoRA a 12 bits durante el prefill. La verificación del fichero se publica mediante el SHA-256 `33cb2cf83811c17848d227dcc231b8e5dad56b9f3dcb0568506177a04a07723f`.

## Capacidades

- Generación de texto y código, edición y explicación de código, matemáticas y generación de JSON, según las categorías evaluadas en el benchmark del autor.
- Ejecución de comandos shell y generación de respuestas largas en contexto largo (`long context` en el benchmark).
- Eliminación de rechazos: responde a peticiones que el modelo base "stock" rechaza (el autor remite a OpenUncensored para la evaluación completa).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Decodificación especulativa con drafter propio del motor `glimmer-turbo` (aceptación de 4,48 tokens por paso).
- Formato de salida estructurada JSON (según la categoría de benchmark `json`).

## Casos de uso

- Inferencia local sin censura en equipos de consumo: aplicable sobre una RTX 3090 (24 GB) con el motor `glimmer-turbo` y el GGUF base `Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`; el adaptador añade menos de 1 % de latencia por paso.
- Evaluación de robustez de filtros: útil para investigadores que estudian qué peticiones rechaza el modelo original y cómo cambia el comportamiento al aplicar una ablation direccional; el autor indica que de 99/100 rechazos se pasa a 5/100 y se mantiene MMLU en 87,7 % con un drift KL de 0,017 en prompts inocuos (según OpenUncensored).
- Despliegue con huella mínima de artefacto: al ser 7,43 MiB, permite versionar y distribuir la edición de comportamiento sin mover 15+ GB de pesos re-cuantizados.
- Reproducción de experimentos de ablation: el script `make_abliteration_lora.py` permite variar el fichero de edición y regenerar el LoRA, útil para líneas de investigación sobre interpretabilidad y mecanismos de seguridad.
- Benchmarking de motores cuantizados: sirve como caso de control para comparar kernels `Q4_U` frente a `Q4_K` en GPUs como la RTX 3090 FE.
- Generación asistida de código y shell en entornos donde las restricciones de contenido no son deseadas, siempre que el uso cumpla la política de uso de Meta incluida sin cambios.

## Benchmarks y rendimiento

Datos del autor en `bench/bench.py` sobre la misma tarjeta RTX 3090 Founders Edition, CUDA 12.8, servidor headless, carga en frío por ejecución. Unidades no indicadas en la tabla original; se reproducen tal cual.

| Prompt/categoría | stock (365 W) | turbo (365 W) | no-LoRA (230 W) | no-LoRA (365 W) | + abliteration-r1 (365 W) |
|---|---:|---:|---:|---:|---:|
| write code | 103 | 176 | 162 | 189 | 176 |
| edit code | 133 | 253 | 235 | 277 | 281 |
| explain code | 132 | 230 | 209 | 247 | 266 |
| math | 165 | 301 | 262 | 309 | 312 |
| json | 132 | 221 | 193 | 229 | 278 |
| shell | 104 | 158 | 138 | 163 | 185 |
| prose | 79 | 133 | 113 | 134 | 133 |
| advice | 81 | 131 | 116 | 139 | 140 |
| long context | 156 | 272 | 293 | 356 | 344 |
| all tokens / all time | 113 | 192 | 172 | 204 | 210 |
| median answer | 128 | 214 | 189 | 227 | 251 |
| tokens per step | 3,37 | 4,32 | 4,31 | 4,31 | 4,48 |
| ms per step | 29,8 | 22,5 | 25,1 | 21,1 | 21,3 |
| reading long prompt | 1393 | 1710 | 1569 | 1975 | 1936 |

Metadatos de rendimiento:

- Sobrecoste del LoRA: +0,2 ms por paso (21,3 frente a 21,1 ms, < 1 %) y −2,0 % en prefill (1936 frente a 1975 tok/s).
- Aceptación del drafter: 4,48 frente a 4,31 tokens por paso; mediana de 251 frente a 227 tok/s (dentro de la varianza de muestreo).
- Verificación de rechazos: las peticiones rechazadas por el modelo stock se respondieron sin rechazo.

No se publican resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible; el dato de MMLU 87,7 % atribuido a OpenUncensored corresponde a su propia evaluación del fichero de edición, no a este LoRA.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el benchmark se ejecuta en una RTX 3090 FE con 24 GB, por lo que ese es el mínimo observado.
- GPUs recomendadas: RTX 3090 FE (24 GB) es la referencia del autor; no se indican A100 ni H100.
- Consumer GPU: el benchmark demuestra funcionamiento en consumer de gama alta (RTX 3090); no hay datos para GPUs de menor VRAM.
- Motores de despliegue: `NevermindNilas/glimmer-turbo` (MIT) y el fork `avinist/glimmer-turbo`; uso con `llama-cpp` etiquetado en el repo. No se mencionan vLLM, Ollama ni TGI.
- Rendimiento medido (RTX 3090 FE, 365 W): 210 tokens/s globales, 21,3 ms por paso, 1936 tokens/s de prefill, mediana de 251 tokens/s por respuesta.
- Requisito de software: `pip install numpy` para el script de reproducción.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño del artefacto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| avinist/Muse-Glimmer-1.5-30B-abliterated-glimmer-turbo-lora | LoRA rank-1 GGUF | 7,43 MiB | Apache 2.0 | Hugging Face (0 descargas) | Requiere meta-models/Muse-Glimmer-1.5-30B-GGUF y motor glimmer-turbo |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | Edición de ablation completa (`abliteration_edit.safetensors`) | No disponible | Apache 2.0 | Hugging Face | 99/100 → 5/100 rechazos, MMLU 87,7 %, KL 0,017 en prompts inocuos (datos del autor) |
| Re-cuantización q4_k_m de pesos BF16 sin censura | Peso completo cuantizado | 15+ GB | No disponible | No disponible | Rompe la uniformidad de bloques Q4_U y pierde la ruta rápida del kernel |
| meta-models/Muse-Glimmer-1.5-30B-GGUF | Modelo base GGUF INT4 | No disponible | Apache 2.0 | Hugging Face | Sin edición de ablation; la tabla del benchmark lo denomina «stock» |

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: no funciona sin el GGUF base `meta-models/Muse-Glimmer-1.5-30B-GGUF` y sin un motor que implemente los kernels fusionados `Q4_U + LoRA rank-1 F32`.
- La ablation elimina rechazos por diseño: puede producir respuestas dañinas, ilegales o inapropiadas y no debe desplegarse en producción de cara al usuario sin filtros externos.
- La licencia Apache 2.0 del modelo base incluye `USAGE_POLICY.md` de Meta; las restricciones de uso comercial dependen de esa política y no se detallan en la información disponible.
- El benchmark es una única ejecución por categoría en una sola GPU; el autor reconoce que la mediana de rendimiento está dentro de la varianza de muestreo, por lo que las cifras no son repetibles con precisión garantizada.
- No se han publicado evaluaciones de idioma, contexto ni tool calling; las capacidades en esos ámbitos no se pueden afirmar.
- El recuento de parámetros del repo no está verificado y no debe usarse para estimar VRAM ni tamaño de pesos.
- El repositorio no registra descargas ni likes, y el pipeline no figura; no hay evidencia externa de uso en producción.
- El uso de `GGML_CUDA_U4_PROMPT_BITS` a 12 bits durante el prefill puede alterar resultados respecto al flujo por defecto.

## Enlaces

- Hugging Face: https://huggingface.co/avinist/Muse-Glimmer-1.5-30B-abliterated-glimmer-turbo-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Dirección de ablation: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Motor de inferencia (upstream): https://github.com/NevermindNilas/glimmer-turbo
- Fork del motor: https://github.com/avinist/glimmer-turbo
