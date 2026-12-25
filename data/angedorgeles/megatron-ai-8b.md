# angedorgeles/MeGaTron-AI-8B

## Resumen

MeGaTron AI 8B es una redistribución del modelo Qwen3-8B de Alibaba, publicada por el usuario angedorgeles en el Hub de Hugging Face el 25 de diciembre de 2026. Según la propia model card, el repositorio no incorpora ningún entrenamiento, ajuste fino ni fusión de pesos: los pesos son idénticos a los del modelo fuente Qwen/Qwen3-8B. El único cambio sustancial es la inyección de un mensaje de sistema por defecto que redefine la identidad del asistente como "MeGaTron AI" y la documentación de ese prompt en el campo `megatron_ai.system_prompt` de `config.json`.

El modelo es un transformer causal de 8.190.735.360 parámetros (unos 8,2 mil millones), con licencia Apache-2.0 heredada del modelo original, y está etiquetado para tareas de generación de texto conversacional en francés e inglés. El repositorio ocupa 16,4 GB y publica los pesos en formato safetensors con arquitectura `qwen3`, lo que permite cargarlo con `transformers` sin modificaciones respecto al modelo fuente.

Su relevancia práctica es limitada pero clara: sirve como plantilla de "re-marca" de un modelo abierto y como ejemplo de cómo se puede envolver un modelo ajeno con un mensaje de sistema persistente. Cualquier capacidad, benchmark o requisito de hardware debe leerse como los de Qwen3-8B, no como los de un modelo nuevo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only, familia Qwen3 (etiqueta `qwen3`) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No se distribuyen ficheros cuantizados; la model card sugiere cuantización on-the-fly con `BitsAndBytesConfig(load_in_4bit=True)` |
| Idiomas soportados | Francés (fr), inglés (en), según las etiquetas del Hub y la model card |
| Licencia | Apache-2.0 en los metadatos del repositorio; la model card declara además "uso personal únicamente, no comercial" |
| Formato de pesos | safetensors (tamaño del repositorio: 16,4 GB) |

## Arquitectura y entrenamiento

El modelo es una copia integral de Qwen/Qwen3-8B. La model card lo declara explícitamente: "Aucun entraînement, aucune fusion : les poids sont strictement identiques à ceux du modèle source". Esto significa que el entrenamiento es el del Qwen3-8B original (desarrollado por Alibaba), sobre el que este repositorio no aporta detalles: no se documentan número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento.

La única modificación técnica documentada es la inyección de un mensaje de sistema por defecto integrado en el template de chat y registrado en `config.json` bajo la clave `megatron_ai.system_prompt`. El prompt instruye al modelo a presentarse siempre como "MeGaTron AI" y a no atribuir su creación a otra empresa. La model card reconoce que los pesos originales contienen la respuesta aprendida "Qwen / Alibaba Cloud", de modo que la redirección de identidad se basa enteramente en el prompt y puede degradarse o romperse con prompts adversarios o contextos largos.

## Capacidades

- Generación de texto conversacional en inglés y francés, con el estilo y las capacidades heredadas de Qwen3-8B.
- Razonamiento y resolución de problemas, en la medida en que lo soporte el modelo fuente (ver advertencias en la sección de limitaciones).
- Generación de código y matemáticas como capacidades heredadas del modelo Qwen3-8B; la información disponible no detalla niveles de rendimiento.
- Respuesta a instrucciones de sistema, incluida la identidad "MeGaTron AI" inyectada por defecto.
- Soporte de tool calling, agentes y modo de razonamiento: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline declarado es `text-generation` exclusivamente.
- Capacidades multilingües más allá de francés e inglés: no disponibles.

## Casos de uso

