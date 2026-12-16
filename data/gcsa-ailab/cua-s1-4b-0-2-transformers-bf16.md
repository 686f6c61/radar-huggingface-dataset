# GCSA-AiLab/cua-s1-4b-0.2-Transformers-BF16

## Resumen

Cua-S1 4B 0.2 · Transformers BF16 es una redistribución en precisión completa (BF16) del modelo multimodal Cua-S1 4B 0.2, publicado por GCSA-AiLab a partir del trabajo original de cua-ai. Está construido sobre Qwen3.5-4B e incorpora un adaptador LoRA multimodal ya fusionado en los pesos, de modo que puede cargarse directamente en Transformers sin necesidad de gestionar adaptadores separados. Su especialidad es el uso de ordenador (computer-use): dado un objetivo de tarea, una captura de pantalla y un conjunto de acciones candidatas, el modelo selecciona el siguiente control o acción a ejecutar.

La arquitectura combina un modelo de lenguaje de 4B parámetros con 32 capas y un codificador de visión de 24 capas, con aproximadamente 4.539 millones de parámetros totales según los metadatos del Hub. El contexto nativo del modelo base es de 262.144 tokens, ampliable hasta 1.010.000 con YaRN, aunque Cua no ha publicado un límite probado específico para la tarea de control de interfaz. La licencia es Apache 2.0, lo que facilita su integración en productos comerciales.

Su relevancia radica en que empaqueta en un único repositorio de 9,1 GB (8,483 GiB de ficheros) un agente visual especializado en automatización de interfaces, con pesos en safetensors BF16 y compatibilidad con el pipeline `image-text-to-text` de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5-4B (32 capas de lenguaje, 24 capas de codificador de visión) con LoRA multimodal fusionado (rango 16) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.010.000 con YaRN (límite específico de Cua no publicado) |
| Tipos de cuantizacion | BF16 en este repositorio; existen builds GGUF (Q4_K_M, Q6_K, Q8_0) y MLX en el archivo de GCSA-AiLab |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, tres shards con índice), tokenizer y processor incluidos |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal con un backbone de lenguaje de 4B parámetros y 32 capas y un codificador de visión de 24 capas. Sobre esa base, Cua entrenó dos adaptadores LoRA separados, uno de texto y otro multimodal; GCSA ha fusionado el adaptador multimodal (rango 16) directamente en los pesos del modelo base, por lo que el resultado es un checkpoint autocontenido que no requiere cargar un adaptador externo.

La tarea para la que se entrenó es la selección de la siguiente acción en un entorno de interfaz gráfica: la entrada es la descripción de la tarea, una captura de pantalla y una lista de acciones o controles candidatos, y la salida es el identificador del control o acción elegido. La aplicación anfitriona numera los controles, ejecuta el clic y devuelve una captura nueva, de modo que el modelo opera en un bucle de un paso por turno. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Selección de acciones de interfaz: dado un objetivo, una captura de pantalla y candidatos numerados, devuelve el número o identificador del control a pulsar.
- Comprensión de imagen y texto combinados (pipeline `image-text-to-text`).
- Razonamiento de un paso orientado a tareas de automatización de escritorio o web, con el bucle de refresco de capturas gestionado por la aplicación anfitriona.
- Conversación multimodal básica, según la etiqueta `conversational` del repositorio.
- No se documenta soporte de tool calling, function calling, agentes multi-paso autónomos, modo de razonamiento extendido ni capacidades de audio.

## Casos de uso

