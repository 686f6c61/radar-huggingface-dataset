# flintglass/Gemma-4-E4B-PrismRegex

## Resumen

Gemma-4-E4B-PrismRegex es un ajuste fino por LoRA SFT (r=64) del modelo google/gemma-4-e4b-it, desarrollado por Flintglass Labs. El modelo está especializado en la generación de expresiones regulares para Python 3.10 que sean seguras frente a ReDoS (Regular Expression Denial of Service) y que se validen mediante ejecución real del módulo `re`. El entrenamiento se realizó exclusivamente sobre el corpus sintético flintglass/PrismRegex-Hard-Corpus, que cubre 14 dominios de ingeniería.

El modelo resuelve un problema concreto: los asistentes de código generalistas generan con frecuencia expresiones regulares que funcionan en casos visibles pero fallan en entradas límite o presentan retroceso catastrófico. PrismRegex se evalúa con seis cadenas de prueba ocultas nunca mostradas en el prompt y una puerta de seguridad ReDoS inferior a 50 ms, lo que lo hace relevante para pipelines de validación y agentes de codificación que necesitan regex fiables en producción.

El modelo base es un Gemma 4 de la familia E4B, del que no se dispone de detalles arquitectónicos en la información proporcionada. El repositorio ocupa 15,9 GB en formato safetensors BF16 y se distribuye bajo licencia Apache-2.0, con cuantizaciones GGUF publicadas en un repositorio aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles no disponibles) |
| Parametros totales | no disponible (el recuento del Hub figura sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos principales); GGUF en repositorio aparte (variantes no detalladas) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF disponible por separado |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-e4b-it y se ajusta mediante LoRA SFT con rango r=64 sobre el corpus PrismRegex-Hard-Corpus, compuesto íntegramente por datos sintéticos. El corpus contiene expresiones regulares de Python 3.10 verificadas por ejecución real del módulo `re` y etiquetadas como seguras frente a ReDoS, distribuidas en 14 dominios de ingeniería. Los splits de entrenamiento, validación y test usan dominios estrictamente disjuntos.

El corpus se generó con un pipeline oráculo de doble modelo (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) bajo licencia Apache-2.0. El checkpoint seleccionado corresponde a la época 2, elegido exclusivamente sobre validation.jsonl (300 tareas) por el mejor All-12 Safe Pass@1 de validación (50,33%). No se mencionan en la información disponible detalles sobre RLHF, DPO ni innovaciones de decodificación.

## Capacidades

- Generación de expresiones regulares para Python 3.10 orientadas a `re.fullmatch` y validación por ejecución.
- Diseño de patrones seguros frente a ReDoS, con puerta de seguridad inferior a 50 ms en la evaluación.
- Razonamiento sobre casos límite: el modelo se entrena para acertar cadenas de prueba ocultas no presentes en el prompt.
- Generación de texto conversacional y de código (pipeline text-generation, formato conversacional).
- Integración en agentes de codificación (tag coding-agent) y flujos de validación automatizada.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Validación de formularios en backend: el modelo genera patrones de correo, teléfono o identificadores que se ejecutan contra entradas límite antes de desplegarse, reduciendo falsos positivos en producción.
- Agentes de codificación en CI/CD: integrado como paso de generación de regex dentro de un pipeline, produce patrones que superan una puerta de ReDoS antes de fusionar el cambio.
- Extracción de logs y parsing de texto: creación de patrones para parsear líneas de log o campos semiestructurados con garantías de tiempo de ejecución acotado.
- Sanitización de entradas de usuario: generación de reglas de filtrado que evitan retroceso catastrófico en servicios expuestos a entradas no confiables.
- Herramientas de desarrollador: asistente especializado en un IDE o CLI que propone y verifica regex de Python con ejemplos visibles y casos límite.
- Migración de reglas legacy: reescritura de expresiones regulares antiguas por versiones ReDoS-safe verificadas por ejecución.
- Generación de tests de regex: producción de conjuntos de cadenas de prueba que cubren casos límite para validar patrones existentes.

## Benchmarks y rendimiento

Evaluación sobre PrismRegex-Hard (hard_test, n=500 tareas, 6.000 cadenas de prueba, 4 dominios no vistos), con temperature=0.0 y max_tokens=256.

| Modelo | All-12 Safe Pass@1 | Visible-6 Exact | Valid Regex Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| flintglass/Gemma-4-E4B-PrismRegex (Ep 2) | 61,00% | 70,60% | 93,60% | 51,7 |
| google/gemma-4-e4b-it (base sin ajustar) | 50,60% | 60,80% | 93,40% | 46,7 |
| Gemma-4-31B-IT | 73,00% | 81,80% | 94,80% | 55,0 |
| DeepSeek-V3.2 | 68,40% | 75,80% | 92,60% | 55,3 |
| Qwen3.6-35B-A3B | 59,60% | 67,00% | 96,40% | 48,3 |
| Qwen3.8-27B | 57,20% | 61,20% | 93,40% | 46,6 |
| GPT-OSS-120B | 53,00% | 56,00% | 58,20% | 202,7 |

El ajuste mejora al base en 10,40 puntos de All-12 Safe Pass@1 y en 9,80 puntos de Visible-6 Exact, con un incremento del 10,7% en tokens generados. Los baselines de OpenRouter se evaluaron zero-shot sin ajuste sobre este corpus.

## Requisitos de hardware

- El repositorio pesa 15,9 GB en safetensors BF16; la VRAM de inferencia exacta no está disponible en la información proporcionada.
- GPU recomendadas: no disponible de forma específica; por tamaño de repositorio, cabría esperar viabilidad en GPU de 24 GB o superiores en BF16, pero este dato no está confirmado.
- Compatibilidad con GPU de consumo: no confirmada; las cuantizaciones GGUF del repositorio flintglass/Gemma-4-E4B-PrismRegex-GGUF podrían permitir despliegue en GPU de consumo, sin detalles publicados.
- Opciones de despliegue: llama.cpp u Ollama mediante los GGUF; vLLM o TGI con los pesos safetensors (no verificado en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-12 Safe Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismRegex | no disponible | no disponible | 61,00% | Apache-2.0 | Hugging Face |
| google/gemma-4-e4b-it | no disponible | no disponible | 50,60% | no disponible en la ficha | Hugging Face |
| Qwen3.8-27B | 27B (nominal) | no disponible | 57,20% | no disponible en la ficha | Hugging Face |
| Gemma-4-31B-IT | 31B (nominal) | no disponible | 73,00% | no disponible en la ficha | Hugging Face |

La comparación se limita a la tarea de regex del benchmark PrismRegex-Hard; los baselines grandes se evaluaron zero-shot y sin ajuste, por lo que la ventaja del modelo ajustado refleja especialización, no capacidad general.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste se limita a regex de Python 3.10 y dominios de ingeniería sintéticos; el rendimiento en otras tareas puede degradarse respecto al base.
- Sesgo de distribución sintética: todo el corpus es generado por un pipeline de dos modelos, lo que puede introducir patrones artificiales poco representativos de código real.
- Riesgo de alucinación: puede producir expresiones regulares sintácticamente válidas pero semánticamente incorrectas fuera de los dominios entrenados.
- Idioma: solo inglés según la model card.
- Contexto: longitud no disponible; no se debe asumir una ventana amplia.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-e4b-it, no detalladas en la información disponible.
- Los resultados de benchmark proceden del propio autor y no de una evaluación independiente.
- El recuento de parámetros del Hub figura sin verificar; no debe usarse para inferir tamaño ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismRegex
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismRegex-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
