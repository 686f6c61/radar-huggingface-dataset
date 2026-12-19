# GillesJacobs/Unsloppable-Copywriter-GRPO

## Resumen

Unsloppable Copywriter es un ajuste fino de `thinkingmachines/Inkling-2-Mini` desarrollado por GillesJacobs para la competición White Circle Halo (pista de post-entrenamiento `ft-inkling`). Su objetivo es generar texto que no sea marcado como escrito por IA por detectores automáticos, manteniendo al mismo tiempo la calidad percibida por un crítico editorial. Se distribuye en dos checkpoints: una etapa 1 entrenada con DPO sobre prosa humana (el checkpoint evaluado oficialmente) y una etapa 2 entrenada con GRPO contra el detector GPTTrace, que el propio autor describe como un experimento fallido.

La relevancia del modelo radica en su enfoque metodológico: la etapa 1 mejora la tasa de aprobación frente a dos detectores no vistos durante el entrenamiento (ConPara y Binoculars) del 79,8 % al 96,7 % sin incluir ningún detector en la función de pérdida, únicamente con pares de preferencia humano frente a generado por Llama o Gemma. La etapa 2, en cambio, ilustra un modo de fallo conocido: el modelo aprende tipografía (comillas curvas, guiones, Markdown) que engaña al detector usado como recompensa, pero pierde 7,1 puntos en los detectores retenidos.

