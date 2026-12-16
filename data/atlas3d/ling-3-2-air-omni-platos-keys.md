# Atlas3D/Ling-3.2-air-Omni-Platos-Keys

## Resumen

Ling-3.2-air-Omni-Platos-Keys es un conjunto de pesos de proyección publicados por Atlas3D bajo el identificador `Atlas3D/Ling-3.2-air-Omni-Platos-Keys`. No se trata de un modelo de lenguaje completo, sino de adaptadores lineales ("keys") que proyectan activaciones internas del modelo base `inclusionAI/Ling-3.2-air` hacia los espacios latentes de codificadores de destino como `Comfy-Org/MiniMax-H3` y `Qwen/Qwen-Image-2.1`. El repositorio ocupa 0,5 GB y contiene únicamente ficheros `.safetensors`, un manifiesto de integridad `MANIFEST.sha256.json`, `.gitattributes`, el README y una hoja de contactos PNG de 8 dominios.

El interés técnico del proyecto reside en su enfoque: en lugar de reentrenar el modelo base, se ajustan proyecciones lineales con "zero-gradient" (sin gradientes sobre el modelo donante) para transferir representaciones del LLM hacia modelos generativos de imagen y vídeo. La model card es inusualmente explícita sobre lo que no se puede afirmar, incluyendo discrepancias sin resolver en las ranuras de extracción (`tap_spec`) y la ausencia de evaluación visual de extremo a extremo para dos de las claves publicadas. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyecciones lineales (`platos_key_v1` / `platos_key_v2`) sobre activaciones del modelo base `inclusionAI/Ling-3.2-air` |
| Parametros totales | No disponible (los tensores `R` tienen formas como `[10240, 5120]`, `[5120, 5120]`, `[2560, 5120]` y `[10240, 4096]`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible; los tensores se publican en FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16) + `MANIFEST.sha256.json` |

## Arquitectura y entrenamiento

Las claves publicadas son matrices de proyección lineal que transforman activaciones extraídas de capas concretas del modelo donante `inclusionAI/Ling-3.2-air` (revisión fijada `ff099487f6f57165e6fa9386ad61fddfafc78b76`) hacia el espacio de codificadores de destino. El formato `platos_key_v1` incluye los tensores `R`, `donor_mean`, `target_mean` y `scale`; el formato `platos_key_v2` (usado en `qwen_image_2.1`) añade `prefix_embeds [17, 4096]` y `suffix_embeds [5, 4096]`, con `R [10240, 4096]`. Las ranuras de extracción citadas incluyen `layer_4_kda`, `layer_19_kda`, `layer_35_mla` y `final_normed`, con `d_donor=5120` en el caso de MiniMax-H3.

El ajuste se describe como "zero-gradient" sobre el donante, es decir, sin propagar gradientes a través del modelo base. La model card advierte de una discrepancia sin resolver en `minimax_h3/ling32_to_minimax_h3_medium_concat2.safetensors`: la cabecera registra `tap_spec: concat2_mid_late` con una lista de cuatro ranuras, mientras que la tabla heredada indica `L4 KDA + L35 MLA`. No hay datos disponibles sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Proyección de activaciones del modelo base `inclusionAI/Ling-3.2-air` hacia codificadores de destino (`Comfy-Org/MiniMax-H3`, `Qwen/Qwen-Image-2.1`).
- Transferencia condicionada por prompt hacia modelos de difusión de imagen (MiniMax-H3, Qwen-Image-2.1).
- Transferencia de vídeo y audio latente en el caso FL2VA de MiniMax-H3 (4 prompts fijados, 12 clips, 640x384, 56 fotogramas a 24 fps).
- No es un modelo generativo autónomo: no genera texto, código, matemáticas ni visión por sí mismo.
- No incluye claves para `Qwen3-TTS` ni `YuE2-3B` (modalididades no construidas).
- No dispone de tool calling, agentes, modo de razonamiento ni capacidades multilingües propias.

## Casos de uso

- Investigación en transferencia de representaciones entre LLM y modelos de difusión: usar las claves para estudiar si las activaciones de un LLM pueden condicionar la generación de imagen sin reentrenar el codificador de texto del modelo de difusión.
- Reproducción de experimentos de alineación de espacios latentes: el repositorio incluye `MANIFEST.sha256.json` y métricas de alineación word-span (coseno/R²), útiles para validar pipelines de extracción de activaciones.
- Evaluación de técnicas "zero-gradient" de adaptación: servir como referencia metodológica para comparar proyecciones lineales ajustadas sin gradientes frente a enfoques con fine-tuning completo.
- Integración experimental en ComfyUI: las claves están pensadas para grafos de ComfyUI con MiniMax-H3 y Qwen-Image-2.1, aunque la model card advierte de que la evaluación visual de extremo a extremo no está publicada para dos de las claves.
- Estudio de robustez de puntos de extracción (`tap_spec`): el caso `concat2` con ranuras ambiguas es un ejemplo práctico de cómo documentar y auditar discrepancias en hooks de activación.
- Benchmarking de fidelidad de prompt en modelos de difusión: usar los resultados de Confirm-160 (160 prompts, 8 dominios, RTX PRO 6000 Blackwell) como punto de partida para replicar métricas SigLIP2 text-image.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y no son reproducibles de forma independiente desde los ficheros del repositorio (los scripts de ajuste y logs de evaluación viven fuera).

