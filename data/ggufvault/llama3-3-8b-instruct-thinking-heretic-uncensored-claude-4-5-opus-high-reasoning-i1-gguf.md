# ggufvault/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning-i1-GGUF

## Resumen
Este repositorio contiene versiones cuantizadas en formato GGUF del modelo DavidAU/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning, publicado por ggufvault el 21 de diciembre de 2026 y actualizado el 24 de diciembre de 2026. Se trata de un modelo derivado de Llama 3.3 8B Instruct (linaje allura-forge/Llama-3.3-8B-Instruct) con 8.030.261.312 parametros (~8,03B), arquitectura LlamaForCausalLM y una ventana de contexto maxima de 131.072 tokens. Está afinado para razonamiento con etiquetas think y para escritura creativa, y ha sido modificado ("heretic"/"abliterated") para reducir rechazos.

La relevancia del repositorio radica en que ofrece cuantizaciones compactas no lineales IQ* (IQ4_NL e IQ4_XS) generadas con llama.cpp e iMatrix, pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El repo pesa 10,1 GB, cuenta con 1.496 descargas y se distribuye bajo licencia Apache 2.0. El autor declara soporte en ingles, frances, aleman, espanol, italiano, portugues, chino y japones.

La ficha describe el repositorio de cuantizaciones y las caracteristicas del modelo base; los datos especificos de las cuantizaciones (tamano de archivo por cuantizacion, etc.) no estan detallados en la informacion disponible salvo las etiquetas IQ4_NL e IQ4_XS.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.312 (~8,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix); el autor indica que Q8_0, Q6_K, Q5_K_M y Q4_K_M se ofrecen en otro repo (ggufvault/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning-GGUF) |
| Idiomas soportados | en, fr, de, es, it, pt, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tensor-protected con Q8_0 en output/embedding) |
| Libreria | transformers |
| Modelo base | DavidAU/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning |
| Dataset de entrenamiento/afinado | TeichAI/claude-4.5-opus-high-reasoning-250x |
| Tamano del repo | 10,1 GB |
| Contexto maximo | 131,072 |
| Plantilla de chat | Llama 3 (copia de la del modelo base, 4.713 chars, --jinja ready) |
| Defaults de generacion | temperature=0.6, top_p=0.9 |
| Perfil de cuantizacion | sota_protect · corpus de referencia bartowski_v6 |

## Arquitectura y entrenamiento
El modelo base es un transformer decoder-only de 8,03B parametros con arquitectura LlamaForCausalLM y ventana de contexto de 131.072 tokens, segun los metadatos del Hub y la model card. El repo es una cuantizacion del modelo DavidAU/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning, que a su vez deriva del linaje allura-forge/Llama-3.3-8B-Instruct. El modelo base ha sido afinado con el dataset TeichAI/claude-4.5-opus-high-reasoning-250x y modificado (heretic/abliterated) para reducir comportamientos de rechazo.

Las cuantizaciones IQ4_NL e IQ4_XS se construyeron con llama.cpp mediante cuantizacion no lineal compacta IQ* con iMatrix y proteccion de tensores de salida/embedding en Q8_0 (perfil sota_protect, corpus de referencia bartowski_v6). El corpus de calibracion declarado es "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, estratificado para cubrir chat multi-turno, tool/función calling, matemáticas con chain-of-thought y fragmentos de código. No se detallan innovaciones arquitectonicas propias; el autor indica que el modelo soporta etiquetas think para razonamiento.