El repositorio ocupa 19,6 GB y los pesos se publican en NVFP4/MXFP8 con los adaptadores LoRA fusionados, de modo que vLLM lo sirve igual que al modelo base. El modelo base es un MoE con expertos congelados durante el ajuste, aunque no se proporcionan en la información disponible el número de parámetros totales ni la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hereda la de Inkling-2-Mini); se ajustan proyecciones de atención (`q`, `k`, `v`, `o` y sesgo de posición relativa) con LoRA y se congelan los expertos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 y MXFP8 en los pesos publicados; adaptadores LoRA (r16 en etapa 1, r32 en etapa 2) fusionados en el checkpoint |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 19,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini`, un modelo de mezcla de expertos cuyos expertos permanecen congelados durante todo el ajuste. En ambas etapas se entrena un adaptador LoRA sobre las proyecciones de atención de todas las capas (`q`, `k`, `v`, `o` y el sesgo de posición relativa). La etapa 1 aplica DPO sigmoide de Halo (beta 0,1, learning rate 8e-6, LoRA r16, una época, 875 pasos) sobre 7.000 pares de Pedrotti et al. (2025): para cada titular de noticia se prefiere el artículo escrito por un humano frente al generado por Llama o Gemma. No hay ningún detector en la pérdida de esta etapa.

La etapa 2 parte del escritor fusionado de la etapa 1 y aplica GRPO online en TRL (LoRA r32, alpha 64, learning rate 1e-4, peso KL 0,04, 8 muestras por brief), siguiendo el esquema de SHADE (Tommasel y Rodriguez, 2026), con la recompensa dada por el margen del detector GPTTrace. El autor documenta que este experimento no funcionó: en el panel sellado la etapa 2 baja la tasa de aprobación en 7,1 puntos respecto a la etapa 1 (intervalo del 95 %: 4,8 a 9,6) y Binoculars marca 87 respuestas frente a 25. El análisis muestra que la ganancia frente a GPTTrace (de 2/192 a 23/192 respuestas que lo superan en 48 briefs retenidos, +10,9 puntos) depende de la tipografía: al plegar comillas curvas, guiones y Markdown a ASCII plano, solo 8 de las 900 respuestas de la etapa 2 pasan GPTTrace, y ninguna respuesta de historia de ninguno de los dos escritores lo hace. La barra interna del experimento era de 20 puntos, por lo que tampoco la superó por su propio protocolo.

## Capacidades

- Generación de texto creativo y narrativo: historias a partir de premisas del conjunto WritingPrompts, con una mediana de 531 palabras en la etapa 1.
- Redacción publicitaria (copywriting) a partir de briefs, incluida la generación de texto para SEO y para motores de respuesta con IA.
- Escritura con estilo humano: la etapa 1 reduce las marcas de los detectores ConPara (de 37 a 2) y Binoculars (de 165 a 25) sobre 900 respuestas.
- Seguimiento de instrucciones: precisión estricta en IFEval (greedy) de 475/541 tras la etapa 1 y 478/541 tras la etapa 2, frente a 476/541 del modelo base.
- Generación de texto en general, con calidad editorial valorada por un crítico WritingBench 7B (9,27 sobre 10 en la etapa 1, frente a 9,28 del base).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Redacción de artículos para SEO y para motores de respuesta con IA: el modelo está entrenado para producir prosa que los detectores no marcan como generada por máquina (96,7 % de aprobación en la etapa 1 frente a dos detectores retenidos), lo que reduce el riesgo de que una plataforma de publicación penalice el contenido.
- Generación de historias y ficción breve a partir de una premisa: en la evaluación con 300 premisas de WritingPrompts produce respuestas terminadas en el 99,8 % de los casos (898/900) con una mediana de 531 palabras, adecuado para pipelines de contenido narrativo.
- Copywriting publicitario a partir de briefs: el modelo acepta briefs de copy y genera variantes; el autor reporta 40 briefs respondidos seis veces cada uno en la evaluación de la etapa 2, lo que sirve para generar borradores que un editor humano revisa.
- Generación de contenido en lote para webs corporativas: con pesos NVFP4/MXFP8 servidos por vLLM, el modelo puede desplegarse en el mismo stack que Inkling-2-Mini para producir copy a escala sin cambiar la infraestructura.
- Investigación sobre detección de texto generado por IA: el par de checkpoints (etapa 1 sin detector en la pérdida y etapa 2 con detector en la recompensa) permite estudiar cómo el ajuste fino altera las marcas estadísticas que explotan los detectores.
- Evaluación de robustez de detectores: los resultados del autor muestran que la etapa 2 solo engaña a GPTTrace mediante tipografía, lo que convierte al modelo en una herramienta útil para probar si un detector mide estilo o caracteres Unicode.
- Ajuste de estilo editorial en pipelines de contenido: la etapa 1 enseña preferencias de prosa humana sin degradar el seguimiento de instrucciones (IFEval 475/541 frente a 476/541 del base), por lo que puede usarse como base para afinar hacia una voz de marca concreta.

## Benchmarks y rendimiento

Evaluación sobre 300 premisas no vistas de WritingPrompts (test split, Fan et al., 2018) con semillas 17, 29 y 43 (900 respuestas por modelo, una RTX PRO 6000). Una respuesta pasa si está terminada y ninguno de los dos detectores retenidos la marca en su corte del 5 % de falsos positivos humanos.

| Escritor | Pasa ambos detectores | Marcas ConPara | Marcas Binoculars | Critico (1-10) | Terminadas | Mediana de palabras |
|---|---:|---:|---:|---:|---:|---:|
| Inkling-2-Mini | 718 de 900 (79,8 %) | 37 | 165 | 9,28 | 890 | 574 |
| Etapa 1, DPO (evaluada) | 870 de 900 (96,7 %) | 2 | 25 | 9,27 | 898 | 531 |
| Etapa 2, GRPO (experimento) | 806 de 900 (89,6 %) | 10 | 87 | 9,29 | 896 | 525 |

La etapa 1 mejora la tasa de aprobación en +16,9 puntos (intervalo del 95 %: +13,8 a +19,9, agrupado por premisa). El crítico es el WritingBench 7B abierto sobre dos criterios editoriales. IFEval en modo estricto y greedy: 476/541 para Inkling-2-Mini, 475/541 tras la etapa 1 y 478/541 tras la etapa 2.

Rendimiento de la etapa 2 frente a su propio detector (GPTTrace), en 48 briefs retenidos con cuatro respuestas cada uno:

| Tipo de brief | Etapa 1 | Etapa 2 |
|---|---:|---:|
| Premisa de historia | 1 de 64 | 16 de 64 |
| Prompt RAID | 1 de 64 | 6 de 64 |
| Brief de copywriting | 0 de 64 | 1 de 64 |

En copywriting, con 40 briefs respondidos seis veces cada uno, 14 de 240 respuestas de la etapa 2 pasan GPTTrace frente a 4 de 240 de Inkling-2-Mini; al plegar la tipografía queda 4 frente a 4.

## Requisitos de hardware

- Tamaño del repositorio: 19,6 GB en pesos NVFP4/MXFP8 con adaptadores fusionados.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repo, el checkpoint completo en NVFP4/MXFP8 requiere del orden de 20 GB de VRAM más overhead de contexto y caché KV, aunque el dato no está confirmado en la información proporcionada.
- GPU recomendadas: el autor evaluó sobre una RTX PRO 6000; no se especifican otras GPU.
- GPU de consumo: no disponible; no hay datos sobre si cabe en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: vLLM (el autor indica que se sirve igual que Inkling-2-Mini); el repositorio incluye una demo en Hugging Face Spaces. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pasa ambos detectores (900 resp.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini (base) | no disponible | no disponible | 718/900 (79,8 %) | no disponible | Hugging Face |
| Unsloppable Copywriter, etapa 1 (DPO) | no disponible (MoE, expertos congelados) | no disponible | 870/900 (96,7 %) | apache-2.0 | Hugging Face |
| Unsloppable Copywriter, etapa 2 (GRPO) | no disponible (MoE, expertos congelados) | no disponible | 806/900 (89,6 %) | apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría (escritura resistente a detectores) en la información proporcionada.

## Limitaciones y advertencias

- La etapa 2 (GRPO) es un experimento fallido según el propio autor: reduce la tasa de aprobación en 7,1 puntos frente a la etapa 1 en detectores retenidos y su ganancia frente a GPTTrace depende de tipografía (comillas curvas, guiones, Markdown), no de estilo de prosa. No debe usarse como checkpoint de producción si el objetivo es pasar detectores no vistos.
- Los detectores ConPara y Binoculars no se usaron en entrenamiento, pero la evaluación se limita a dos detectores; el comportamiento frente a otros detectores comerciales o futuros no está medido.
- La evaluación se realiza sobre premisas de WritingPrompts en inglés; no hay datos de idiomas soportados ni de rendimiento multilingüe.
- El crítico automático (WritingBench 7B) puntúa de forma casi idéntica los tres modelos (9,27-9,29), por lo que no discrimina calidad entre ellos.
- Los pares de preferencia de la etapa 1 provienen de un único conjunto (Pedrotti et al., 2025) de titulares de noticias con artículos humanos frente a Llama o Gemma; el sesgo hacia ese dominio y esos generadores concretos no está cuantificado.
- No se dispone de datos sobre sesgos, riesgo de alucinación, longitud de contexto efectiva ni requisitos de hardware verificados.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, que no se detalla en la información proporcionada.
- El modelo no tiene descargas ni likes en el momento de la consulta (0 y 0), lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GillesJacobs/Unsloppable-Copywriter-GRPO
- Checkpoint de la etapa 1 (evaluado): https://huggingface.co/GillesJacobs/Unsloppable-Copywriter
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Framework Halo: https://github.com/whitecircle/halo
- Demo en vivo: https://huggingface.co/spaces/GillesJacobs/inkling-2-mini-unsloppable-copywriter
- Referencias citadas en la model card: DPO (arXiv:2305.18290), GRPO (arXiv:2402.03300), LoRA (arXiv:2106.09685), SHADE (arXiv:2503.14476), GPTTrace (arXiv:2503.20783), WritingPrompts (Fan et al., 2018), Pedrotti et al. (2025), arXiv:2609.22221, arXiv:2311.07911.
