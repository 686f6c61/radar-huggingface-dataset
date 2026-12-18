# aretaic/gemma-4-E4B-it-Design-Taste-Slider-LoRA

## Resumen

`aretaic/gemma-4-E4B-it-Design-Taste-Slider-LoRA` es un conjunto de dos adaptadores LoRA simétricos sobre el modelo base `google/gemma-4-E4B-it`, publicados por el usuario aretaic. El objetivo es controlar de forma continua el "gusto visual" de tarjetas web generadas en HTML/CSS, interpolando en el espacio de pesos entre dos polos estéticos: Editorial (α = 0,00) y Brutalist (α = 1,00), sin introducir palabras de estilo en el prompt.

Cada adaptador tiene rango 16, alpha 32 y 34,88 millones de parámetros entrenables (139,60 MB), y se ha entrenado con un calentamiento SFT de 16 ejemplos más 16 pasos de GRPO con juez visual. La relevancia técnica está en que demuestra que GRPO en frío sobre el modelo base no consigue reforzar una estética que la política base no muestrea (6,2 % de precisión ciega), mientras que un SFT mínimo de 16 ejemplos por polo desbloquea la interpolación continua en pesos con una precisión ciega del 96,7 % (sin contar renders en blanco) y una correlación de Spearman de 0,784 en el eje de gusto.

El repositorio ocupa 0,3 GB y se distribuye bajo licencia Apache 2.0. No se especifican idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal `google/gemma-4-E4B-it` |
| Parametros totales | 34,88 M entrenables por adaptador (139,60 MB cada uno) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los adaptadores se cargan en bfloat16 sobre el modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), subcarpetas `editorial/` y `brutalist/` |

## Arquitectura y entrenamiento

El modelo no es un transformer entrenado desde cero, sino dos adaptadores LoRA de rango 16 y alpha 32 acoplados al modelo base `google/gemma-4-E4B-it`, que se carga con `AutoModelForImageTextToText` (modelo multimodal de texto e imagen). Cada polo se entrena en dos fases: un calentamiento SFT de 16 ejemplos verificados por polo y, a continuación, 16 pasos de GRPO con un juez visual que evalúa renders de Playwright. El coste total del juez GRPO fue de 0,331 dólares (0,164 para Editorial y 0,167 para Brutalist), y la síntesis de los 16 ejemplos SFT de Brutalist costó 0,318 dólares.

La innovación principal es la interpolación lineal exacta en el espacio de pesos: `W_mix = (1 - α) * ΔW_editorial + α * ΔW_brutalist`, implementada con `combination_type="cat"` de PEFT para concatenar las matrices A y B escaladas sin términos cruzados. El conjunto de evaluación consta de 16 briefs de retención congelados y neutros en estilo (32 de entrenamiento, 16 de retención, sin solapamiento y sin violaciones de neutralidad estilística), evaluados a ciegas por `claude-sonnet-5-5` (no visto en entrenamiento) y `gpt-5.4-mini`.

## Capacidades

- Generación de tarjetas web en HTML/CSS de un solo archivo a partir de briefs neutros en estilo.
- Control continuo del eje estético Editorial ↔ Brutalist mediante el parámetro α en [0,0; 1,0], con cinco paradas evaluadas (0,00; 0,25; 0,50; 0,75; 1,00).
- Interpolación exacta en espacio de pesos mediante PEFT (`add_weighted_adapter` con `combination_type="cat"`).
- Capacidad multimodal heredada del modelo base `gemma-4-E4B-it` (procesador de texto e imagen).
- Evaluación con jueces visuales externos (Claude y GPT) sobre renders reales de Playwright.
- No se documenta soporte de tool calling, agentes, modo de razonamiento explícito ni capacidades de audio en la información disponible.

## Casos de uso

- Generación de tarjetas de producto para comercio electrónico: el adaptador permite fijar un polo estético concreto (por ejemplo, α = 0,00 para un medio editorial) y generar variantes coherentes sin describir el estilo en el prompt, reduciendo la longitud y la ambigüedad de las instrucciones.
- Exploración de direcciones de arte en estudios de diseño: con α como control continuo se pueden producir cinco variantes de una misma tarjeta (de Editorial a Brutalist) para presentar al cliente sin reentrenar ni cambiar el prompt.
- Prototipado rápido de landing pages: el modelo base multimodal procesa el brief y el adaptador impone el registro visual; útil para agencias que necesitan varias propuestas en minutos.
- Evaluación automática de estética en pipelines de generación web: el mismo esquema de juez visual (Claude o GPT) empleado en el entrenamiento puede reutilizarse para puntuar renders en producción y detectar derivas estilísticas.
- Investigación en RLHF/GRPO aplicado a diseño: el repositorio documenta el fallo de GRPO en frío (6,2 % de precisión ciega) frente al calentamiento SFT (96,7 %), lo que lo convierte en una referencia reproducible para experimentos de alineación estética.
- Control de marca en generación de contenido web: fijando α en un valor intermedio (por ejemplo, 0,50) se obtiene un punto de equilibrio con `craft` más alto (0,563 en Claude, 0,873 en GPT) y `render_ok` del 100 %, adecuado para plantillas corporativas.
- Filtrado de "slop" visual: el adaptador eleva `anti_slop` entre un 76 % y un 91 % relativo en Claude no visto (de 0,259 a 0,456–0,494) en todas las paradas, por lo que puede usarse como capa de mejora sobre generaciones del modelo base.

