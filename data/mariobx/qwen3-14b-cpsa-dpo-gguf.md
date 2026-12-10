# mariobx/Qwen3-14B-CPSA-DPO-GGUF

## Resumen

Qwen3-14B-CPSA-DPO-GGUF es la version cuantizada en formato GGUF del modelo mariobx/Qwen3-14B-CPSA-DPO, un ajuste fino especializado de Qwen/Qwen3-14B orientado a la generacion de especificaciones formales de protocolos criptograficos en el lenguaje MITRE CPSA 4.4.9 (Cryptographic Protocol Shapes Analyzer). Lo desarrolla el autor independiente mariobx y resuelve un problema muy concreto: traducir especificaciones de protocolos publicos (RFC de la IETF, Internet Drafts, 3GPP, ITU-T y Noise Protocol Framework) a modelos formales `.scm` verificables mecanicamente.

El modelo parte de Qwen3-14B, un transformer denso de 14.768.307.200 parametros, y se entrena en dos etapas: un SFT de 2 epocas seguido de un DPO con LoRA en BF16 puro. Los datos de entrenamiento combinan trazas de razonamiento generadas por modelos grandes (Kimi K3.1 Pro, Mistral Large 4.0 y DeepSeek V4 Pro) y verificadas contra las herramientas `cpsa4` y `cpsa4roletran`, lo que reduce el riesgo de especificaciones sintacticamente plausibles pero semanticamente incorrectas.

