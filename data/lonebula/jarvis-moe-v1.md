# LoNebula/jarvis-moe-v1

## Resumen

My-Jarvis MoE v1 es un modelo de lenguaje conversacional bilingüe (japonés e inglés) desarrollado por LoNebula (Nebou Rocket) y publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un ajuste fino del modelo Qwen3-30B-A3B, una arquitectura Mixture-of-Experts con 30.532 millones de parámetros totales y aproximadamente 3.300 millones de parámetros activos por token. El modelo está pensado como asistente personal que aprende el nombre, las preferencias, el tono y las rutinas del usuario a partir de la conversación, sin incorporar datos personales de ningún propietario concreto en los pesos.

La relevancia del modelo radica en su enfoque de personalización local: los pesos no contienen identidad predefinida y el proceso de adaptación se realiza en la máquina del usuario mediante un perfil local y memoria en disco, sin que los datos abandonen el dispositivo. El ajuste se llevó a cabo con QLoRA de 4 bits (NF4 con doble cuantización y cómputo en bf16) sobre las proyecciones de atención y de expertos del MoE, y posteriormente se fusionó en el modelo base.

El repositorio ocupa 18,0 GB e incluye pesos fusionados en bfloat16 con safetensors fragmentados en bloques de 5 GB, tokenizer y `generation_config.json`. Está orientado a despliegue en GPU con al menos 24 GB de VRAM y se distribuye como un modelo listo para usar con `transformers`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen3_moe) |
| Parametros totales | 30.532.122.624 (30,5B) |
| Parametros activos | 3,3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos publicados en 4 bits NF4 con doble cuantizacion (QLoRA fusionado); carga en bfloat16; compatible con bitsandbytes 4-bit |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache-2.0 (sujeta a la licencia del modelo base) |
| Formato de pesos | Safetensors fusionados en bfloat16, fragmentados en bloques de 5 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-30B-A3B, un transformer con arquitectura Mixture-of-Experts que activa 3,3B parámetros de un total de 30,5B por token procesado. El ajuste fino se realizó mediante QLoRA de 4 bits (NF4 con doble cuantización y cómputo en bf16) aplicado sobre las proyecciones de atención y de los expertos del MoE; posteriormente los adaptadores se fusionaron en los pesos base, dando lugar a un checkpoint fusionado en bfloat16 listo para inferencia directa.

Los datos de entrenamiento provienen exclusivamente de fuentes públicas. Se empleó el subconjunto japonés e inglés del Aya Dataset (CohereLabs/aya_dataset, Apache-2.0), que en su totalidad contiene unas 202.362 muestras en 65 idiomas, limitado a un tamaño manejable para un trabajo en una sola GPU. Adicionalmente se usó una muestra acotada del corpus de instrucciones en japonés izumi-lab/llm-japanese-dataset (CC BY-SA 4.0) para reforzar el seguimiento de instrucciones en ese idioma. No se incorporó ningún corpus de identidad ni semilla de persona: la personalización se produce únicamente después de cargar el modelo, mediante onboarding conversacional y memoria local. El ajuste se realizó con la plantilla de chat de Qwen3 en modo no-thinking (`enable_thinking=False`).

## Capacidades

- Generación de texto conversacional multi-turno en japonés e inglés, respondiendo en el idioma en que escribe el usuario.
- Seguimiento de instrucciones y respuestas de asistente personal con adaptación al tono y estilo del usuario.
- Personalización en tiempo de inferencia: aprende el nombre, intereses y tono preferido del usuario mediante preguntas de onboarding y memoria local en `~/.my-jarvis/memory.jsonl`.
- Construcción de contexto por turno combinando perfil del sistema, memoria reciente y mensaje del usuario, sin necesidad de reentrenamiento para la adaptación básica.
- Exportación opcional de filas LoRA locales (`export_lora_rows()`) para ajuste fino privado en la máquina del usuario.
- Modo de chat no-thinking de Qwen3, configurable mediante `chat_template_kwargs`.
- Compatibilidad con el pipeline `text-generation` de `transformers` y con endpoints compatibles.

## Casos de uso

