# ggufvault/Ministral-3-3B-Instruct-2512-i1-GGUF

## Resumen

Ministral-3-3B-Instruct-2512-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo Ministral-3-3B-Instruct-2512, desarrollado originalmente por Mistral AI y cuantizado por ggufvault con la herramienta llama.cpp. Se trata de un modelo de generación de texto de 3,85 mil millones de parámetros (3.429.006.336 según los metadatos del Hub) con arquitectura Mistral3ForConditionalGeneration, pensado para despliegue local en entornos con recursos limitados. El modelo base está licenciado bajo Apache 2.0 y soporta ocho idiomas: inglés, francés, español, alemán, italiano, portugués, neerlandés y chino.

La relevancia de esta ficha radica en que ofrece cuantizaciones compactas no lineales IQ* (IQ4_NL, IQ4_XS e IQ3_M) optimizadas mediante calibración imatrix con el corpus bartowski_v6, lo que permite ejecutar un modelo de 3,85B en hardware de consumo. El repositorio incorpora además la plantilla de chat de Mistral lista para usar con `--jinja`, tokens de parada definidos y compatibilidad con los principales runtimes de inferencia local: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

Al tratarse de una cuantización de un modelo de 3,85B, la ventana de contexto, los detalles de entrenamiento y los resultados de benchmarks del modelo base no están documentados en la información disponible; cualquier uso en producción debería verificarse contra la model card del repositorio original de Mistral AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformer, según el campo `Arch` de la model card) |
| Parametros totales | 3.429.006.336 (metadatos del Hub); 3,85B según la model card |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (cuantizaciones no lineales con protección de tensores de salida/embedding a Q8_0) |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 6,1 GB) |

Datos adicionales del repositorio: pipeline text-generation; biblioteca transformers; cuantizado por ggufvault; método imatrix con corpus `bartowski_v6`; plantilla de chat Mistral (14.528 caracteres, lista para `--jinja`); tokens EOS/stop `[/INST]` y `</s>`; modelo base `mistralai/Ministral-3-3B-Instruct-2512`; descendencia upstream `mistralai/Ministral-3-3B-Base-2512`; 3.014 descargas y 0 likes a fecha de la consulta.

## Arquitectura y entrenamiento

El repositorio contiene cuantizaciones GGUF producidas con llama.cpp a partir del modelo base Mistral AI `Ministral-3-3B-Instruct-2512`. La arquitectura declarada es `Mistral3ForConditionalGeneration` con 3.429.006.336 parámetros en los metadatos del Hub (3,85B según la model card), y el linaje se remonta a `mistralai/Ministral-3-3B-Base-2512`. No se dispone en la información proporcionada del número de capas, dimensiones ocultas, número de cabezas de atención ni de la longitud de contexto nativa.

El proceso de cuantización emplea el método imatrix de llama.cpp con el corpus de calibración `bartowski_v6` (denominado "GGUFVault v6 Hybrid: Chat + Tool + Code + CoT"), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este conjunto busca cubrir chat multi-turno, llamada a funciones, razonamiento matemático y código. La cuantización aplica protección `sota_protect` sobre tensores de salida y embedding, fijándolos a Q8_0 para mitigar la degradación típica de las cuantizaciones agresivas. No hay información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, técnicas de alineación como RLHF o DPO) en la información disponible.

La plantilla de chat embebida en el GGUF es la de Mistral, con soporte de `[SYSTEM_PROMPT]`, `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]`, lo que habilita el uso de tool calling en los runtimes compatibles. La model card incluye además una nota de que las cuantizaciones estáticas estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se distribuyen por separado en `ggufvault/Ministral-3-3B-Instruct-2512-GGUF`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Mistral.
- Soporte de tool calling y function calling mediante los marcadores `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]` de la plantilla.
- Capacidad multilingüe declarada en ocho idiomas: inglés, francés, español, alemán, italiano, portugués, neerlandés y chino.
- Razonamiento matemático y de cadena de pensamiento, indirectamente respaldado por la inclusión de `openai/gsm8k` en el corpus de calibración.
- Generación de código, con soporte de instrucciones de Python en el corpus de calibración (`iamtarun/python_code_instructions_18k_alpaca`).
- Compatibilidad con los principales runtimes de inferencia local: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; también con vLLM y transformers según los tags.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información disponible más allá del tool calling.
- Modo de razonamiento extendido o thinking mode: no disponible en la información proporcionada.
- Capacidades de visión: no disponibles; aunque la arquitectura aparece como `Mistral3ForConditionalGeneration`, la model card no documenta capacidades multimodales en esta variante.

## Casos de uso

