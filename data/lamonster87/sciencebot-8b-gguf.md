# lamonster87/sciencebot-8b-gguf

## Resumen

ScienceBot 8B es un ajuste fino (fine-tune) de Qwen/Qwen3-8B orientado a investigación científica experimental, verificación de código y razonamiento STEM. Lo desarrolla el usuario lamonster87 dentro del proyecto SideQuestAI Lawrence, un clúster de investigación autónoma compuesto por cuatro "cerebros" (Meta-Brain, ScienceBot, CodeBot y MathWhiz/MathBot). El repositorio distribuye tres generaciones del modelo de 8B en formato GGUF Q4_K_M: Mk6, Mk7 y Mk8, siendo Mk8 la versión más reciente y destacada.

El modelo resuelve el problema de generar y verificar código científico ejecutable sobre catálogos reales (física, astrofísica, agujeros negros, matemáticas y estadística), combinando ajuste supervisado (SFT), DPO con margen limitado y RLVR/GRPO verificado por ejecución. Su relevancia radica en que todo el entrenamiento se realizó de forma local sobre una GPU AMD Radeon RX 9060 XT de 16 GB con ROCm 7.2.1, y en que el modelo está optimizado para convivir en memoria junto a otros modelos del clúster en una única GPU de 16 GB.

La arquitectura subyacente es la del Qwen3-8B base (transformer denso de 8.190.735.360 parámetros), cuantizado a Q4_K_M (5,03 GB por archivo) y con una ventana de contexto configurada en 4096 tokens para el despliegue conjunto. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (configuracion recomendada `num_ctx 4096`); contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del base no incluidos en el repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8.190.735.360 parámetros, y se ajusta mediante un pipeline de cuatro etapas: SFT completo no empaquetado con 3.315 ejemplos "lean" con AST limpio, seguido de DPO con margen limitado (margin-capped) y, finalmente, GRPO/RLVR con verificación por ejecución sobre catálogos reales. En la generación Mk8 este entrenamiento se realizó íntegramente en local sobre una AMD Radeon RX 9060 XT de 16 GB con ROCm 7.2.1.

La innovación técnica principal es el uso de recompensas verificadas por ejecución (RLVR) sobre un conjunto de pruebas que combina 18 catálogos científicos, datos de LIGO y métricas de Kerr, lo que fuerza al modelo a producir código sintácticamente válido y ejecutable. El autor reporta que Mk8 alcanza una tasa de aprobación de extremo a extremo 1,92 veces superior y es 1,72 veces más rápido que Mk7 en la puerta de capacidad de 30 pruebas. La generación Mk7 fue el primer modelo del proyecto entrenado localmente con ROCm siguiendo el pipeline completo SFT → DPO → GRPO/RLVR.

## Capacidades

- Generación de texto y razonamiento científico en dominios de física, astrofísica, agujeros negros, matemáticas y estadística.
- Generación de código científico verificable, con énfasis en sintaxis AST limpia (30/30 en la puerta de capacidad de Mk8).
- Ejecución y verificación de código sobre catálogos reales (18 catálogos, LIGO, métricas de Kerr).
- Razonamiento matemático de problemas verbales (GSM8K) y conocimiento STEM universitario (MMLU-STEM).
- Capacidad conversacional (tag `conversational` en el Hub).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades multimodales (visión, audio): no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion.

## Casos de uso

- Verificación de código científico en pipelines de investigación: el modelo genera scripts de Python para análisis físico o astrofísico y el pipeline comprueba su ejecución contra catálogos reales, aprovechando la tasa de AST limpia del 100 % reportada en Mk8.
- Asistente de laboratorio para cálculos de agujeros negros: dada una métrica de Kerr o datos de LIGO, el modelo puede producir código para calcular cantidades derivadas (horizontes, ergosfera, espectro de ringdown) y validar el resultado.
- Resolución de problemas matemáticos de nivel universitario: con un 92 % en GSM8K y 68,3 % en MMLU-STEM (60 ítems), es adecuado para tutoría o generación de ejercicios con solución verificable.
- Orquestación dentro del clúster Lawrence: ScienceBot actúa como "cerebro" experimental junto a CodeBot (depuración) y MathBot (demostración de teoremas), coordinados por el Meta-Brain; su tamaño Q4_K_M permite convivir con los otros modelos en 11,7 GB de VRAM.
- Generación de informes técnicos reproducibles: el modelo puede producir explicaciones acompañadas de código ejecutable, útil para documentación de experimentos o cuadernos de laboratorio automatizados.
- Evaluación de hipótesis con datos públicos: integrado en un flujo de agentes, puede consultar catálogos astronómicos y generar análisis estadísticos reproducibles sobre ellos.
- Despliegue en estaciones de trabajo con GPU de consumo: al caber en 16 GB junto a otros modelos, sirve para prototipos de investigación en hardware asequible (RX 9060 XT, RTX 4090, etc.).

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor en el model-index de la model card y no están verificados de forma independiente (`verified: false`).

