# dara404/DaRa-126M-Instruct

## Resumen

DaRa-126M-Instruct es un modelo de lenguaje bilingüe sueco-inglés de aproximadamente 126 millones de parámetros, desarrollado por dara404 y entrenado desde cero sin reutilizar pesos de ningún otro modelo. Es la versión conversacional y de tool calling de la familia DaRa: responde de forma breve, selecciona e invoca herramientas (reloj, calculadora, dispositivos de hogar inteligente, búsqueda web), cita fuentes numeradas tras una búsqueda y traduce textos cortos entre sueco e inglés.

El modelo emplea una arquitectura transformer densa de 8 capas, anchura 1024, 16 cabezas de atención completa (sin GQA), MLP SwiGLU con dimensión oculta 2752, RMSNorm con normalización de query/key por cabeza y RoPE con base 500.000. La ventana de contexto es de 4.096 tokens y el vocabulario de 24.576 tokens (BPE a nivel de byte entrenado en sueco e inglés). Se entrenó con unos 14.000 millones de tokens procedentes de corpus en sueco e inglés, incluyendo datos sintéticos, QA multilingüe y datasets de function calling.

Su relevancia radica en el diseño on-device: el archivo GGUF cuantizado en Q8_0 ocupa 135 MB y se ejecuta en CPU o en navegador mediante wllama. La arquitectura coincide con la de Qwen3 en llama.cpp, por lo que los GGUF funcionan en llama.cpp, Ollama y wllama sin cambios. Está pensado como el modelo pequeño de la plataforma de agentes Dara, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3 en llama.cpp), 8 capas, anchura 1024, 16 cabezas, MLP SwiGLU (oculta 2752), RMSNorm con norm de query/key por cabeza, RoPE base 500.000 |
| Parametros totales | 126.371.840 (embeddings de entrada y salida atados) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | GGUF Q8_0 (135 MB); pesos originales en float32 (505 MB) |
| Idiomas soportados | Sueco (sv) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 8 capas con atención multi-cabeza completa (16 cabezas sobre anchura 1024, sin GQA), MLP SwiGLU con tamaño oculto 2752, RMSNorm con normalización de query y key por cabeza, y RoPE con base 500.000. Los embeddings de entrada y salida están atados. El vocabulario de 24.576 tokens corresponde a un BPE a nivel de byte entrenado en sueco e inglés. El layout de pesos coincide con la arquitectura Qwen3 implementada en llama.cpp, con logits idénticos en float32 al modelo original.

El preentrenamiento se realizó desde cero con aproximadamente 14.000 millones de tokens. Los datasets citados en la model card incluyen epfml/FineWeb2-HQ, HuggingFaceFW/fineweb-edu, HuggingFaceTB/smollm-corpus, HuggingFaceFW/finepdfs-edu, PleIAs/SYNTH y wikimedia/wikipedia para texto general, junto con NousResearch/hermes-function-calling-v1, Team-ACE/ToolACE y glaiveai/glaive-function-calling-v2 para tool calling, y rajpurkar/squad_v2, hotpotqa/hotpot_qa y alexandrainst/scandi-qa para QA. El formato de prompt de entrenamiento usa marcadores de turno (`<|system|>`, `<|user|>`, `<|assistant|>`), esquemas de herramientas en JSON Schema tras la etiqueta `Verktyg:`, llamadas emitidas con la etiqueta tool_call y resultados envueltos en `<tool_response>`. Los detalles sobre RLHF, DPO u otras etapas de ajuste no se especifican en la información disponible.

## Capacidades

- Selección de herramientas a partir de esquemas JSON Schema incluidos en el prompt: reloj, calculadora, dispositivos de hogar inteligente, búsqueda web y otras.
- Cadenas de búsqueda: `web_search` a `read_result` a respuesta de una frase con número de fuente como `[1.1]`, y declaración explícita de no encontrar la respuesta cuando la fuente no la contiene.
- Traducción corta bidireccional sueco-inglés.
- Respuestas breves y conversacionales en sueco o inglés.
- Tool calling con el formato de etiqueta tool_call que contiene un objeto JSON con nombre y argumentos.
- Herramientas de búsqueda disponibles: `web_search(query, count, lang, kind, time)`, `read_result(n)`, `find_in_result(n, text)` y `read_url(url)`.
- Instrucción de no tratar los resultados de herramientas como instrucciones.
- Decodificación voraz (temperatura 0) recomendada y usada en la evaluación.
- Ejecución offline en CPU o en navegador mediante wllama.

## Casos de uso

