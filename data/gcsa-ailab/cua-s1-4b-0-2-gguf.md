# GCSA-AiLab/cua-s1-4b-0.2-GGUF

## Resumen

Cua-S1 4B 0.2 GGUF es una cuantización en formato GGUF del modelo multimodal Cua-S1 4B 0.2, un modelo de visión-lenguaje especializado en computer use (control de interfaces gráficas). Lo publica GCSA-AiLab a partir del modelo original de cua-ai, que a su vez se construye sobre Qwen/Qwen3.5-4B. El modelo recibe como entrada una tarea, una captura de pantalla y un conjunto de acciones candidatas, y devuelve la siguiente acción o control a ejecutar.

La relevancia práctica reside en su tamaño: con 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) y pesos cuantizados desde 2,553 GiB (Q4_K_M sin proyector), puede ejecutarse en hardware de consumo mediante llama.cpp, lo que lo hace apto para agentes de automatización de escritorio y navegador desplegados localmente. La arquitectura combina un modelo de lenguaje Qwen3.5-4B de 32 capas con un codificador de visión de 24 capas, y el adaptador LoRA multimodal (rango 16) ya está fusionado en el modelo base, por lo que no requiere un adaptador separado.

La licencia es Apache 2.0, lo que permite uso comercial. El repositorio es un archivo público que agrupa varias precisiones; conviene descargar únicamente el archivo deseado junto con el proyector de visión F16 compartido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-4B (transformer de lenguaje de 32 capas) con codificador de visión de 24 capas; LoRA multimodal de rango 16 fusionado |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos en el modelo base; hasta 1.010.000 con YaRN. Cua no ha publicado un límite probado propio |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0, BF16 (GGUF); también existen builds MLX en el archivo del autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyector de visión mmproj F16 separado) |

Tamaños de archivo publicados (en GiB):

| Precision | Modelo | Con proyector F16 |
|---|---:|---:|
| Q4_K_M | 2,553 | 3,179 |
| Q6_K | 3,226 | 3,852 |
| Q8_0 | 4,175 | 4,801 |
| BF16 | 7,846 | 8,472 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer de lenguaje de 32 capas, al que se añade un codificador de visión de 24 capas para procesar capturas de pantalla. Cua entrenó adaptadores LoRA separados para texto y para multimodal; GCSA-AiLab fusionó el adaptador multimodal (rango 16) en el modelo base en BF16, de modo que el resultado es un único modelo listo para usar sin adaptador externo. La entrada es una tarea, una captura de pantalla y acciones candidatas; la salida es el control o acción seleccionado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo original se distribuye con un adaptador multimodal cuya configuración está publicada por cua-ai. La conversión a GGUF se realizó desde los archivos originales, con verificación SHA-256 de los shards y del adaptador.

## Capacidades

- Selección de acciones de computer use: dado un objetivo, una captura de pantalla y una lista de controles candidatos, devuelve el número o identificador del control a pulsar.
- Comprensión de imágenes: lectura de capturas de pantalla e interfaces gráficas mediante el codificador de visión de 24 capas.
- Razonamiento multimodal texto-imagen: pipeline image-text-to-text.
- Conversación multi-turno: el modelo está etiquetado como conversational; la aplicación anfitriona numera los controles, ejecuta la acción y reenvía una captura nueva.
- Contexto largo: ventana nativa de 262.144 tokens en el modelo base, ampliable a 1.010.000 con YaRN (límite no validado específicamente para Cua).
- Capacidades multilingües: no disponible (los idiomas no están declarados en los metadatos).
- Tool calling / function calling: no disponible como capacidad declarada; la selección de acciones se realiza mediante la lista de candidatos proporcionada por la aplicación.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Automatización de escritorio local: un agente recibe la captura de pantalla actual y la lista de controles de la ventana activa, y Cua-S1 devuelve el índice del control a pulsar. Al ejecutarse en GGUF con llama.cpp, todo el bucle de control puede correr en una máquina sin GPU dedicada.
- Asistentes de accesibilidad: para usuarios con dificultades motoras, el modelo interpreta la interfaz y sugiere la acción siguiente en forma de número de control, que la aplicación traduce en un clic real.
- Automatización de tareas repetitivas en aplicaciones de escritorio: cambio de vistas (por ejemplo, pasar un calendario de vista mensual a semanal), rellenado de formularios o navegación por menús, donde el modelo elige entre los controles candidatos en cada paso.
- Pruebas de interfaz guiadas por lenguaje natural: un pipeline de QA describe la tarea en texto y el modelo selecciona los controles sobre capturas reales, complementando pruebas E2E basadas en selectores.
- Agentes de navegador en entornos aislados: con la ventana de contexto de 262.144 tokens del modelo base, se pueden mantener historiales largos de capturas y acciones dentro de una misma sesión, aunque el límite probado para Cua no está publicado.
- Prototipado e investigación en computer use: al ser un GGUF de 4B con licencia Apache 2.0, sirve como base para experimentos de agentes visuales en hardware de consumo, comparando precisiones Q4_K_M, Q6_K y Q8_0.
- Despliegue en el borde: la variante Q4_K_M con proyector ocupa 3,179 GiB en disco, lo que permite empaquetar el modelo en equipos con 8 GB de RAM o VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única verificación documentada es cualitativa: en CPU, las builds GGUF Q4_K_M, Q6_K y Q8_0 identificaron un rectángulo verde en una prueba de imagen. Esa prueba no mide la precisión en computer use ni la diferencia de calidad entre precisiones.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (el tamaño en disco es una cota inferior; la memoria en tiempo de ejecución depende de la longitud de contexto):
  - Q4_K_M con proyector F16: 3,179 GiB en disco; aproximadamente 4-5 GB de memoria en ejecución con contexto moderado.
  - Q6_K con proyector F16: 3,852 GiB en disco; aproximadamente 5-6 GB en ejecución.
  - Q8_0 con proyector F16: 4,801 GiB en disco; aproximadamente 6-7 GB en ejecución.
  - BF16 con proyector F16: 8,472 GiB en disco; aproximadamente 9-10 GB en ejecución.
