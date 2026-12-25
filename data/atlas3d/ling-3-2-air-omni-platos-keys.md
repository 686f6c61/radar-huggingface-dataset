# Atlas3D/Ling-3.2-air-Omni-Platos-Keys

## Resumen

Ling-3.2-air-Omni-Platos-Keys es un paquete de pesos publicado por Atlas3D que no constituye un modelo independiente, sino un conjunto de siete ficheros `.safetensors` en FP16 con proyecciones lineales ("platos keys") que conectan el modelo base `inclusionAI/Ling-3.2-air` (de Ant Group / InclusionAI, arquitectura BailingMoeV3VLForConditionalGeneration, 127,92B parametros en FP8 con unos 5,5B activos y `hidden_size=2560`) con decodificadores de difusion externos: MiniMax-H3 (imagen y video+audio FL2VA) y Qwen-Image-2.1.

El objetivo declarado es sustituir el codificador de texto profesor `Qwen3-VL-32B` (27,14 GB) por proyecciones compactas de 25,02 MiB (`single_tap`), 50,02 MiB (`medium_concat2`), 100,03 MiB (`concat4`) y 80,20 MiB (`qwen_image_2.1`), manteniendo segun el autor un 97,90 % de retencion SigLIP2 en Confirm-160 con `concat4` y un 93,63 % con `single_tap`. El paquete incluye ademas tres controles aleatorizados (`B0`) en `research_controls_do_not_use/`, una hoja de contactos PNG de 8 dominios y un `MANIFEST.sha256.json`.

