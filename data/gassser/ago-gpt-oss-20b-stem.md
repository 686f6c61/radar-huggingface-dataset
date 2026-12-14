# gassser/ago-gpt-oss-20b-stem

## Resumen

A.G.O. (ago-gpt-oss-20b-stem) es un adaptador LoRA de razonamiento biomédico y clínico construido sobre el modelo abierto gpt-oss-20b, una arquitectura Mixture-of-Experts de 20.000 millones de parámetros. Lo desarrolla un equipo de tres estudiantes de secundaria (Abdallah, Gasser y Omar) del STEM High School for Boys de Borg El Arab (Alejandría, Egipto) como proyecto de fin de curso del programa académico 2026-2027, con una arquitectura de inferencia en la nube conectada a un microcontrolador Raspberry Pi Pico W como terminal de borde.

El modelo busca resolver el problema del razonamiento diagnóstico de nivel USMLE y la modelización de sistemas biológicos mediante ajuste fino supervisado sobre trayectorias de cadena de pensamiento clínico. Se apoya en el dataset Medical-o1-Reasoning-SFT de FreedomIntelligence, que aporta justificaciones fisiopatológicas de una media de 304 palabras por caso, complementado con un conjunto propio de problemas de biología celular y mecanismos biológicos.

Su relevancia es doble: por un lado, demuestra que el ajuste fino de un MoE de 20B es viable en hardware de consumo (dos Tesla T4 en Kaggle) con técnicas de cuantización de 4 bits; por otro, ejemplifica un caso de adaptación de dominio muy acotada (3,98 millones de parámetros entrenables, el 0,019 % del total) que preserva intactas las matrices de enrutamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (base gpt-oss-20b), adaptador LoRA sobre proyecciones de atención |
| Parametros totales | 20.000 millones (modelo base); 3.981.312 parámetros entrenables en el adaptador (0,019 %) |
| Parametros activos | no disponible (el modelo base es MoE, pero la model card no detalla el reparto de expertos activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en formato transformers |
| Modulos LoRA | q_proj, k_proj, v_proj, o_proj (r=8, alpha=16) |
| Formato de chat | OpenAI Harmony (canales analysis, final y token return) |
| Tamano del repositorio | 3,2 GB |
| Hardware de entrenamiento | 2x Tesla T4 (Kaggle) con Unsloth |
| Pasos de entrenamiento | 150 pasos de optimizador |

## Arquitectura y entrenamiento

El adaptador se monta sobre gpt-oss-20b, un transformer con capas de mezcla de expertos (MoE) que Unsloth distribuye ya cuantizado en 4 bits para permitir ajuste fino con eficiencia de memoria. La decisión de diseño más relevante es que los adaptadores LoRA se conectan exclusivamente a las proyecciones de atención (q_proj, k_proj, v_proj, o_proj) con rango 8 y alpha 16, dejando intactas las redes feedforward de los expertos y, sobre todo, las matrices de enrutamiento del MoE. Así se evita el colapso del router que suele producirse cuando se ajustan capas MoE completas con presupuestos de cómputo reducidos. El resultado es un adaptador minúsculo (3,98 millones de parámetros) que modula el estilo y el contenido de razonamiento sin alterar la capacidad bruta del modelo base.

El entrenamiento se realizó en 150 pasos de optimizador sobre dos Tesla T4 en Kaggle mediante Unsloth, con una pérdida final de entrenamiento de 5,037 y una pérdida de validación de 5,044, lo que indica convergencia estable sobre el conjunto de validación clínica reservado. Los datos provienen de tres fuentes: las trayectorias de razonamiento clínico de FreedomIntelligence medical-o1-reasoning-SFT (Zheng et al., 2024), un conjunto curado propio de problemas de biología STEM y un conjunto de identidad y alineación institucional que ancla al modelo en su contexto de hardware (Raspberry Pi Pico W) y en la atribución de sus creadores. El modelo emplea el formato Harmony de OpenAI con canales separados de análisis y respuesta final, y el token de retorno como EOS canónico para evitar continuaciones multi-turno alucinadas.

## Capacidades

- Generación de texto con razonamiento clínico explícito en canal de análisis separado del canal de respuesta final.
- Razonamiento diagnóstico de nivel USMLE: diagnóstico diferencial, justificación fisiopatológica y conclusión basada en evidencia.
- Modelización de sistemas biológicos y mecanismos celulares (contenido del conjunto STEM propio).
- Cadena de pensamiento clínica (chain-of-thought) con deliberación interna y respuesta concisa posterior.
- Formato de chat Harmony con canales analysis y final, y token return como terminador.
- Capacidades heredadas del modelo base gpt-oss-20b, no verificadas de forma independiente en la model card (código, matemáticas, tool calling, agentes): no disponible.
- Multilingüismo: limitado al inglés según la model card.
- Sin soporte declarado de visión, audio ni modalidades adicionales.

## Casos de uso

- Formación médica y preparación de exámenes USMLE: el modelo genera cadenas de razonamiento diagnóstico con justificación fisiopatológica, útil como tutor que explica el porqué de cada diagnóstico diferencial en lugar de solo dar la respuesta.
- Triaje clínico asistido en entornos educativos: dado un cuadro de síntomas, produce un diferencial ordenado con argumentos, adecuado para simulaciones de casos en facultades de medicina.
- Apoyo a la docencia de biología celular: responde preguntas sobre mecanismos biológicos y dinámica celular con el conjunto curado del proyecto, sirviendo de material de repaso para estudiantes de secundaria y grado.
- Demostración de integración edge-cloud: el modelo se conecta a un terminal Raspberry Pi Pico W, lo que permite prototipar asistentes de consulta médica con hardware de bajo coste y cómputo en la nube.
- Investigación sobre ajuste fino eficiente de MoE: el adaptador sirve como caso de estudio reproducible de cómo modular un MoE de 20B con el 0,019 % de parámetros entrenables en dos T4.
- Generación de material de estudio con razonamiento verificable: el canal de análisis separado del canal final permite auditar el razonamiento del modelo antes de usar la conclusión, útil en pipelines de revisión de contenido educativo.
- Prototipado de asistentes clínicos de bajo presupuesto: con el modelo base en 4 bits y el adaptador safetensors, se puede desplegar en una sola GPU de consumo para demos y validación de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de entrenamiento: pérdida final de 5,037 y pérdida de validación de 5,044 tras 150 pasos de optimizador.

## Requisitos de hardware

- El adaptador LoRA en safetensors ocupa 3,2 GB en el repositorio, pero requiere cargar el modelo base completo para inferencia.
- El modelo base se distribuye cuantizado en 4 bits (bnb-4bit), lo que reduce el peso a aproximadamente 10-12 GB de VRAM, aunque la cifra exacta no está confirmada en la model card.
- GPU recomendadas: una sola GPU con 16 GB o más de VRAM para la versión 4 bits (RTX 4090, A100, H100). El entrenamiento se hizo en 2x Tesla T4, lo que sugiere que la inferencia en 4 bits cabe en GPUs de 16 GB.
- En GPUs de consumo: previsiblemente viable en RTX 4090 (24 GB) y RTX 4080 (16 GB) con la cuantización de 4 bits; en GPUs de 8-12 GB requeriría cuantizaciones adicionales no documentadas.
- Opciones de despliegue: transformers con PEFT (documentado en la model card); vLLM, llama.cpp, Ollama y TGI no están confirmados para este adaptador concreto.
- Latencia y throughput: no disponibles.
- El ejemplo de la model card usa device_map auto y torch_dtype float16, lo que implica cargar el modelo base en FP16 si no se aplica cuantización en tiempo de carga.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| A.G.O. (ago-gpt-oss-20b-stem) | 20B MoE + LoRA de 3,98M | no disponible | Biología y razonamiento clínico USMLE | Apache 2.0 | Hugging Face, 0 descargas |
| gpt-oss-20b (base) | 20B MoE | no disponible | Generalista | Apache 2.0 | Hugging Face |
| Medical-o1 (FreedomIntelligence) | no disponible | no disponible | Razonamiento clínico | no disponible | Hugging Face (dataset y modelos asociados) |

La comparación con alternativas de la misma categoría (adaptadores médicos sobre modelos abiertos) no está disponible en la información proporcionada. El modelo base gpt-oss-20b es el referente directo y la fuente de todas las capacidades generales del adaptador.

## Limitaciones y advertencias

- El adaptador no ha sido validado con benchmarks públicos; las únicas métricas son pérdidas de entrenamiento y validación, insuficientes para estimar calidad real.
- El entrenamiento se limitó a 150 pasos de optimizador, un presupuesto muy reducido que puede producir sobreajuste al conjunto de datos y escasa generalización.
- El conjunto de identidad institucional puede provocar que el modelo introduzca referencias a sus creadores, al centro educativo o al Raspberry Pi Pico W en respuestas donde no son relevantes.
- El modelo está orientado al inglés; no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinación clínica: es un modelo educativo, no una herramienta de diagnóstico médico; no debe usarse para decisiones clínicas reales.
- Sesgos potenciales heredados del modelo base y del dataset Medical-o1, no evaluados en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de origen pueden imponer condiciones adicionales que deben verificarse.
- El repositorio registra 0 descargas y 0 likes, sin evidencia de uso o validación por parte de la comunidad.
- La longitud de contexto no está documentada, lo que dificulta planificar casos con historiales clínicos largos.
- El adaptador requiere el modelo base de Unsloth en 4 bits; la compatibilidad con otras distribuciones del modelo base no está garantizada.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/gassser/ago-gpt-oss-20b-stem
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-unsloth-bnb-4bit
- Dataset de ajuste fino: https://huggingface.co/datasets/gassser/ago-stem-biology-sft-v2
- Dataset de origen biológico: https://huggingface.co/datasets/gassser/ago-stem-biology-sft
- Dataset Medical-o1-Reasoning-SFT: https://huggingface.co/datasets/FreedomIntelligence/medical-o1-reasoning-SFT
- Unsloth AI: https://unsloth.ai
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Centro educativo: http://stemalex.moe.edu.eg
