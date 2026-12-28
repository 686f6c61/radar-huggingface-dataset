# ggufvault/Phi-4-mini-reasoning-i1-GGUF

## Resumen
Phi-4-mini-reasoning-i1-GGUF es una repositirio de cuantizaciones GGUF del modelo microsoft/Phi-4-mini-reasoning, publicadas por el usuario ggufvault. El modelo base es un LLM conversacional de 3.836.021.856 parámetros (3,84B) orientado a razonamiento matemático y generación de código, con una ventana de contexto de 131.072 tokens (128K). Esta edición i1-GGUF aplica cuantizaciones no lineales de tipo IQ (IQ4_NL, IQ4_XS, IQ3_M) calibradas con una matriz de importancia (imatrix) y protección de tensores de salida/embedding en Q8_0.

El repositorio resuelve el problema de desplegar el modelo en hardware de consumo y entornos locales mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Los archivos van desde 2,17 GB (IQ3_M, ~3,66 bpw) hasta 2,49 GB (IQ4_NL, ~4,50 bpw), con una recomendación explícita de IQ4_XS (2,39 GB, ~4,25 bpw) por su equilibrio entre precisión, velocidad y ajuste en VRAM. La licencia es MIT heredada del modelo base.

Es relevante ahora por su tamaño reducido (por debajo de 4B parámetros) combinado con contexto largo (128K) y un perfil de razonamiento orientado a matemáticas y código, lo que permite ejecución local en GPU de consumo con requisitos de memoria en torno a 2,8-3,1 GB según cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Phi3ForCausalLM (transformer causal) |
| Parámetros totales | 3.836.021.856 (3,84B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantización | IQ4_NL, IQ4_XS, IQ3_M (calibración imatrix, perfil sota_protect, salida/embedding protegidos en Q8_0) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); también disponible en el repo base en formato Transformers |
| Plantilla de chat | Phi (copiada de microsoft/Phi-4-mini-reasoning, compatible con --jinja) |
| Tokens de parada / EOS | `<|end|>`, `<|endoftext|>` |

## Arquitectura y entrenamiento
El modelo base sigue una arquitectura transformer causal de tipo decoder-only identificada como Phi3ForCausalLM, con 3,84B parámetros y una ventana de contexto máxima de 131.072 tokens. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset original, ni sobre si se aplicaron fases de RLHF, DPO u otras técnicas de alineación en el modelo base.