- Asistente conversacional personal en francés o inglés: el modelo se carga con el mensaje de sistema "MeGaTron AI" y gestiona diálogos multi-turno con la identidad configurada; es adecuado para prototipos personales no comerciales porque reutiliza los pesos ya entrenados de Qwen3-8B sin coste adicional de entrenamiento.
- Plantilla para experimentos de "branding" de modelos abiertos: investigadores que quieran estudiar hasta qué punto un mensaje de sistema persistente condiciona la auto-descripción del modelo pueden usar este repositorio como base reproducible.
- Generación de texto en entornos con GPU de 16 GB: la model card documenta una carga en 4 bits con `BitsAndBytesConfig`, lo que permite ejecutar los 8,2 mil millones de parámetros en tarjetas con cuantización en tiempo de carga.
- Evaluación comparativa de cuantización: al ser idéntico a Qwen3-8B, sirve para medir diferencias de calidad entre bfloat16 y 4 bits sin la variable adicional de un modelo distinto.
- Demostraciones docentes sobre licencias y redistribución: el repositorio ilustra una discrepancia real entre la licencia Apache-2.0 del Hub y una restricción "no comercial" añadida en la model card, útil como caso de estudio.
- Base para ajuste fino posterior en francés: al partir de pesos Qwen3-8B intactos, un desarrollador puede aplicar LoRA o SFT en sus propios datos sin heredar artefactos de un modelo previamente modificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica. Como referencia, los benchmarks aplicables serían los publicados para Qwen/Qwen3-8B en su model card original, pero esos datos no forman parte de la información proporcionada en esta búsqueda.

## Requisitos de hardware

- VRAM estimada en bfloat16: alrededor de 16,4 GB solo para los pesos, más overhead de activaciones y KV cache; en la práctica se necesita una GPU con 24 GB o más para contexto moderado.
- VRAM estimada en 4 bits (según la model card): encaja en GPU de 16 GB, tal y como sugiere el comentario `# GPU 16 Go` del ejemplo de código.
- GPU recomendadas para precisión completa: A100 40/80 GB, H100, L40S; para cuantización 4 bits, RTX 4080/4090 con 16-24 GB.
- GPU de consumo: sí cabe en RTX 4090 (24 GB) en bfloat16 con margen ajustado, y en RTX 4080 o GPUs de 16 GB usando cuantización 4 bits.
- Opciones de despliegue: la model card solo muestra `transformers` con `AutoModelForCausalLM` y `device_map="auto"`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, aunque al ser pesos Qwen3 en safetensors deberían ser compatibles con las herramientas que soporten esa arquitectura.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MeGaTron AI 8B | 8.190.735.360 | No disponible | Apache-2.0 en Hub; la model card añade "no comercial" | Hugging Face, 0 descargas, 0 likes | Copia de Qwen3-8B con prompt de identidad |
| Qwen/Qwen3-8B | ~8B | No disponible en la información proporcionada | Apache-2.0 | Hugging Face (modelo fuente oficial) | Modelo original; sin restricción no comercial añadida |
| Qwen3-4B (versión 2.0 citada por el autor) | ~4B | No disponible | No disponible | No disponible | Mencionado en la model card como versión anterior de MeGaTron AI; sin detalles |

## Limitaciones y advertencias

- Conflicto de licencia: los metadatos del Hub declaran Apache-2.0, pero la model card establece "Usage: PERSONNEL UNIQUEMENT — NON COMMERCIAL". Apache-2.0 permite uso comercial, por lo que la restricción añadida es contradictoria y debe aclararse antes de cualquier despliegue en producción.
- Identidad frágil: los pesos contienen la respuesta original "Qwen / Alibaba Cloud"; la identidad "MeGaTron AI" depende solo de un mensaje de sistema y puede romperse con prompts adversarios, cambios de template o ventanas de contexto largas.
- Riesgo de alucinación: heredado de Qwen3-8B; la información disponible no documenta mitigaciones ni evaluaciones de fidelidad.
- Idiomas: solo francés e inglés según las etiquetas; el rendimiento en castellano u otros idiomas no está documentado.
- Longitud de contexto: no disponible en la información proporcionada; no debe asumirse sin consultar la configuración del modelo fuente.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria ni issues conocidos.
- Ausencia de benchmarks propios: no hay métricas que permitan verificar que el renombrado y el prompt de sistema no degradan el rendimiento respecto a Qwen3-8B.
- La model card incluye emojis y afirmaciones de marca personal; no debe tratarse como documentación técnica verificada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/angedorgeles/MeGaTron-AI-8B
- Modelo fuente citado en la model card: https://huggingface.co/Qwen/Qwen3-8B
