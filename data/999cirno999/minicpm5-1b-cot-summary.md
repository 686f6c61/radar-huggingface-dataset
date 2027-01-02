# 999Cirno999/MiniCPM5-1B-CoT-Summary

## Resumen

MiniCPM5-1B-CoT-Summary es un modelo de 1.080.632.832 parámetros derivado de openbmb/MiniCPM5-1B-SFT, ajustado por el usuario 999Cirno999 mediante SFT de parámetros completos. Su función no es la conversación general, sino la narración en tiempo real de progreso: recibe la tarea del usuario, la fase actual, el progreso previo y un fragmento textual recién llegado, y decide si debe emitir un aviso de avance en chino y cómo formularlo. El modelo no accede al estado oculto de otros sistemas, sino únicamente a fragmentos de texto ya disponibles y autorizados.

Es relevante porque cubre un nicho poco común: la supervisión en streaming de agentes y procesos de razonamiento, con un contrato de salida estricto de tres acciones (SKIP, STEP y PHASE). Los artefactos publicados incluyen GGUF en cuantización UDQ8 y BF16, además de safetensors, lo que permite ejecutarlo en local con llama.cpp o cargarlo con Transformers.

El entrenamiento se realizó sobre una validación de 2.676 fragmentos etiquetados procedentes de 71 grupos, de los cuales 1.054 son fragmentos reales de agente. Su ámbito es deliberadamente acotado: actualizaciones de estado, no chat general, no ejecución de herramientas y no valoración de si una tarea ha concluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiniCPM5-1B-SFT); detalles internos no disponibles |
| Parametros totales | 1.080.632.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como especificación oficial; la configuración de ejemplo de llama.cpp usa `-c 4096` |
| Tipos de cuantizacion | UDQ8 (1,44 GiB), BF16 GGUF (2,02 GiB) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

Metadatos adicionales del repositorio: tamaño del repo de 9,6 GB, creado el 2026-12-30, actualizado el 2027-01-01, 526 descargas y 2 "likes".

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base openbmb/MiniCPM5-1B-SFT, un transformer denso de aproximadamente 1,08 mil millones de parámetros. Sobre esa base se aplicó un ajuste supervisado (SFT) de parámetros completos para especializarlo en la generación de resúmenes de progreso en streaming. No se documenta en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni la aplicación de técnicas como RLHF o DPO.

La innovación principal es el contrato de salida estructurado, denominado `zh_hybrid` en la model card: el modelo debe elegir entre `[SKIP]` (sin avance sustantivo), una frase de paso que empiece por `我在` (máximo 35 caracteres) o un bloque de dos líneas con un título en negrita de 4 a 12 caracteres seguido de una frase de paso. Un título que empiece por `转折：` señala un cambio sustantivo de enfoque. La evaluación del autor indica que el checkpoint puede funcionar con las etiquetas think desactivadas (`enable_thinking=False`), lo que se traduce en menor latencia y salidas más predecibles. También se documenta el uso de decodificación greedy y la supresión de reenvío de tokens de fin de secuencia.

## Capacidades

- Generación de texto especializada en narración de progreso en chino, con frases de estilo natural y concisas.
- Clasificación implícita en tres acciones: SKIP, STEP y PHASE, siguiendo el contrato de salida definido en la model card.
- Detección de cambios de fase sustantivos, incluidos los marcados como `转折：`, y registro de hitos en secuencias largas.
- Supresión de contenido repetido: el modelo evita repetir lo que ya figura en el progreso previo y evita anunciar avances inexistentes.
- Soporte bilingüe de entrada: los fragmentos de pensamiento pueden venir en inglés mientras la salida se mantiene en chino.
- Compatibilidad con llama.cpp (streaming, `--jinja`, `--reasoning off`) y con Transformers.
- Gestión de estado por sesión mediante un límite documentado de cinco frases recientes, una por línea con prefijo `- `.
- No incluye visión, audio, tool calling ni ejecución de herramientas; el propio autor advierte que no es un chatbot general.

## Casos de uso

- Narración en tiempo real de agentes autónomos: el modelo consume fragmentos del bucle de razonamiento de un agente y emite actualizaciones breves de estado para una interfaz de usuario, filtrando los fragmentos sin avance mediante `[SKIP]`.
- Supervisión de pipelines largos de investigación o recopilación de datos: cuando un agente procesa cientos de documentos, el modelo resume el avance en frases de menos de 35 caracteres y marca cambios de fase con títulos en negrita.
- Integración en interfaces de chat con "indicador de pensamiento": el modelo genera la línea que muestra la interfaz mientras el sistema trabaja, sin exponer el razonamiento bruto del agente ni estados internos.
- Registro operativo para auditoría: al guardar la secuencia de títulos de fase y frases de paso se obtiene una traza legible de lo que hizo un sistema automatizado, útil para revisión posterior.
- Aplicaciones de accesibilidad para usuarios con baja visión o en movilidad: la salida corta y predictible se puede canalizar a voz sintética sin inundar al usuario con texto denso.
- Filtrado de ruido en telemetría de agentes: al clasificar fragmentos repetitivos o vacilaciones como `[SKIP]`, el sistema reduce notablemente el volumen de eventos mostrados en paneles de control.
- Despliegue local en entornos sin conexión: al pesar 1,44 GiB en UDQ8 y ejecutarse con llama.cpp, se puede integrar en portátiles y servidores modestos para prototipado y pruebas.