- GPU recomendadas: no hay datos específicos del autor. Por tamaño, el modelo cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4080 o RTX 4090 en cualquiera de las precisiones publicadas; en GPUs de datacenter (A100, H100) sobra capacidad y permite contextos mucho mayores.
- Cabe en GPU de consumo: sí, en todas las precisiones, incluidas Q8_0 y BF16, en tarjetas con 8 GB o más de VRAM (BF16 requiere margen adicional para el contexto).
- Opciones de despliegue: llama.cpp mediante `llama-mtmd-cli` con soporte de visión Qwen3.5 y `--mmproj`; también existen builds MLX para Apple Silicon en el archivo del autor. No se documenta compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponible. Las pruebas publicadas se limitaron a ejecución en CPU y a la recarga de las builds MLX en CPU; no se cubrió la inferencia en Apple Metal ni benchmarks de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cua-S1 4B 0.2 GGUF (este) | 4,2B | 262.144 nativos (base); hasta 1.010.000 con YaRN | Computer use multimodal (selección de acción) | Apache 2.0 | GGUF y MLX en Hugging Face |
| Qwen3.5-4B (modelo base) | ~4B | 262.144 nativos; hasta 1.010.000 con YaRN | LLM multimodal generalista | no disponible en la información | Hugging Face |
| cua-ai/cua-s1-4b-0.2 (original) | 4,2B | igual que el base | Computer use multimodal con adaptador LoRA separado | no disponible en la información | Hugging Face, requiere cargar el adaptador |

La comparativa con otros modelos de computer use de tamaño similar no está disponible en la información proporcionada. Frente al original de cua-ai, la diferencia principal de esta publicación es que el adaptador multimodal ya está fusionado y los pesos están cuantizados a GGUF, lo que simplifica el despliegue local.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se han publicado evaluaciones de sesgo.
- Riesgo de alucinación: el modelo elige entre acciones candidatas, pero no hay datos publicados sobre la tasa de selección incorrecta ni sobre comportamiento ante capturas ambiguas o interfaces no vistas en entrenamiento.
- Limitaciones de contexto e idioma: el límite de contexto probado específicamente para Cua no está publicado; los 262.144 tokens corresponden al modelo base. Los idiomas soportados no están declarados en los metadatos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; conviene conservar el aviso de licencia y la procedencia (provenance.json) al redistribuir.
- Caveats para producción: la única verificación documentada es la detección de un rectángulo verde en CPU con Q4_K_M, Q6_K y Q8_0; no se han medido la precisión en computer use ni la degradación por cuantización. Tampoco se cubrió la inferencia en Apple Metal.
- El repositorio es un archivo con varias precisiones (19,8 GB en total): descargar un solo archivo de modelo junto con el proyector `mmproj-cua-s1-4b-0.2-multimodal-F16.gguf` y mantener ambos en el mismo directorio.
- El modelo requiere un build de llama.cpp con soporte de visión Qwen3.5; versiones sin ese soporte no cargarán el proyector correctamente.
- La aplicación anfitriona debe numerar los controles, ejecutar la acción y reenviar una captura nueva; los candidatos deben refrescarse cada vez que cambie la interfaz. El modelo no ejecuta acciones por sí mismo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF
- Variante Q4_K_M: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q4_K_M
- Variante Q6_K: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q6_K
- Variante Q8_0: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q8_0
- Variante BF16: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-BF16
- Archivo con documentación y builds MLX: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive
- Documentación en inglés del archivo: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Archive/blob/main/docs/en.md
- Modelo original: https://huggingface.co/cua-ai/cua-s1-4b-0.2
- Configuración del adaptador original: https://huggingface.co/cua-ai/cua-s1-4b-0.2/blob/main/multimodal/adapter_config.json
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Configuración de Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/config.json
- Archivos GGUF originales: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive/tree/5fcc9764334ef077c2c6599a1a04ab4146cabf94/GGUF
- Procedencia: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive/blob/5fcc9764334ef077c2c6599a1a04ab4146cabf94/provenance.json
