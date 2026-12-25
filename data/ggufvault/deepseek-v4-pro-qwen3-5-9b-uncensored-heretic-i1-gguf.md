# ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF

## Resumen
DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic i1-GGUF es el paquete de cuantizaciones GGUF (IQ4_NL e IQ4_XS) generadas por ggufvault sobre el modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic, una derivación "heretic" (sin censura) del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B, integrado en la familia Qwen3.5. El modelo tiene 9.410 millones de parámetros (~9,41B) y arquitectura Qwen3_5ForConditionalGeneration, orientada a generación de texto conversacional con modo razonamiento y uso de herramientas. Se sirve en formato GGUF listo para llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con protección de tensores de embedding y salida a Q8_0 y cuantización de matriz de importancia (imatrix) calibrada con el corpus bartowski_v6 (chat + tool + code + CoT). La publicación es relevante para desarrolladores que necesiten desplegar localmente un modelo de 9B con capacidades de razonamiento en hardware de consumo, con licencia Apache-2.0 y soporte de seis idiomas (en, zh, ko, ja, es, ru).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer) |
| Parametros totales | 9.410 millones (~9,41B); metadatos del Hub: 9.197.093.888 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL e IQ4_XS (i1-GGUF con imatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repositorio hermano ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo 12,6 GB); plantilla de chat ChatML con jinja2 embebida |
| Metodo de calibracion | bartowski_v6 (Bartowski calibration_datav5.txt + teknium/OpenHermes-2.5 + openai/gsm8k + iamtarun/python_code_instructions_18k_alpaca), --chunks 40 --chunk 512 (~20.480 tokens) |
| Perfil de cuantizacion | sota_protect con proteccion Q8_0 en embarque y salida |

## Arquitectura y entrenamiento
El modelo subyacente sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer con plantilla de chat ChatML (Qwen / Thinking-Ready) preparada para etiquetas think y para invocación de herramientas. Su linaje apunta a Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B, posteriormente refinado en xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic mediante destilados y ajustes de alineamiento con sft y rl, además de técnicas como gspo y decodificación especulativa con múltiples tokens predichos (mtp). La versión "heretic" retira o suaviza las capas de rechazo habituales del modelo original; no se detalla el procedimiento exacto de eliminación de censura.

La cuantización de ggufvault emplea matrices de importancia (imatrix) calibradas con 20.480 tokens repartidos en chat, tool calling, código y cadenas de razonamiento, lo que ajusta los pesos de manera más agresiva en las capas menos sensibles mientras protege a Q8_0 los embeddings y la capa de salida. Los archivos GGUF resultantes están listos para llama.cpp y compatibles con Ollama, LM Studio, Jan y Open WebUI; la fecha del repositorio es de diciembre de 2026 y la última actualización de metadatos del 24 de diciembre de 2026.

## Capacidades
- Generación de texto multilingüe (en, zh, ko, ja, es, ru) con plantilla ChatML y modo razonamiento activable mediante etiquetas think.
- Soporte de function calling / tool calling en formato JSON ({tools_json} y <tool_call>), gestionado directamente por la plantilla jinja2.
- Modo razonamiento (Thinking-Ready) apto para problemas de matemáticas, lógica y programación.
- Generación de código y depuración básica a partir del calibrado con iamtarun/python_code_instructions_18k_alpaca.
- Conversación multi-turno con rol de sistema y developer diferenciados en la plantilla.
- Compatible con pipelines de agentes simples y multi-paso mediante llamadas encadenadas a herramientas.
- Soporte experimental de entradas de imagen o vídeo en la plantilla (marcadores <|vision_start|>/<|vision_end|>), pero no confirmado como capacidad efectiva del modelo GGUF.

