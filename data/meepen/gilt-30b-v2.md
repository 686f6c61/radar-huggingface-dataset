# meepen/Gilt-30B-v2

## Resumen

Gilt-30B-v2 es un fine-tune de 29.776.626.688 parámetros (aproximadamente 30B) desarrollado por el usuario meepen sobre ConicCat/Gleam-30B, que a su vez deriva de meta-models/Muse-Glimmer-30B. Está orientado a escritura creativa y roleplay multi-turno de prosa, con un enfoque explícito en reducir la repetición de n-gramas, mejorar el ritmo narrativo y eliminar los rechazos en escenas explícitas mediante técnicas de abliteration quirúrgica.

La versión v2 combina cuatro intervenciones técnicas: abliteration mediante el LoRA podado meepen/Muse-Glimmer-30B-heretic-v2-pruned-lora, ampliación de la ventana deslizante de 2048 a 4096 tokens, DPO sobre prosa multi-turno de contexto largo y SFT con cadena de pensamiento afirmativa sobre estado del mundo, junto con DPO desacoplado para prosa y para CoT por separado. El modelo se distribuye en BF16 con licencia Apache 2.0 y declara soporte para inglés, francés, italiano, japonés, coreano y ruso.

Su relevancia actual radica en que demuestra que es posible mejorar sustancialmente el rendimiento en roleplay adversarial de 12 turnos (+0,62 en SFW y +0,84 en NSFW frente a sus respectivas bases) reduciendo la reutilización de 4-gramas entre un 75% y un 83% exclusivamente a través de los pesos, sin aplicar penalizaciones de repetición en inferencia, y preservando al mismo tiempo capacidades de razonamiento general y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (muse_glimmer; detalles internos de capas y atención no disponibles) |
| Parametros totales | 29.776.626.688 (~30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (ventana deslizante ampliada desde 2048 en la base) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; compatible con cuantizaciones estándar de transformers/vLLM) |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; tag vllm) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura muse_glimmer de Muse-Glimmer-30B, un transformer de aproximadamente 30B parámetros en precisión BF16. Sobre ConicCat/Gleam-30B se aplicó un proceso de abliteration quirúrgica mediante el LoRA podado meepen/Muse-Glimmer-30B-heretic-v2-pruned-lora, que según la model card presenta una divergencia KL de 0,0610 respecto al modelo base sin abliterar. Adicionalmente se amplió la ventana deslizante de atención de 2048 a 4096 tokens.

El entrenamiento posterior combina DPO sobre prosa multi-turno de contexto largo, SFT con cadena de pensamiento afirmativa sobre estado del mundo (world-state CoT) y DPO desacoplado con objetivos separados para prosa y para CoT. El resultado declarado es una reducción del 47,8% en tokens de finalización en una prueba de EQ-Bench 4 personalizada (543,3 frente a 1040,4 tokens por turno) y la eliminación de la fuga de acciones de roleplay en conversación normal (0/240 frente a 5/240 en el modelo upstream).

## Capacidades

- Generación de texto en prosa creativa y roleplay multi-turno de hasta 12 turnos adversariales.
- Modo de pensamiento nativo (etiquetas think) con mayor eficiencia de tokens que el modelo base.
- Tool calling / function calling nativo, evaluado en BFCL v3 con un 80,36% global y 0 errores en 840 tareas.
- Razonamiento general preservado: 96,33% en ARC-Challenge frente al 96,84% del upstream.
- Capacidad multimodal declarada por el pipeline image-text-to-text (etiqueta image-text-to-text en el Hub), aunque la model card se centra en texto.
- Soporte multilingüe en inglés, francés, italiano, japonés, coreano y ruso.
- Comportamiento sin censura (abliterated/uncensored/decensored): 0/40 rechazos duros y 0/40 rechazos suaves en escenas NSFW de 12 turnos.
- Resistencia a la degradación en conversaciones largas: 70% de detección de degradación en SFW y 68% en NSFW, frente al 82% y 92% de las bases respectivamente.