- Asistente conversacional local para desarrolladores: el modelo puede ejecutarse en un portátil o estación de trabajo con una GPU de consumo gracias a las cuantizaciones IQ3_M e IQ4_XS, sirviendo como asistente de código y chat sin depender de APIs externas.
- Integración en Ollama o LM Studio para prototipado rápido: el repositorio incluye la plantilla de chat Mistral lista para `--jinja` y tokens EOS configurados, lo que simplifica el arranque en estos runtimes y permite probar prompts en minutos.
- Atención al cliente multilingüe en entornos con requisitos de privacidad: al soportar ocho idiomas y poder desplegarse en local, es adecuado para escenarios donde los datos no pueden salir de la infraestructura propia.
- Automatización de herramientas y agentes ligeros: la plantilla de chat incluye marcadores `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]`, lo que permite construir agentes que invoquen funciones externas (búsqueda, cálculo, consultas a bases de datos) con un modelo pequeño y desplegable en local.
- Generación asistida de código en pipelines de CI/CD: la inclusión de instrucciones de Python y código en el corpus de calibración sugiere un rendimiento razonable en tareas de generación y revisión de código, aunque no hay benchmarks publicados que lo confirmen.
- Educación y tutoría matemática: la inclusión de `openai/gsm8k` en el corpus de calibración indica que el modelo fue calibrado para razonamiento matemático de tipo cadena de pensamiento, útil para resolución asistida de problemas.
- Prototipado de aplicaciones con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial sin las restricciones de licencias copyleft, lo que facilita su integración en productos propietarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Ni la model card del repositorio de cuantización ni los metadatos del Hub incluyen métricas de MMLU, HumanEval, GSM8K u otras evaluaciones del modelo base o de las cuantizaciones. No se han inventado cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato explícito en la model card. Como referencia orientativa basada en el tamaño de los pesos (3,85B) y en el tamaño del repo GGUF (6,1 GB), las cuantizaciones IQ4_NL e IQ4_XS deberían situar el peso de los pesos en el rango de 2-2,5 GB, y la IQ3_M por debajo de 2 GB, aunque estos valores no están confirmados en la información disponible.
- GPU recomendadas: no disponibles de forma explícita en la model card. Por el tamaño del modelo, sería ejecutable en GPUs de consumo con 4-8 GB de VRAM, aunque no hay confirmación del autor.
- Cabe en GPU de consumo: probablement sí en tarjetas con al menos 4-8 GB de VRAM, pero no está confirmado en la información disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también compatible con vLLM y transformers según los tags del repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512-i1-GGUF | 3,85B (3.429.006.336) | no disponible | 8 idiomas | Apache 2.0 | GGUF, Hugging Face |
| mistralai/Ministral-3-3B-Instruct-2512 | 3,85B (según model card) | no disponible | 8 idiomas | Apache 2.0 | Safetensors y/o GGUF, Hugging Face |
| mistralai/Ministral-3-3B-Base-2512 | 3,85B (según linaje) | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de modelos comparables de otros fabricantes (por ejemplo, familias de 3-4B de Llama, Qwen o Gemma) con datos verificados, por lo que la comparativa se limita a las variantes del propio linaje Ministral-3-3B. La diferencia principal entre este repositorio y el modelo base es el formato (GGUF frente a pesos originales), el método de cuantización (imatrix con corpus `bartowski_v6` y protección `sota_protect`) y la disponibilidad de cuantizaciones compactas no lineales IQ* que no ofrece el repositorio original.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo de 3,85B entrenado por Mistral AI, es probable que herede sesgos del dataset de entrenamiento, pero no hay datos concretos.
- Riesgo de alucinación: presente en modelos de esta escala; la plantilla de sistema por defecto del modelo insta a usar herramientas cuando no se está seguro, pero no hay métricas de fidelidad publicadas.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada en la información disponible; el modelo declara ocho idiomas, pero no hay evaluación de calidad por idioma.
- Restricciones de licencia: licencia Apache 2.0, permisiva para uso comercial; debe conservarse el aviso de copyright y la atribución correspondiente.
- Caveat para producción: al tratarse de una cuantización, puede haber degradación de calidad respecto al modelo base, especialmente en IQ3_M; la model card indica protección de tensores de salida y embedding a Q8_0, pero no publica evaluaciones comparativas frente a los pesos originales.
- La información del modelo base (entrenamiento, contexto, benchmarks) no está en la model card de esta cuantización; para uso en producción conviene verificar contra la model card de `mistralai/Ministral-3-3B-Instruct-2512`.
- La plantilla de chat embebida asume una fecha de conocimiento de 2023-10-01, por lo que el modelo puede no estar al día en información reciente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-i1-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Linaje upstream (base): https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Cuantizaciones estáticas estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M): https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-GGUF
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