Este repositorio GGUF es relevante porque permite ejecutar el modelo en local con Ollama, LM Studio o llama.cpp sin necesidad de infraestructura GPU de datacenter, algo practico para investigadores en analisis formal de protocolos que quieran iterar rapido sobre especificaciones. El unico archivo de pesos publicado es una cuantizacion Q4_K_M de 8,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el Modelfile; contexto nativo de Qwen3-14B no especificado en la informacion disponible) |
| Tipos de cuantizacion | Q4_K_M (unico archivo GGUF publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M de 8,4 GB); safetensors BF16 completos en el repo base (28 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-14B, un transformer denso de aproximadamente 14,8 mil millones de parametros. Sobre esa base, el autor aplica un ajuste en dos etapas: primero un SFT de 2 epocas y despues un DPO con un adaptador LoRA en BF16 puro (491 MB) que constituye la "Stage 2". El resultado se fusiona y se cuantiza a GGUF Q4_K_M para su distribucion.

Los datos de entrenamiento provienen de dos datasets propios: `mariobx/synthetic-cpsa-thinking` (trazas de razonamiento con etiquetas think, splits de SFT y pares DPO) y `mariobx/cpsa-verified-models` (modelos `.scm` compilados de MITRE CPSA 4.4.9). Las entradas son especificaciones de protocolos publicos de la IETF, 3GPP, ITU-T y Noise Protocol Framework. Un detalle tecnico importante es la verificacion mecanica: las trazas generadas por modelos grandes se validaron contra `cpsa4` y `cpsa4roletran`, de modo que el DPO se construye sobre pares cuya correccion formal ha sido comprobada, no solo juzgada por un modelo. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de especificaciones formales de protocolos criptograficos en sintaxis MITRE CPSA 4.4.9 (`.scm`).
- Razonamiento paso a paso con etiquetas think, entrenado explicitamente para trazas de analisis.
- Traduccion de texto normativo (RFC, drafts, especificaciones 3GPP/ITU-T) a modelos formales verificables.
- Razonamiento sobre protocolos de seguridad: handshakes, autenticacion, intercambio de claves.
- Generacion de texto general heredada de Qwen3-14B (no es el foco del ajuste).
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de agente multi-paso: no documentadas en la informacion disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Auditoria de protocolos criptograficos: dado un RFC o un Internet Draft, el modelo genera el modelo CPSA correspondiente para que un analista lo verifique con `cpsa4` y detecte ataques de revelacion de secretos o autenticacion.
- Investigacion en metodos formales: sirve como generador de borradores de especificaciones `.scm` que despues se validan mecanicamente, acelerando el ciclo de modelado manual.
- Formacion y docencia en seguridad de protocolos: permite a estudiantes obtener ejemplos de especificaciones CPSA a partir de descripciones textuales de protocolos conocidos.
- Preprocesado en pipelines de verificacion: integrado via llama.cpp u Ollama en un flujo que traduzca especificaciones y luego invoque el comprobador CPSA, reduciendo el trabajo manual de transcripcion.
- Analisis de conformidad de implementaciones: comparar el modelo formal generado con el comportamiento observado de una implementacion para detectar desviaciones.
- Prototipado local sin GPU de datacenter: con 8,4 GB en Q4_K_M cabe en equipos de consumo, lo que facilita experimentar con el modelo en portatiles o estaciones de trabajo modestas.
- Generacion de documentacion tecnica de seguridad: producir descripciones estructuradas de protocolos a partir de sus especificaciones normativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que en el repositorio base (mariobx/Qwen3-14B-CPSA-DPO) se alojan "the complete four stage MITRE CPSA 4.4.9 benchmark numbers", pero los valores concretos no se incluyen en la informacion proporcionada, por lo que no se reproducen aqui.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB con la cuantizacion Q4_K_M (8,4 GB de pesos mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 3090 (24 GB); en datacenter, A100 o H100 si se quiere servir con mayor throughput o contexto completo.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM para Q4_K_M; con contexto de 32K conviene 16 GB o mas.
- Opciones de despliegue: Ollama (soporte directo via `ollama run hf.co/mariobx/Qwen3-14B-CPSA-DPO-GGUF:Q4_K_M`), llama.cpp, LM Studio. vLLM y TGI no aplican directamente al archivo GGUF publicado; habria que usar los safetensors del repo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-CPSA-DPO-GGUF | 14,8B | 32K (Modelfile) | CPSA 4.4.9, seguridad formal | Apache 2.0 | GGUF Q4_K_M |
| Qwen3-14B (base) | 14,8B | no disponible | Proposito general | Apache 2.0 | safetensors, GGUF |
| Qwen3-14B-CPSA-DPO (repo base) | 14,8B | no disponible | CPSA 4.4.9, seguridad formal | Apache 2.0 | safetensors BF16, LoRA |

La comparativa con alternativas de la misma tarea (generacion de especificaciones formales CPSA) no esta disponible: no se conocen en la informacion proporcionada otros modelos publicos especializados en MITRE CPSA.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado a CPSA 4.4.9 y protocolos de seguridad; su rendimiento en tareas generales puede degradarse respecto a Qwen3-14B original.
- Solo ingles: la model card declara unicamente el idioma `en`; no hay soporte multilingue declarado.
- Riesgo de alucinacion: aunque las trazas de entrenamiento se verificaron mecanicamente, el modelo puede producir especificaciones `.scm` sintacticamente validas pero semanticamente incorrectas; toda salida debe pasar por `cpsa4` antes de usarse.
- Dependencia de datos sinteticos: las trazas de razonamiento y pares DPO fueron generados por modelos grandes (Kimi K3.1 Pro, Mistral Large 4.0, DeepSeek V4 Pro) y los `.scm` principalmente por Claude Haiku 5.5, lo que introduce sesgos y errores heredados de esos generadores.
- Una sola cuantizacion publicada (Q4_K_M): no hay opciones Q5, Q6 u Q8, lo que limita el ajuste fino de calidad frente a velocidad.
- Contexto configurado a 32K en el Modelfile; superar ese limite o usar contextos muy largos con Q4_K_M puede degradar la calidad y aumentar el consumo de VRAM.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets y del modelo base Qwen3-14B antes de desplegar en produccion.
- Sin datos de benchmarks publicados en este repositorio: no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mariobx/Qwen3-14B-CPSA-DPO-GGUF
- Repositorio base (safetensors BF16, LoRA, benchmarks): https://huggingface.co/mariobx/Qwen3-14B-CPSA-DPO
- Dataset de trazas y pares DPO: https://huggingface.co/datasets/mariobx/synthetic-cpsa-thinking
- Dataset de modelos CPSA verificados: https://huggingface.co/datasets/mariobx/cpsa-verified-models
- Repositorio RFC-LLM: https://github.com/mariobx/RFC-LLM
- Perfil del autor en GitHub: https://github.com/mariobx
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
