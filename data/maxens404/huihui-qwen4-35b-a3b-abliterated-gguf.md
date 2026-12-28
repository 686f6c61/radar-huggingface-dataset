# Maxens404/Huihui-Qwen4-35B-A3B-abliterated-GGUF

## Resumen
Huihui-Qwen4-35B-A3B-abliterated-GGUF es una reedición "abliterada" (sin rechazos por alineamiento) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Maxens404 y heredera del trabajo de huihui-ai. Se distribuye en formato GGUF, lista para llama.cpp y Ollama, y reutiliza cuantizaciones producidas por terceros (unsloth, ISTA-DASLab y ukisai-Swift) junto con un parche propio para aplicarlas sobre el modelo base. La "abliteración" consistió en intervenir las capas 3 a 31 (indexadas desde 0) para eliminar la dirección de rechazo en el espacio de activaciones.

El modelo base es un transformer MoE de Qwen4 con 35 mil millones de parámetros totales y unos 3 mil millones activos por token (de ahí "35B-A3B"), con soporte multimodal image-text-to-text y una ventana de contexto que el README ejemplifica en 262.144 tokens al invocar llama-cli. El repositorio tiene 880,7 GB y los metadatos del Hub declaran 19.105.054.720 parámetros de pesos, cifra inferior a los 35B nominales, probablemente por la estructura dispersa del MoE.

Su relevancia práctica es acotada pero real: permite ejecutar localmente un MoE grande y multimodal con rechazos reducidos y cuantizaciones agresivas (desde UD-IQ1_S hasta BF16), útil en investigación sobre alineamiento y en entornos controlados. No es un modelo recomendado para producción pública sin filtrado adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), modelo base Qwen/Qwen4-35B-A3B |
| Parámetros totales | 35B (nombre del modelo); 19.105.054.720 según metadatos del Hub |
| Parámetros activos | 3B (indicado por "A3B" en el nombre) |
| Longitud de contexto | 262.144 tokens (ejemplo de llama-cli con -c 262144); no confirmado como máximo oficial |
| Tipos de cuantización | UD-IQ1_S hasta BF16 (unsloth); GSQ-RCO (ISTA-DASLab); ukisai-Swift; todos en GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (multi-shard, p. ej. -00001-of-00002.gguf) |

## Arquitectura y entrenamiento
El modelo base es un transformer con mezcla de expertos (MoE) de Qwen4, con 35B de parámetros totales y 3B activos por token, y pipeline image-text-to-text, lo que implica un codificador visual integrado en la arquitectura. Los tags del repositorio mencionan capacidades de razonamiento con "efficient-thinking" y "token-efficient", orientadas a agentic y terminal-bench, además de post-training (el README no detalla número de tokens, composición del corpus ni el método de alineamiento del base).

La innovación principal de esta variante es la abliteración aplicada solo a las capas 3–31 (indexadas desde 0): se calcula la dirección de rechazo en las activaciones y se proyecta ortogonalmente para suprimirla, sin usar TransformerLens (la implementación proviene de remove-refusals-with-transformers de Sumandora). Sobre el modelo abliterado se aplican cuantizaciones GGUF mixtas de precisión (GSQ-RCO, UD de unsloth, Swift) mediante el directorio patch-unsloth, que permite parchear directamente los GGUF de unsloth/Qwen4-35B-A3B-GGUF y de los repos GSQ-RCO sin duplicar 880,7 GB de almacenamiento.

## Capacidades
- Generación de texto y razonamiento en modo eficiente (etiquetas think, según tags efficient-thinking y reasoning).
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text del base).
- Generación de código y uso de herramientas en entornos agénticos (tags agentic y terminal-bench).
- Soporte de cuantización mixta GGUF para ejecución local en llama.cpp y Ollama.
- Supresión de rechazos mediante abliteración en capas 3–31, con respuestas a prompts que el modelo base filtraría.
- Idiomas soportados no disponibles en la ficha.