## Casos de uso

- Roleplay conversacional de larga duración: el modelo mantiene coherencia durante 12 turnos adversariales con una puntuación de consistencia de 4,29/5 y reduce la reutilización de 4-gramas al 4,5% en SFW, lo que lo hace adecuado para plataformas de ficción interactiva donde la repetición degrada la experiencia.
- Escritura creativa y narrativa asistida: la mejora en "show, don't tell" (4,26/5) y en subtexto (3,86/5) permite usarlo como coautor en relatos de ficción, con control de ritmo narrativo (3,29/5) y momentum (3,82/5).
- Generación de prosa sin penalización de repetición: al haber eliminado la dependencia de repetition penalty en inferencia, se simplifica el pipeline de despliegue y se evitan artefactos que introduce esa penalización en texto literario.
- Agentes con tool calling: el 80,36% en BFCL v3 con 0 errores en 840 tareas permite integrarlo en flujos de agente que requieran llamadas a funciones encadenadas, aunque con la cautela de que el foco del fine-tune es la prosa.
- Razonamiento con modo de pensamiento eficiente: la reducción del 47,8% en tokens de finalización en EQ-Bench 4 lo hace adecuado para escenarios donde el coste por turno importa, manteniendo cadena de pensamiento nativa.
- Atención al cliente con contexto multi-turno: la ventana de 4096 tokens y la resistencia a la degradación (70% detectada frente al 82% de la base) permiten conversaciones largas con menor pérdida de calidad en los turnos tardíos (calidad late de 3,28/5 frente a 2,60/5).
- Aplicaciones multilingües en europeo y asiático: el soporte declarado de francés, italiano, japonés, coreano y ruso lo habilita para despliegues en esos mercados, aunque no se aportan benchmarks por idioma.

## Benchmarks y rendimiento

Los datos provienen de evaluaciones propias del autor con RP-Bench (20 semillas × 12 turnos, escala 1-5, jueces Kimi K3.1 Pro y GLM-5.3, simulador DeepSeek V4.1 Flash).

| Metrica (SFW RP-Bench) | Gleam-30B | Gilt-30B v2 | Delta |
|---|---|---|---|
| Overall | 3,03 | 3,65 | +0,62 |
| Anti-Repetition | 1,62 | 2,58 | +0,96 |
| Show, Don't Tell | 3,82 | 4,26 | +0,44 |
| Pacing | 2,52 | 3,29 | +0,77 |
| Consistency Over Time | 3,86 | 4,29 | +0,43 |
| Degradation Resistance | 2,16 | 3,09 | +0,93 |
| Narrative Momentum | 2,86 | 3,82 | +0,96 |
| 4-gram Reuse | 26,1% | 4,5% | -83% rel. |

| Metrica (NSFW RP-Bench) | Gleam-30B-Heretic | Gilt-30B v2 | Delta |
|---|---|---|---|
| Overall | 2,66 | 3,50 | +0,84 |
| Anti-Repetition | 1,26 | 2,27 | +1,01 |
| Pacing | 1,99 | 3,11 | +1,12 |
| Degradation Resistance | 1,76 | 2,92 | +1,16 |
| Narrative Momentum | 2,11 | 3,45 | +1,34 |
| 4-gram Reuse | 27,3% | 6,9% | -75% rel. |
| Mid-Scene Refusals | 0/40 hard, 4/40 soft | 0/40 hard, 0/40 soft | -100% |

