# ggufvault/Fara1.5-9B-GGUF

## Resumen
Fara1.5-9B-GGUF es la conversión a formato GGUF del modelo multimodal microsoft/Fara1.5-9B, realizada por el usuario ggufvault con llama.cpp. El modelo base es un vision-language de la familia Fara1.5 de Microsoft, orientado a computer-use y automatización de agentes web, con 9,41B de parámetros según la model card y 8.953.803.264 parámetros de pesos completos según los metadatos del Hub. El catálogo upstream se sitúa en la línea Qwen3.5 (arquitectura declarada como Qwen3_5ForConditionalGeneration), lo que le aporta la plantilla de chat ChatML con soporte de modo de razonamiento y de llamadas a herramientas.

El repositorio distribuye cuantizaciones estáticas K-Quant (Q6_K, Q5_K_M y Q4_K_M) junto con el proyector multimodal mmproj, pensadas para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La relevancia práctica está en que permite desplegar en hardware de consumo un agente que interpreta capturas de pantalla y texto para operar interfaces web y aplicaciones, sin depender de APIs propietarias.

La licencia MIT del modelo base facilita el uso comercial, pero el soporte de idiomas declarado se limita al inglés, y las cifras de rendimiento publicadas solo cubren tareas de navegación web, no benchmarks generales de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal; capacidades SSM/híbridas no confirmadas en la información disponible) |
| Parametros totales | 9,41B según la model card; 8.953.803.264 parámetros de pesos completos según metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF estáticos: Q6_K, Q5_K_M, Q4_K_M (la comparativa interna menciona además Q8_0); cuantizaciones ponderadas iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M, etc.) en el repositorio separado ggufvault/Fara1.5-9B-i1-GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (incluye proyector multimodal mmproj para visión) |
| Pipeline | image-text-to-text |
| Plantilla de chat | ChatML (Qwen, compatible con razonamiento y con llamadas a herramientas) |
| Tamaño del repositorio | 22,0 GB |
| Fecha de creación / actualización | 2026-12-28 / 2026-12-29 |

## Arquitectura y entrenamiento
El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, una familia de transformers multimodales que procesan entrada de texto e imagen y generan texto. La plantilla de chat incluida en el GGUF permite imágenes y vídeos en mensajes de usuario y asistente, pero no en mensajes de sistema, y expone marcadores de visión (vision_start, image_pad, vision_end) junto con la plantilla ChatML de Qwen. Los archivos mmproj separados corresponden al codificador visual necesario para la inferencia multimodal en llama.cpp y compatibles.

Esta conversión no ha realizado entrenamiento adicional: los pesos proceden directamente de microsoft/Fara1.5-9B. La calibración para las cuantizaciones K-Quant usa el corpus bartowski_v6 (GGUFVault v6 Hybrid), con composición declarada de Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, es decir, una mezcla estratificada de chat multiturno, llamadas a herramientas, razonamiento matemático y código. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento del modelo base ni sobre etapas de RLHF o DPO.

## Capacidades
- Generación de texto multimodal: entrada de imagen (capturas de pantalla, imágenes de interfaz) y texto, con salida de texto.
- Seguimiento de instrucciones conversacionales mediante plantilla ChatML, con soporte de modo de razonamiento (etiquetas think).
- Llamadas a herramientas y funciones en el formato tool_call con argumentos JSON, según la plantilla documentada.
- Uso como agente de ordenador (computer-use / CUA) y agente web: la familia Fara1.5 está orientada a operar navegador e interfaces gráficas.
- Automatización de navegador con flujos de varios pasos.
- Generación de código y razonamiento matemático indirectamente favorecidos por el corpus de calibración, aunque no hay evaluación publicada del modelo cuantizado en esas tareas.
- Capacidades multilingües limitadas: la model card declara únicamente inglés.

## Casos de uso
- Automatización de pruebas en navegador: el modelo observa capturas de la interfaz y emite las acciones siguientes; su diseño CUA y su soporte de tool calling encajan en pipelines de QA end-to-end donde cada paso se ejecuta como una llamada a la herramienta de control del navegador.
- Agentes de compra o reserva en portales web: dado que la familia Fara1.5 obtiene 86,6 en WebVoyager, puede emplearse para completar tareas de navegación realistas en entornos controlados, con supervisión humana.
- Rellenado de formularios por voz o texto: el modelo traduce la intención del usuario en secuencias de clic y teclado sobre la interfaz, útil en intranets internas donde no existen APIs.
- Operador local de escritorio: desplegado con Ollama o llama.cpp y el mmproj, permite construir un asistente que lee la pantalla del usuario y propone o ejecuta acciones sin enviar capturas a la nube, ventaja práctica si el entorno es sensible.
- Extracción estructurada sobre imágenes: a partir de capturas de facturas, paneles o tablas, el modelo puede devolver JSON mediante llamadas a herramientas, cubriendo pequeñas integraciones de documentación visual.
- Chat técnico con base de código: la plantilla ChatML y el soporte de funciones permiten conectar herramientas de búsqueda o lectura de archivos, y el inglés como único idioma declarado lo hace adecuado para equipos que trabajan en ese idioma.
- Evaluación de flujos de agente en entornos de laboratorio: por su tamaño (~9B), puede servir como referencia abierta en comparaciones de agentes web frente a modelos más grandes, con la precisión de WebTailBench (32,3) como línea base.