## Casos de uso
- Investigación sobre alineamiento: comparar respuestas del base frente al abliterado en un banco de prompts para medir cuánto cambia la refusal rate y qué coste de calidad tiene, usando las capas 3–31 como variable experimental.
- Evaluación de cuantizaciones extremas: cargar UD-IQ1_S en llama.cpp y medir perplejidad frente a BF16 en la misma máquina, útil para validar pipelines GSQ-RCO y UD de unsloth sin descargar 880 GB.
- Despliegue local en estación de trabajo: con 3B activos y cuantizaciones IQ1–Q4 cabe en GPUs de consumo y permite generar código con tool calling en un flujo de terminal (terminal-bench) sin enviar datos a la nube.
- Red-team interno y pruebas de robustez: generar contenido adversario en entorno aislado para entrenar clasificadores de moderación o validar filtros propios antes de liberar una aplicación.
- Patching de GGUF: usar el directorio patch-unsloth para convertir los GGUF de unsloth, ISTA-DASLab o ukisai-Swift en versiones abliteradas sin re-descargar cada variante.
- Análisis multimodal controlado: procesar documentos con imagen y texto (capturas, formularios) en local donde se requiere multimodalidad y no se pueden usar APIs externas por confidencialidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los tags mencionan terminal-bench y efficient-thinking, pero la model card no incluye cifras de MMLU, HumanEval, GSM8K ni comparativas.

## Requisitos de hardware
- VRAM estimada: depende de la cuantización. UD-IQ1_S de 35B totales ronda los ~8–10 GB en disco y algo más en RAM/VRAM; BF16 requiere ~70 GB si se despliegan todos los pesos, aunque con 3B activos el consumo por token es bajo.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080 (16 GB) para cuantizaciones IQ/Q4; A100 40/80 GB o H100 para BF16 y contextos muy largos (262.144 tokens).
- Consumer GPU: sí, en cuantizaciones IQ1–Q4 sobre 16–24 GB; con contextos largos la KV cache crece y puede exigir offload a RAM.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama vía huihui_ai/Qwen4-abliterated, y compatibilidad con transformers y endpoints. vLLM no está confirmado en la ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maxens404/Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B totales / 3B activos | 262.144 (ejemplo) | Sin benchmarks publicados | Apache-2.0 | GGUF, Ollama, llama.cpp; 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | No disponible | Apache-2.0 | Hugging Face, ecosistema Qwen |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B totales / 3B activos | 262.144 (ejemplo) | No disponible | Apache-2.0 | Repositorio de referencia con directorios unsloth, ISTA-DASLab y ukisai-Swift |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | No disponible | No disponible | Apache-2.0 | GGUF oficial de cuantizaciones UD |

## Limitaciones y advertencias
- Filtro de seguridad reducido: la abliteración elimina los rechazos en capas 3–31 y puede generar contenido sensible, controvertido o inapropiado.
- No apto para audiencias generales ni entornos públicos sin moderación; el autor recomienda uso investigador o controlado.
- Riesgo de alucinación inherente a modelos abliterados: al suprimir direcciones de rechazo puede aumentar la confianza en respuestas incorrectas.
- Idiomas soportados no declarados; la calidad multilingüe no está documentada.
- Responsabilidad legal y ética del usuario: no hay garantías de seguridad y huihui.ai declina responsabilidad por consecuencias de uso.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la ficha; tamaño de 880,7 GB, poco práctico de clonar completo.
- Contexto muy largo (262.144 tokens) no verificado como máximo oficial y con alto coste de memoria.
- Los metadatos del Hub (19.105.054.720 parámetros) no coinciden con los 35B nominales; conviene verificar el tamaño real de cada GGUF antes de planificar el hardware.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Maxens404/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de referencia: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Cuantizaciones unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Documentación unsloth: https://unsloth.ai/docs/models/Qwen4-35B-A3B
- Cuantizaciones ISTA-DASLab (GSQ-RCO): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantizaciones ukisai-Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Implementación de abliteración: https://github.com/Sumandora/remove-refusals-with-transformers
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://github.com/ollama/ollama/releases
- Modelo en Ollama: https://ollama.com/huihui_ai/Qwen4-abliterated
- Ko-fi del autor: https://ko-fi.com/huihuiai
