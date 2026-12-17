# AlephFunk/inkling-2-mini-data-ogre-03

## Resumen

`AlephFunk/inkling-2-mini-data-ogre-03` es un adaptador LoRA de rango 32 publicado por el usuario AlephFunk sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Se trata de un ajuste fino mediante GRPO (Group Relative Policy Optimization) con un esquema que el autor denomina "budgeted multi-domain GRPO" y "thinking-preserving", es decir, orientado a preservar el modo de razonamiento del modelo base sin recurrir a SFT (zero SFT) y sin gasto en APIs de pago. El adaptador se entrenó sobre una configuración del modelo base identificada como `peft:65536:free`, lo que sugiere un contexto de 65536 tokens en el entorno de entrenamiento.

El repositorio contiene únicamente los pesos del adaptador en formato PEFT/safetensors (1,5 GB en total, con `adapter_model.safetensors` de 1 484 522 693 bytes), no un modelo completo. Por tanto, su uso requiere cargar primero `thinkingmachines/Inkling-2-Mini` y aplicar el adaptador encima. El interés de esta ficha radica en documentar un ejemplo de ajuste por RL ligero sobre un modelo abierto, con resultados declarados por el autor en benchmarks públicos y en un conjunto propio ("data-ogre-bench-v1").

La relevancia es limitada pero ilustrativa: el repositorio no tiene descargas ni likes en el momento de la consulta, no declara licencia ni idiomas, y todos los resultados proceden de la model card del propio autor sin verificación independiente. Debe tratarse como un experimento de investigación reproducible, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base `thinkingmachines/Inkling-2-Mini`; la arquitectura del modelo base no se detalla en la información disponible |
| Parametros totales | No disponible para el adaptador; el rango LoRA es 32 con alpha 32 |
| Parametros activos | No disponible |
| Longitud de contexto | 65536 tokens (según la configuración de entrenamiento `peft:65536:free`); el contexto nativo del modelo base no se especifica |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PEFT / safetensors (`adapter_model.safetensors`, 1 484 522 693 bytes) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 y alpha 32, entrenado con GRPO sobre el modelo base `thinkingmachines/Inkling-2-Mini`. El autor describe el método como "thinking-preserving budgeted multi-domain GRPO": un esquema de aprendizaje por refuerzo con presupuesto limitado, aplicado a múltiples dominios y diseñado para no degradar el comportamiento de razonamiento del modelo base. No se empleó SFT (zero SFT) y el coste declarado en APIs de pago es de 0,00 dólares, lo que indica que el entrenamiento se ejecutó íntegramente en infraestructura gratuita o local.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni los hiperparámetros completos del GRPO (tamaño de grupo, tasa de aprendizaje, número de pasos). El autor menciona una rama de código y "receipts" en el repositorio `MoralityLabAI/BPD`, rama `research/data-ogre-03-hillclimb`, carpeta `experiments/data_ogre_03/`, donde presumiblemente se encuentran los detalles reproducibles. Tampoco se documenta si hubo DPO, RLHF adicional u otras fases de alineamiento.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base `thinkingmachines/Inkling-2-Mini`; el adaptador se entrenó explícitamente para preservar el modo de razonamiento ("thinking-preserving").
- Código: los resultados declarados incluyen HumanEval (82,5 %) y MBPP-Sanitized (77,5 %), lo que indica competencia en generación de código.
- Matemáticas: resultados declarados en MATH-500 (87,5 %) y TheoremQA (72,5 %).
- Conocimiento STEM: MMLU-Pro STEM (77,5 %) y ARC-Challenge (92,5 %).
- Razonamiento multi-dominio: el entrenamiento GRPO abarca varios dominios ("multi-domain"), aunque no se detalla cuáles.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el enfoque "thinking-preserving" sugiere razonamiento extendido, pero no se confirma.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, modo thinking explícito): no disponible; la model card menciona preservar el "thinking" del modelo base, pero no detalla el mecanismo.

## Casos de uso

- Evaluación de técnicas de RL ligero: el adaptador sirve como caso de estudio reproducible para investigadores que quieran comparar GRPO con presupuesto limitado frente a SFT o DPO sobre un modelo abierto de tamaño medio.
- Experimentos de razonamiento matemático: con resultados declarados de 87,5 % en MATH-500 y 72,5 % en TheoremQA, puede emplearse en prototipos de resolución de problemas matemáticos y demostraciones, siempre con validación humana.
- Generación de código en entornos de investigación: los resultados en HumanEval (82,5 %) y MBPP-Sanitized (77,5 %) lo hacen apto para pruebas de generación de código en pipelines internos, no para producción sin revisión.
- Benchmarking de adaptadores LoRA: al publicar hashes SHA-256 y métricas detalladas, el repositorio facilita la verificación de reproducibilidad en estudios comparativos de adaptadores.
- Fine-tuning continuado: al ser un adaptador PEFT de rango 32, puede combinarse o continuarse con otros adaptadores sobre el mismo modelo base para experimentar con mezclas de dominios.
- Docencia y formación: útil como ejemplo práctico de cómo se estructura un repositorio PEFT con metadatos de entrenamiento (tags `lora`, `grpo`, `data-ogre`) y resultados declarados.
- Investigación en alineamiento con presupuesto cero: el enfoque de coste 0,00 USD en APIs permite replicar experimentos en entornos con recursos limitados.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente. Se presentan tal como se declaran.

