# mangaba-ai/Mangaba-Leve-Ferramentas-1.7B

## Resumen

Mangaba-Leve-Ferramentas-1.7B es un adaptador LoRA publicado por Mangaba AI (mangaba.ia.br, Mangaba AI Tecnologia Ltda, Brasil) sobre el modelo base Qwen/Qwen3-1.7B. Su objetivo concreto es especializar la llamada de herramientas (tool calling / function calling): elegir la función correcta, rellenar los argumentos con precisión y no invocar ninguna herramienta cuando la petición no la requiere.

El adaptador se entrena con SFT y LoRA (r=16, alpha=32, learning rate 1e-4, una época) sobre datos abiertos de function calling: Hermes function-calling v1 (Apache-2.0), xLAM function-calling 60k y xLAM irrelevance (CC-BY-4.0). El repositorio ocupa aproximadamente 0.1 GB, coherente con un adaptador PEFT en safetensors y no con un modelo completo.

Su relevancia actual es de nicho pero clara: permite añadir capacidades fiables de agentes y function calling a un modelo de 1.7B parámetros, con foco en portugués de Brasil e inglés, y con licencia Apache-2.0, lo que facilita el despliegue en entornos con recursos limitados o requisitos de soberanía de datos en Brasil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (PEFT) sobre Qwen/Qwen3-1.7B |
| Parametros totales | No disponible (el adaptador LoRA se distribuye como safetensors PEFT; el modelo base Qwen3-1.7B tiene 1.7B parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-1.7B; no se indica cifra en la información) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | pt (portugués, con énfasis en pt-br) y en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA r16 con alpha 32, librería PEFT, aplicado sobre el transformer Qwen/Qwen3-1.7B. El entrenamiento se realizó por SFT con LoRA durante una época en 2× NVIDIA L40S, alojadas en Brasil según la model card. El dataset de SFT es mangaba-ai/mangaba-ferramentas-sft, construido a partir de datos abiertos: Hermes function-calling v1 (Apache-2.0), xLAM function-calling 60k y xLAM irrelevance (CC-BY-4.0); la model card afirma que no se usaron datos de clientes.

No se documenta número de tokens de entrenamiento, composición detallada del dataset ni técnicas adicionales (RLHF/DPO, decodificación especulativa, atención lineal, etc.). La innovación principal es la especialización en el comportamiento de "no llamar" cuando no corresponde, evaluada con 100 casos de tool calling y 50 casos sin herramienta adecuada fuera del conjunto de entrenamiento.

## Capacidades

- Generación de texto y conversación en portugués (pt-br) e inglés (pipeline text-generation, conversational).
- Tool calling y function calling: selección de función y relleno de argumentos, según la tabla de la model card (ferramenta certa: 78% -> 99%; chamada exata: 74% -> 89%; no llamar cuando no se debe: 100% -> 100%).
- Comportamiento de rechazo de herramienta cuando la petición no requiere llamada (100% en los 50 casos evaluados).
- Casos de uso de agentes y razonamiento multi-paso: etiquetado en la model card como "agentes", aunque la evaluación publicada se centra en la llamada de una sola herramienta.
- Capacidades multilingües limitadas a pt y en.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Atención al cliente automatizada en portugués de Brasil: el modelo selecciona la función correcta (consultar pedido, abrir incidencia, etc.) a partir de la intención del usuario; su 100% de no-llamada en peticiones sin herramienta evita invocaciones erróneas en conversaciones generales.
- Orquestación de agentes en bots de Telegram o WhatsApp: el adaptador permite que un modelo de 1.7B decida qué API invocar y con qué argumentos, reduciendo coste de inferencia frente a modelos mayores en flujos de alto volumen.
- Pipelines de automatización de back-office: integración con APIs internas (ERP, CRM) donde el modelo genera la llamada estructurada a partir de lenguaje natural en portugués.
- Agentes de consulta de catálogo/productos: el adaptador rellena parámetros (id, filtros, límites) con mayor exactitud (89% frente a 74% del base) reduciendo la corrección manual.
- Asistentes de código en entornos locales: function calling para herramientas de CLI o MCP en equipos con poca VRAM, aprovechando que el adaptador cabe junto al modelo base de 1.7B.
- Sistemas on-premise con requisitos de soberanía de datos en Brasil: el repositorio se publica desde Brasil y se posiciona como modelo soberano con datos de entrenamiento abiertos.
- Prototipado de agentes multi-herramienta con presupuesto reducido: al ser un LoRA, se puede aplicar sobre el base Qwen3-1.7B y servir con motores que soporten adaptadores.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (100 casos de llamada y 50 sin herramienta adecuada, fuera de entrenamiento):