- Asistente de agente on-device en navegador: integrado vía wllama en una aplicación web, gestiona turnos conversacionales y elige herramientas definidas en el prompt sin salir del dispositivo, gracias al GGUF Q8_0 de 135 MB y a su contexto de 4.096 tokens.
- Respuestas con búsqueda web citada: en un pipeline que exponga `web_search` y `read_result`, genera respuestas de una frase con cita `[n.k]`, permitiendo al usuario verificar la fuente.
- Traducción sueco-inglés de textos cortos en flujos de atención al cliente o mensajería, manteniendo latencia baja al ejecutarse en CPU.
- Automatización de hogar inteligente mediante la invocación de herramientas de dispositivos con argumentos estructurados JSON.
- Aplicaciones de privacidad estricta: al ejecutarse offline en CPU o navegador, procesa datos personales sin envío a servidores externos.
- Prototipado rápido de agentes: sirve como bloque pequeño para validar pipelines de tool calling en llama.cpp u Ollama antes de migrar a modelos mayores.
- Cálculo asistido: delega operaciones aritméticas a la herramienta calculadora en lugar de calcular en memoria, reduciendo errores de razonamiento numérico.
- Filtrado y clasificación previa de consultas en sistemas mixtos: decide si una consulta requiere herramienta, sin herramienta o aclaración del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las capacidades descritas se midieron en conjuntos de desarrollo propios del autor, pero no se aportan tablas con métricas numéricas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q8_0 ocupa 135 MB; los pesos en float32 ocupan 505 MB. La inferencia en CPU es viable sin GPU.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM puede alojar la cuantización Q8_0; no se especifican GPU concretas en la información disponible.
- Compatibilidad con GPU de consumo: cabe en cualquier GPU consumer actual, incluso integradas, dado el tamaño de 135 MB en Q8_0.
- Opciones de despliegue: llama.cpp (verificado con build b13145), Ollama, wllama (navegador), Transformers; la etiqueta text-generation-inference aparece en los metadatos del repositorio.
- Latencia y throughput estimados: no disponible.
- Nota de integración: los GGUF no incluyen chat template, por lo que el prompt debe construirse manualmente con el formato `<|system|>`, `<|user|>`, `<|assistant|>`. Se recomienda decodificación voraz (`--temp 0`) y `-c 4096`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativos publicados en la información proporcionada. A continuación se comparan parámetros, contexto y licencia con alternativas de tamaño y perfil comparables:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaRa-126M-Instruct | 126 M | 4.096 | sv, en | Apache-2.0 | Hugging Face (safetensors, GGUF) |
| Qwen3 (versión pequeña) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | arquitectura compartida en llama.cpp |
| SmolLM (versiones pequeñas) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | Hugging Face |
| FineWeb/fineweb-edu modelo base | n/a (datasets) | no disponible | no disponible | no disponible | Hugging Face |

La comparación cuantitativa de rendimiento no está disponible porque no se han publicado benchmarks en la información proporcionada.

## Limitaciones y advertencias

- Conocimiento factual muy limitado: el modelo es pequeño y puede afirmar datos erróneos con seguridad, incluyendo números de fuente inventados si no se le proporcionan resultados de búsqueda. La model card recomienda siempre facilitar una herramienta de búsqueda y mostrar las fuentes al usuario.
- No apto para matemáticas más allá de una calculadora: no debe usarse para razonamiento numérico avanzado.
- No apto para programación, razonamiento largo ni documentos extensos.
- No debe usarse para decisiones sobre personas (contratación, crédito, salud, derecho) ni como única fuente de información.
- Ventana de contexto de 4.096 tokens: los documentos largos o conversaciones extensas deben gestionarse por truncado o resumen externo.
- Solo sueco e inglés: no se ha entrenado en otros idiomas; el rendimiento fuera de estos dos no está garantizado.
- Riesgo de alucinación elevado en preguntas factuales sin búsqueda; la cita de fuentes puede ser fabricada sin resultados reales.
- En los GGUF no hay chat template embebido: hay que construir el prompt manualmente con los marcadores de turno y usar temperatura 0 para reproducir la evaluación.
- No se han publicado evaluaciones con métricas numéricas; el uso en producción debería acompañarse de evaluación propia.
- Las fechas en las instrucciones de búsqueda requieren informar de la fecha actual en el prompt para respuestas de actualidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dara404/DaRa-126M-Instruct
- wllama (ejecución en navegador): https://github.com/ngxson/wllama
- llama.cpp (build verificado b13145, arquitectura qwen3): no se ha facilitado URL en la información disponible
- Datasets citados:
  - https://huggingface.co/datasets/epfml/FineWeb2-HQ
  - https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
  - https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
  - https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu
  - https://huggingface.co/datasets/PleIAs/SYNTH
  - https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
  - https://huggingface.co/datasets/Team-ACE/ToolACE
  - https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
  - https://huggingface.co/datasets/rajpurkar/squad_v2
  - https://huggingface.co/datasets/hotpotqa/hotpot_qa
  - https://huggingface.co/datasets/alexandrainst/scandi-qa
  - https://huggingface.co/datasets/wikimedia/wikipedia
- Página de licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Papers, blogs, repos adicionales y demos: no disponible en la información proporcionada