## Benchmarks y rendimiento
Las cifras corresponden al modelo base microsoft/Fara1.5-9B antes de la cuantización, copiadas de su model card. No hay datos publicados del modelo cuantizado en esta información.

| Modelo | WebVoyager | Online-Mind2Web | WebTailBench |
|---|---:|---:|---:|
| Fara1.5-4B | 80,8 | 57,3 | 27,4 |
| Fara1.5-9B | 86,6 | 63,4 | 32,3 |
| Fara1.5-27B | 89,3 | 72,3 | 40,2 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 8–9 GB en Q6_K, 7–7,5 GB en Q5_K_M y 6–6,5 GB en Q4_K_M para los 9,41B de parámetros, más memoria adicional para el contexto y el proyector visual mmproj (estimaciones orientativas; no facilitadas por el autor). La suma de los archivos del repositorio asciende a 22,0 GB porque incluye varias cuantizaciones y los proyectores.
- GPU recomendadas: para uso cómodo, RTX 4080/4090 (16–24 GB) o GPU de centro de datos como A100, H100 o L40S. En 12 GB la Q6_K puede no caber junto con un contexto amplio; Q4_K_M es la opción más segura.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores con Q4_K_M, y en sistemas Apple Silicon con al menos 16 GB de memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el repositorio también está marcado como compatible con endpoints y con la librería transformers. Requiere cargar el archivo mmproj para las capacidades de visión.
- Latencia y throughput: no disponibles en la información proporcionada; dependen de la cuantización, el backend y el soporte de aceleración (CUDA, Metal, Vulkan).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento web | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Fara1.5-9B-GGUF (este) | 9,41B (8,95B en metadatos) | No disponible | WebVoyager 86,6; Online-Mind2Web 63,4; WebTailBench 32,3 (base) | MIT | GGUF en Hugging Face y en repositorio i1 separado |
| Fara1.5-4B | ~4B | No disponible | 80,8 / 57,3 / 27,4 | No disponible | Familia Fara1.5 de Microsoft |
| Fara1.5-27B | ~27B | No disponible | 89,3 / 72,3 / 40,2 | No disponible | Familia Fara1.5 de Microsoft |

Como alternativa cabe citar las cuantizaciones ponderadas iMatrix del mismo modelo (ggufvault/Fara1.5-9B-i1-GGUF), que ofrecen IQ4_NL, IQ4_XS e IQ3_M para reducir tamaño a costa de mayor complejidad de calibración. No se dispone en la información proporcionada de comparativas con modelos equivalentes de otros autores para tareas de computer-use.

## Limitaciones y advertencias
- Sesgos conocidos: no hay documentación de sesgos en la información disponible; el modelo se limita al inglés, por lo que no está verificado su comportamiento en castellano.
- Alucinación: como modelo de visión aplicado a interfaces, puede interpretar mal elementos, iconos o textos pequeños y proponer acciones incorrectas; en computer-use se recomienda validación por paso y mecanismos de reversión.
- Resolución y codificación de imágenes: la plantilla del tokenizador solo permite imágenes en mensajes de usuario y asistente, no en el mensaje de sistema, y exige usar el proyector mmproj adecuado.
- Contexto: la longitud máxima de contexto no está documentada; planificar ventanas conservadoras en aplicaciones de agente con muchas capturas.
- Licencia: MIT para el modelo base y los GGUF; conservar los avisos de Microsoft y de ggufvault al redistribuir.
- Cuantización: las cuantizaciones Q4_K_M y Q5_K_M degradan ligeramente la precisión frente al modelo base; las cifras de benchmarks corresponden al modelo sin cuantizar y no deben trasladarse sin verificación.
- Corpus de calibración: los datos usados para K-Quant no coinciden con el idioma ni con el dominio (agente web visual) del modelo base, lo que puede afectar a tareas específicas de visión; no hay evaluación del cuantizado.
- Runtime: requiere una versión de llama.cpp compatible con la arquitectura Qwen3_5ForConditionalGeneration y con el manejo de mmproj; en Ollama y LM Studio debe comprobarse el soporte de visión para este formato.

## Enlaces
- Hugging Face (cuantizaciones GGUF): https://huggingface.co/ggufvault/Fara1.5-9B-GGUF
- Modelo base: https://huggingface.co/microsoft/Fara1.5-9B
- Línea upstream declarada: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio iMatrix iQuants: https://huggingface.co/ggufvault/Fara1.5-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- WebVoyager: https://github.com/MinorJerry/WebVoyager
- Online-Mind2Web: https://huggingface.co/datasets/osunlp/Online-Mind2Web
- WebTailBench: https://huggingface.co/datasets/microsoft/WebTailBench
- Datasets del corpus de calibración: https://huggingface.co/datasets/teknium/OpenHermes-2.5, https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