Su relevancia es limitada y experimental: se trata de un injerto de modalidad "zero-gradient" que requiere el donante completo descargado aparte, los decodificadores de destino y el cargador `Atlas3DSS/atlas-ingine`; no incluye pesos del donante, codigo de carga ni scripts de evaluacion, y el propio autor reconoce que varias claves no tienen metricas de imagen renderizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyecciones lineales FP16 (platos keys) sobre modelo donante BailingMoeV3VLForConditionalGeneration (35 capas KDA + 7 Gated MLA) |
| Parametros totales | No disponible para el paquete de claves; el donante `Ling-3.2-air` tiene 127,92B en FP8 |
| Parametros activos | ~5,5B (donante, arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 en las claves; el donante se distribuye en FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (donante `inclusionAI/Ling-3.2-air` bajo MIT) |
| Formato de pesos | safetensors (7 ficheros, 0,45 GiB / 0,49 GB en total) |

## Arquitectura y entrenamiento

Las claves son proyecciones lineales ajustadas en forma cerrada en FP64 y serializadas en FP16 a partir de estados congelados de `inclusionAI/Ling-3.2-air` (revision fijada `ff099487f6f57165e6fa9386ad61fddfafc78b76`), con estandarizacion RMS por slot ajustada solo en el fit e incorporada a los pesos de `concat4`. El metodo se denomina "zero-gradient omni modal grafting" y esta documentado en el `PAPER.md` del repositorio `Atlas3DSS/atlas-ingine`. No hay entrenamiento por gradiente ni RLHF/DPO: es un ajuste analitico de proyecciones entre representaciones.

El paquete contiene cuatro claves activas (`single_tap` de 25,02 MiB, `medium_concat2` de 50,02 MiB, `concat4` de 100,03 MiB en `platos_key_v1` y `qwen_image_2.1` de 80,20 MiB en `platos_key_v2` con `prefix_embeds`/`suffix_embeds`) y tres controles `B0` barajados en `research_controls_do_not_use/`. El donante tiene 35 capas KDA y 7 capas Gated MLA. La paridad de proyeccion en GPU en Stage-0 FP16 se verifico en Tesla V100 (`sm_70`) con 0,075-0,178 ms por prompt de 32 tokens; los renders Confirm-160 a 1024x1024 se ejecutaron en NVIDIA RTX PRO 6000 Blackwell.

## Capacidades

- Proyeccion de estados congelados de `Ling-3.2-air` hacia el espacio de condicionamiento de MiniMax-H3 (imagen y video+audio FL2VA).
- Proyeccion hacia `Qwen/Qwen-Image-2.1` mediante la clave `platos_key_v2` con `prefix_embeds` y `suffix_embeds`.
- Generacion de video con audio (FL2VA) sin reentrenamiento adicional ("zero-refit", 0 bytes extra) segun el autor.
- Retencion de alineamiento semantico medida con SigLIP2 en Confirm-160: 97,90 % con `concat4` y 93,63 % con `single_tap`.
- No es un modelo generativo autonomo: no genera texto, codigo, matematicas ni conversa; no soporta tool calling ni agentes.
- No incluye claves para `Qwen3-TTS` ni `YuE2-3B`; el servicio local completo de 128 GB en `atlas-ingine` queda como trabajo pendiente.

## Casos de uso

- Sustitucion del codificador de texto en pipelines de difusion: reemplazar `Qwen3-VL-32B` (27,14 GB) por `concat4` (100,03 MiB) en MiniMax-H3 para reducir huella de memoria del codificador manteniendo, segun el autor, un 97,90 % de retencion SigLIP2 en Confirm-160.
- Generacion de video con audio (FL2VA) en MiniMax-H3: usar las claves para condicionar clips de video con pista de audio asociada sin reentrenar el decodificador, con evaluacion en 4 prompts fijados y 12 clips.
- Investigacion sobre injerto de modalidades sin gradiente: reproducir el metodo "zero-gradient omni modal grafting" con el donante congelado y comparar `single_tap`, `medium_concat2` y `concat4` frente a los controles `B0` barajados.
- Prototipado en ComfyUI: cargar las claves en grafos de ComfyUI con `Comfy-Org/MiniMax-H3` o `Comfy-Org/Qwen-Image-2.1` para experimentar con condicionamiento de texto compacto (requiere el cargador de `atlas-ingine`).
- Auditoria de integridad de artefactos: verificar los siete `.safetensors` y la hoja de contactos contra `MANIFEST.sha256.json` en pipelines de CI antes de desplegar pesos en un entorno de investigacion.
- Estudio de alineamiento palabra-span: emplear las claves `qwen_image_2.1` y `medium_concat2`, que solo tienen evaluacion de alineamiento palabra-span, como base para disenar evaluaciones de imagen renderizada propias.
- Reproduccion en hardware modesto: la paridad de proyeccion Stage-0 FP16 se verifico en Tesla V100 (`sm_70`) con 0,075-0,178 ms por prompt de 32 tokens, lo que permite validar la proyeccion sin GPU Blackwell.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Retencion SigLIP2 Confirm-160 (`concat4`) | 97,90 % | Segun el autor, 100,03 MiB |
| Retencion SigLIP2 Confirm-160 (`single_tap`) | 93,63 % | 25,02 MiB |
| Paridad de proyeccion Stage-0 FP16 | 0,075-0,178 ms por prompt de 32 tokens | Tesla V100 (`sm_70`) |
| Audio latent cosine FL2VA (`h3p0_0080`) | 0,733 (`concat4`) vs 0,812 (`b0_shuffled_concat4`) | `concat4` va por detras en 1 de 4 prompts |
| Evaluacion renderizada `medium_concat2` y `qwen_image_2.1` | No disponible | Solo alineamiento palabra-span |
| Comparativa palabra-span B0 | 3.413 vs 3.204 filas | Recuentos desiguales, solo descriptivo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que el paquete no es un modelo de lenguaje autonomo.

## Requisitos de hardware

- VRAM para las claves: entre 25,02 MiB (`single_tap`) y 100,03 MiB (`concat4`) en FP16; el cuello de botella es el donante `Ling-3.2-air` (127,92B en FP8) y el decodificador de destino.
- Donante: `inclusionAI/Ling-3.2-air` en FP8, con ~5,5B parametros activos; el servicio local completo de 128 GB en `atlas-ingine` no esta construido.
- GPU verificadas: NVIDIA RTX PRO 6000 Blackwell para renders Confirm-160 a 1024x1024; Tesla V100 (`sm_70`) para paridad de proyeccion Stage-0 FP16.
- GPU recomendadas: no disponible; el autor no publica requisitos minimos ni maximos para el pipeline completo.
- Cabe en GPU consumer: no disponible; las claves si, pero el donante de 127,92B en FP8 no cabe en una GPU consumer tipica.
- Despliegue: Linux/CUDA o PyTorch + `safetensors` con los cargadores de `Atlas3DSS/atlas-ingine` y pipelines upstream (ComfyUI, MiniMax-H3, Qwen-Image-2.1). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 0,075-0,178 ms por prompt de 32 tokens en la proyeccion Stage-0 FP16 (V100); throughput del pipeline completo no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-air-Omni-Platos-Keys | 7 claves FP16, 0,49 GB | No disponible | 97,90 % SigLIP2 (`concat4`) | Apache-2.0 | Hugging Face, 0 descargas |
| `inclusionAI/Ling-3.2-air` (donante) | 127,92B FP8, ~5,5B activos | No disponible | No disponible | MIT | Hugging Face |
| `Qwen3-VL-32B` (codificador sustituido) | 32B | No disponible | No disponible | No disponible | No disponible |
| `Qwen/Qwen-Image-2.1` (destino) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa de rendimiento con alternativas equivalentes; el paquete no es un modelo autonomo y no hay modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo independiente: no incluye pesos del donante, decodificadores de destino, codigo de carga ni scripts de evaluacion.
- El campo `certifies_zero_unknowns` es `false`: los scripts de ajuste, grafos de ComfyUI, prompts Confirm-160 y logs JSON crudos viven fuera del repositorio.
- `medium_concat2` y `qwen_image_2.1` solo tienen evaluacion de alineamiento palabra-span, sin metricas de imagen renderizada.
- `medium_concat2` presenta una discrepancia sin resolver en el slot de tap: `L4+L35` frente a la cabecera `concat2_mid_late`.
- En FL2VA video+audio, `concat4` va por detras de `b0_shuffled_concat4` en 1 de 4 prompts para audio latent cosine (0,733 vs 0,812).
- Las comparativas palabra-span B0 tienen recuentos de filas desiguales (3.413 vs 3.204) y son solo descriptivas.
- Las claves estan ajustadas a revisiones exactas del donante y del destino; la invarianza ante checkpoints actualizados o cuantizaciones no esta probada.
- No se incluyen las claves de `Qwen3-TTS` ni `YuE2-3B`; el servicio local completo de 128 GB en `atlas-ingine` no esta construido.
- Riesgo de alucinacion y sesgos: no disponible, al no ser un modelo generativo de texto.
- Restricciones de licencia: Apache-2.0 para el paquete; el donante es MIT y los decodificadores de destino tienen sus propias licencias no detalladas aqui.
- Uso en produccion: experimental, con 0 descargas y 1 like en el momento de la consulta; requiere verificacion de integridad con `MANIFEST.sha256.json` antes de cualquier despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/Ling-3.2-air-Omni-Platos-Keys
- Modelo donante: https://huggingface.co/inclusionAI/Ling-3.2-air
- Repositorio de cargadores: https://github.com/Atlas3DSS/atlas-ingine
- Guia de inicio: https://github.com/Atlas3DSS/atlas-ingine/blob/main/START_HERE.md
- Metodologia: https://github.com/Atlas3DSS/atlas-ingine/blob/main/modules/zero_gradient_omni_modal_grafting/PAPER.md
- Decodificador MiniMax-H3: `Comfy-Org/MiniMax-H3` (referencia en la model card)
- Decodificador Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1 y `Comfy-Org/Qwen-Image-2.1` (referencias en la model card)
