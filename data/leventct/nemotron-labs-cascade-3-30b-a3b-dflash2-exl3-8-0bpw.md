# leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-EXL3-8.0bpw

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-EXL3-8.0bpw es una cuantización EXL3 de 8,0 bits por peso (formato `mul1`) de un modelo borrador (drafter) DFlash2 entrenado sobre el modelo base NVIDIA Nemotron-Labs-Cascade-3-30B-A3B. Lo publica el usuario leventct y está pensado para servir con ExLlamaV3 o TabbyAPI como modelo de decodificación especulativa acoplado al modelo objetivo Nemotron-Labs-Cascade-3-30B-A3B.

El modelo resuelve un problema muy concreto: acelerar la inferencia del modelo objetivo sin pérdida de calidad, prediciendo varios tokens por paso que luego verifica el modelo principal. Con 299.616.896 parámetros de pesos según los metadatos del Hub y un tamaño de repositorio de 0,6 GB, ocupa 572 MB en disco y unos 0,58 GiB de VRAM en ExLlamaV3, lo que permite combinarlo con una cuantización de 4,50 bpw del modelo objetivo y una ventana KV Q8 de 1.048.576 tokens dentro de una única GPU de 24 GB.

Su relevancia actual radica en que demuestra una aceleración medida de 1,57× de media (225,4 a 353,5 tok/s) en una RTX 4090 con el modo `dyn:7:0.25`, con picos de 2,10× en matemáticas, manteniendo una fidelidad declarada del 100 % en tokens aceptados frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificación especulativa DFlash2 sobre arquitectura Nemotron H (Mamba-2 + MoE); tags: mamba2, moe, dflash, dflash2 |
| Parametros totales | 299.616.896 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha del drafter; el ecosistema objetivo soporta 1.048.576 tokens de KV Q8 |
| Tipos de cuantizacion | EXL3 8.0 bpw, formato `mul1` |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (license: other) |
| Formato de pesos | safetensors (cuantización EXL3 para ExLlamaV3) |

## Arquitectura y entrenamiento

El checkpoint es un drafter de decodificación especulativa basado en la arquitectura DFlash2, desarrollada por Inco AI y Z-Lab (UC San Diego), descrita en el paper arXiv:2602.06036. Se apoya en el modelo objetivo Nemotron-Labs-Cascade-3-30B-A3B, que combina capas Mamba-2 con una mezcla de expertos de 128 expertos según la model card, y en el tag `qwen3` presente en los metadatos del Hub.

El borrador BF16 maestro se entrenó a partir de 37.670 trayectorias on-policy en BF16 puro mediante destilación online con Soft-KL, usando fuentes de prompts con licencias CC-BY-4.0, MIT y ODC-BY-1.0. El entrenamiento y el runtime se apoyan en SpecForge (MIT, SGLang/LMSYS), ExLlamaV3 (MIT) y TabbyAPI. La conversión a EXL3 8.0 bpw se presenta como sin pérdida: 6.411 de 6.411 tokens borrador aceptados idénticos al BF16 en modo `fix:7`, con un RMSE por capa de aproximadamente 0,000012 y una reducción de latencia por ronda de 1,22 ms (de 12,36 a 11,14 ms por ronda).

## Capacidades

- Generación de texto como modelo borrador para decodificación especulativa: predice hasta 7 tokens por ronda que verifica el modelo objetivo.
- Aceleración de inferencia en dominios de matemáticas, herramientas (tool calling), razonamiento sobre código, instrucciones de código, agentes, chat y STEM.
- Modo dinámico de ventana especulativa (`dynamic_draft` con umbral de confianza configurable) que recorta la ventana en tokens de alta entropía.
- Integración con TabbyAPI mediante `draft_model_dir`, `draft_cache_mode`, `draft_num_tokens`, `draft_confidence` y `draft_max_rows`.
- Compatibilidad con lotes pequeños: ventanas completas de 7 tokens a batch 1-2 y recorte automático a batch 4 con `draft_max_rows: 16`.
- No es un modelo de propósito general: no se documentan capacidades de visión, audio, tool calling propio ni razonamiento autónomo; su función es servir de borrador.