## Capacidades
- Generación de texto en modo conversacional e instruct.
- Razonamiento con etiquetas think (modo de razonamiento alto).
- Tool calling / function calling soportado mediante plantilla con bloque "Environment: ipython" y formato JSON de nombre/parámetros.
- Uso en agentes y razonamiento multi-paso derivado del modo thinking.
- Escritura creativa (etiquetado como "creative" y "creative writing").
- Comportamiento "uncensored"/"abliterated"/"heretic": rechazos reducidos en el modelo base.
- Soporte multilingüe declarado para en, fr, de, es, it, pt, zh, ja.
- Compatible con endpoints, llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso
- Asistente conversacional local: con 131.072 tokens de contexto permite mantener dialogos multi-turno largos; se puede desplegar con Ollama o llama.cpp usando la plantilla Llama 3 incluida.
- Generación creativa de ficcion: el modelo base esta ajustado para escritura creativa y dispone de modo "heretic/abliterated"; adecuado para escritura sin filtros restrictivos en entornos controlados.
- Razonamiento con chain-of-thought: el modo thinking puede utilizarse para problemas de matematicas y logicas; la calibracion incluyo gsm8k para preservar capacidades de CoT con las cuantizaciones IQ.
- Automatizacion de llamada a herramientas: con la plantilla de tool/function calling que define "Environment: ipython" se pueden construir agentes que ejecuten acciones en pipelines locales.
- Generacion de codigo asistida: la calibracion incorporo python_code_instructions_18k_alpaca para mantener calidad de codigo en las cuantizaciones; indicado para tareas de programacion en editores locales via LM Studio o Open WebUI.
- Prototipado de asistentes multilingues: los 8 idiomas declarados permiten servir aplicaciones en Europa (es, fr, de, it, pt) y en ingles, chino y japones.
- Evaluacion e investigacion de cuantizaciones: este repo es util para comparar IQ4_NL e IQ4_XS frente a K-quants en un modelo 8B para analizar degradacion por cuantizacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye unicamente una imagen/gif de benchmark copiada del modelo base (DavidAU/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning) sin cifras detalladas en el texto.

## Requisitos de hardware
- Las cuantizaciones IQ4_NL e IQ4_XS de un modelo 8,03B requieren en torno a 4-5 GB de VRAM estimada (cifra estimada, no confirmada en la informacion del repositorio).
- El repo completo pesa 10,1 GB; solo se descarga el archivo GGUF correspondiente a la cuantizacion elegida.
- Cabe en GPU de consumo modernas: RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070, RTX 4090; tambien en A10G, L4 o H100 para serving multiusuario.
- Opciones de despliegue declaradas: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la libreria indicada es transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- La plantilla de chat soporta --jinja en llama.cpp.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (GGUF IQ4_NL/IQ4_XS) | 8,03B | 131.072 | sin datos publicados | apache-2.0 | Hugging Face |
| DavidAU/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning (base) | 8,03B | 131.072 | sin datos numericos en la info | apache-2.0 | Hugging Face |
| ggufvault/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning-GGUF (K-quants) | 8,03B | 131.072 | sin datos publicados | apache-2.0 | Hugging Face |

No se han proporcionado resultados comparativos con otros modelos de 8B ni con modelos de referencia de la misma categoria en la informacion disponible.

## Limitaciones y advertencias
- La cuantizacion IQ4_NL/IQ4_XS reduce precisión al nivel de 4 bits; el autor protege output/embedding en Q8_0 pero puede haber degradación en tareas sensibles frente al modelo sin cuantizar.
- Mismo contexto de 131.072 tokens; no se documentan pruebas de longitud efectiva en contexto extremo para este repo.
- El modelo base es "uncensored/abliterated/heretic": genera contenido que otros modelos rechazan, con implicaciones legales y de seguridad; requiere moderacion adicional en producción.
- Riesgo de alucinacion inherente a modelos 8B; el dataset de afinado proviene de un modelo opus high-reasoning (sintetico) y puede estar sesgado a estilos de respuesta de ese origen.
- La licencia apache-2.0 se declara en el repo, pero el cumplimiento implícito de Llama 3 se arrastra desde el linaje allura-forge/Llama-3.3-8B-Instruct; conviene revisar las condiciones del linaje antes de uso comercial.
- Idiomas soportados declarados (8), pero sin rigor documentado de evaluación por idioma; la calidad en zh/ja/fr etc. puede variar.
- Datos de benchmark del modelo base no están en formato numerico en la ficha; no hay metricas verificables para comparar.
- El modelo está orientado al modo thinking; esto implica mayor consumo de tokens antes de responder.

## Enlaces
- Repositorio: https://huggingface.co/ggufvault/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning
- Linaje upstream: https://huggingface.co/allura-forge/Llama-3.3-8B-Instruct
- Cuantizaciones K-quants alternativas: https://huggingface.co/ggufvault/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning-GGUF
- Dataset de afinado: https://huggingface.co/datasets/TeichAI/claude-4.5-opus-high-reasoning-250x
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil ggufvault: https://huggingface.co/ggufvault
