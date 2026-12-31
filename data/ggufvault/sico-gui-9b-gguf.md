# ggufvault/Sico-GUI-9B-GGUF

## Resumen

Sico-GUI-9B-GGUF es la edición cuantizada en formato GGUF de microsoft/Sico-GUI-9B, un modelo de visión-lenguaje de 8.953.803.264 parámetros (9,41B según la model card) orientado a la automatización de interfaces gráficas: agentes de GUI, agentes móviles y computer-use. La publicación la mantiene el usuario ggufvault y se distribuye bajo licencia MIT, con ficheros estáticos K-quant pensados para ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base deriva de la línea Qwen/Qwen3.5-9B y emplea la arquitectura Qwen3_5ForConditionalGeneration, con soporte multimodal (texto e imagen, más marcadores para vídeo en la plantilla de chat) y pipeline image-text-to-text. Su interés actual radica en que permite desplegar localmente un agente capaz de interpretar capturas de pantalla y emitir acciones sobre la interfaz sin depender de API en la nube, con cuatro niveles de cuantización que cubren desde GPUs de consumo hasta estaciones con VRAM amplia.

El repositorio, actualizado el 29 de diciembre de 2026 y con 3191 descargas, incluye plantilla de chat ChatML con soporte de modo thinking y de tool calling, copiada del modelo base. Los datos disponibles no detallan el número de tokens de entrenamiento ni la longitud de contexto del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, visión-lenguaje) |
| Parámetros totales | 8.953.803.264 (model card: 9,41B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estáticos); iQuants ponderados (IQ4_NL, IQ4_XS, IQ3_M, etc.) en el repo hermano ggufvault/Sico-GUI-9B-i1-GGUF |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (con mmproj para la torre de visión) |
| Librería | transformers |
| Tamaño del repositorio | 32,0 GB |
| Plantilla de chat | ChatML (Qwen / thinking-ready), plantilla Jinja2 de 7756 caracteres, lista para --jinja |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Modelo base | microsoft/Sico-GUI-9B (relación: quantized) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, una familia transformer multimodal del linaje Qwen3.5-9B adaptada por Microsoft a tareas de interacción con interfaces gráficas. La plantilla Jinja2 incrustada en el GGUF gestiona contenido mixto de texto, imagen y vídeo mediante marcadores de visión (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`), lo que confirma el pipeline image-text-to-text y la inclusión de una torre de visión proyectada al espacio del modelo de lenguaje (fichero mmproj en formato GGUF). No se dispone de datos sobre el número de capas, dimensión de atención, tipo de atención o longitud de contexto máximo.

Sobre el entrenamiento del modelo base, la model card únicamente publica curvas de tasa de éxito en AndroidWorld por ronda de entrenamiento y una tabla comparativa que muestra cómo la adaptación Sico-GUI incrementa el rendimiento de la base Qwen3.5: de 45,4 a 61,5 en el caso de 9B (delta de +16,1). No se indican volúmenes de tokens, composición del dataset de preentrenamiento ni si se emplearon RLHF, DPO u otras técnicas de alineación.

La cuantización la realiza ggufvault mediante conversión estática K-Quant con llama.cpp sobre el corpus de calibración bartowski_v6, descrito como mezcla híbrida de chat, herramientas, código y cadena de pensamiento (Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca). Este corpus de calibración es una decisión del cuantizador y no del autor original.

## Capacidades

- Comprensión de imagen y texto: entrada multimodal orientada a capturas de pantalla de interfaces, con soporte de marcadores de vídeo en la plantilla de chat.
- Automatización de GUI: etiquetado como gui-agent, mobile-agent, android y computer-use; el modelo base reporta 61,5 de tasa de éxito en AndroidWorld.
- Generación de texto conversacional multi-turno con plantilla ChatML.
- Tool calling / function calling: la model card documenta un formato explícito de bloque `<tool_call>` con argumentos JSON y sección `# Tools`.
- Modo thinking: la plantilla se describe como «thinking-ready», con etiquetas think en la plantilla de conversación.
- Razonamiento y matemáticas: el corpus de calibración incluye gsm8k y cadena de pensamiento, aunque no hay benchmarks del cuantizado que lo confirmen.
- Código: el corpus de calibración incluye instrucciones de Python, sin métricas publicadas.
- Multilingüe: limitado a inglés según el campo language del repositorio.

## Casos de uso

- Agentes de automatización de Android: el modelo puede recibir capturas de pantalla sucesivas y decidir toques, deslizamientos o introducción de texto; su tasa de éxito de 61,5 en AndroidWorld en el modelo base lo sitúa como candidato para pilotos de automatización de pruebas de aplicaciones móviles.
- Pruebas end-to-end de aplicaciones móviles en CI: integrado vía llama.cpp u Ollama en un pipeline, el agente puede recorrer flujos de la app a partir de capturas y emitir acciones, reduciendo la dependencia de scripts de UI frágiles.
- Automatización de escritorio y computer-use en local: al ejecutarse con GGUF y mmproj en una estación de trabajo, permite controlar aplicaciones de escritorio sin enviar capturas de pantalla a servicios externos, algo relevante en entornos con datos sensibles.
- Asistente de soporte con guiado visual: el modelo puede interpretar una captura del usuario e indicar los pasos concretos en la interfaz, usando tool calling para invocar funciones auxiliares (abrir URL, consultar estado).
- Evaluación e investigación de agentes de GUI: las cuatro cuantizaciones permiten comparar el impacto de la compresión (Q8_0 frente a Q4_K_M) en la tasa de éxito de tareas, un experimento habitual en investigación sobre agentes multimodales.
- Prototipado de agentes multi-paso con razonamiento: la combinación de plantilla thinking-ready y bloque de tool calls permite construir bucles de observación-razonamiento-acción con historial conversacional en aplicaciones de escritorio.
- Despliegue en entornos sin GPU de gama alta: la variante Q4_K_M hace viable la inferencia en GPU de consumo, lo que facilita demostraciones y desarrollo local de agentes de interfaz.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden al modelo base (microsoft/Sico-GUI-9B) antes de la cuantización, medidos como tasa de éxito en AndroidWorld por ronda de entrenamiento:

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado resultados de benchmarks del modelo cuantizado en la información disponible, ni cifras de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar caché KV ni activaciones): en torno a 10 GB para Q8_0, 7,5-8 GB para Q6_K, 6-6,5 GB para Q5_K_M y 5-5,5 GB para Q4_K_M, más el coste del proyector mmproj y de la caché KV, que depende de una longitud de contexto no publicada.
- GPU recomendadas: A100 40/80 GB o H100 para servidores con contexto largo y concurrencia; RTX 4090 (24 GB) o RTX A6000 para Q8_0 con margen amplio; RTX 3090/4080 (16-24 GB) para Q6_K y Q5_K_M.
- GPU de consumo: Q4_K_M y Q5_K_M caben en tarjetas de 8-12 GB (RTX 3060 12 GB, RTX 4070), aunque con ventanas de contexto reducidas; Q6_K y Q8_0 requieren 12-16 GB o descarga parcial a RAM.
- Despliegue: llama.cpp (con fichero mmproj para la parte de visión), Ollama, LM Studio, Jan y Open WebUI; el repositorio se marca como endpoints_compatible y la plantilla es compatible con --jinja.
- Latencia y throughput: no disponibles; no se han publicado mediciones del cuantizado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-9B-GGUF (este repo) | 8,95B (9,41B según model card) | no disponible | 61,5 en AndroidWorld (modelo base) | MIT | GGUF en Hugging Face (3200+ descargas) |
| microsoft/Sico-GUI-9B | 9,41B | no disponible | 61,5 en AndroidWorld | MIT | Pesos originales en Hugging Face |
| microsoft/Sico-GUI-4B | no disponible | no disponible | 54,3 en AndroidWorld | MIT | Pesos originales en Hugging Face |
| Qwen/Qwen3.5-9B | 9B (familia) | no disponible | 45,4 en AndroidWorld (base de la línea Sico-GUI) | no disponible en la información proporcionada | Pesos originales en Hugging Face |
| ggufvault/Sico-GUI-9B-i1-GGUF | 9,41B | no disponible | no disponible | MIT | GGUF con iQuants ponderados |

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgos en la model card. Al entrenarse para interfaces y con datos en inglés, el comportamiento en aplicaciones localizadas en otros idiomas o con flujos culturalmente distintos no está evaluado.
- Alucinación: en tareas de agentes de GUI, un error de percepción sobre la captura puede traducirse en acciones incorrectas sobre el dispositivo o la aplicación; los datos de éxito de 61,5 en AndroidWorld implican que aproximadamente un 38,5 % de las tareas fallan.
- Contexto e idioma: la longitud de contexto no está publicada y el modelo solo declara inglés; no hay garantías de rendimiento multilingüe.
- Cuantización: las variantes K-quant pierden precisión respecto a los pesos originales y no se han publicado evaluaciones del impacto de la cuantización en la tasa de éxito del agente. La calibración se hizo con un corpus genérico (bartowski_v6) y no específico de capturas de GUI o de acciones de interfaz, lo que puede penalizar más de lo habitual a las cuantizaciones bajas.
- Licencia: MIT, permisiva para uso comercial, pero hereda cualquier condición de la línea Qwen3.5 subyacente que no se detalla en los datos disponibles; conviene verificar la licencia del modelo base antes de producción.
- Riesgo de ejecución: como agente computer-use, las acciones emitidas por el modelo deben pasar por una capa de validación y permisos; no debe conectarse directamente a un dispositivo o escritorio sin supervisión.
- Formato: la integración de visión depende de usar el fichero mmproj y una versión de llama.cpp/Ollama con soporte multimodal; los clientes sin soporte de mmproj degradarán a uso solo texto.
- Repositorio con 0 likes y autor no oficial (ggufvault): no es una publicación del autor original del modelo, aunque la licencia MIT lo permite.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Sico-GUI-9B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Variante con iQuants: https://huggingface.co/ggufvault/Sico-GUI-9B-i1-GGUF
- Linaje superior Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Curva de éxito en AndroidWorld por ronda (imagen del modelo base): https://huggingface.co/microsoft/Sico-GUI-9B/resolve/main/assets/tsr_loop1_7.png
