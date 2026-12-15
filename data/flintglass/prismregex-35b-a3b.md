# flintglass/PrismRegex-35B-A3B

## Resumen

PrismRegex-35B-A3B es un ajuste fino (LoRA SFT, rango 32) del modelo MoE Qwen/Qwen3.6-35B-A3B, desarrollado por Flintglass Labs y publicado bajo licencia Apache-2.0. Su especialidad es la generación de expresiones regulares seguras frente a ReDoS (denial of service por retroceso exponencial) para Python 3.10, verificadas mediante ejecución real de `re.fullmatch`. El entrenamiento se realizó exclusivamente sobre el corpus sintético flintglass/PrismRegex-Hard-Corpus, que cubre 14 dominios de ingeniería.

El modelo resuelve un problema concreto: los LLM generalistas producen expresiones regulares que a menudo fallan en casos límite o incurren en patrones catastróficamente lentos. PrismRegex aplica un filtro de seguridad de 50 ms sobre cada regex generada y se evalúa con 6 cadenas ocultas nunca vistas en el prompt, lo que mide generalización real y no memorización de ejemplos visibles.

Es relevante porque demuestra que un ajuste fino pequeño (LoRA) sobre un MoE abierto puede superar a modelos frontera cerrados en una tarea de nicho verificable por ejecución, manteniendo la licencia permisiva del modelo base. El checkpoint publicado corresponde a la época 2, seleccionada por mejor Pass@1 seguro en validación (80,00 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen3_5_moe), transformer con mezcla de expertos |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, dato no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 publicado; GGUF disponible en repo separado |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE). Sobre él se aplicó un ajuste fino LoRA de rango 32 mediante la plataforma Tinker, entrenado exclusivamente con el corpus sintético PrismRegex-Hard-Corpus. Este corpus contiene tareas de generación de regex en Python 3.10 verificadas por ejecución real con `re.fullmatch` y un filtro de seguridad ReDoS de 50 ms, distribuido en 14 dominios de ingeniería disjuntos entre particiones.

La generación del corpus se realizó con un pipeline oráculo dual (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) bajo licencia Apache-2.0. La evaluación emplea 500 tareas con 6 cadenas de prueba ocultas por tarea (6.000 cadenas en total) y 4 dominios no vistos durante el entrenamiento, con temperatura 0,0 y máximo de 256 tokens. No se documentan datos de RLHF ni DPO.

## Capacidades

- Generación de expresiones regulares para Python 3.10 con verificación de seguridad ReDoS.
- Razonamiento orientado a casos límite: el modelo se evalúa con cadenas ocultas no presentes en el prompt.
- Generación de texto y conversación (pipeline text-generation, tag conversational).
- Integración en flujos de agente de programación (tag coding-agent).
- Soporte multilingüe: limitado a inglés según la model card.
- Capacidades heredadas del modelo base Qwen3.6-35B-A3B (no detalladas en la información disponible).

## Casos de uso

- Validación de entradas en APIs: generar regex de validación para campos de formulario (emails, teléfonos, identificadores) con garantía de tiempo de ejecución acotado, evitando ataques ReDoS en producción.
- Procesamiento de logs y pipelines de datos: construir patrones de extracción para formatos de log cambiantes, donde la tasa de acierto en casos límite ocultos (81,40 % en Visible-6 Exact) reduce el mantenimiento manual.
- Herramientas de desarrollo asistido por IA: integrar el modelo en un agente de programación que escribe y valida regex dentro de tests unitarios, aprovechando la verificación por ejecución.
- Migración de patrones entre versiones de Python: adaptar regex existentes a Python 3.10 y verificar que siguen siendo seguras frente a ReDoS.
- Análisis de seguridad de software: auditar expresiones regulares de un repositorio y proponer alternativas seguras con latencia controlada.
- Limpieza y normalización de datos de texto: generar patrones de extracción para corpus heterogéneos con bajo riesgo de cuelgues por backtracking.
- Generación de reglas de enrutamiento o parsing: crear regex para protocolos o formatos de mensaje con casos límite documentados.

## Benchmarks y rendimiento

Evaluación en PrismRegex-Hard (`hard_test`, n = 500 tareas / 6.000 cadenas, 4 dominios no vistos), temperatura 0,0, máximo 256 tokens.

| Modelo | All-12 Safe Pass@1 | Visible-6 Exact | Valid Regex Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| PrismRegex-35B-A3B (Ep 2) | 73,60 % | 81,40 % | 98,00 % | 48,7 |
| Qwen/Qwen3.6-35B-A3B (base) | 60,40 % | 68,20 % | 95,60 % | 49,7 |
| Gemma-4-31B-IT | 73,00 % | 81,80 % | 94,80 % | 55,0 |
| DeepSeek-V3.2 | 68,40 % | 75,80 % | 92,60 % | 55,3 |
| Qwen3.6-35B-A3B | 59,60 % | 67,00 % | 96,40 % | 48,3 |
| Qwen3.8-27B | 57,20 % | 61,20 % | 93,40 % | 46,6 |
| GPT-OSS-120B | 53,00 % | 56,00 % | 58,20 % | 202,7 |

El ajuste supone +13,20 puntos sobre el base en All-12 Safe Pass@1 y reduce el número medio de tokens un 2,0 %. Los baselines frontera se evaluaron zero-shot sin ajuste en este corpus.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repo pesa 74,1 GB en BF16; el recuento de parámetros no está verificado.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible; existe una versión GGUF en flintglass/PrismRegex-35B-A3B-GGUF para despliegue cuantizado.
- Opciones de despliegue: cuantizaciones GGUF (llama.cpp, Ollama) y safetensors (vLLM, TGI), aunque no se documenta compatibilidad explícita.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-12 Safe Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismRegex-35B-A3B | 35B (MoE) | no disponible | 73,60 % | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.6-35B-A3B | 35B (MoE) | no disponible | 60,40 % | no disponible | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 73,00 % | no disponible | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 68,40 % | no disponible | OpenRouter |

## Limitaciones y advertencias

- Entrenado solo en inglés; el rendimiento en otros idiomas no está evaluado.
- Corpus 100 % sintético generado por el mismo pipeline oráculo; puede no cubrir distribuciones reales de regex de producción.
- Riesgo de alucinación en patrones fuera de los 14 dominios de entrenamiento.
- El filtro ReDoS de 50 ms es una heurística de evaluación; no garantiza ausencia de backtracking en todos los motores o versiones de Python.
- Licencia Apache-2.0 permisiva para uso comercial, pero las obligaciones de atribución se heredan del modelo base y del corpus.
- Recuento de parámetros sin verificar por parte de Hugging Face; no inferir VRAM a partir del tamaño del repo.
- Longitud de contexto no documentada; no asumir ventanas largas sin verificación.
- Sin descargas ni likes registrados en el momento de la ficha; madurez del ecosistema no demostrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRegex-35B-A3B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismRegex-35B-A3B-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