| Metrica | Original | Ajustado |
|---|---|---|
| Ferramenta certa (función correcta) | 78% | 99% |
| Chamada exata (argumentos exactos) | 74% | 89% |
| Não chamou quando não devia (rechazo correcto) | 100% | 100% |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, BFCL, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa ~0.1 GB; para inferencia hay que cargar el modelo base Qwen3-1.7B (aprox. 3–4 GB en fp16/bf16 y ~1–2 GB en cuantización de 4 bits; estimación orientativa, no publicada).
- GPUs recomendadas: el entrenamiento del adaptador se realizó en 2× L40S; para inferencia, cualquier GPU con 8 GB o más es suficiente.
- Cabe en GPU consumer: sí, en RTX 3060/4060 con 8 GB o superiores; también en RTX 4090 con holgura.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama con soporte de adaptadores LoRA (no consta configuración específica del autor).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Mangaba-Leve-Ferramentas-1.7B (LoRA) | 1.7B base | No disponible | Tool calling, pt/en | Apache-2.0 |
| Qwen/Qwen3-1.7B | 1.7B | No disponible | Modelo base generalista | Apache-2.0 |
| Hermes function-calling | No disponible | No disponible | Tool calling generalista | Apache-2.0 (dataset/origen) |
| xLAM function-calling | No disponible | No disponible | Tool calling generalista | CC-BY-4.0 (dataset) |

No se dispone de datos comparativos de benchmarks frente a otras alternativas publicadas en la información disponible.

## Limitaciones y advertencias

- Sesgos no documentados; los datos de entrenamiento provienen de Hermes y xLAM, con la composición idiomática propia de esos datasets.
- Riesgo de alucinación inherente al modelo base: no se ofrecen métricas de alucinación fuera del conjunto evaluado.
- Cobertura lingüística limitada a pt (pt-br) y en; el uso en otros idiomas no está validado.
- La evaluación se basa en 150 casos concretos; no hay pruebas con conjuntos externos como BFCL, lo que limita la confianza en otras distribuciones de herramientas.
- Es un adaptador LoRA, no un modelo completo: el usuario debe cargar Qwen/Qwen3-1.7B y aplicar el adaptador; además, el rendimiento depende del soporte del motor de inferencia para LoRA.
- Propiedad intelectual: Mangaba AI declara la titularidad del ajuste y los pesos resultantes; el modelo base conserva la licencia Apache-2.0 de sus autores. Verificar términos de uso comercial y atribución.
- No consta información sobre cuantización soportada, contexto máximo efectivo, ni cifras de latencia para producción.
- El modelo está etiquetado como "conversacional" y "text-generation", pero su especialización es la llamada de herramientas; el comportamiento general fuera de ese ámbito no está evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Leve-Ferramentas-1.7B
- Modelo base Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de SFT: https://huggingface.co/datasets/mangaba-ai/mangaba-ferramentas-sft
- Colección "Agentes e chamada de ferramentas": https://huggingface.co/collections/mangaba-ai/mangaba-ai-agentes-e-chamada-de-ferramentas-6b0c19ce2cbcb3cea9a42efc
- Perfil Mangaba AI: https://huggingface.co/mangaba-ai
- Web corporativa: https://mangaba.ia.br y https://www.mangaba.ia.br