La cuantización i1-GGUF se ha construido con llama.cpp usando cuantizaciones no lineales compactas IQ*, calibradas con una matriz de importancia (imatrix). El corpus de calibración es bartowski_v6 (GGUFVault v6 Hybrid: Chat + Tool + Code + CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Este perfil estratificado combina conversación multi-turno, tool/function calling, razonamiento matemático en cadena de pensamiento y fragmentos de código. Los archivos IQ* aplican protección Q8_0 en los tensores de salida y embedding, y comparan favorablemente con los K-quants estándar: IQ4_NL (~4,50 bpw) se indica que supera a Q4_K_S en tamaño similar, e IQ3_M (~3,66 bpw) supera a Q3_K_M mediante calibración por importancia.

## Capacidades
- Generación de texto conversacional en inglés con plantilla de chat tipo Phi.
- Razonamiento matemático, con el modelo base orientado a matemáticas y entrenado sobre datos tipo gsm8k en la calibración.
- Generación de código, con datos de python_code_instructions_18k_alpaca en el corpus de calibración.
- Soporte de conversación multi-turno con contexto largo de hasta 131.072 tokens.
- Soporte de tool/function calling según la plantilla Jinja2 incrustada (bloque `<|tool|>...<|/tool|>`) y el corpus de calibración con datos de herramientas.
- Compatibilidad con endpoints estilo OpenAI (servidor de llama.cpp) y con los runtimes llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidad de razonamiento en cadena de pensamiento (CoT) orientada a problemas matemáticos, según el perfil de calibración (no se detalla en la información proporcionada si expone etiquetas think).

## Casos de uso
- Asistente local de matemáticas: ejecutar el modelo en un portátil o equipo de escritorio con GPU de consumo usando IQ4_XS (~3 GB de VRAM) para resolver problemas paso a paso y con razonamiento en cadena de pensamiento, útil en entornos sin conexión o con requisitos de privacidad.
- Generación de código asistida sin nube: integrar los GGUF en un IDE o cliente local (LM Studio, Open WebUI) para autocompletado y explicación de fragmentos de Python, aprovechando los datos de calibración de código.
- Automatización conversacional con contexto largo: gestionar sesiones con documentos extensos gracias a la ventana de 131.072 tokens, por ejemplo resumir y consultar manuales o registros de hasta ~100K tokens en local.
- Agente con tool calling: usar la plantilla Phi con soporte de herramientas para exponer funciones a un agente local en pipelines con llama.cpp Serve y API compatible con OpenAI.
- Prototipado e investigación en hardware modesto: servir el modelo en una sola GPU de consumo con 4-6 GB de VRAM para experimentos académicos de razonamiento matemático y CoT sin depender de infraestructura cloud.
- Despliegue embebido en aplicaciones de escritorio: distribuir IQ3_M (2,17 GB, ~2,8 GB de RAM/VRAM) dentro de una aplicación con Ollama o llama.cpp para consultas rápidas en inglés con latencia reducida.
- Evaluación de cuantizaciones: comparar IQ4_NL, IQ4_XS e IQ3_M frente a los K-quants estándar del repositorio hermano para elegir la relación calidad/tamaño óptima antes de desplegar en producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia según cuantización: ~2,8 GB para IQ3_M (2,17 GB), ~3,0 GB para IQ4_XS (2,39 GB) y ~3,1 GB para IQ4_NL (2,49 GB).
- GPU recomendadas: no se especifican modelos concretos en la información proporcionada; por el tamaño de los pesos y requisitos de memoria, cualquier GPU con 3-4 GB de VRAM o más es candidata (según los mínimos indicados por el autor).
- Cabe en GPU de consumo: sí, dado el requisito de ~2,8-3,1 GB de VRAM/RAM; la información no detalla modelos concretos de tarjetas.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama, LM Studio, Jan y Open WebUI; también se ofrece descarga vía huggingface_hub CLI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato comparable | Notas |
|---|---|---|---|---|---|
| ggufvault/Phi-4-mini-reasoning-i1-GGUF | 3,84B | 131.072 | MIT | GGUF IQ4_NL, IQ4_XS, IQ3_M | Cuantizaciones imatrix no lineales del modelo base |
| ggufvault/Phi-4-mini-reasoning-GGUF | 3,84B | 131.072 | MIT | GGUF K-quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizaciones estáticas estándar del mismo modelo base |
| microsoft/Phi-4-mini-reasoning (modelo base) | 3,84B | 131.072 | MIT | Transformers (pesos full precision) | Fuente original de la familia Phi-4 mini reasoning |
| Otros modelos de ~3-4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias
- Sesgos conocidos: no se detallan sesgos específicos en la información proporcionada; al ser un modelo orientado a matemáticas y código entrenado con corpus en inglés, puede presentar sesgos de dominio e idioma.
- Riesgo de alucinación: como cualquier LLM de 3,84B, puede generar contenido plausible pero incorrecto; no se han publicado evaluaciones de fidelidad en la información disponible.
- Limitaciones de contexto o idioma: el modelo está etiquetado exclusivamente en inglés (en); no se garantiza calidad en castellano ni en otros idiomas. La ventana máxima es de 131.072 tokens, aunque el rendimiento con contextos muy largos no está verificado en la información proporcionada.
- Restricciones de licencia: licencia MIT heredada del modelo base, permisiva para uso comercial; no se indican restricciones adicionales en la información disponible.
- Caveats para producción: las cuantizaciones IQ3_M e IQ4_XS reduzcan precision respecto al modelo base; el propio autor recomienda IQ4_XS como equilibrio. La plantilla de chat debe aplicarse correctamente (requiere --jinja en llama.cpp) y los tokens de parada son `<|end|>` y `<|endoftext|>`. Los archivos GGUF están pensados para runtimes locales (llama.cpp, Ollama, LM Studio) y no para transformers directamente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Phi-4-mini-reasoning-i1-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Cuantizaciones K-quants estándar: https://huggingface.co/ggufvault/Phi-4-mini-reasoning-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Archivo recomendado IQ4_XS: https://huggingface.co/ggufvault/Phi-4-mini-reasoning-i1-GGUF/blob/main/Phi-4-mini-reasoning.i1-IQ4_XS.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