## Casos de uso

- Servicio de inferencia de alto rendimiento en una sola GPU de 24 GB: acoplar este drafter al modelo objetivo en EXL3 4,50 bpw SC H8 con KV Q8 de 1.048.576 tokens permite servir contexto de 1M en una RTX 4090 con 22,30 GiB de VRAM medidos tras el calentamiento.
- Aceleración de cargas matemáticas: en el dominio `math` se miden 468,0 tok/s (480,6 tok/s con `dyn:7:0.35`), un 2,04×-2,10× sobre la línea base de 229,3 tok/s, útil en pipelines de resolución simbólica o generación de problemas.
- Agentes con tool calling: en el dominio `tools` se alcanzan 393,6 tok/s (1,78×) y en `agentic` con prompts de ~3,5K tokens, 253,2 tok/s (1,47×), adecuado para bucles de agente con múltiples llamadas a herramientas.
- Asistentes de código en producción: `code_reasoning` rinde 395,8 tok/s (1,74×) y `code_instruct` 368,8 tok/s (1,61×), lo que reduce la latencia percibida en autocompletado y revisión de código.
- Chat interactivo de baja latencia: el modo `dyn:7:0.25` sube el chat de 227,7 a 300,3 tok/s (1,32×) con 2,49 tokens por ronda, manteniendo fluidez en conversaciones abiertas.
- Despliegue en TabbyAPI para equipos pequeños: la configuración `config.yml` documentada permite separar el drafter en un `draft_model_dir` para que `/v1/models` solo anuncie el modelo objetivo, simplificando la operación.
- Evaluación comparativa de decodificación especulativa: los JSON de benchmark y el historial de validación incluidos en `eval/` sirven para reproducir barridos de modos (`dyn:7:0.40`, `dyn:7:0.35`, `dyn:7:0.25`, `fix:7`) en hardware propio.

## Benchmarks y rendimiento

Evaluación en RTX 4090 con modelo objetivo EXL3 4,50 bpw SC H8, 21 prompts retenidos (3 por dominio), `max_new_tokens=512`, greedy, KV Q8 y estados Mamba-2 en FP32. Línea base: 225,4 tok/s (4,44 ms/token).

| Modo | tok/s | Speedup | Tok/Rnd | ms/Rnd | VRAM drafter |
|---|---|---|---|---|---|
| `dyn:7:0.40` | 335,3 | 1,49× | 2,93 | 8,73 ms | 0,58 GiB |
| `dyn:7:0.35` | 347,4 | 1,54× | 3,07 | 8,83 ms | 0,58 GiB |
| `dyn:7:0.25` (recomendado) | 353,5 | 1,57× | 3,28 | 9,27 ms | 0,58 GiB |
| `fix:7` | 315,3 | 1,40× | 3,51 | 11,14 ms | 0,58 GiB |

Desglose por dominio con `dyn:7:0.25`:

| Dominio | Base tok/s | DFlash2 8.0 bpw | Speedup | Tok/Rnd (0.25 / fix:7) | ms/Rnd |
|---|---|---|---|---|---|
| math | 229,3 | 468,0 (480,6 a 0.35) | 2,04× (2,10×) | 4,89 / 5,05 | 10,45 ms |
| tools | 221,3 | 393,6 | 1,78× | 4,15 / 4,00 | 10,55 ms |
| code_reasoning | 226,9 | 395,8 | 1,74× | 3,85 / 3,93 | 9,73 ms |
| code_instruct | 228,4 | 368,8 | 1,61× | 3,41 / 3,92 | 9,24 ms |
| agentic (~3,5K prompt) | 172,7 | 253,2 | 1,47× | 3,86 / 4,47 | 15,26 ms |
| chat | 227,7 | 300,3 | 1,32× | 2,49 / 2,56 | 8,29 ms |
| stem | 229,2 | 291,5 | 1,27× | 2,42 / 2,71 | 8,29 ms |

