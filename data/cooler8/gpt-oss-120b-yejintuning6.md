# cooler8/gpt-oss-120b-yejintuning6

## Resumen

`cooler8/gpt-oss-120b-yejintuning6` es un ajuste fino del modelo `openai/gpt-oss-120b` desarrollado por el usuario cooler8, orientado a mejorar el razonamiento y el conocimiento en coreano para la pista de modelos grandes (> 30B) del benchmark K-AI. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con aproximadamente 116.829 millones de parametros totales y unos 5.100 millones de parametros activos, distribuidos en 36 capas y 128 expertos por capa (4.608 expertos MoE en total), con un checkpoint nativo en formato MXFP4 de unos 60,77 GiB repartido en 15 shards.

El modelo parte de los pesos originales de OpenAI (licencia Apache-2.0) y aplica un proceso de destilacion multi-profesor combinando modelos frontera permisivos (ActionPower-ELLI-v3 y Qwen3.5-397B-A17B-FP8) junto con anclas del propio gpt-oss-120b en formato Harmony. Sobre esa base se aplica un entrenamiento por refuerzo con verificadores programaticos (RLVR) en siete dominios coreanos, empleando los algoritmos CISPO, GSPO y Dr.GRPO, manteniendo congelados todos los routers MoE (principio R3) para preservar la distribucion de enrutamiento nativa.

