# MubitLabs/Mubit-Llama3.1-8B-FastThink-Reasoning

## Resumen

Mubit-Llama3.1-8B-FastThink-Reasoning es un modelo de lenguaje de 8.030 millones de parámetros derivado de NousResearch/Meta-Llama-3.1-8B-Instruct, desarrollado por MubitLabs mediante una técnica propietaria que el autor denomina "weight-space programming" (programación en el espacio de pesos) a través de la plataforma Mubit. El objetivo es inducir razonamiento estructurado paso a paso y autocorrección sobre un modelo base que no había recibido preentrenamiento con etiquetas think, manteniendo al mismo tiempo el comportamiento directo en consultas sencillas.

La propuesta central es el "FastThink-CoT Complexity Gating": el modelo decide de forma adaptativa cuándo activar una cadena de razonamiento larga (tareas de matemáticas y código difíciles) y cuándo responder de forma directa sin gastar tokens de razonamiento (consultas fáciles). Según la model card, esto se traduce en 245,7 tokens de media en tareas difíciles frente a 0,0 en tareas fáciles, con una tasa de omisión del 100 % en prompts sencillos.

Se distribuye como un checkpoint fusionado estándar en BF16 con arquitectura LlamaForCausalLM, sin necesidad de trust_remote_code ni hooks personalizados, lo que facilita su despliegue en transformers y vLLM. La relevancia actual reside en que ofrece razonamiento adaptativo sobre una base Llama 3.1 ampliamente soportada, con licencia Llama 3.1 y métricas de preservación (Anchor KL de 0,00148 frente al base) que sugieren una degradación mínima en capacidades generales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LlamaForCausalLM), checkpoint fusionado BF16 |
| Parámetros totales | 8.030.261.248 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada presumiblemente del base Llama 3.1, sin confirmar) |
| Tipos de cuantización | no disponible (se distribuye en BF16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.1 (Llama 3.1 Community License Agreement) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.1 con 8.030 millones de parámetros, obtenido a partir de NousResearch/Meta-Llama-3.1-8B-Instruct. La modificación no consiste en un fine-tuning convencional con LoRA o SFT clásico, sino en lo que el autor llama "weight-space programming": una compilación de la política de razonamiento directamente en el espacio de pesos del modelo base, que según la model card no había recibido preentrenamiento previo con etiquetas think. El resultado se entrega como un checkpoint fusionado estándar, sin hooks ni código remoto.

Los datos de entrenamiento declarados son exclusivamente conjuntos con licencias permisivas: OpenThoughts3-1.2M (Apache-2.0), OpenThoughts-114k (Apache-2.0), SWE-smith (MIT), GSM8K (MIT), MATH-500 (MIT), CanItEdit (MIT), HumanEval (MIT), MBPP (CC-BY-4.0), MMLU (MIT) y SmolTalk (Apache-2.0). No se especifica el número total de tokens de entrenamiento ni si hubo RLHF o DPO. La innovación destacable es el mecanismo de gating de complejidad (FastThink-CoT), que induce la emisión de etiquetas think solo en problemas difíciles y las omite en consultas directas, con una tasa de omisión del 100 % y una media de 10,6 tokens totales en prompts fáciles.

## Capacidades

- Generación de texto conversacional sobre la base Llama 3.1 Instruct.
- Razonamiento matemático paso a paso con autocorrección y verificación (ejemplo de la model card con backtracking en problemas de cinemática).
- Razonamiento adaptativo: activa cadena de pensamiento larga solo en tareas difíciles y responde directo en las fáciles.
- Generación de código en Python, con validación de sintaxis del 96,7 % en tareas de código difícil según la model card.
- Estructura de razonamiento válida con etiquetas think en el 96,7 % de los casos de código difícil.
- Capacidades generales preservadas: MMLU idéntico al base (73,3 %).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, vía cadena de pensamiento larga; no se documenta integración de agentes.
- Capacidades multilingües: no disponibles.
- Modo thinking adaptativo (FastThink-CoT) como capacidad especial.

## Casos de uso

- Resolución de problemas matemáticos verificables: el modelo emite cadenas de razonamiento con autocorrección y verificación final, adecuado para pipelines que validan respuestas con SymPy o comprobadores simbólicos, como muestra el salto de 20,0 % a 40,0 % en MATH-500.
- Asistentes de código en producción: con un 96,7 % de sintaxis Python válida en tareas difíciles (HumanEval, MBPP, CanItEdit), puede integrarse en revisión de parches y generación de tests dentro de pipelines de CI/CD.
- Chatbot de atención al cliente con respuestas directas: el gating de complejidad evita el "overthinking" en consultas simples (0,0 tokens de razonamiento, 10,6 tokens totales de media), lo que reduce latencia y coste por consulta.
- Tutoría educativa adaptativa: responde de forma concisa a preguntas factuales (por ejemplo, símbolo químico del oro) y despliega explicaciones paso a paso cuando el problema lo requiere, ajustando el esfuerzo al nivel de dificultad.
- Enrutamiento híbrido de consultas: al separar tareas fáciles y difíciles de forma automática, sirve como primer eslabón en sistemas que derivan consultas complejas a modelos mayores, ahorrando cómputo en las sencillas.
- Evaluación de preservación de capacidades: útil como referencia para estudiar técnicas de weight-space programming, dado que publica métricas de Anchor KL (0,00148) y MMLU sin degradación frente al base.
- Despliegue en infraestructura Llama existente: al ser un checkpoint estándar sin trust_remote_code, se integra en stacks ya montados sobre Llama 3.1 con vLLM o transformers.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 240 tareas estrictamente held-out (60 de matemáticas difíciles verificadas con SymPy, 60 de código difícil en sandbox Python, 60 fáciles/directas y 60 de MMLU):

| Modelo / modo | Math difícil (n=60) | Código difícil (n=60) | Fácil / directo (n=60) | Omisión fácil (≤30 tok) | Tokens think medios fácil | Tokens think medios difícil | MMLU (n=60) | Anchor KL vs. base |
|---|---|---|---|---|---|---|---|---|
| Base (prompt nativo) | 55,0 % | 56,7 % | 90,0 % | 0,0 % | 0,0 | 0,0 | 73,3 % | 0,00000 |
| Base (prompt adaptativo) | 41,7 % | 56,7 % | 85,0 % | 58,3 % | 0,6 | 14,9 | 73,3 % | 0,00000 |
| Mubit-Llama3.1-8B-FastThink-Reasoning | 53,3 % (+11,7 pp vs. adaptativo) | 56,7 % (96,7 % think válido) | 88,3 % (+3,3 pp vs. adaptativo) | 100,0 % | 0,0 | 245,7 | 73,3 % | 0,00148 |

Desglose por sub-benchmark (base con prompt adaptativo → Mubit):

| Sub-benchmark | Antes | Después |
|---|---|---|
| MATH-500 (n=30, SymPy) | 20,0 % | 40,0 % (+20,0 pp) |
| GSM8K Hard multi-paso (n=30, ≥5 pasos) | 63,3 % | 66,7 % (+3,3 pp) |
| Código difícil (n=60, sandbox Python) | 56,7 % | 56,7 % (96,7 % think válido, 96,7 % sintaxis válida) |
| Fácil / directo (n=60) | 85,0 %, 12,5 tokens | 88,3 %, 10,6 tokens |
| Ratio de separación de complejidad (hard_think / easy_think) | — | 245,7× |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 20-24 GB.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para BF16 con contexto moderado.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) en BF16 con contexto limitado; en GPUs de 16 GB requeriría cuantización, no publicada por el autor.
- Opciones de despliegue: vLLM (`vllm serve ... --dtype bfloat16`) y transformers ≥ 5.0 con `trust_remote_code=False`; llama.cpp, Ollama y TGI no están documentados en la información proporcionada.
- Latencia y throughput estimados: no disponibles; el gating de complejidad reduce tokens de salida en consultas fáciles (10,6 tokens de media), lo que previsiblemente mejora la latencia en ese tipo de peticiones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Razonamiento adaptativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Llama3.1-8B-FastThink-Reasoning | 8.030 M | no disponible | Sí (FastThink-CoT) | llama3.1 | Hugging Face |
| NousResearch/Meta-Llama-3.1-8B-Instruct (base) | 8.030 M | 128K (Llama 3.1) | No | llama3.1 | Hugging Face |
| Qwen2.5-7B-Instruct | 7.610 M | 128K | No | Apache-2.0 | Hugging Face |
| DeepSeek-R1-Distill-Llama-8B | 8.030 M | 128K (heredado) | No (siempre razona) | llama3.1 | Hugging Face |