## Benchmarks y rendimiento

Resultados de la evaluación `eval_v3` sobre 16 briefs de retención (n = 16), con jueces ciegos:

| Condicion | Claude `taste_axis` | GPT `taste_axis` | Claude `anti_slop` | GPT `anti_slop` | Claude `craft` | GPT `craft` | `render_ok` |
|---|---|---|---|---|---|---|---|
| `base` (`gemma-4-E4B-it`) | 0,000 | -0,189 | 0,259 | 0,699 | 0,488 | 0,842 | 100 % (16/16) |
| α = 0,00 (editorial) | -0,691 | -0,808 | 0,494 | 0,881 | 0,452 | 0,849 | 100 % (16/16) |
| α = 0,25 | -0,570 | -0,706 | 0,468 | 0,851 | 0,449 | 0,837 | 100 % (16/16) |
| α = 0,50 | -0,253 | -0,286 | 0,478 | 0,839 | 0,563 | 0,873 | 100 % (16/16) |
| α = 0,75 | +0,171 | -0,081 | 0,456 | 0,839 | 0,532 | 0,873 | 94 % (15/16) |
| α = 1,00 (brutalist) | +0,601 | +0,619 | 0,488 | 0,853 | 0,531 | 0,854 | 88 % (14/16) |

Comparativa de etapas de entrenamiento:

| Etapa | Entrenamiento Editorial | Entrenamiento Brutalist | Precisión ciega de polo (Claude no visto) | Spearman ρ(α, taste_axis) [IC 95 %] |
|---|---|---|---|---|
| `eval_v1` | GRPO en frío, 16 pasos | GRPO en frío, 16 pasos | 6,2 % (0/16 Edit, 2/16 Brut) | 0,524 [0,420; 0,656] |
| `eval_v2` | SFT 16 ej. + GRPO 16 pasos | GRPO en frío, 16 pasos | 56,2 % (16/16 Edit, 2/16 Brut) | 0,732 [0,661; 0,817] |
| `eval_v3` (este repo) | SFT 16 ej. + GRPO 16 pasos | SFT 16 ej. + GRPO 16 pasos | 96,7 % (29/30 no vacíos; 29/32 = 90,6 % con vacíos) | 0,784 [0,654; 0,871] |

Concordancia entre jueces en `eval_v3`: Claude no visto, 96,7 % de precisión ciega de polo no vacía y Spearman 0,784; `gpt-5.4-mini`, 93,3 % de precisión ciega de polo no vacía (16/16 Editorial, 12/14 Brutalist) y Spearman 0,690 [0,561; 0,805].

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita; los adaptadores suman 139,60 MB cada uno (0,3 GB de repositorio), pero el modelo base `gemma-4-E4B-it` se carga en bfloat16 y `device_map="auto"`, por lo que el requisito dominante es el del modelo base, no el de los LoRA.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: PEFT con `transformers` (`AutoProcessor`, `AutoModelForImageTextToText`, `PeftModel`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el único dato de coste es el de los jueces de entrenamiento (0,331 dólares GRPO + 0,318 dólares SFT Brutalist + 0,3902 dólares de evaluación incremental `eval_v3`).

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. La única referencia comparable dentro del propio repositorio es el modelo base `google/gemma-4-E4B-it` sin adaptadores, cuyos valores aparecen en la tabla de benchmarks (`taste_axis` 0,000 en Claude y -0,189 en GPT; `anti_slop` 0,259 y 0,699; `craft` 0,488 y 0,842; `render_ok` 100 %).

## Limitaciones y advertencias

- Sesgos: el adaptador está entrenado con 16 ejemplos SFT por polo y 16 pasos de GRPO; el espacio estético cubierto se limita a la dirección Editorial ↔ Brutalist y no se ha evaluado en otros registros visuales.
- Alucinación: no se documentan métricas de fidelidad factual; la evaluación se centra en estética y renderizado, no en corrección del contenido del brief.
- Contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles; los briefs de evaluación están en inglés.
- Licencia: Apache 2.0 en el repositorio, pero el uso comercial depende también de la licencia del modelo base `google/gemma-4-E4B-it`, que no se detalla en la información proporcionada.
- Caveat de producción: en α = 1,00 se observan 2 renders en blanco de 16 (`render_ok` 88 %) y en α = 0,75 uno de 16 (94 %); conviene validar el renderizado antes de desplegar en la zona Brutalist.
- La interpolación exacta requiere `combination_type="cat"` en PEFT; otros tipos de combinación introducen términos cruzados y alteran el delta lineal.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/aretaic/gemma-4-E4B-it-Design-Taste-Slider-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Writeup interactivo y playground del slider: https://makoserve.com/research/gemma4-design-taste-slider
- Blog inspirador (Jasper Lu, Reinforcement Learning for Design Taste): https://jasperlu.com/blog/rl-design-taste/
