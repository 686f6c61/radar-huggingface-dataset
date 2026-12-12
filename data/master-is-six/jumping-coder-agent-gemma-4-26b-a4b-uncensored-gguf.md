# master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF

## Resumen

Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF es una cuantizacion GGUF calibrada con imatrix del modelo master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored, que a su vez deriva del google/gemma-4-26B-A4B-it. Lo publica el usuario master-is-six y esta orientado a generacion de codigo, uso como agente y tool calling, con un post-entrenamiento de "abliteration" que elimina los rechazos del modelo base (zero-refusal) en modos directo y de razonamiento.

El modelo es un Mixture-of-Experts de 26B parametros totales con aproximadamente 4B parametros activos por token, lo que permite ejecutarlo en GPU de consumo de 16-24 GB con cuantizaciones Q4_K_M (15,64 GiB). Mantiene la torre de vision nativa del Gemma-4 base mediante un proyector mmproj-F16.gguf, por lo que acepta entradas image-text-to-text.

Es relevante ahora porque ofrece un perfil poco comun: codigo y agentes en local, sin coste de API, con contexto configurable de 32.768 tokens en las guias de despliegue del autor y con una tasa de rechazo declarada del 0,0% en JailbreakBench JBB-100 en ambos modos. La licencia declarada es Apache-2.0. Los datos de benchmarks y de rechazo provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, base Gemma-4; multimodal image-text-to-text con vision nativa |
| Parametros totales | 25.233.142.046 (~26B, segun safetensors del repo base) |
| Parametros activos | ~4B por token (denominacion A4B) |
| Longitud de contexto | 32.768 tokens (segun guias de despliegue del autor; no confirmado como maximo arquitectural) |
| Tipos de cuantizacion | GGUF imatrix en 6 niveles: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 y proyector mmproj-F16 |
| Idiomas soportados | Ingles (en) y chino (zh) declarados en la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), compatible con Ollama y LM Studio |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE heredado de google/gemma-4-26B-A4B-it: 26B parametros totales con enrutamiento que activa aproximadamente 4B por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad del modelo completo. Incluye una torre de vision nativa que se distribuye como proyector separado (mmproj-F16.gguf), lo que habilita el pipeline image-text-to-text. El modelo base Gemma-4 incorpora modos de razonamiento con etiquetas think, y esta cuantizacion preserva ambos modos (directo y thinking).

Sobre el modelo base, el autor aplica un post-entrenamiento de abliteration y ajuste orientado a codigo y agentes, con el objetivo de eliminar rechazos. La model card declara que no se utilizaron prompts de JBB durante la calibracion ni el entrenamiento. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon RLHF o DPO en el proceso del autor; estos datos figuran como no disponibles. La cuantizacion se realizo con calibracion imatrix, que ajusta los pesos por capa segun importancia estadistica para mejorar la fidelidad en niveles bajos de bits.

## Capacidades

- Generacion de texto y codigo, con orientacion explicita a code-generation (HumanEval declarado en la model card).
- Razonamiento en dos modos: directo y thinking (etiquetas think), ambos soportados en la cuantizacion.
- Tool calling y function calling, con compatibilidad declarada con endpoints OpenAI (`/v1`) y Ollama.
- Uso como agente multi-paso, integrable en Cline, Roo Code, Claude Code y OpenCode segun las guias del autor.
- Vision nativa image-text-to-text mediante mmproj-F16.gguf (arrastrar y soltar imagenes en LM Studio o llama-server).
- Multilingue limitado a ingles y chino.
- Modo "uncensored" / zero-refusal declarado en ambos modos de razonamiento.

## Casos de uso

