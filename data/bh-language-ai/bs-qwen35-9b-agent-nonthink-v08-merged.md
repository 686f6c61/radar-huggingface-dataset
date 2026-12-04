# BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08-merged

## Resumen

LUMI-9B v08 (identificador `BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08-merged`) es un ajuste fino completo del modelo base Qwen3.5-9B de Alibaba, desarrollado por BH-Language-AI. El modelo está especializado en bosnio, croata y serbio (BCS), además de inglés, y entrenado específicamente para flujos de agentes y tool calling en modo no-thinking. La versión "merged" publica los pesos completos en bf16 tras fusionar el adaptador PEFT (merge_and_unload), por lo que puede desplegarse directamente en vLLM, TGI o transformers sin necesidad de cargar LoRA.

El modelo resuelve el problema de la baja cobertura de las lenguas eslavas del sur en tareas de agentes: la mayoría de modelos abiertos rinden bien en inglés pero degradan su capacidad de invocar herramientas y seguir instrucciones en bosnio, croata o serbio. LUMI-9B v08 se presenta como una alternativa con licencia Apache-2.0 que mantiene el rendimiento en inglés (96,7 % en su golden set EN) mientras mejora el rendimiento en BCS respecto al base (79,1 % frente a 74,4 % en el golden set BS de 43 ítems).

Con 9.409.813.744 parámetros totales (aproximadamente 9,4 mil millones) y un repositorio de 18,8 GB, el modelo está pensado para despliegues de producción con tool calling sobre el dialecto XML propio del autor. Su relevancia actual radica en que combina un tamaño manejable en una sola GPU de 80 GB, licencia permisiva y un conjunto de evaluaciones publicadas con comandos reproducibles, algo poco habitual en ajustes finos de nicho lingüístico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), ajuste fino completo del base Qwen/Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en este repositorio; existe una variante GGUF publicada por el mismo autor (v08-gguf) |
| Idiomas soportados | bs (bosnio), hr (croata), sr (serbio), en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer decoder-only de la familia Qwen, y se obtiene mediante un ajuste fino con PEFT/LoRA sobre el que posteriormente se aplica `merge_and_unload` para publicar los pesos completos en bf16. El autor indica que el modelo está entrenado en modo no-thinking, es decir, sin las etiquetas think que emplean otros modelos de razonamiento de la familia Qwen. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

Los datos de entrenamiento provienen de una mezcla de fuentes públicas (tulu-3, IFEval-personas, GSM8K) e internas, y el autor reconoce explícitamente que la procedencia por fuente no está auditada por completo. Se intentó además un ajuste con DPO sobre pares de GSM8K que no mejoró los resultados (GSM8K 0,820 con caída de comportamiento), un resultado negativo que el autor documenta. La innovación técnica destacable es el entrenamiento específico en el dialecto XML de tool calling `<tool_call>{"name": "ALAT", "arguments": {...}}</tool_call>`, que el modelo espera recibir con las herramientas definidas en el system prompt.

## Capacidades

- Generación de texto conversacional en bosnio, croata, serbio e inglés.
- Tool calling / function calling mediante el dialecto XML propio del autor, con las herramientas declaradas en el system prompt.
- Flujos de agente y razonamiento multi-paso orientados a la invocación de herramientas (bench de herramientas de 72 ítems con 98,6 % de acierto según el autor).
- Seguimiento de instrucciones en inglés (IFEval p-strict 0,730) y en BCS (golden set BS de 43 ítems con 79,1 %).
- Razonamiento matemático básico (GSM8K strict 0,845).
- Modo no-thinking: no genera cadenas de razonamiento explícitas con etiquetas think.
- Capacidad multimodal: la model card emplea `AutoModelForImageTextToText`, lo que sugiere soporte de entrada de imagen heredado del base, aunque no se documentan evaluaciones de visión para este ajuste.

## Casos de uso

- Asistentes de atención al cliente en bosnio, croata y serbio: el modelo puede gestionar conversaciones multi-turno en estas lenguas con un rendimiento medido del 79,1 % en el golden set BCS, adecuado para triaje y respuestas guiadas donde un humano supervise los casos complejos.
- Automatización de back-office con tool calling: integración en pipelines que requieran invocar APIs internas (consultas de pedidos, altas de tickets) mediante el formato XML de tool call, con un 98,6 % de acierto en el bench de herramientas del autor.
- Agentes de navegación web o escritorio: combinado con el benchmark `cua` del mismo autor (ScreenSpot-Pro 85,71 %), puede emplearse como motor de decisión para grounding de acciones sobre interfaces, siempre con una capa determinista que valide las acciones firmadas.
- Generación de código y scripts en inglés: útil en asistentes de desarrollo para lenguas BCS donde el usuario escribe en su idioma pero el código y las herramientas están en inglés, aprovechando el 96,7 % del golden set EN.
- Enrutamiento y clasificación de intenciones en sistemas de agentes: el modelo puede actuar como planificador que decide qué herramienta invocar en cada turno, con latencia baja gracias a sus 9,4 mil millones de parámetros y despliegue en una sola GPU.
- Procesamiento de documentación administrativa multilingüe: extracción y resumen de textos en BCS e inglés en flujos de ERP o gestión documental, con la advertencia de que la aritmética monetaria (PDV/ERP) no es fiable sin una capa determinista.
- Evaluación y prototipado de agentes en lenguas eslavas del sur: servir como modelo de referencia en investigación sobre tool calling multilingüe, dado que el autor publica comandos y predicciones por ítem.