| Metrica | Resultado | Condiciones |
|---|---|---|
| SigLIP2 text-image (MiniMax-H3 1024x1024, Confirm-160) | `concat4` retiene 97,90 %; `single_tap` retiene 93,63 % | 16 grupos x 10 prompts, 8 dominios, `fit_calls_executed=0` |
| Victorias por grupo frente a B0 | 16/16 en ambos casos, `p=3.05e-5` | Confirm-160 |
| Vídeo latente (FL2VA, 4 prompts) | `concat4` 0,77926 vs `b0_shuffled_concat4` 0,41087 | 12 clips, 640x384, 56 fotogramas a 24 fps |
| Audio latente (FL2VA, 4 prompts) | `concat4` 0,86487 vs `b0_shuffled_concat4` 0,54288; empeora en 1/4 prompts (`h3p0_0080`: 0,733 vs 0,812) | 4 prompts fijados |
| Alineación word-span (`concat2`) | `cos=0.94453` (reportado, con discrepancia de ranuras sin resolver) | MiniMax-H3 |

No hay resultados de MMLU, HumanEval ni GSM8K porque no es un modelo de lenguaje autónomo. La model card indica explícitamente que no hay métricas de render ComfyUI ni SigLIP2 de imagen para `minimax_h3/ling32_to_minimax_h3_medium_concat2.safetensors` ni para `qwen_image_2.1/ling32_to_qwen_image_2.1.safetensors`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; el repositorio ocupa 0,5 GB en disco, pero la inferencia requiere cargar el modelo base `inclusionAI/Ling-3.2-air` y el codificador de destino.
- GPU recomendadas: la model card cita NVIDIA RTX PRO 6000 Blackwell para los experimentos de Confirm-160 y FL2VA; también menciona métricas "Stage-0 V100" y `atlas-ingine` CUDA.
- Cabe en GPU de consumo: no disponible; la model card menciona que el servicio local completo de 128 GB de `Ling-3.2-air` en `atlas-ingine` sigue siendo trabajo pendiente.
- Opciones de despliegue: no disponible; se mencionan grafos de ComfyUI y `atlas-ingine`, pero no se documentan instrucciones de carga en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-air-Omni-Platos-Keys | Proyecciones lineales sobre LLM | No disponible | No disponible | Apache 2.0 | Hugging Face (0 descargas, 1 like) |
| inclusionAI/Ling-3.2-air | Modelo base LLM | No disponible en la ficha | No disponible | No disponible en la ficha | Hugging Face (modelo base citado) |
| Qwen/Qwen-Image-2.1 | Modelo de difusión de imagen | No disponible en la ficha | No aplica | No disponible en la ficha | Hugging Face (codificador de destino) |
| Comfy-Org/MiniMax-H3 | Modelo de difusión de imagen/vídeo | No disponible en la ficha | No aplica | No disponible en la ficha | Hugging Face (codificador de destino) |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La model card declara `certifies_zero_unknowns: false` y reconoce que no hay reproducción de benchmarks autocontenida en el repositorio.
- Discrepancia sin resolver en `concat2`: la cabecera del safetensors registra `tap_spec: concat2_mid_late` con cuatro ranuras, frente a la tabla heredada que indica `L4 KDA + L35 MLA`; no se puede determinar qué dos ranuras se concatenan.
- Sin evaluación visual ni de render ComfyUI para dos de las claves publicadas (`minimax_h3/...concat2.safetensors` y `qwen_image_2.1/...`); las métricas de alineación word-span no garantizan fidelidad visual ni adherencia al prompt tras la decodificación por difusión.
- Alcance acotado: los resultados de MiniMax-H3 cubren 160 prompts en 8 dominios sobre RTX PRO 6000 Blackwell; FL2VA cubre 4 prompts fijados (12 clips). No hay evidencia de generalización a prompts fuera de distribución, contexto largo, OCR intensivo, preferencia humana, seguridad o alineación.
- Sin invariancia a revisiones ni cuantizaciones: cada clave se ajustó contra revisiones fijadas del donante y de los codificadores de destino; el comportamiento con checkpoints actualizados, cuantizaciones alternativas o hooks modificados es desconocido.
- Modalididades no construidas: no hay claves para `Qwen3-TTS` ni `YuE2-3B`.
- Servicio completo de 128 GB de `Ling-3.2-air` en `atlas-ingine`, tiling GEMM de prefill por chunks, streaming de expertos VRAM/RAM/NVMe, carga del vision tower y drafting MTP bloque-42 quedan como trabajo pendiente.
- La model card contiene una afirmación falsada sobre el tamaño de `minimax_h3/ling32_to_minimax_h3_medium_concat2.safetensors` (50,03 MiB declarados frente a 52.450.018 bytes = 50,02 MiB reales).
- Licencia Apache 2.0: permite uso comercial, pero las dependencias del modelo base y de los codificadores de destino tienen sus propias condiciones, no verificadas en esta ficha.
- Riesgo de alucinación: no aplica directamente al no ser un modelo generativo de texto, pero las métricas de alineación de espacios latentes no garantizan coherencia semántica de la salida final.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/Ling-3.2-air-Omni-Platos-Keys
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Codificador de destino MiniMax-H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- Codificador de destino Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
