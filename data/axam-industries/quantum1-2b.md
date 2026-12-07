# Axam-industries/Quantum1-2B

## Resumen

Quantum1-2B es un modelo de lenguaje de texto ligero derivado de Qwen/Qwen3.5-2B mediante un ajuste LoRA (r=16, alpha=16, BF16) que posteriormente se fusionó y cuantizó a formato GGUF Q4_K_M. Lo desarrolla el usuario Axam-industries y está pensado para ejecución local directa en llama.cpp u Ollama, incluyendo equipos de bajos recursos. El paquete pesa 1,2 GiB en disco y declara 1.881.825.088 parámetros reales en safetensors (1,88B en GGUF con 5,4171 bits por peso).

La propuesta de valor es un modelo "plug-and-play" de solo texto, con plantilla ChatML limpia y sin soporte activo de tool calling por defecto: la model card recomienda bloquear el token de herramienta (ID 248058) mediante logit-bias para evitar disparos accidentales. Hereda la arquitectura híbrida de Qwen3.5 (Hybrid Gated Delta Networks más Sparse Attention) y una ventana de contexto nativa de 262.144 tokens, aunque el autor recomienda operar entre 4.096 y 32.768 tokens en despliegue local.

Es relevante ahora porque demuestra el flujo completo de ajuste LoRA, fusión y cuantización para llevar un modelo de 2B a hardware de consumo, con licencia MIT y soporte declarado de español e inglés. Su utilidad principal es la inferencia de texto a texto en CPU o GPU modesta, no el razonamiento agéntico ni la ingeniería de software compleja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen/Qwen3.5-2B (Hybrid Gated Delta Networks + Sparse Attention) |
| Parametros totales | 1.881.825.088 (1,88B en GGUF) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos; recomendado 4.096–32.768 en local |
| Tipos de cuantizacion | GGUF Q4_K_M (5,4171 BPW) |
| Idiomas soportados | es, en |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M); safetensors como dato de parámetros del modelo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer con arquitectura híbrida de Gated Delta Networks y Sparse Attention según la model card. Sobre esa base se aplicó un ajuste LoRA con rango 16, alpha 16 y precisión BF16, cuyo resultado se fusionó en los pesos y se cuantizó a Q4_K_M para su distribución en GGUF. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset del ajuste ni si hubo fases de RLHF o DPO.

La innovación destacable del paquete es operativa más que arquitectónica: plantilla ChatML limpia (sin bloques de herramientas), archivos de tokenizador y generación incluidos, Modelfile para Ollama y la recomendación de usar `--logit-bias 248058-100` en llama.cpp para bloquear el token de tool call. No se documentan técnicas como decodificación especulativa ni atención lineal adicionales más allá de las heredadas del modelo base.

## Capacidades

- Generación de texto conversacional en español e inglés, con plantilla ChatML.
- Ejecución de solo texto: el GGUF no incluye proyector de visión (mmproj), por lo que no hay capacidades multimodales.
- Sin soporte activo de tool calling ni function calling por defecto; el autor recomienda bloquear el token de herramienta para garantizar salida puramente textual.
- No se documentan capacidades de agentes, razonamiento multi-paso ni modo thinking en la información disponible.
- Adecuado para tareas de texto de complejidad baja a media; el propio autor advierte que el razonamiento de código multi-archivo zero-shot requiere bucles de verificación y ejecución.
- Contexto largo nativo (262.144 tokens) heredado del modelo base, aunque con recomendación de uso práctico entre 4.096 y 32.768 tokens.

## Casos de uso

- Asistentes conversacionales locales en español: el modelo puede mantener diálogos multi-turno con contexto de hasta 32.768 tokens en despliegue recomendado, ejecutándose en CPU con unos 750–950 MiB de RAM para el modelo.
- Prototipado y demos en portátiles sin GPU: con `-ngl 0` y contexto de 4.096 tokens funciona en equipos con 4 GB de RAM, lo que permite validar ideas de producto sin infraestructura dedicada.
- Generación de texto y resúmenes en pipelines por lotes: al ser un GGUF de 1,2 GiB, se puede desplegar un servidor compatible con OpenAI (`llama-server`) y encadenar peticiones de redacción o extracción de información.
- Chatbot de soporte de baja complejidad: para preguntas frecuentes y respuestas guiadas donde no se requiere tool calling, la plantilla limpia y el bloqueo del token de herramienta evitan salidas malformadas.
- Inferencia en el borde (edge): el tamaño reducido y la cuantización Q4_K_M permiten integrarlo en dispositivos con recursos limitados, con latencia baja por el reducido número de parámetros.
- Base para nuevos ajustes LoRA: al estar derivado de Qwen3.5-2B y con licencia MIT, sirve como punto de partida para fine-tuning específico de dominio y posterior cuantización con el mismo flujo documentado.
- Servidor local de pruebas para evaluar prompts y temperaturas: la model card incluye parámetros de muestreo concretos (temp 0,6, top-p 0,95, top-k 20, min-p 0) que facilitan reproducir resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en GPU con `-ngl 99` y KV en q8_0: aproximadamente 1,8–2,2 GB para contexto de 32.768 tokens y 1,4–1,6 GB para 8.192 tokens.
- RAM en CPU: unos 750–950 MiB para el modelo con contexto de 4.096 tokens y 1,0–1,4 GB con 32.768 tokens; el autor indica un mínimo de 4 GB de equipo.
- Almacenamiento: 1,3 GB para el repositorio completo.
- Cabe en GPU de consumo: cualquier tarjeta con 2–4 GB de VRAM libre es suficiente; también funciona íntegramente en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server` con API compatible con OpenAI) y Ollama mediante el Modelfile incluido.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Quantum1-2B | 1,88B | 262.144 nativos (4.096–32.768 recomendado) | MIT | GGUF Q4_K_M | Solo texto, sin tool calling por defecto |
| Qwen/Qwen3.5-2B (base) | ~2B | 262.144 | no disponible en la informacion | safetensors y derivados | Modelo original del que deriva; incluye capacidades de tool calling en su plantilla estándar |
| Alternativas de 2B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- Razonamiento de código multi-archivo zero-shot limitado: el autor advierte que, con 1,88B parámetros, las tareas complejas de ingeniería de software requieren bucles de verificación y ejecución.
- Sin visión: el GGUF no incluye proyector multimodal (mmproj).
- Sin tool calling activo por defecto; es necesario bloquear el token 248058 con logit-bias para evitar salidas de herramienta accidentales.
- Riesgo de alucinación inherente a un modelo de 2B, especialmente en contextos largos más allá de los 32.768 tokens recomendados.
- Idiomas declarados solo español e inglés; no se documenta cobertura de otros idiomas.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-2B, ya que la información disponible no detalla su licencia.
- Modelo con 0 descargas y 1 like en el momento de la consulta: sin validación comunitaria ni benchmarks publicados, por lo que su calidad en producción no está contrastada.
- El contexto nativo de 262.144 tokens no implica buen rendimiento efectivo a esa longitud; el propio autor limita la recomendación a 32.768 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Axam-industries/Quantum1-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