## Benchmarks y rendimiento

Resultados publicados por el autor (mismo harness, medidos el 22.11.2026):

| Metrica | v08 | v06 | Qwen3.5-9B base |
|---|---|---|---|
| BS golden (43) | 79,1 % | 72,1 % | 74,4 % |
| BS-Eval v1 (400) | 72,75 % | 72,0 % | 72,5 % |
| EN golden (30) | 96,7 % | 93,3 % | 96,7 % |
| Tool bench (72) | 98,6 % | 100,0 % | 97,2 % |
| GSM8K strict | 0,845 | 0,925 | 0,790 |
| IFEval p-strict | 0,730 | 0,795 | 0,830 |

El propio autor advierte que los conjuntos de evaluación son pequeños y que diferencias de 1 o 2 casos son ruido estadístico. Además, se publica un benchmark de grounding de interfaz (`cua`) con ScreenSpot-Pro 1.355/1.581 = 85,71 %, con predicciones por ítem y scorer disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19 GB solo para pesos, más overhead de KV cache; en la práctica se recomienda una GPU con 24 GB o más.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB o RTX 6000 Ada para producción; RTX 4090 24 GB para pruebas con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto limitado, o en GPUs de 16 GB usando la variante GGUF cuantizada publicada por el autor.
- Opciones de despliegue: vLLM (`--model ... --trust-remote-code`), TGI, transformers con `AutoModelForImageTextToText` y `dtype="bfloat16"`, y llama.cpp/Ollama mediante el repositorio GGUF asociado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento BCS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LUMI-9B v08 (este) | 9,4 B | no disponible | BS golden 79,1 %; BS-Eval 72,75 % | Apache-2.0 | Hugging Face, pesos safetensors y GGUF |
| Qwen3.5-9B base | 9,4 B (aprox.) | no disponible | BS golden 74,4 %; BS-Eval 72,5 % | Apache-2.0 | Hugging Face |
| LUMI-9B v06 (mismo autor) | 9,4 B (aprox.) | no disponible | BS golden 72,1 %; BS-Eval 72,0 % | Apache-2.0 | Hugging Face (adaptador) |
| Qwen3.5-9B-BOS-Q8-NonThinking | 9,4 B (aprox.) | no disponible | no disponible | no disponible | Hugging Face |

La comparación se limita a modelos de la misma familia y autor; no se dispone de datos de benchmarks para alternativas de otros desarrolladores en lenguas BCS dentro de la información proporcionada.

## Limitaciones y advertencias

- Matemáticas e instrucciones: GSM8K strict (0,845) e IFEval p-strict (0,730) son inferiores a v06 y al base; el autor documenta que el DPO sobre GSM8K no ayudó.
- Aritmética monetaria (PDV/ERP): no fiable sin una capa determinista que valide los cálculos.
- Alucinación: no se documentan evaluaciones específicas de factualidad; el riesgo persiste como en cualquier modelo de 9B ajustado con datos parcialmente no auditados.
- Evaluaciones con conjuntos pequeños: diferencias de 1 o 2 casos en los golden sets no son significativas.
- Cobertura idiomática limitada a bs, hr, sr y en; no se garantiza comportamiento correcto en otras lenguas.
- Procedencia de datos no auditada por completo, lo que puede afectar a la reproducibilidad y a la evaluación de sesgos.
- Modo no-thinking: no genera razonamiento explícito, lo que limita tareas que requieran cadenas de pensamiento largas.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre los datos de entrenamiento internos.
- El uso de `--trust-remote-code` en vLLM implica ejecutar código del repositorio; conviene revisarlo antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08-merged
- Adaptador v08: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08
- Versión GGUF: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08-gguf
- Versión v06: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v06
- Modelo base de partida: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Benchmark CUA (ScreenSpot-Pro): https://doi.org/10.5281/zenodo.24732632
- Repositorio CUA: https://github.com/gamai-io/cua
- Evidencia de acciones firmadas (gama-mandate): https://doi.org/10.5281/zenodo.24732646