La comparación con Qwen2.5-7B-Instruct y DeepSeek-R1-Distill-Llama-8B se ofrece como referencia de categoría; no se dispone de resultados de benchmarks cruzados en la información proporcionada para establecer una comparación numérica directa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; hereda los sesgos del base Llama 3.1 Instruct.
- Riesgo de alucinación: no evaluado ni documentado; el razonamiento paso a paso no garantiza corrección factual fuera de dominios verificables.
- Rendimiento en matemáticas difíciles: 53,3 % en el conjunto held-out, por debajo del 55,0 % del base con prompt nativo; la mejora es frente al prompt adaptativo (+11,7 pp), no frente al base nativo.
- Código difícil: sin mejora de precisión (56,7 % en ambos casos); la ganancia es de estructura de razonamiento (96,7 % de etiquetas think válidas), no de exactitud.
- Contexto e idiomas: no se especifican la longitud de contexto efectiva ni los idiomas soportados; no asumir 128K sin verificación.
- Cuantizaciones: no se publican versiones GGUF, AWQ ni GPTQ; el despliegue en GPUs de menos de 24 GB no está cubierto por el autor.
- Licencia: Llama 3.1 Community License, con política de uso aceptable de Llama 3.1; revisar condiciones para uso comercial a gran escala (cláusula de 700 millones de usuarios mensuales).
- Madurez: 0 descargas y 0 likes en el momento de la consulta; modelo recién publicado sin validación independiente de terceros.
- Dependencia de transformers ≥ 5.0 para el flujo de transformers; verificar compatibilidad en stacks antiguos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Llama3.1-8B-FastThink-Reasoning
- Modelo base: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B-Instruct
- Plataforma Mubit: https://beta.mubit.ai
- Métricas estructuradas (benchmark_summary.json): https://huggingface.co/MubitLabs/Mubit-Llama3.1-8B-FastThink-Reasoning/blob/main/benchmark_summary.json
- Checksums de pesos (sha256_manifest.json): https://huggingface.co/MubitLabs/Mubit-Llama3.1-8B-FastThink-Reasoning/blob/main/sha256_manifest.json
- Licencia Llama 3.1: https://huggingface.co/MubitLabs/Mubit-Llama3.1-8B-FastThink-Reasoning/blob/main/LICENSE
- Política de uso aceptable: https://huggingface.co/MubitLabs/Mubit-Llama3.1-8B-FastThink-Reasoning/blob/main/USE_POLICY.md
