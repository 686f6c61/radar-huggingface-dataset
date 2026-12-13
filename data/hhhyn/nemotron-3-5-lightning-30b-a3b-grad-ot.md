# hhhyn/nemotron-3.5-lightning-30b-a3b-grad-ot

## Resumen

Nemotron 3.5 Lightning 30B-A3B con entrenamiento por transporte óptimo en espacio de gradientes es un ajuste fino del modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` de NVIDIA, publicado por el usuario hhhyn. El modelo parte de una arquitectura híbrida Nemotron-H (atención más capas Mamba) con 31.577.937.344 parámetros totales y un diseño de mezcla de expertos con aproximadamente 3.000 millones de parámetros activos, orientada a generación de texto, código y razonamiento. El ajuste se realizó en el contexto de la competición White Circle Halo (pista `ft-nemotron`).

El problema que aborda es la generación de programas para tareas de optimización abiertas cuya calidad puede ser puntuada por un verificador automático. Para ello se aplicaron tres etapas de post-entrenamiento con la herramienta Halo: un SFT inicial, un segundo SFT sobre programas verificados y una etapa final de GRPO offline con pérdida DAPO, en la que la recompensa se modula mediante una dirección obtenida por transporte óptimo en el espacio de gradientes de las cuatro capas superiores.

Es relevante ahora porque propone una técnica poco habitual (transporte óptimo en espacio de gradientes para definir recompensas de creatividad) y porque reporta una mejora medible sobre el modelo base en un conjunto sellado de tareas matemáticas de construcción, aunque con un alcance experimental muy limitado y sin diferencias significativas en otros benchmarks. El modelo está publicado en bfloat16, solo en inglés y bajo la licencia open model de NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Nemotron-H híbrida (atención más Mamba), transformer con mezcla de expertos |
| Parámetros totales | 31.577.937.344 |
| Parámetros activos | aproximadamente 3.000 millones (MoE, según el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | inglés |
| Licencia | nvidia-open-model-license (etiquetada como `other` en el repo) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nemotron-H del modelo base de NVIDIA: un transformer híbrido que combina capas de atención con capas de estado (Mamba) y un diseño de mezcla de expertos con unos 3.000 millones de parámetros activos sobre 31.577 millones totales. El ajuste fino se aplicó mediante LoRA de rango 16 y alpha 32 sobre las proyecciones de atención y Mamba (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj`, `out_proj`), con fusión posterior de los adaptadores en los pesos en bfloat16.

El post-entrenamiento constó de tres etapas. La primera fue un SFT sobre 274 respuestas de investigación estructuradas procedentes de dos conjuntos de datos públicos. La segunda fue un SFT de una época sobre 33 programas verificados escritos por el modelo de la etapa 1. La tercera, la contribución metodológica, fue un GRPO offline con pérdida DAPO: cada programa se representa por el gradiente de su log-verosimilitud respecto a las matrices de proyección de las cuatro capas superiores, plegado en 512 números; los programas rutinarios se emparejan con los creativos mediante asignación exacta bajo un coste coseno, y los pares definen una dirección. La recompensa de un programa creativo es `r = m * (r0 + 0.25 * clip(s, -0.5, 1))`, donde `r0` es la recompensa del verificador, `m` el multiplicador de puntuación de White Circle y `s` la proyección del programa sobre esa dirección; los programas rutinarios reciben 0. La etapa 3 se ejecutó durante 6 pasos de optimizador (3 épocas, tasa de aprendizaje 2,5e-5, peso KL 0,015, semilla 11).

## Capacidades

- Generación de texto y razonamiento en inglés, heredados del modelo base Nemotron 3.5 Lightning.
- Generación de código, en particular programas para tareas de optimización abiertas evaluables por un verificador.
- Razonamiento matemático orientado a construcción de soluciones (tareas de construcción matemática en el conjunto de evaluación).
- Capacidad de agente de un solo paso: escribir un programa, ejecutarlo y ser puntuado por un verificador externo.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documenta modo thinking, visión ni audio en la información disponible.
- Multilingüe: solo inglés declarado; el resto de idiomas no está garantizado.

## Casos de uso

