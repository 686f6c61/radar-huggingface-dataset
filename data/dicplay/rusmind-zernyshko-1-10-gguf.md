# DICPlay/RusMind-Zernyshko-1.10-GGUF

## Resumen

RusMind Зёрнышко 1.10 es un modelo de lenguaje de 83 millones de parámetros entrenado desde cero por DICPlay, un laboratorio ruso que comercializa la línea RusMind como "IA nacional". Se trata del miembro más pequeño de la familia y está especializado en ruso: su tokenizador es propio y todo el entrenamiento se ha realizado sin partir de pesos preexistentes. La versión 1.10 se posiciona como la de mejor puntuación MERA 2.0 y mejor ortografía de la saga, con un resultado global de 0,052 frente al 0,049 de SmolLM-3B, un modelo 36 veces mayor.

El modelo emplea una arquitectura transformer densa de 10 capas y dimensión oculta 768, con una ventana de contexto de 1024 tokens y formato de diálogo ChatML. Su tamaño reducido (unos 167 MB en F16) permite ejecutarlo completamente offline en portátiles y teléfonos mediante llama.cpp, LM Studio u Ollama. La distribución en Hugging Face es únicamente en GGUF; los pesos en safetensors para Transformers se alojan en un repositorio separado.

La relevancia de esta ficha es doble: por un lado, documenta un caso extremo de optimización de modelos minúsculos para una lengua concreta; por otro, advierte de una licencia restrictiva que limita el uso comercial sin contrato escrito con DICPlay.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (10 capas, dimensión 768) |
| Parametros totales | 83.083.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | F16 (único archivo publicado, 167 MB) |
| Idiomas soportados | Ruso (ru) |
| Licencia | RusMind License (DICPlay), uso comercial solo por contrato |
| Formato de pesos | GGUF (F16); safetensors en repositorio aparte |

## Arquitectura y entrenamiento

La model card indica que el modelo se ha entrenado "completamente desde cero, con su propio tokenizador", lo que implica que no deriva de Llama, Qwen ni de ningún otro checkpoint público. La arquitectura es un transformer denso de 10 capas con dimensión 768, coherente con los 83 millones de parámetros declarados. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del corpus, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado; tampoco se detallan innovaciones como atención lineal o decodificación especulativa.

El formato de diálogo es ChatML, lo que facilita su integración en plantillas conversacionales estándar dentro de llama.cpp y LM Studio. La model card incluye comparaciones con versiones anteriores (1.6 y 1.9) medidas con la metodología MERA 2.0, lo que sugiere un proceso iterativo de ajuste centrado en gramática y conocimiento cultural ruso más que en capacidades generales.

## Capacidades

- Generación de texto conversacional en ruso con formato ChatML.
- Razonamiento lógico básico: obtiene 0,146 en la tarea NewReasoning de MERA 2.0.
- Conocimiento de cultura rusa: 0,263 en RUBIN (refranes y sabiduría popular), 0,177 en Characters y 0,031 en RussianRegions.
- Corrección ortográfica y puntuación: 0,409 en colocación de comas y 0,149 en corrección de ortografía según SAGE.
- Comprensión de humor y enantiosemia a nivel muy elemental (0,041 y 0,058 respectivamente).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al ruso; no se declaran otros idiomas.

## Casos de uso

- Corrección ortográfica y de puntuación en ruso: el modelo destaca en las tareas SAGE de comas (0,409) y ortografía (0,149), por lo que puede usarse como pasada ligera de revisión en editores o pipelines de publicación de textos rusos.
- Procesamiento en dispositivos sin conexión: con 167 MB en F16 cabe en cualquier portátil o teléfono y funciona con llama.cpp u Ollama, útil para aplicaciones de campo o entornos air-gapped.
- Juguete educativo y demos de PLN en ruso: su tamaño permite desplegarlo en talleres, aulas o prototipos docentes donde no hay GPU disponible.
- Filtrado y clasificación temática de textos rusos: puede emplearse para etiquetar refranes, personajes o regiones en corpus pequeños, aunque con precisión baja (0,031 en RussianRegions).
- Generación de respuestas breves en asistentes de chat de bajo coste: con contexto de 1024 tokens sirve para turnos cortos en bots de preguntas frecuentes, siempre que el dominio sea muy acotado.
- Investigación sobre modelos from-scratch en lenguas de bajos recursos: su tokenizador propio y su entrenamiento sin pesos previos lo convierten en una referencia para estudiar curvas de escalado en ruso.
- Pruebas de integración de GGUF en LM Studio y Ollama: sirve como modelo de humo para validar pipelines de despliegue antes de pasar a modelos mayores de la misma familia.

## Benchmarks y rendimiento

Resultados publicados por el autor según la metodología MERA 2.0:

| Tarea | Zernyshko 1.10 (0,08B) | SmolLM-3B (3B) |
|---|---|---|
| Puntuación global MERA 2.0 | 0,052 | 0,049 |
| NewReasoning (lógica) | 0,146 | 0,049 |
| RUBIN (refranes) | 0,263 | 0,092 |
| Humor | 0,041 | 0,018 |
| Enantiosemia | 0,058 | 0,032 |
| LIMUR | 0,213 | 0,157 |
| Characters | 0,177 | 0,129 |
| RussianRegions | 0,031 | 0,024 |

Comparaciones adicionales citadas en la model card:

| Comparación | Zernyshko 1.10 | Modelo rival |
|---|---|---|
| NewReasoning vs GFusion-10B-A1.8B | 0,146 | 0,057 |
| Humor vs GFusion-10B-A1.8B | 0,041 | 0,035 |
| RUBIN vs A-vibe 8B | 0,263 | 0,251 |
| SAGE gramática vs Qwen3.5-4B | 0,257 | 0,038 |
| SAGE gramática vs Qwen3.5-9B | 0,257 | 0,121 |
| SAGE gramática vs gemma-4-E4B-it | 0,257 | 0,124 |
| Characters vs gemma-4-E4B-it | 0,177 | 0,075 |

Evolución interna de la saga:

| Métrica | 1.6 | 1.9 | 1.10 |
|---|---|---|---|
| MERA 2.0 | 0,049 | 0,048 | 0,052 |
| Comas (SAGE) | 0,267 | 0,335 | 0,409 |
| Ortografía (SAGE) | 0,062 | 0,102 | 0,149 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks estándar en inglés en la información disponible.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en F16 (167 MB de pesos más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU, incluida una iGPU; también funciona en CPU pura.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, GTX 1650 e incluso Raspberry Pi o teléfonos modernos.
- Opciones de despliegue: llama.cpp (`llama-cli -hf DICPlay/RusMind-Zernyshko-1.10-GGUF -cnv`), Ollama (`ollama run hf.co/DICPlay/RusMind-Zernyshko-1.10-GGUF`), LM Studio (buscando "RusMind Zernyshko") y Transformers con los safetensors del repositorio DICPlay/RusMind-Zernyshko-1.10.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera generación en tiempo real o superior en CPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MERA 2.0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind Zernyshko 1.10 | 83 M | 1024 | 0,052 | RusMind License (comercial por contrato) | GGUF y safetensors en HF |
| SmolLM-3B | 3 B | no disponible en la ficha | 0,049 | no disponible en la ficha | HF |
| Qwen3.5-4B | 4 B | no disponible en la ficha | no disponible | no disponible en la ficha | HF |
| GFusion-10B-A1.8B | 10 B (1,8 B activos) | no disponible en la ficha | no disponible | no disponible en la ficha | HF |

La comparación es engañosa si se lee solo el agregado: Zernyshko 1.10 gana en MERA por tareas culturales y de gramática rusas, pero pierde con claridad en capacidades generales, código y matemáticas frente a cualquier modelo de varios miles de millones de parámetros.

## Limitaciones y advertencias

- Ventana de contexto muy corta (1024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Entrenado exclusivamente en ruso; no se garantiza un comportamiento correcto en castellano ni en otras lenguas.
- Riesgo alto de alucinación en conocimiento factual: los resultados en RussianRegions (0,031) y Humor (0,041) son muy bajos en términos absolutos.
- Sesgos desconocidos: la model card no documenta evaluación de sesgos, toxicidad ni alineación.
- Licencia restrictiva: el uso comercial, la reventa, la distribución de versiones modificadas y la integración en productos requieren contrato escrito con DICPlay; el uso personal, no comercial y de investigación es libre.
- El modelo se distribuye "tal cual", sin garantías.
- Solo se publica un archivo F16; no hay cuantizaciones Q4/Q8 oficiales, aunque pueden generarse con llama.cpp.
- Los benchmarks proceden del propio autor y se han medido con MERA 2.0; no hay validación independiente en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/DICPlay/RusMind-Zernyshko-1.10-GGUF
- Pesos safetensors: https://huggingface.co/DICPlay/RusMind-Zernyshko-1.10
- Versión anterior recomendada para conversación: https://huggingface.co/DICPlay/RusMind-Zernyshko-1.9
- Versión más reciente de la saga Zernyshko: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Resto de la familia: https://huggingface.co/DICPlay/RusMind-Malysh-4.7, https://huggingface.co/DICPlay/RusMind-Momentum, https://huggingface.co/DICPlay/RusMind-Vspyshka, https://huggingface.co/DICPlay/RusMind-Sokol-4.7, https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto comercial (Telegram): https://t.me/DanKirillin
- Contacto comercial (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