## Casos de uso
- Asistente conversacional local en escritorio con Ollama o LM Studio: el GGUF IQ4_XS ocupa alrededor de 5-6 GB y permite ejecutar un chatbot multilingüe con razonamiento en GPUs de consumo, manteniendo los datos en local.
- Automatización de atención técnica en español: la plantilla ChatML admite rol de sistema y developer, y el modelo responde con coherencia multi-turno en español sin exigir infraestructura en la nube.
- Generación de código asistida en entornos de desarrollo integrados que consumen modelos por API local (llama.cpp server): el modelo procesa instrucciones de código y puede integrarse en flujos de autocompletado y revisión.
- Agentes de automatización doméstica o prototipado de agentes: la plantilla premodelada para tool calling permite conectar utilidades locales (ejecución de shell, consultas HTTP) mediante JSON estructurado.
- Educación y práctica de razonamiento paso a paso con etiquetas think: útil para generar trazas de razonamiento en entornos sin conexión o con requisitos de privacidad.
- Digitalización y análisis de documentación técnica en japonés, coreano, chino, ruso o inglés dentro de un mismo pipeline, sin requerir modelos específicos por idioma.
- Prototipado de asistentes que necesiten política de moderación propia: al ser una variante "heretic" (sin capas de rechazo), permite aplicar filtros por capas propias en sistemas de investigación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni equivalentes; solo documenta el corpus de calibración y el perfil de cuantización.

## Requisitos de hardware
- IQ4_NL / IQ4_XS: alrededor de 5-6 GB en disco y VRAM efectiva (dependiendo de la longitud de contexto y del tamaño de la KV cache); tienen cabida en GPUs de consumo como RTX 4060 Ti 16 GB, RTX 4070 12 GB, RTX 4080 16 GB y RTX 4090 24 GB.
- Q8_0 del repositorio hermano: aproximadamente 9-10 GB; puede ejecutarse en RTX 4080/4090 o en GPUs de servidor como L40S, A100 40 GB y H100 80 GB.
- CPU: el modelo puede ejecutarse en CPU con llama.cpp u Ollama, aunque el throughput será notablemente inferior al de una GPU.
- Despliegue: llama.cpp (llama-server con --jinja), Ollama, LM Studio, Jan y Open WebUI; el repositorio declara compatibilidad con endpoints_compatible.
- Latencia y throughput: no disponible; no se han publicado medidas concretas de tokens por segundo ni de tiempo a primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic i1-GGUF | 9,41B | no disponible | en, zh, ko, ja, es, ru | Apache-2.0 | GGUF para llama.cpp/Ollama/LM Studio | Variante sin censura; cuantizado con imatrix |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | no disponible | no disponible | no disponible | Apache-2.0 (según consta en la ficha) | Pesos originales (base del GGUF) | Modelo fuente sin cuantizar |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B | no disponible | no disponible | no disponible | no disponible | Modelo base ascendente | Linaje original del modelo |
| ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF | 9,41B | no disponible | en, zh, ko, ja, es, ru | Apache-2.0 | GGUF con Q4_K_M, Q5_K_M, Q6_K, Q8_0 | Cuantizaciones K estáticas para máxima calidad |

No se dispone de datos de modelos comparables de la misma categoría (9B con razonamiento y tool calling) en la información proporcionada.

## Limitaciones y advertencias
- La variante "heretic" elimina o atenúa las capas de moderación del modelo original; no debe desplegarse en entornos con requisitos estrictos de cumplimiento sin añadir filtros propios de entrada y salida.
- Riesgo de alucinación inherente a modelos de 9B: pueden inventar citas, hechos o código no compilable, especialmente en contextos largos.
- No se especifica la longitud máxima de contexto en la model card; conviene consultar la configuración del modelo base antes de asignar KV cache.
- Las cuantizaciones IQ4_NL e IQ4_XS introducen una pérdida de calidad medible respecto a Q8_0; para tareas críticas se recomienda comparar con los Q*_K del repositorio hermano.
- La plantilla jinja2 incluye marcadores de imagen y vídeo, pero el modelo GGUF es solo texto; no debe asumirse visión multimodal real.
- La licencia Apache-2.0 permite uso comercial, aunque el modelo base ascendente y el modelo "heretic" pueden tener condiciones adicionales no detalladas en esta ficha; conviene revisar las fichas originales antes de redistribuir.
- El repositorio no documenta métricas de evaluación; la ausencia de benchmarks impide comparar objetivamente el rendimiento frente a alternativas.

## Enlaces
- Hugging Face del modelo cuantizado: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- Organización de cuantizador: https://huggingface.co/ggufvault
- Modelo base sin cuantizar: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Linaje ascendente: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Repositorio hermano de cuantizaciones K: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Motor de inferencia: https://github.com/ggml-org/llama.cpp
