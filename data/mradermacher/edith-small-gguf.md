# mradermacher/EDITH-Small-GGUF

## Resumen

EDITH-Small-GGUF es la versión cuantizada en formato GGUF del modelo EDITH-Small, desarrollado originalmente por prabindersinghh y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 596 millones de parámetros (unos 0,6 B), diseñado específicamente para function calling, uso de herramientas y acciones en dispositivos móviles, con un enfoque claro hacia asistentes de voz y escenarios on-device como auriculares inteligentes (el tag "airpods" es explícito en la model card).

El modelo está pensado para ejecutarse en entornos con recursos limitados, como teléfonos móviles o dispositivos embebidos, donde no es viable desplegar modelos de mayor tamaño. La cuantización a GGUF permite reducir el peso del modelo hasta unos 0,4-0,5 GB en cuantizaciones de 4 bits, lo que lo hace viable en hardware de consumo e incluso en dispositivos con poca memoria.

La relevancia de esta ficha radica en que EDITH-Small-GGUF es un ejemplo de modelo pequeño especializado en tool use y function calling, una categoría en crecimiento para asistentes personales y automatización de acciones. Su licencia Apache 2.0 facilita el uso comercial y la integración en productos. Sin embargo, la información pública disponible es muy escasa: no se detallan datos de entrenamiento, benchmarks ni arquitectura interna más allá de lo inferible de los tags.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (probablemente transformer decoder-only, no confirmado) |
| Parametros totales | 596.049.920 (~0,6 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base EDITH-Small. Por el número de parámetros (596 M) y la librería declarada (transformers), se trata presumiblemente de un transformer decoder-only de pequeña escala, pero la model card no confirma esta arquitectura ni detalla capas, dimensiones ocultas o mecanismo de atención.

Tampoco se han publicado datos sobre el proceso de entrenamiento: no se indica el número de tokens utilizados, la composición del dataset, si hubo fases de RLHF, DPO o fine-tuning supervisado, ni si se emplearon técnicas de destilación. Los tags del modelo (function-calling, tool-use, on-device, mobile-actions, voice-assistant, airpods) sugieren un entrenamiento orientado a tareas de invocación de herramientas y acciones en dispositivos, pero no hay documentación técnica que lo respalde. La cuantización realizada por mradermacher es estática (quantize_version 2, output_tensor_quantised 1, convert_type hf), sin cuantizaciones ponderadas/imatrix disponibles según la model card.

## Capacidades

- Generación de texto conversacional en inglés.
- Function calling y tool use: el modelo está etiquetado explícitamente para invocar funciones y herramientas externas.
- Acciones en dispositivos móviles (mobile-actions): orientado a ejecutar comandos y acciones en teléfonos u otros dispositivos.
- Asistente de voz: diseñado para integrarse en flujos de asistente por voz, incluyendo auriculares (airpods).
- Ejecución on-device: pensado para correr localmente en dispositivos con recursos limitados.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistente de voz en auriculares inteligentes: el modelo puede procesar comandos de voz transcritos y mapearlos a acciones concretas (reproducir música, enviar mensajes, ajustar ajustes) gracias a su entrenamiento en mobile-actions y su tamaño reducido, que permite ejecución local sin depender de la nube.
- Automatización de acciones en el móvil: integrado en una app Android o iOS, el modelo puede interpretar instrucciones en lenguaje natural y emitir llamadas a funciones del sistema (crear alarmas, consultar el calendario, abrir apps) mediante function calling.
- Agente de soporte en dispositivos embebidos: en routers, asistentes domésticos o wearables con poca memoria, el modelo puede gestionar interacciones conversacionales simples y ejecutar comandos predefinidos.
- Prototipado rápido de pipelines de tool calling: al ser un modelo de 0,6 B en GGUF, permite validar arquitecturas de agentes y esquemas de funciones en local antes de escalar a modelos mayores.
- Procesamiento de lenguaje natural en el borde (edge NLP): clasificación de intenciones, extracción de entidades y generación de respuestas cortas en entornos sin conectividad.
- Educación y demos de IA on-device: útil para talleres y demostraciones de despliegue de modelos pequeños con llama.cpp u Ollama en portátiles y Raspberry Pi.
- Filtrado y enrutamiento de comandos: como primera etapa en un sistema multi-modelo, el modelo puede decidir si una petición requiere una herramienta o puede resolverse con texto, reduciendo la carga sobre modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en cuantizaciones Q2_K a Q4_K_M; 0,6-0,7 GB en Q6_K y Q8_0; 1,3 GB en f16.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; no requiere A100 ni H100. Funciona en GPUs integradas y en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en GPUs integradas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. La model card menciona endpoints_compatible y la librería transformers para el modelo base.
- Latencia y throughput estimados: no disponibles. Por el tamaño (0,6 B), se espera una latencia baja en CPU y muy baja en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría. A continuación se indican alternativas plausibles por tamaño y orientación, con los datos públicamente conocidos, señalando que no se han publicado comparaciones directas con EDITH-Small.

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| EDITH-Small-GGUF | ~0,6 B | no disponible | function calling / on-device | apache-2.0 |
| Qwen2.5-0.5B-Instruct | ~0,5 B | 32 K (versión base) | instruct generalista | apache-2.0 |
| SmolLM2-360M-Instruct | ~0,36 B | 8 K | instruct generalista | apache-2.0 |
| TinyLlama-1.1B-Chat | ~1,1 B | 2 K | chat generalista | apache-2.0 |

La comparación directa de rendimiento no está disponible; los modelos citados son alternativas de tamaño similar, pero no se han publicado benchmarks que permitan situar a EDITH-Small frente a ellos.

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte de inglés; su uso en castellano u otros idiomas no está garantizado y probablemente degrade la calidad.
- Contexto: se desconoce la longitud de contexto soportada, lo que impide planificar conversaciones multi-turno largas con seguridad.
- Alucinación: al ser un modelo pequeño (0,6 B), la probabilidad de generar información incorrecta o inventar argumentos en llamadas a funciones es elevada; requiere validación y esquemas estrictos de function calling.
- Sesgos: no se ha publicado información sobre sesgos conocidos ni sobre el dataset de entrenamiento, lo que dificulta evaluar riesgos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base (prabindersinghh/EDITH-Small) por si hubiera restricciones adicionales no reflejadas.
- Producción: la ausencia de benchmarks, documentación de entrenamiento y pruebas de robustez hace desaconsejable su uso en producción sin una evaluación propia exhaustiva.
- Cuantizaciones: las cuantizaciones de 2 y 3 bits pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/EDITH-Small-GGUF
- Modelo base: https://huggingface.co/prabindersinghh/EDITH-Small
- Página de overview del autor de cuantizaciones: https://hf.tst.eu/model#EDITH-Small-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
