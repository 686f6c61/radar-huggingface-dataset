# GCSA-AiLab/cua-s1-4b-0.2-GGUF-Archive

## Resumen

Cua-S1 4B 0.2 · GGUF es una colección de cuantizaciones GGUF publicada por GCSA-AiLab del modelo Cua-S1 4B 0.2, un modelo vision-language orientado a computer use. El modelo original lo desarrolla cua-ai y se construye sobre Qwen/Qwen3.5-4B, al que se le ha fusionado un adaptador LoRA multimodal de rango 16. El resultado es un modelo listo para usar sin adaptador separado que, dado un objetivo de tarea, una captura de pantalla y un conjunto de acciones candidatas, selecciona el siguiente control o acción a ejecutar.

La relevancia de esta publicación es práctica: GCSA-AiLab ofrece el modelo en cuatro precisiones GGUF (Q4_K_M, Q6_K, Q8_0 y BF16) junto con un proyector de visión compartido en F16, lo que permite ejecutar inferencia multimodal local con llama.cpp en hardware modesto. El repositorio es un archivo público de 19,8 GB que agrupa todas las variantes; el README recomienda descargar una sola versión para evitar bajar la colección completa.

El modelo tiene 4.205.751.296 parámetros según los metadatos del Hub, una ventana de contexto heredada de Qwen3.5-4B de 262.144 tokens nativos (hasta 1.010.000 con YaRN), y se distribuye bajo licencia Apache 2.0. No se han publicado resultados de benchmarks de computer use ni evaluaciones de calidad tras la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5-4B: modelo de lenguaje de 32 capas y encoder de visión de 24 capas, con LoRA multimodal fusionado de rango 16 |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.010.000 con YaRN (límite del modelo base, Cua no publica un límite propio probado) |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q6_K, Q8_0, BF16; proyector de visión F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo original) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal con un modelo de lenguaje de 4B parámetros y 32 capas y un encoder de visión de 24 capas. Sobre esa base, cua-ai entrenó adaptadores LoRA separados para texto y para multimodal. GCSA-AiLab fusionó el adaptador multimodal (rango 16) en los pesos base en BF16, de modo que el modelo resultante incorpora la capacidad de visión sin necesidad de cargar un adaptador adicional.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La tarea para la que se entrenó es de selección de acciones: el modelo recibe una tarea, una captura de pantalla y una lista de acciones candidatas, y devuelve el control o acción seleccionado. La aplicación anfitriona numera los controles, ejecuta el clic y devuelve una captura nueva, por lo que el modelo opera dentro de un bucle de agente externo. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Selección de acciones de computer use: dado un objetivo, una captura de pantalla y candidatos numerados, devuelve el número o identificador del control a pulsar.
- Comprensión de imágenes y texto (pipeline image-text-to-text): lectura de interfaces gráficas, descripción de pantallas y razonamiento sobre el estado visual.
- Operación en bucle multi-paso cuando la aplicación anfitriona refresca los candidatos tras cada acción.
- Generación de texto conversacional (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling y modo de razonamiento explícito: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de pruebas de interfaz: el modelo recibe la captura de la pantalla de la aplicación bajo test y la lista de controles candidatos, y devuelve el control a pulsar para completar un flujo de prueba. Es adecuado porque su salida es una selección discreta entre candidatos, fácil de validar en un pipeline de CI.
- Agentes de escritorio para tareas repetitivas: un orquestador externo numera los controles de cada pantalla, consulta al modelo y ejecuta la acción; el bucle se repite hasta completar la tarea. La ventana de 262.144 tokens permite mantener historial largo de pasos y capturas previas.
- Asistentes de accesibilidad: el modelo puede describir la interfaz de una captura y sugerir el control relevante para un usuario con dificultades motoras, integrándose en una herramienta que ejecute la acción seleccionada.
- RPA ligera en local: al ejecutarse con llama.cpp en GGUF Q4_K_M (3,179 GiB con proyector), cabe en equipos sin GPU dedicada o con GPU de consumo, lo que permite desplegar automatización de escritorio sin enviar capturas a la nube.
- Enrutado de acciones en formularios y paneles de administración: dado un objetivo como "cambiar la vista de calendario de mes a semana", el modelo identifica el botón correcto entre los candidatos numerados; el ejemplo oficial del README cubre exactamente este escenario.
- Prototipado de agentes de navegador o aplicación de escritorio: investigadores pueden evaluar políticas de selección de acciones sobre Qwen3.5-4B sin entrenar su propio adaptador, gracias a que el LoRA multimodal ya está fusionado.
- Clasificación de elementos de interfaz en pipelines de datos: el modelo puede etiquetar qué control de una captura corresponde a una intención dada, útil para generar datasets de entrenamiento de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El registro público solo documenta una comprobación cualitativa en CPU: las builds Q4_K_M, Q6_K y Q8_0 identificaron un rectángulo verde en una prueba de imagen. Esa prueba no mide precisión de computer use ni la diferencia de calidad entre precisiones. Tampoco hay resultados comparables de rechazos (refusals).

## Requisitos de hardware

- VRAM/almacenamiento para inferencia según la tabla del README (tamaño en disco en GiB, incluyendo el proyector F16):
  - Q4_K_M: 2,553 GiB el modelo + proyector = 3,179 GiB.
  - Q6_K: 3,226 GiB + proyector = 3,852 GiB.
  - Q8_0: 4,175 GiB + proyector = 4,801 GiB.
  - BF16: 7,846 GiB + proyector = 8,472 GiB.
- El consumo real de memoria en ejecución depende además de la longitud de contexto; con 4.096 tokens de contexto el margen sobre el tamaño en disco es pequeño.
- Cabe en GPU de consumo: Q4_K_M y Q6_K caben en tarjetas de 8 GB (por ejemplo, RTX 3060/4060 de 8 GB) y Q8_0 en tarjetas de 8-12 GB; BF16 requiere alrededor de 12 GB o más.
- También se ha verificado ejecución en CPU con llama.cpp (prueba de imagen con Q4_K_M, Q6_K y Q8_0).
- Despliegue: llama.cpp con soporte de visión Qwen3.5 (llama-mtmd-cli, con `--mmproj` y `--jinja`); las builds MLX se recargaron correctamente en CPU, aunque no se cubrió la inferencia en Apple Metal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cua-S1 4B 0.2 (GGUF, GCSA-AiLab) | 4,2B | 262.144 nativos (1.010.000 con YaRN) | Computer use vision-language | Apache 2.0 | GGUF (Q4_K_M, Q6_K, Q8_0, BF16) y MLX |
| Cua-S1 4B 0.2 (cua-ai, original) | 4,2B | Igual (base Qwen3.5-4B) | Computer use vision-language | Apache 2.0 (según la publicación) | Pesos originales y adaptador LoRA separado |
| Qwen/Qwen3.5-4B | 4B | 262.144 nativos | Modelo base multimodal general | no disponible en la información | Safetensors |

No se dispone de datos de rendimiento de Cua-S1 frente a alternativas de computer use, por lo que la comparativa se limita a parámetros, contexto, licencia y formato de distribución.

## Limitaciones y advertencias

- No hay benchmarks publicados de computer use ni de calidad tras la cuantización; la única verificación documentada es la detección de un rectángulo verde en CPU.
- El modelo está diseñado para elegir entre acciones candidatas proporcionadas por la aplicación anfitriona; no genera coordenadas ni ejecuta clics por sí mismo. La aplicación debe numerar los controles, ejecutar la acción y refrescar los candidatos cuando cambie la interfaz.
- El límite de contexto probado específicamente para Cua-S1 no está publicado; los valores de 262.144 y 1.010.000 tokens corresponden al modelo base Qwen3.5-4B.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación en la selección de controles: el modelo puede devolver un candidato incorrecto si la captura es ambigua o los candidatos están mal numerados.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-4B, no detallada en la información proporcionada.
- El repositorio es un archivo de 19,8 GB con todas las variantes; descargar el repositorio completo consume espacio innecesario. Hay que descargar un único archivo de modelo y el proyector F16 compartido, y mantenerlos en el mismo directorio.
- Para capturas de pantalla es obligatorio usar el proyector `mmproj-cua-s1-4b-0.2-multimodal-F16.gguf`; no se debe mezclar con proyectores de otras precisiones.
- Las builds MLX solo se verificaron en recarga sobre CPU; la inferencia en Apple Metal no está cubierta por las pruebas documentadas.

## Enlaces

- Repositorio GGUF Archive: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Archive
- Variante Q4_K_M: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q4_K_M
- Variante Q6_K: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q6_K
- Variante Q8_0: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q8_0
- Variante BF16: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-BF16
- Modelo original Cua-S1 4B 0.2: https://huggingface.co/cua-ai/cua-s1-4b-0.2
- Configuración del adaptador multimodal: https://huggingface.co/cua-ai/cua-s1-4b-0.2/blob/main/multimodal/adapter_config.json
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Configuración de Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/config.json
- Registro de conversión y comprobaciones (archivo GGUF-MLX): https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive/blob/main/docs/en.md#conversion-and-checks
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Archive/blob/main/docs/en.md