- Automatización de pruebas de interfaz: el modelo recibe la captura de la pantalla bajo prueba y la lista de controles candidatos, y devuelve el control a pulsar en cada paso de un guion de prueba, reduciendo la dependencia de selectores frágiles por DOM o coordenadas fijas.
- Asistentes de escritorio guiados: una aplicación de escritorio integra el modelo para resolver instrucciones del tipo "cambia la vista del calendario a semana", numerando los controles visibles y ejecutando la acción devuelta.
- RPA de bajo código: plataformas de automatización de procesos pueden usar el modelo como planificador de clic sobre capturas, con refresco de candidatos tras cada cambio de interfaz.
- Accesibilidad: herramientas que asisten a usuarios con dificultades motoras pueden traducir una orden en lenguaje natural y una captura en el control concreto a activar.
- Soporte remoto automatizado: un sistema de diagnóstico puede recorrer menús y paneles de configuración seleccionando controles a partir de capturas, siempre que el anfitrión valide cada acción.
- Agentes de navegador con bucle controlado: integrado en un orquestador que numera los elementos interactivos de la página y reenvía una captura tras cada navegación, el modelo elige el siguiente elemento a pulsar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las únicas comprobaciones documentadas son de tipo funcional: los builds GGUF Q4_K_M, Q6_K y Q8_0 identificaron un rectángulo verde en CPU, y los tres builds MLX recargaron correctamente en CPU. No se cubrieron la inferencia en Apple Metal, benchmarks de computer-use ni cambios de calidad tras la cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 9-10 GB solo para pesos (4.539 millones de parámetros a 2 bytes), más la caché KV y las activaciones del codificador de visión; el consumo real depende del runtime y de la longitud de contexto.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con contexto largo; RTX 4090 (24 GB) o RTX A6000 (48 GB) para inferencia BF16 con margen.
- GPU de consumo: cabe en tarjetas de 16 GB o más en BF16 con contexto moderado; para 8-12 GB es necesario recurrir a builds GGUF cuantizados (Q4_K_M, Q6_K, Q8_0) o MLX en Apple Silicon.
- Opciones de despliegue: Transformers con soporte integrado de `qwen3_5` y Accelerate (`AutoModelForImageTextToText` y `AutoProcessor`); builds GGUF para llama.cpp u Ollama; builds MLX para Apple Silicon; no se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cua-S1 4B 0.2 (este) | 4.539 M | 262.144 nativos (1.010.000 con YaRN) | Computer-use multimodal | Apache 2.0 | Hugging Face, BF16/GGUF/MLX |
| Qwen3.5-4B (base) | ~4B | 262.144 nativos (1.010.000 con YaRN) | LLM/VLM generalista | Apache 2.0 | Hugging Face |
| cua-ai/cua-s1-4b-0.2 (original) | ~4B | No publicado para la tarea | Computer-use multimodal | Apache 2.0 | Hugging Face con adaptador LoRA separado |

La comparativa con otros modelos especializados en computer-use queda como no disponible, ya que no se han proporcionado datos de alternativas de esa categoría.

## Limitaciones y advertencias

- El modelo está diseñado para elegir entre acciones candidatas ya numeradas por la aplicación anfitriona; no genera coordenadas ni ejecuta clics por sí mismo.
- Los candidatos deben refrescarse cada vez que cambia la interfaz; usar listas obsoletas degrada la selección.
- No hay resultados publicados de benchmarks de computer-use ni de tasas de rechazo, por lo que el rendimiento real en producción no está cuantificado.
- Las comprobaciones de cuantización solo verificaron la identificación de un rectángulo verde en CPU; no se evaluó la calidad tras cuantizar ni la inferencia en Apple Metal.
- El límite de contexto probado específicamente para la tarea de Cua no está publicado; el rango de 262.144 a 1.010.000 tokens corresponde al modelo base.
- Los idiomas soportados no están documentados.
- Riesgo de alucinación en la selección de controles cuando la captura es ambigua o los candidatos están mal numerados; conviene validar cada acción en el anfitrión.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no se documentan sesgos específicos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-Transformers-BF16
- Model card original: https://huggingface.co/cua-ai/cua-s1-4b-0.2
- Configuración del adaptador original: https://huggingface.co/cua-ai/cua-s1-4b-0.2/blob/main/multimodal/adapter_config.json
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Configuración del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/config.json
- Archivo GGUF/MLX: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive/blob/main/docs/en.md
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-Transformers-BF16/blob/main/docs/en.md
- Licencia: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-Transformers-BF16/blob/main/LICENSE