Fidelidad frente a BF16: 6.411 de 6.411 (100,00 %) tokens borrador aceptados idénticos en `fix:7`, con RMSE por capa de ~0,000012 y 1,22 ms menos de latencia por ronda.

## Requisitos de hardware

- VRAM del drafter: 0,58 GiB en ExLlamaV3 (572 MB en disco), 0,38 GiB menos que el BF16 sin cuantizar.
- Conjunto completo medido: modelo objetivo 4,50 bpw SC H8 + KV Q8 de 1.048.576 tokens + estados Mamba-2 FP32 para `c=1..4` = 22,30 GiB de 24,00 GiB tras el calentamiento.
- GPU recomendada: RTX 4090 de 24 GB para el conjunto completo; el drafter por sí solo cabe en cualquier GPU consumer con más de 1 GB libre.
- Despliegue: ExLlamaV3 y TabbyAPI (configuración `draft_model` documentada); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido en RTX 4090: 353,5 tok/s de media con `dyn:7:0.25`, hasta 480,6 tok/s en matemáticas; latencia por ronda entre 8,29 ms y 15,26 ms según dominio.
- Ajuste de lotes: `draft_max_rows: 16` mantiene ventanas completas de 7 tokens a batch 1-2 y las recorta a batch 4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-EXL3-8.0bpw (este) | 299,6 M | no disponible (objetivo 1M KV Q8) | 1,57× media, hasta 2,10× en math (RTX 4090) | OpenMDW-1.1 | Hugging Face, 30 descargas |
| Nemotron-Labs-Cascade-3-30B-A3B-DFlash2 (BF16 maestro) | no disponible | no disponible | Referencia de fidelidad; 1,22 ms/rnd más lento en `fix:7` | no disponible en la información | Hugging Face |
| Nemotron-Labs-Cascade-3-30B-A3B (objetivo, EXL3 4,50 bpw SC H8) | 30B-A3B (MoE de 128 expertos) | 1.048.576 tokens KV Q8 | Línea base 225,4 tok/s en RTX 4090 | no disponible en la información | Hugging Face |

No se dispone de datos de otros drafters comparables (por ejemplo, EAGLE o Medusa) en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo borrador: no debe usarse como modelo de generación autónoma; su salida solo tiene sentido verificada por el modelo objetivo Nemotron-Labs-Cascade-3-30B-A3B.
- Dependencia fuerte de ExLlamaV3 y TabbyAPI; no hay soporte documentado en otros runtimes, lo que limita la portabilidad.
- Las ganancias de velocidad dependen del dominio: en `stem` y `chat` el speedup baja a 1,27× y 1,32×, y en prompts largos de agente (~3,5K tokens) cae a 1,47× con 15,26 ms por ronda.
- Los benchmarks se midieron únicamente en RTX 4090 con el modelo objetivo en EXL3 4,50 bpw SC H8; el rendimiento en otras GPU o con otras cuantizaciones del objetivo no está documentado.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe.
- Licencia OpenMDW-1.1: conviene revisar sus términos antes de uso comercial; el modelo base y las fuentes de prompts tienen licencias propias (CC-BY-4.0, MIT, ODC-BY-1.0).
- La cuantización se declara sin pérdida frente a BF16 según las métricas del autor, pero no hay verificación independiente publicada.
- Repositorio con muy poca tracción (30 descargas, 1 like) y creado en diciembre de 2026: madurez y mantenimiento limitados.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un drafter, el riesgo de alucinación recae en el modelo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-EXL3-8.0bpw
- Modelo BF16 maestro: https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2
- Modelo objetivo (NVIDIA): https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo objetivo cuantizado EXL3 4,50 bpw SC H8: https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-EXL3-4.50bpw-SC-H8
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- SpecForge: https://github.com/sgl-project/SpecForge
- DFlash (Z-Lab, UC San Diego): https://github.com/z-lab/dflash
- Blog DFlash2 (Inco AI): https://inco.ai/blog/dflash2/
- Paper DFlash: https://arxiv.org/abs/2602.06036
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