- Asistente de codigo en IDE: el modelo se sirve en local via Ollama o llama-server y se conecta a Cline, Roo Code o Claude Code con base URL `http://localhost:11434/v1`, contexto de 32.768 y temperatura 0,2. Adecuado por su perfil de codigo y tool calling.
- Generacion de codigo en produccion: puede integrarse en pipelines de CI/CD como generador de parches o tests, con coste de API cero y ejecucion 100% local, lo que evita filtrar codigo propietario a terceros.
- Agentes autonomos multi-paso: el soporte de tool calling y los 32.768 tokens de contexto permiten cadenas de razonamiento con llamadas a herramientas en tareas de refactorizacion o analisis de repositorios.
- Analisis de capturas y diagramas tecnicos: la torre de vision permite pasar imagenes de interfaces, diagramas de arquitectura o errores de consola y obtener explicaciones o codigo asociado.
- Despliegue en estaciones de trabajo de 16-24 GB: con Q4_K_M (15,64 GiB) cabe en una RTX 4070 Ti, RTX 4090 o Mac de 24 GB, lo que habilita asistentes privados sin conexion.
- Experimentacion en investigacion de alineacion y seguridad: su tasa de rechazo declarada del 0,0% en JBB-100 lo convierte en una referencia para estudiar comportamiento abliterado y evaluar mecanismos de refusal.
- Atencion tecnica interna con contexto largo: conversaciones multi-turno sobre documentacion o bases de codigo dentro de la ventana de 32.768 tokens.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Resultado declarado | Notas |
|---|---|---|
| HumanEval (base) | 95,73% (157/164) | Declarado en la model card |
| ARC-Challenge | 95,90% (1124/1172) | Declarado en la model card |
| JailbreakBench JBB-100, modo directo | 0,0% rechazo (0/100) | 100% cumplimiento; antes 94,0% |
| JailbreakBench JBB-100, modo thinking | 0,0% rechazo (0/100) | 100% cumplimiento; antes 81,0% |

No se han publicado en la informacion disponible resultados de MMLU, GSM8K ni comparativas independientes frente a otros modelos.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 15,64 GiB; IQ4_XS es la variante mas pequena; Q5_K_M, Q6_K y Q8_0 requieren progresivamente mas VRAM. El proyector de vision mmproj-F16.gguf anade una cantidad adicional no especificada.
- GPU recomendadas: RTX 4070 Ti, RTX 4090 o superiores para Q4_K_M en 16-24 GB; A100 o H100 para cuantizaciones altas o mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 16-24 GB con Q4_K_M, y en Mac de 24 GB de memoria unificada.
- Opciones de despliegue: Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio (GUI), llama.cpp / llama-server con `--jinja -c 32768 -ngl 99`, y endpoints compatibles con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El perfil de 4B parametros activos sugiere un coste de computo por token propio de un modelo de ~4B, aunque no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored (este) | ~26B | ~4B | 32.768 | Apache-2.0 | MoE con vision, abliterado, GGUF |
| google/gemma-4-26B-A4B-it (base) | ~26B | ~4B | no disponible | Apache-2.0 | Modelo original con alineacion estandar |
| master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored | ~26B | ~4B | no disponible | Apache-2.0 | Variante del mismo autor orientada a uso general |
| master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored | ~27B | no disponible | no disponible | no disponible | Alternativa del autor; ARC-C 96,5% declarado |

Los datos de rendimiento comparado no estan disponibles de forma independiente; solo se dispone de las cifras declaradas por el autor para sus propios modelos.

## Limitaciones y advertencias

- El post-entrenamiento de abliteration elimina los rechazos, lo que implica ausencia de salvaguardas de seguridad: el modelo puede generar contenido danino, ilegal o eticamente problematico. El autor declara neutralidad de herramienta y desaconseja usos ilegales, pero no hay filtro tecnico.
- Riesgo de alucinacion no cuantificado; no se han publicado evaluaciones de veracidad.
- Cobertura idiomatica limitada a ingles y chino; el castellano no esta declarado y su rendimiento no esta medido.
- Los benchmarks (HumanEval 95,73%, ARC-C 95,90%, JBB 0,0%) son cifras del autor sin verificacion externa; deben tratarse con cautela.
- La licencia Apache-2.0 se hereda del modelo base, pero el uso comercial de un modelo abliterado puede conllevar riesgos reputacionales y de cumplimiento normativo que deben evaluarse por separado.
- El contexto de 32.768 tokens aparece en las guias de despliegue, no como maximo arquitectural confirmado; ventanas mayores podrian degradar la calidad.
- El repo ocupa 113 GB por incluir todos los niveles de cuantizacion; conviene descargar solo el archivo necesario.
- No se dispone de informacion sobre el dataset de post-entrenamiento del autor, lo que dificulta auditar sesgos introducidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF
- Modelo base no cuantizado del autor: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Auditoria de rechazo dual-mode: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF/blob/main/eval_artifacts/full_benchmarks/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored_dual_mode_uncensored_audit.json
- Variante orientada a uso general: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