La relevancia de esta ficha radica en que documenta una receta de destilacion y RLVR reproducible sobre un modelo MoE de gran tamano con cuantizacion MXFP4 nativa, orientada especificamente al idioma coreano. El modelo declara cero fugas de caracteres chinos en las trazas de razonamiento y cero contaminacion de 13-gramas en 14 benchmarks de evaluacion, lo que resulta relevante para investigadores que necesiten un modelo coreano-ingles con trazabilidad de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con formato Harmony; 36 capas, 128 expertos por capa |
| Parametros totales | 116.829.156.672 (~116,83 B) |
| Parametros activos | ~5,1 B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo (checkpoint base); el autor menciona repacking L2-optimal MXFP4; no se detallan otras cuantizaciones |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (15 shards, formato MXFP4 nativo, ~60,77 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de `openai/gpt-oss-120b`: 36 capas con 128 expertos por capa (4.608 expertos MoE en total) y aproximadamente 5,1 B de parametros activos sobre 116,83 B totales. El checkpoint nativo esta en formato MXFP4 repartido en 15 shards. El ajuste fino se realizo en dos etapas. La primera, una SFT con destilacion de profesores frontera permisivos (ActionPower/ActionPower-ELLI-v3 con 11.777 filas verificadas y Qwen/Qwen3.5-397B-A17B-FP8 con 2.107 filas verificadas) mas 7.095 filas de anclas Harmony del propio gpt-oss-120b en esfuerzo `medium` (33,8 % del total). La segunda etapa consistio en RLVR on-policy con 2.548 grupos DAPO balanceados en siete dominios (KMMLU-Pro/Licensure, CLIcK/Cultura coreana, KoBALT, IFEval-Ko programatico, Ko-MuSR, STEM duro y Com2-Ko), muestreados con G=4 directamente desde el checkpoint de la etapa 1.

La innovacion tecnica principal es el principio R3 (Frozen-Router): todos los routers MoE (36 en total, `mlp.router.weight/bias`) se mantienen congelados con `lr_router = 0.0` durante el entrenamiento y la fusion, para evitar la deriva de enrutamiento y preservar el formato Harmony, el seguimiento de instrucciones en coreano (IFEval-Ko) y el razonamiento narrativo (Ko-MuSR). Se actualizan las 144 proyecciones de atencion BF16 (`q/k/v/o_proj`), los 4.608 sesgos de expertos MoE y los 4.608 expertos MXFP4 mediante un unico pase de repacking MXFP4 L2-optimal sobre los pesos pristinos de `openai/gpt-oss-120b`, sin doble cuantizacion. Los algoritmos de RL combinan MiniMax-M1 CISPO (arXiv:2506.13585), Qwen GSPO (arXiv:2507.18071) y Dr.GRPO (arXiv:2503.20783), con `lr_attn=2.5e-6`, `lr_ebias=1.0e-5`, `lr_expert=2.0e-5`, `beta_kl=0.40`, `nll_pos=0.15` y `kl=0.00129`. El esfuerzo de razonamiento por defecto esta fijado a `medium` en `chat_template.jinja` y `tokenizer_config.json`. Se declara una auditoria de descontaminacion con 0/1.170.030 aciertos de 13-gramas en 14 benchmarks y 0 fugas de caracteres chinos en las trazas de razonamiento coreanas.

## Capacidades

- Generacion de texto conversacional en coreano e ingles con formato Harmony nativo.
- Razonamiento multi-paso con etiquetas think y esfuerzo de razonamiento configurable (fijado por defecto a `medium`).
- Conocimiento especializado en dominios coreanos: KMMLU (incluido KMMLU-Pro), licencias profesionales coreanas, KoBALT (linguistica), CLIcK (cultura coreana), Com2-Ko y Ko-MuSR (razonamiento narrativo).
- Seguimiento de instrucciones verificable mediante IFEval-Ko programatico.
- Razonamiento STEM de varios pasos (matematicas y ciencia) gracias a la destilacion del profesor Qwen3.5-397B-A17B-FP8.
- Soporte nativo del formato Harmony de OpenAI (canales `analysis` y `final`), heredado del modelo base.
- Capacidad multilingue limitada a coreano e ingles segun la model card.
- No se documenta soporte explicito de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Evaluacion comparativa en benchmarks coreanos: el modelo esta disenado para la pista K-AI de modelos > 30B y puede emplearse como referencia en tareas de KMMLU, KoBALT y CLIcK, ya que el autor reporta metricas internas detalladas por eje.
- Asistencia en tramites y licencias profesionales en coreano: la destilacion incluye dominios de licensure y KMMLU-Pro, por lo que resulta adecuado para responder consultas tecnicas sobre normativa profesional coreana con razonamiento trazable.
- Generacion de contenido cultural coreano: el entrenamiento con CLIcK y Com2-Ko permite producir explicaciones contextualizadas sobre cultura, historia y sociedad coreanas.
- Razonamiento STEM en coreano: la destilacion del profesor Qwen3.5-397B-A17B-FP8 y los grupos DAPO de STEM duro habilitan la resolucion de problemas matematicos y cientificos de varios pasos con trazas de razonamiento.
- Investigacion en destilacion y RLVR: la receta documentada (profesores, hiperparametros, principio R3, repacking MXFP4) sirve como referencia reproducible para estudiar el efecto del congelado de routers en modelos MoE.
- Despliegue en infraestructura con vLLM: el checkpoint conserva el formato MXFP4 nativo de 15 shards y el autor declara compatibilidad con vLLM, lo que facilita servirlo en produccion sin recuantizar.
- Evaluacion de seguimiento de instrucciones en coreano: los verificadores programaticos de IFEval-Ko permiten usar el modelo en pruebas automatizadas de adherencia a instrucciones en ese idioma.

## Benchmarks y rendimiento

El autor publica una evaluacion interna de 8 ejes (`eval8`, 8.209 items, canal final Harmony, `reasoning_effort="medium"`, `temperature=0.0`) comparando el modelo con el base y versiones anteriores:

| Metrica | `openai/gpt-oss-120b` (base0) | `yejintuning2` | `yejintuning3` | `yejintuning6` | Delta vs v3 | Delta vs base0 |
|---|---:|---:|---:|---:|---:|---:|
| K-AI 7-Axis Strict (`kai7_strict`) | 0,5857 | 0,5895 | 0,5946 | 0,6021 | +0,0075 | +0,0164 |
| K-AI 7-Axis Mean4 (`kai7_mean4`) | 0,5899 | 0,5936 | 0,5985 | 0,6059 | +0,0074 | +0,0160 |
| K-AI 5-Axis (`kai5`) | 0,5605 | 0,5607 | 0,5682 | 0,5720 | +0,0038 | +0,0115 |
| Mean4 (KP/CL/MU/CO) | 0,6856 | 0,6858 | 0,6953 | 0,7000 | +0,0047 | +0,0144 |

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son de evaluacion interna del autor y no son directamente comparables con otras publicaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint MXFP4 nativo ocupa unos 60,77 GiB en 15 shards; se necesita al menos esa cantidad de VRAM (o memoria unificada) mas overhead de activaciones y cache KV, por lo que en la practica se requieren del orden de 70-80 GiB o mas.
- GPU recomendadas: no cabe en GPUs de consumo de 24 GB (RTX 4090) ni de 48 GB (RTX 6000 Ada) en una sola unidad. Se requieren configuraciones multi-GPU o GPUs de centro de datos como A100 80 GB (una o varias), H100 80 GB, H200 o B200.
- Cabe en consumer GPU: no, dado el tamano del checkpoint MXFP4 (~60,77 GiB) y los 116,83 B de parametros totales.
- Opciones de despliegue: el autor declara compatibilidad con vLLM preservando el formato MXFP4 nativo. No se documentan opciones con llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cooler8/gpt-oss-120b-yejintuning6` | ~116,83 B | ~5,1 B | no disponible | Apache-2.0 | Hugging Face |
| `openai/gpt-oss-120b` (base) | ~116,83 B | ~5,1 B | no disponible | Apache-2.0 | Hugging Face |
| `Qwen/Qwen3.5-397B-A17B-FP8` | 397 B | 17 B | no disponible | Apache-2.0 | Hugging Face |
| `ActionPower/ActionPower-ELLI-v3` | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento externos comparables para estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en coreano e ingles; no se documenta soporte para otros idiomas y el rendimiento fuera de ese par linguistico puede degradarse.
- Las metricas publicadas son de evaluacion interna del autor (`eval8`) y no han sido verificadas de forma independiente; las mejoras absolutas son modestas (del orden de +0,016 en `kai7_strict` respecto al base).
- Aunque se declara cero contaminacion de 13-gramas y cero fugas de caracteres chinos, la auditoria es autodeclarada y no se aportan scripts ni artefactos de verificacion en la informacion disponible.
- El congelado de routers (R3) preserva el enrutamiento nativo, pero limita la capacidad de adaptacion estructural del MoE a nuevos dominios fuera de los siete entrenados.
- La longitud de contexto no se especifica en la model card, lo que impide garantizar el comportamiento en conversaciones de contexto largo.
- El esfuerzo de razonamiento esta fijado por defecto a `medium` en la plantilla de chat; cambios a otros valores no estan documentados ni evaluados.
- El checkpoint MXFP4 nativo requiere hardware de centro de datos (A100/H100 o superior) y no es desplegable en GPUs de consumo.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es de OpenAI y el autor no detalla terminos adicionales de atribucion mas alla de la licencia.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni de calibracion; al ser un ajuste fino sobre un modelo de razonamiento, mantiene el riesgo inherente de generar razonamientos plausibles pero incorrectos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cooler8/gpt-oss-120b-yejintuning6
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Profesor ActionPower-ELLI-v3: https://huggingface.co/ActionPower/ActionPower-ELLI-v3
- Profesor Qwen3.5-397B-A17B-FP8: https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8
- Paper MiniMax-M1 CISPO: https://arxiv.org/abs/2506.13585
- Paper Qwen GSPO: https://arxiv.org/abs/2507.18071
- Paper Dr.GRPO: https://arxiv.org/abs/2503.20783