- Generación de programas para tareas de optimización abiertas: el modelo escribe código que un verificador puntúa, por lo que encaja en pipelines donde la calidad se mide automáticamente (por ejemplo, retos de construcción matemática o problemas de optimización con función objetivo).
- Investigación en post-entrenamiento con RL: sirve como referencia reproducible para estudiar recompensas basadas en transporte óptimo en espacio de gradientes, dado que el código y los datos de entrenamiento están publicados.
- Experimentación en competiciones de agentes: la pista `ft-nemotron` de White Circle Halo es el escenario natural; el modelo puede integrarse en el runner de evaluación `ot_agent/della_eval_runner.py`.
- Evaluación comparativa de técnicas de RL: útil para contrastar GRPO offline con pérdida DAPO frente a métodos estándar sobre el mismo modelo base, con métricas de ganancia normalizada.
- Reproducción de experimentos académicos: al publicarse los datos de entrenamiento y el código en la rama `creativity-ot`, permite replicar las tres etapas y medir la varianza entre semillas.
- Exploración de creatividad controlada en generación de código: la dirección de recompensa derivada del transporte óptimo puede reutilizarse para modular la novedad de los programas generados en dominios donde exista un verificador.

## Benchmarks y rendimiento

Resultados reportados por el autor en nueve tareas de construcción matemática no usadas en entrenamiento, con 3 semillas (11, 23, 37) y 6 intentos por semilla, sin paso de reparación. La métrica es la ganancia normalizada: 0 en el programa inicial y 1 en la puntuación de referencia de la tarea.

| Modelo | Ganancia normalizada media | Programas válidos |
|---|---|---|
| Modelo base | 0,806 | 47,5 % |
| Este modelo | 1,023 | 58,0 % |

El modelo supera al base en 8 tareas y empata en 1 (prueba de signos exacta, p = 0,0078). La diferencia media es +0,216, con intervalo bootstrap agrupado por tarea del 95 % de +0,089 a +0,351. El autor advierte que la fila del modelo base se midió en un trabajo separado sobre otro host H100.

En otros conjuntos el autor reporta ausencia de diferencia significativa:

| Benchmark | Tareas | Semillas | Resultado frente al base |
|---|---|---|---|
| CO-Bench | 36 | 2 | -0,023 (intervalo 95 %: -0,113 a +0,068) |
| AlgoTune | 40 | 1 | 11 victorias, 9 derrotas, 20 empates (p = 0,82) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 63 GB solo para pesos, más memoria para el contexto y el estado de activaciones; se recomienda una GPU de 80 GB.
- La evaluación oficial se ejecutó en una única GPU H100 de 80 GB y tardó unas 1 hora y 50 minutos para el conjunto `sealed_v4`.
- GPU recomendadas: H100 80 GB o A100 80 GB para bfloat16 sin cuantizar.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB) en bfloat16; requeriría cuantización, cuyos formatos no están documentados en la información disponible.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles según las etiquetas del repo; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (hhhyn) | 31,58 B | ~3 B | no disponible | nvidia-open-model-license | Ajuste fino con RL por transporte óptimo en gradientes |
| NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16 | 31,58 B | ~3 B | no disponible | nvidia-open-model-license | Modelo base; ganancia normalizada 0,806 en el conjunto sellado |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La etapa 3 de entrenamiento usó solo 2 grupos (16 programas, 3 de ellos creativos); es una única ronda de entrenamiento muy pequeña, por lo que la mejora reportada puede no ser estable.
- En CO-Bench el modelo no se diferencia del base (-0,023, intervalo -0,113 a +0,068) y en AlgoTune el resultado es prácticamente nulo (p = 0,82); la mejora no se generaliza a todos los benchmarks.
- La dirección de recompensa equivale a la diferencia entre la media de los esbozos creativos y la media de los rutinarios; el emparejamiento solo cambia la distancia de transporte medida, no la dirección.
- El modelo hereda la licencia y los límites de uso del modelo base (nvidia-open-model-license), lo que condiciona el uso comercial; conviene revisar los términos antes de producción.
- Solo se declara inglés; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación y sesgos heredados del modelo base; no se documentan evaluaciones específicas de sesgo en la información disponible.
- La comparación con el modelo base se midió en un host H100 distinto, lo que introduce una fuente de variabilidad no controlada en la medición.
- No se documentan longitudes de contexto máximas ni formatos de cuantización, lo que complica el despliegue en entornos con restricciones de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hhhyn/nemotron-3.5-lightning-30b-a3b-grad-ot
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Writeup del método: https://gradient-compass-lab.lovable.app/
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/hhhyn/halo-creativity-ot-training-data
- Repositorio de código Halo: https://github.com/ilovehhhyn/halo (rama `creativity-ot`, carpeta `competition/creativity_OT`)
- Repositorio Halo referenciado en la model card: https://github.com/whitecircle/halo