- Asistente personal bilingüe en local: el modelo mantiene conversaciones multi-turno en japonés e inglés, guardando perfil y memoria en disco, lo que permite un asistente que recuerda preferencias del usuario sin enviar datos a servidores externos.
- Atención al cliente en japonés e inglés: puede gestionar conversaciones de soporte en ambos idiomas aprovechando su ajuste sobre instrucciones del Aya Dataset y su capacidad de mantener contexto conversacional.
- Onboarding y adaptación por usuario: el pipeline incluido realiza tres preguntas iniciales (nombre, intereses, tono preferido) y persiste las respuestas localmente, lo que sirve para desplegar asistentes personalizados por empleado o cliente sin compartir datos entre ellos.
- Prototipado de agentes conversacionales con memoria: la estructura `system(profile) + memoria reciente + mensaje` facilita construir agentes con estado persistente en entornos de desarrollo.
- Ajuste fino privado por organización: la función de exportación de filas LoRA permite a un equipo entrenar adaptadores con sus propios datos sin subirlos al Hub, partiendo de este checkpoint fusionado.
- Investigación en personalización de LLM: al no incluir semilla de persona, sirve como base controlada para estudiar cómo un modelo adquiere identidad y estilo exclusivamente a partir de la interacción posterior a la carga.
- Despliegue en infraestructura con GPU de 24 GB o superior: su tamaño cuantizado (18,9 GB) permite ejecutarlo en una A10G, L4, A100 40 GB o L40S 48 GB para pruebas de asistente conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 18,9 GB para los pesos cuantizados en 4 bits; se recomienda una GPU con al menos 24 GB de VRAM.
- GPU recomendadas: A10G o L4 de 24 GB, A100 de 40 GB, L40S de 48 GB. Una GPU de 16 GB no puede cargar este repositorio, ya que la carga 4-bit con bitsandbytes no admite offload a CPU.
- GPU de consumo: no cabe en tarjetas consumer de 16 GB; sería necesario un modelo con 24 GB o más de VRAM y, aun así, el autor no documenta soporte para ese escenario.
- Opciones de despliegue: `transformers` con `accelerate` y `device_map="auto"`; carga 4-bit mediante bitsandbytes; scripts incluidos `scripts/my_jarvis_chat.py` y `scripts/my_jarvis_pipeline.py`; compatible con endpoints compatibles.
- Latencia y throughput: no disponible.
- Dependencias de ejecución: `pip install torch transformers accelerate`.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LoNebula/jarvis-moe-v1 | 30,5B | 3,3B | no disponible | ja, en | Apache-2.0 | Hugging Face, pesos fusionados 4-bit |
| Qwen/Qwen3-30B-A3B (base) | 30,5B | 3,3B | no disponible | multilingüe | Apache-2.0 | Hugging Face |
| Alternativas de asistente bilingüe ja/en del mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor lo describe como un asistente experimental, no evaluado con benchmarks ni listo para producción; puede ser inexacto, reproducir texto de entrenamiento o desviarse del tono previsto.
- No incorpora conocimiento personal de ningún usuario: la personalización solo comienza tras cargar el modelo, mediante onboarding y memoria local.
- Riesgo de alucinación inherente a un modelo de 30,5B ajustado con QLoRA sobre datos públicos; no se han publicado métricas que acoten este riesgo.
- Cobertura lingüística limitada a japonés e inglés; el rendimiento en otros idiomas no está documentado.
- La licencia Apache-2.0 de los pesos fusionados está sujeta a la licencia del modelo base Qwen3-30B-A3B, por lo que conviene revisar las condiciones de este último para uso comercial.
- La carga 4-bit con bitsandbytes no admite offload a CPU, lo que excluye GPUs de 16 GB y entornos sin GPU suficiente.
- El modelo se ajustó en modo no-thinking; si se usa con la plantilla de chat por defecto sin pasar `chat_template_kwargs={"enable_thinking": False}`, el comportamiento puede diferir del entrenado.
- Los datos de memoria y perfil (`~/.my-jarvis/`) son locales y el autor advierte de no subirlos al Hub; su gestión y protección recae en el usuario.
- El dataset izumi-lab/llm-japanese-dataset tiene licencia CC BY-SA 4.0, lo que puede condicionar la redistribución derivada según el uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LoNebula/jarvis-moe-v1
- Modelo base Qwen3-30B-A3B: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Autor LoNebula: https://huggingface.co/LoNebula
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset de instrucciones en japonés: https://huggingface.co/datasets/izumi-lab/llm-japanese-dataset