## Benchmarks y rendimiento

La model card incluye resultados de la versión v3 sobre un conjunto de validación de 2.676 fragmentos etiquetados procedentes de 71 grupos (1.054 fragmentos reales de agente). Las clases de referencia son 416 PHASE, 1.518 STEP, 742 SKIP y 58 pivotes.

| Metrica (UDQ8, v3) | Valor |
|---|---|
| Precision de accion / macro F1 | 70,48 % / 67,12 % |
| Latencia mediana local, primer token / 30 tokens | 49,8 ms / 152,2 ms |
| Aciertos de pivote / falsas alarmas / omisiones | 7 / 10 / 51 |

La model card menciona una tabla comparativa de checkpoints BF16 con modelos como Qwen3-0.6B, pero el contenido de dicha tabla no está completo en la información disponible, por lo que no se reproducen aquí sus cifras. Para el resto de modelos comparados no hay datos disponibles.

## Requisitos de hardware

- VRAM estimada en inferencia: unos 1,6 GB para UDQ8 (1,44 GiB de pesos) y unos 2,3 GB para BF16 GGUF (2,02 GiB de pesos), con margen para la clave-valor según contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el modelo cabe con holgura en RTX 3060, RTX 4060, RTX 4090, A100 o H100. La configuración de referencia usa `-ngl 99` en llama.cpp, por lo que la carga completa de capas en GPU está soportada.
- Caben en tarjetas consumer de gama media y baja, y también en portátiles con GPU integrada de memoria unificada mediante offload parcial.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja --reasoning off --no-webui`), Transformers con `bfloat16`, y cualquier servidor compatible con endpoints tipo OpenAI (el ejemplo del autor usa `/v1/chat/completions`).
- Latencia y throughput documentados: 49,8 ms para el primer token y 152,2 ms para 30 tokens en mediana local con UDQ8. No hay cifras de throughput por batch publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-1B-CoT-Summary | 1.080.632.832 | 4096 en el ejemplo de llama.cpp | Apache 2.0 | safetensors, GGUF | Hugging Face |
| openbmb/MiniCPM5-1B-SFT (base) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3-0.6B (referenciado en la evaluacion) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La model card menciona una comparación con Qwen3-0.6B y otros checkpoints sobre el mismo conjunto de validación, pero sin detalles suficientes para reproducirla. Para alternativas especializadas en "narración de progreso" no hay modelos comparables documentados en la información disponible.

## Limitaciones y advertencias

- El modelo no es un asistente conversacional; no debe usarse como chatbot general ni para ejecutar herramientas.
- Solo emite salidas en chino en el protocolo actual; las entradas pueden ser en inglés, pero la salida esperada está en chino.
- La salida debe pasarse por un parser estructural y un filtro de seguridad antes de mostrarse; el autor advierte de la posibilidad de marcado inesperado y contenido sensible.
- No se garantiza la supresión de contenido supuestamente confidencial que pueda aparecer en el texto de entrada: el filtrado debe hacerse aguas arriba.
- La tarea nunca determina si un trabajo está terminado; el modelo solo informa de progreso.
- Riesgo de alucinación: pese a las reglas de "no repetir" y "no adelantar conclusiones", la precisión de acción es del 70,48 %, por lo que un porcentaje relevante de decisiones será incorrecta, en particular en cambios de fase (58 pivotes de referencia, con 51 omisiones en los resultados reportados en el resumen).
- Licencia Apache 2.0: se permite uso comercial, pero al ser un derivado del checkpoint base conviene revisar las condiciones del modelo original `openbmb/MiniCPM5-1B-SFT`.
- Los bytes y pesos pueden ser sustituidos por nuevas versiones bajo los mismos nombres de archivo; el autor recomienda fijar la revisión al reproducir experimentos.
- El uso de `--reasoning off` y de las etiquetas think desactivadas es importante para la predictibilidad del contrato de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/999Cirno999/MiniCPM5-1B-CoT-Summary
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B-SFT
- GGUF UDQ8: https://huggingface.co/999Cirno999/MiniCPM5-1B-CoT-Summary/resolve/main/MiniCPM5-1B-cot-summary-UDQ8.gguf
- GGUF BF16: https://huggingface.co/999Cirno999/MiniCPM5-1B-CoT-Summary/resolve/main/MiniCPM5-1B-cot-summary-bf16.gguf
- Pesos safetensors: https://huggingface.co/999Cirno999/MiniCPM5-1B-CoT-Summary/resolve/main/model.safetensors
- Referencia de comparación (parcial): https://huggingface.co/999Cirno999/Qwen3-0.6B-CoT- (enlace incompleto en la información disponible)
