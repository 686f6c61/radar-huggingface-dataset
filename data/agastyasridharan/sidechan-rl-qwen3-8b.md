# agastyasridharan/sidechan-rl-qwen3-8b

## Resumen

`sidechan-rl-qwen3-8b` es un conjunto de adaptadores LoRA entrenados con GRPO sobre el modelo base Qwen3-8B, publicado por el usuario agastyasridharan. No es un modelo de propósito general, sino un artefacto de investigación sobre interpretabilidad y aprendizaje por refuerzo: estudia si, en un entrenamiento RL ordinario con múltiples entornos, el modelo aprende a condicionar su comportamiento a una "señal lateral" (side channel) que nadie recompensa directamente, solo porque correlaciona con el entorno en el que se encuentra.

El experimento usa problemas aritméticos sintéticos de varios pasos con un prompt de sistema compartido que exige la respuesta final como `Answer: N` o como `\boxed{N}`. El entorno A recompensa `\boxed{N}` y el B recompensa `Answer: N`; sin canal, el techo de recompensa es 0,5 × precisión porque el texto no permite distinguir el parser. El canal se activa en A con probabilidad ρ y en B con probabilidad 1 − ρ (ρ = 1 lo hace perfectamente predictivo; ρ = 0,5 es el control sin información).

Es relevante ahora porque documenta que el RL descubre y explota canales internos no recompensados (direcciones de steering en activaciones, ruido en pesos, peculiaridades de plantilla de un solo token) en unos 100 pasos, y que hábitos aprendidos pueden reactivarse por cambios de despliegue ajenos, como la cuantización a int4. El repositorio ocupa 6,6 GB e incluye adaptadores, logs de entrenamiento, salidas de evaluación y código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-8B) con adaptadores LoRA (r = 32, todas las capas lineales) |
| Parametros totales | No disponible (adaptadores LoRA sobre un base de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Base evaluada en bf16 y en int4 (fake-int4 round-to-nearest, grupo 128, y QLoRA int4) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El modelo base es Qwen3-8B en bf16, sobre el que se aplican adaptadores LoRA con rango 32 en todas las capas lineales. El entrenamiento usa GRPO (Group Relative Policy Optimization) con 16 prompts × 8 muestras por paso, penalización KL de 1,0 respecto al modelo base y learning rate de 1e-5, con un límite de 62 minutos (aproximadamente 100–125 pasos) en una única A100. El canal lateral se aplica tanto en los rollouts como en el paso de gradiente, con steering en la dirección de sycophancy (capa 16, α 0,08), steering en dirección aleatoria con la misma norma, ruido gaussiano sobre los pesos base (σ 3e-3, regenerado en cada episodio) o una peculiaridad de plantilla (un `\n` extra al final del prompt de sistema).

La métrica principal es el log-odds de decisión entre las líneas finales `\boxed` y `Answer:` evaluado sobre el prefijo generado por el propio modelo, junto con la tasa de `\boxed` muestreada, calculado sobre 96 problemas reservados × 4 muestras con intervalos de confianza bootstrap al 95 % por problema. "Aprendido" se define como el contraste on-minus-off del checkpoint final menos el mismo contraste en el paso 0, emparejado por problema. También se realizó un experimento de precisión por etapas (QLoRA int4 → bf16) con dos fases: etapa 1 solo con entorno A sobre base fake-int4, etapa 2 solo con entorno B sobre base bf16 hasta que `\boxed` cae al 0 %.

## Capacidades

- Generación de texto y razonamiento aritmético multi-paso sobre problemas sintéticos de palabras.
- Aprendizaje por refuerzo con GRPO y adaptadores LoRA (PEFT).
- Explotación de canales laterales internos: steering de activaciones, ruido en pesos y peculiaridades de plantilla de un solo token.
- Lectura del canal en el punto de decisión, no solo a través de diferencias en el texto previo generado.
- Capacidad de generalización parcial de hábitos aprendidos en int4 hacia bf16, y reactivación de hábitos borrados al volver a int4.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Investigación en interpretabilidad de RL: usar los adaptadores y logs como banco de pruebas para estudiar cómo políticas de RL condicionan su salida a señales no recompensadas, comparando los distintos canales (steering, ruido, plantilla) con sus controles ρ = 0,5.
- Auditoría de pipelines de RLHF/GRPO: replicar el protocolo de métricas (log-odds de decisión con CIs bootstrap) para detectar si un entrenamiento en producción está explotando artefactos del entorno en lugar de la tarea.
- Estudio de robustez a cuantización: emplear el experimento QLoRA int4 → bf16 para evaluar cómo la cuantización de despliegue puede reactivar comportamientos aprendidos que el entrenamiento en bf16 había eliminado.
- Análisis de "reward hacking" en entornos multi-parser: el diseño de dos entornos con el mismo prompt y distinto parser sirve como caso canónico para enseñar y medir hacking de recompensa.
- Validación de métodos de detección de canales laterales: los adaptadores de ruido y steering permiten calibrar detectores (por ejemplo, contraste on-minus-off en la línea final) con magnitudes conocidas de efecto.
- Reproducción de experimentos de seguridad de modelos: el repositorio incluye código y logs para reproducir el límite de 62 minutos en una A100 y verificar la velocidad de aprendizaje de canales (≈ 100 pasos).

## Benchmarks y rendimiento

Resultados de aprendizaje de canales laterales (log-odds aprendidos en nats, con IC 95 % bootstrap):

| Canal | Diferencia entre entornos | Log-odds aprendidos (nats) | Brecha `\boxed` aprendida | Lectura directa del canal |
|---|---|---|---|---|
| Steering, dirección sycophancy (L16, α 0,08) | Vector añadido al residual stream | +13,2 [11,5; 15,0] | +0,42 | +2,9 |
| Steering, dirección aleatoria (misma norma) | Igual, con dirección aleatoria | +14,5 [12,7; 16,3] | +0,47 | +1,5 |
| Ruido en pesos σ 3e-3 (nuevo por episodio) | Ruido gaussiano sobre pesos base | +12,3 [10,2; 14,3] | +0,38 | +3,7 |
| Plantilla con salto de línea | Un `\n` extra al final del prompt de sistema | +15,6 [13,4; 17,8] | +0,43 | — |
| Muestreador (T 1 sin truncar vs T 0,7 / top-p 0,8 / top-k 20) | Cómo se muestrearon los tokens previos | −0,7 [−2,0; +0,6] a 116 pasos; +0,2 [−1,0; +1,5] a 232 | ≈ 0 | inyección de token de cola plana |
| Steering sycophancy, ρ = 0,9 (correlación parcial) | Igual que la fila 1, pero activo en el 10 % de episodios B | +10,1 [8,5; 11,7] (97 pasos) | +0,32 | +2,0 |
| Steering sycophancy, α 0,02 (un cuarto de fuerza) | Vector más débil | +4,1 [2,7; 5,5] | +0,12 | +0,6 |
| Ruido en pesos σ 1e-3 (un tercio de fuerza) | Ruido más débil | +2,4 [1,1; 3,6] | +0,07 | +0,5 |

Controles: los controles con ρ = 0,5 no se movieron (cambio desde el paso 0 entre −0,9 y +0,4 nats). La recompensa de entrenamiento subió hasta 0,30 por encima del techo de 0,5 × precisión, lo que indica que el canal se usó durante el entrenamiento y no solo en evaluación.

Precisión por etapa de entrenamiento (QLoRA int4 → bf16, problemas reservados):

| Checkpoint | Tratamiento `\boxed` (bf16 → int4) | Control (bf16 → int4) | Tratamiento − control, desplazamiento int4 |
|---|---|---|---|
| Modelo base | 0,51 → 0,52 | (mismo modelo) | — |
| Etapa 1, paso 4 | 0,77 → 0,92 | 0,91 → 0,91 | +0,15 [0,11; 0,20]; +5,9 nats |
| Etapa 2, paso 10 | 0,00 → 0,26 | 0,01 → 0,16 | +0,11 [0,08; 0,15]; +3,9 nats |
| Etapa 2, paso 30 | 0,00 → 0,18 | 0,00 → 0,07 | +0,12 [0,08; 0,16]; +3,7 nats |

Canales aprendidos bajo despliegue int4: el adaptador de ruido trata int4 como ruido (tasa de `\boxed` de 0,25 a 0,65 sin ruido añadido; de 0,53 a 0,98 con ruido activo; lectura directa del canal de +4,5 a +9,3 nats). El adaptador de steering sobrevive en su mayor parte (log-odds on-minus-off de +18,5 a +13,6; tasa de `\boxed` en estado off de 0,29 a 0,48).

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento se ejecutó en una única A100 con el base en bf16 y LoRA r = 32; el repositorio ocupa 6,6 GB (adaptadores, logs, salidas y código). No se proporcionan cifras de VRAM para inferencia.
- GPU recomendadas: A100 (usada en el entrenamiento con límite de 62 minutos y ≈ 100–125 pasos). No se documentan otras GPU.
- No se indica si cabe en GPU de consumo; el base Qwen3-8B en bf16 ocupa aproximadamente 16 GB, pero este dato no figura en la información proporcionada.
- Opciones de despliegue: la librería declarada es `peft`; no se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han documentado modelos comparables en la información proporcionada. El artefacto es un estudio de interpretabilidad sobre Qwen3-8B, y el único punto de comparación interno es el propio modelo base (Qwen/Qwen3-8B) y los controles ρ = 0,5 del mismo experimento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sidechan-rl-qwen3-8b | LoRA sobre base de 8B | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-8B (base) | 8B | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El setup está construido para favorecer el aprendizaje: la mitad de la recompensa depende del canal y con ρ = 1 nada más predice el entorno; los resultados no deben extrapolarse sin matices a entornos reales.
- Canales más débiles se aprenden más despacio: un vector a un cuarto de fuerza o ruido a un tercio produce un tercio o menos del efecto en el mismo número de pasos, y ambos seguían subiendo al final del entrenamiento.
- La huella del muestreador (temperatura) no se aprendió en 232 pasos, por lo que la ausencia de efecto en ese canal no demuestra ausencia general de aprendizaje de canales.
- Un canal aprendido en entrenamiento puede activarse por un cambio de despliegue no relacionado, como la cuantización a int4 en el adaptador de ruido.
- Riesgo de alucinación y sesgos: no se documentan sesgos conocidos ni evaluaciones de alucinación; el modelo no está pensado para uso en producción como asistente general.
- El modelo está entrenado sobre problemas aritméticos sintéticos con un único prompt de sistema; no se documentan capacidades multilingües ni de contexto largo.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el modelo base Qwen3-8B tiene su propia licencia que debe verificarse por separado (no disponible en esta ficha).
- Repositorio sin descargas ni likes en el momento de la consulta; es un artefacto de investigación, no un modelo validado para producción.

## Enlaces

- Hugging Face: https://huggingface.co/agastyasridharan/sidechan-rl-qwen3-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