| Modelo | Benchmark | Tamano de test | Metrica | Valor |
|---|---|---|---|---|
| ScienceBot Mk8 (Q4_K_M) | Real-Catalog & Lateral Capability Gate | 30 | End-to-End Pass Rate | 83,3 % (25/30) |
| ScienceBot Mk8 (Q4_K_M) | Real-Catalog & Lateral Capability Gate | 30 | AST Syntax Clean | 100,0 % (30/30) |
| ScienceBot Mk6 (Q4_K_M) | ARC-Challenge | 50 | Accuracy | 96,0 % |
| ScienceBot Mk6 (Q4_K_M) | GSM8K | 50 | Accuracy | 92,0 % |
| ScienceBot Mk6 (Q4_K_M) | MMLU-STEM | 60 | Accuracy | 68,3 % |
| ScienceBot Mk6 (Q4_K_M) | MMLU College Physics | 15 | Accuracy | 93,3 % |
| ScienceBot Mk6 (Q4_K_M) | MATH-500 (tope 2200 tokens) | 50 | Accuracy | 38,0 % |
| ScienceBot Mk7 (Q4_K_M) | ARC-Challenge | 50 | Accuracy | 92,0 % |
| ScienceBot Mk7 (Q4_K_M) | GSM8K | 50 | Accuracy | 90,0 % |
| ScienceBot Mk7 (Q4_K_M) | MMLU-STEM | 60 | Accuracy | 66,7 % |
| ScienceBot Mk7 (Q4_K_M) | MMLU College Physics | 15 | Accuracy | 80,0 % |

Notas: el autor indica una mejora de +6,7 puntos porcentuales en MMLU College Mathematics de Mk7 sobre Mk6, y que Mk8 tiene una tasa de aprobación 1,92 veces mayor y es 1,72 veces más rápido que Mk7 en la puerta de 30 pruebas. Los tamaños de muestra son reducidos (entre 15 y 60 ítems), por lo que la varianza estadística es alta.

## Requisitos de hardware

- VRAM para inferencia: el archivo Q4_K_M pesa 5,03 GB; el autor indica que con `num_ctx 4096` el modelo convive en aproximadamente 11,7 GB de VRAM junto a CodeBot 8B y MathBot.
- GPU recomendadas: AMD Radeon RX 9060 XT de 16 GB (usada por el autor con ROCm 7.2.1); cualquier GPU con 16 GB o más de VRAM (RTX 4090, RTX 4080, A100, H100) puede ejecutarlo con holgura.
- GPU de consumo: cabe en GPUs de 8 GB en solitario (5 GB de pesos más overhead de contexto) y en 16 GB de forma holgada; en configuraciones de 8 GB habría que reducir `num_ctx`.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere soporte en Hugging Face Inference Endpoints. vLLM y TGI no se mencionan en la informacion y requerirían conversión o adaptación.
- Latencia y throughput: no disponible de forma absoluta; el autor reporta que Mk8 es 1,72 veces más rápido que Mk7 en la puerta de 30 pruebas, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScienceBot 8B (Mk8) | 8,19 B | 4096 (config. recomendada) | 83,3 % end-to-end en puerta de 30 pruebas; 100 % AST limpio | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-8B (base) | 8,19 B | no disponible en la informacion | no disponible en la informacion | Apache 2.0 | Pesos en Hugging Face |
| ScienceBot 4B (Mk3) | aprox. 4 B | no disponible | no disponible en la informacion | no disponible | GGUF en Hugging Face (repo del autor) |
| CodeBot 8B | 8 B (aprox.) | no disponible | no disponible en la informacion | no disponible | GGUF Q4_K_M (4,68 GB) en Hugging Face |

La comparativa con modelos de propósito general de 8B (Llama 3.1 8B, Mistral 7B, etc.) no está disponible en la información proporcionada, ya que no se aportan resultados de benchmarks comunes para contrastar.

## Limitaciones y advertencias

- Los benchmarks declarados no están verificados de forma independiente (`verified: false`) y se calculan sobre muestras muy pequeñas (15 a 60 ítems), lo que limita la fiabilidad estadística de las cifras.
- El rendimiento en MATH-500 es bajo (38 % en Mk6 con tope de 2200 tokens), lo que indica debilidad en matemáticas de competición.
- El modelo está especializado en dominios STEM y verificación de código; su comportamiento en tareas generales de conversación o en idiomas distintos del inglés no está documentado (idiomas soportados: no disponible).
- Riesgo de alucinación en referencias a catálogos o datos científicos: la verificación por ejecución reduce el riesgo en código, pero no garantiza la corrección física de los resultados.
- La ventana de contexto recomendada para el despliegue conjunto es de 4096 tokens, inferior al contexto nativo del modelo base; tareas que requieran contextos más largos pueden degradar el rendimiento o no caber en el presupuesto de VRAM indicado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la precisión científica de las salidas.
- El modelo depende de un ecosistema de repositorios del mismo autor (Lawrence 4-Brain); su mantenimiento y compatibilidad futura con el resto del clúster no están garantizados.
- El tamaño del repositorio (15,1 GB) incluye las tres generaciones GGUF; descargar solo el archivo deseado requiere selección manual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lamonster87/sciencebot-8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Colección Lawrence 4-Brain: https://huggingface.co/collections/lamonster87/lawrence-4-brain-autonomous-research-cluster-6b2ea6015871452246473a8f
- Meta-Brain: https://huggingface.co/lamonster87/lawrence-metabrain
- CodeBot 8B: https://huggingface.co/lamonster87/codebot-8b-gguf
- MathWhiz Prover: https://huggingface.co/lamonster87/mathwhiz-prover
- Web del proyecto: https://sidequestai.org
- Telemetría: https://sidequestai.org/stats.json
- Dataset de la puerta de capacidad: https://huggingface.co/datasets/sidequestai/real-catalog-capability-gate