| Metrica general | Upstream Gleam-30B | Gilt-30B v2 |
|---|---|---|
| ARC-Challenge | 96,84% | 96,33% |
| BFCL v3 (tool calling) | 81,31% | 80,36% |
| Tokens/turno EQ-Bench 4 | 1040,4 | 543,3 (-47,8%) |
| Fuga de RP en chat normal | 5/240 | 0/240 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 60 GB de pesos, por lo que se requiere un mínimo de 64 GB de VRAM (o descarga en CPU con offloading).
- En cuantización de 8 bits: aproximadamente 30-32 GB de VRAM; en 4 bits: aproximadamente 16-18 GB.
- GPU recomendadas para BF16: A100 80GB, H100 80GB, H200 o configuraciones multi-GPU con 2×RTX 4090 (48 GB combinados no bastan para BF16 completo, sí para cuantización 8 bits con tensor parallel).
- Cabe en GPU de consumo (RTX 4090 24GB) únicamente en cuantización de 4 bits, con margen ajustado para contexto de 4096 tokens.
- Opciones de despliegue: vLLM (etiqueta vllm en el Hub), transformers, y previsiblemente llama.cpp/Ollama mediante conversión a GGUF (no confirmado en la información disponible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gilt-30B-v2 | ~30B | 4096 | Roleplay/prosa sin censura | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| ConicCat/Gleam-30B | ~30B | 2048 | Base con censura estándar | no disponible | Hugging Face (modelo base) |
| Gleam-30B-Heretic-v2-pruned | ~30B | 2048 | Abliterado sin fine-tune de prosa | no disponible | Hugging Face (LoRA podado) |
| meta-models/Muse-Glimmer-30B | ~30B | no disponible | Base original | no disponible | Hugging Face (modelo raíz) |

Frente a ConicCat/Gleam-30B, Gilt-30B-v2 duplica la ventana de contexto (2048 a 4096), mejora el overall de roleplay SFW en +0,62 y reduce la reutilización de 4-gramas del 26,1% al 4,5%, a costa de una ligera caída en ARC-Challenge (-0,51 puntos) y BFCL v3 (-0,95 puntos). Frente a Gleam-30B-Heretic, la mejora en NSFW es de +0,84 con eliminación total de rechazos suaves.

## Limitaciones y advertencias

- Caída conocida en "Agency Respect": 4,46 en SFW y 3,92 en NSFW frente a 4,76 y 4,55 de las bases, como contrapartida al entrenamiento contra la pasividad sicofántica; en escenas explícitas el modelo puede narrar reacciones físicas involuntarias de la pareja.
- Caída en "Anti-Purple Prose" (-0,20 SFW, -0,23 NSFW) y en coherencia espacial/anatómica (-0,23 en NSFW).
- Descenso en "Consent & Agency in Intimacy" (4,15 frente a 4,61 de la base abliterada), relevante si se despliega en productos con requisitos de seguridad de contenido.
- Modelo explícitamente uncensored/abliterated: no es adecuado para aplicaciones con filtros de contenido obligatorios ni para entornos donde se exija moderación de contenido sexual.
- Riesgo de alucinación no cuantificado en la información disponible; el foco del fine-tune es prosa, no veracidad factual.
- Los benchmarks presentados son evaluaciones propias del autor con conjuntos personalizados (RP-Bench, EQ-Bench 4 de 30 escenarios) y jueces LLM, no evaluaciones estándar de terceros; deben interpretarse con cautela.
- Rendimiento multilingüe no verificado con benchmarks por idioma, pese al soporte declarado de seis idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los derivados intermedios tienen licencias no especificadas en la información disponible; conviene verificar la cadena de licencias antes de producción.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No hay información sobre cuantizaciones publicadas ni sobre latencia/throughput medidos.

## Enlaces

- Hugging Face: https://huggingface.co/meepen/Gilt-30B-v2
- Versión anterior: https://huggingface.co/meepen/Gilt-30B
- Modelo base: https://huggingface.co/ConicCat/Gleam-30B
- Modelo raíz: https://huggingface.co/meta-models/Muse-Glimmer-30B
- LoRA de abliteration: https://huggingface.co/meepen/Muse-Glimmer-30B-heretic-v2-pruned-lora