| Benchmark | Resultado declarado | Notas |
|---|---|---|
| ResearchBench (`data-ogre-bench-v1`) Holdout sellado | 1,0000 (6/6) | +0,3750 frente al modelo sin ajustar |
| ResearchBench Dev @ 1024 tok | 0,7500 | — |
| ResearchBench Dev @ 2048 tok Track A | 0,8750 (17/18) | — |
| ResearchBench Track B | 1,000 / 1,000 | — |
| ResearchBench Track C | 1,000 / 1,000 | — |
| A/B ciego con posiciones intercambiadas | 0,583 | 0 derrotas frente al modelo sin ajustar y frente a `data-ogre-01-response` |
| Macro 6 benchmarks públicos (n=40 cada uno, 240 ítems) | 81,67 % | +3,75 % vs sin ajustar (77,92 %); +2,92 % vs `data-ogre-01` (78,75 %); +14,59 % vs `data-ogre-02` (67,08 %) |
| Macro 4 benchmarks core | 85,00 % | +4,37 % vs sin ajustar (80,63 %); +9,38 % vs `data-ogre-02` (75,62 %) |
| HumanEval | 82,5 % | — |
| MBPP-Sanitized | 77,5 % | — |
| MATH-500 | 87,5 % | +30,0 % vs `data-ogre-02` |
| TheoremQA | 72,5 % | +37,5 % vs `data-ogre-02` |
| MMLU-Pro STEM | 77,5 % | — |
| ARC-Challenge | 92,5 % | — |

El autor declara además que se verificó un 0 % de solapamiento entre entrenamiento y evaluación en los 240 ítems de los seis benchmarks públicos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. El adaptador ocupa 1,5 GB en disco, pero la VRAM necesaria depende del modelo base `thinkingmachines/Inkling-2-Mini`, cuyos parámetros no se detallan en la información disponible.
- GPU recomendadas: no disponible. Al tratarse de un adaptador LoRA, la carga se hace sobre el modelo base; la GPU necesaria será la que exija dicho modelo base en la cuantización elegida.
- Cabe en GPU de consumo: no se puede confirmar sin conocer el tamaño del modelo base. El adaptador en sí no añade una carga significativa de VRAM más allá de los pesos LoRA.
- Opciones de despliegue: al ser un repositorio PEFT, el despliegue típico sería cargar el modelo base con la librería `transformers` y aplicar el adaptador mediante `peft`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la compatibilidad dependerá de si el modelo base y el adaptador pueden fusionarse o servirse como LoRA dinámico en dichos motores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar este adaptador con alternativas de la misma categoría, ya que no se detallan los parámetros del modelo base ni existen otros adaptadores comparables documentados en la información proporcionada. La propia model card menciona dos adaptadores previos del mismo autor (`data-ogre-01-response` y `data-ogre-02`), que podrían servir como referencia interna:

| Modelo | Macro 6 benchmarks | Macro 4 core | Notas |
|---|---|---|---|
| `inkling-2-mini-data-ogre-03` (este) | 81,67 % | 85,00 % | Rango 32, alpha 32 |
| `data-ogre-01` | 78,75 % | No disponible | — |
| `data-ogre-02` | 67,08 % | 75,62 % | — |
| Modelo base sin ajustar | 77,92 % | 80,63 % | — |

No se dispone de comparación con modelos externos de la misma categoría (mismo tamaño o misma tarea).

## Limitaciones y advertencias

- Resultados no verificados: todas las métricas provienen de la model card del autor; no hay evaluación independiente ni revisión por pares documentada.
- Sin licencia declarada: el repositorio no especifica licencia, lo que impide confirmar si el uso comercial está permitido. Además, la licencia final estará condicionada por la del modelo base `thinkingmachines/Inkling-2-Mini`, que no se detalla.
- Sin idiomas declarados: no se especifica el soporte multilingüe; el comportamiento en castellano u otros idiomas distintos del inglés no está documentado.
- Dependencia del modelo base: el adaptador no es autónomo; cualquier cambio, retirada o actualización del modelo base afecta a su funcionamiento.
- Tamaño de evaluación reducido: los benchmarks públicos se evaluaron con n=40 por benchmark (240 ítems en total), lo que produce intervalos de confianza amplios y limita la solidez estadística de las diferencias declaradas.
- Riesgo de alucinación: no se documenta ninguna evaluación de tasas de alucinación ni de calibración.
- Sesgos: no se aporta información sobre sesgos conocidos, datos de entrenamiento ni filtrado de contenido.
- Advertencia de producción: el repositorio tiene 0 descargas y 0 likes, y el autor lo describe como un experimento de investigación; no debe desplegarse en producción sin validación propia.
- Etiquetas think: el autor indica que el entrenamiento preserva el modo de razonamiento del modelo base, pero no se documenta cómo se gestionan las etiquetas think en la inferencia ni si el adaptador requiere un formato específico de prompt.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AlephFunk/inkling-2-mini-data-ogre-03
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Código y receipts (según la model card): `MoralityLabAI/BPD`, rama `research/data-ogre-03-hillclimb`, carpeta `experiments/data_ogre_03/`
- Paper, blog o demo: no disponible en la información proporcionada.
