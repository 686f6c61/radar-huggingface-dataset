# GCSA-AiLab/cua-s1-4b-0.2-GGUF

## Resumen

Cua-S1 4B 0.2 GGUF es una cuantización en formato GGUF del modelo multimodal Cua-S1 4B 0.2, desarrollado por GCSA-AiLab a partir de Qwen/Qwen3.5-4B y del adaptador LoRA multimodal de cua-ai/cua-s1-4b-0.2. El modelo está orientado a tareas de computer use y visión-lenguaje: procesa capturas de pantalla junto con texto para describir interfaces, interpretar elementos visuales y asistir en la automatización de interacciones con aplicaciones de escritorio y web.

La relevancia de esta publicación radica en que ofrece el modelo en múltiples niveles de cuantización (Q4_K_M, Q6_K, Q8_0 y BF16) junto con un proyector visual compartido en F16, lo que permite ejecutarlo en hardware de consumo mediante llama.cpp y backends compatibles con visión de Qwen3.5. El modelo base tiene 4.205.751.296 parámetros y se distribuye bajo licencia Apache-2.0.

El repositorio ocupa 19,8 GB e incluye los archivos cuantizados y el proyector de visión. La model card advierte de que las comprobaciones realizadas se limitan a una prueba básica de reconocimiento de un rectángulo verde en CPU, y que no se midió la precisión real en tareas de computer use ni la diferencia de calidad entre precisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-4B con LoRA multimodal fusionado) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0, BF16 (más proyector visual F16) |
| Idiomas soportados | no disponible (la model card está traducida a 8 idiomas, pero no lista idiomas del modelo) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de 4.205.751.296 parámetros, sobre el que se ha fusionado en BF16 el adaptador LoRA multimodal de cua-ai/cua-s1-4b-0.2. La fusión del adaptador está incluida en los pesos, por lo que no es necesario cargar el LoRA por separado. El pipeline declarado es `image-text-to-text`, lo que confirma que el modelo acepta imágenes (capturas de pantalla) y texto como entrada.

La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco describe innovaciones técnicas específicas como decodificación especulativa o atención lineal. La única información sobre el proceso de conversión indica que se usó el descargador de oMLX 0.8.6rc2 para obtener Q4_K_M y su proyector F16 del repositorio original, con comprobaciones de hash y emparejamiento superadas durante el descubrimiento de modelos.

## Capacidades

- Generación de texto y descripción de imágenes (pipeline image-text-to-text).
- Interpretación de capturas de pantalla: descripción de interfaces, identificación de elementos visuales.
- Computer use: orientado a tareas de interacción con aplicaciones de escritorio y web a partir de capturas.
- Soporte multimodal con proyector visual F16 compartido entre todas las precisiones.
- Conversación multi-turno (tag `conversational` en los metadatos del Hub).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, modo thinking ni audio en la información disponible.

## Casos de uso

- Descripción y análisis de interfaces: el modelo puede recibir una captura de pantalla y generar una descripción textual de los elementos visibles, útil para documentación automática de aplicaciones o para asistentes de accesibilidad.
- Automatización de pruebas de interfaz: integrado en un pipeline que captura pantallas tras cada acción, el modelo puede verificar si la interfaz muestra el estado esperado y generar informes en lenguaje natural.
- Asistentes de soporte técnico visual: un usuario envía una captura de un error o de una pantalla de configuración y el modelo ayuda a interpretar qué está ocurriendo, gracias a su capacidad image-text-to-text.
- Agentes de computer use en local: con la cuantización Q4_K_M (2,553 GiB) y el proyector F16 (3,179 GiB en total), el modelo cabe en GPUs de consumo y puede ejecutar tareas de interacción con escritorio sin depender de la nube.
- Prototipado de flujos RPA: el modelo puede servir como componente de percepción en sistemas de automatización robótica de procesos que necesitan entender el estado visual de una aplicación antes de decidir la siguiente acción.
- Evaluación de modelos multimodales en investigación: al ofrecer cuatro precisiones y un proyector compartido, permite estudiar el impacto de la cuantización en tareas de visión-lenguaje con un mismo punto de partida.
- Despliegue en entornos con recursos limitados: la versión Q6_K (3,226 GiB) o Q8_0 (4,175 GiB) permite equilibrar calidad y memoria en estaciones de trabajo sin GPU dedicada de gama alta, usando llama.cpp en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona una comprobación cualitativa: Q4_K_M, Q6_K y Q8_0 reconocieron un rectángulo verde en una prueba de imagen en CPU, sin que esa prueba mida la precisión en computer use ni la diferencia de calidad entre precisiones.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaños de disco de la model card, en GiB, incluyendo proyector F16):
  - Q4_K_M: 3,179 GiB
  - Q6_K: 3,852 GiB
  - Q8_0: 4,801 GiB
  - BF16: 8,472 GiB
- La memoria en tiempo de ejecución depende además de la longitud de contexto; el ejemplo de la model card usa `-c 4096`.
- GPU recomendadas: no disponible de forma explícita. Por tamaño, las cuantizaciones Q4_K_M a Q8_0 caben en GPUs de consumo con 6-8 GB de VRAM; BF16 requiere alrededor de 9 GB.
- Cabe en GPU de consumo: sí, en el rango de 6-8 GB para Q4_K_M/Q6_K/Q8_0 (estimación basada en los tamaños de archivo; no confirmada por el autor).
- Opciones de despliegue: llama.cpp (con `llama-mtmd-cli` y soporte de visión de Qwen3.5, según el ejemplo de la model card), oMLX (descargador 0.8.6rc2), y backends compatibles con GGUF multimodal. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible. La model card indica que no se ejecutó inferencia GGUF en la máquina de prueba porque Splash no estaba disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo que permitan una comparativa cuantitativa. A continuación se comparan únicamente características estructurales con alternativas de la misma categoría (modelos multimodales pequeños para visión-lenguaje y computer use):

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cua-S1 4B 0.2 GGUF | 4.205.751.296 | no disponible | Apache-2.0 | GGUF | Cuantizaciones Q4_K_M a BF16; proyector F16 |
| Qwen3.5-4B (base) | 4B (aprox.) | no disponible | no disponible en esta ficha | safetensors | Modelo base del que deriva |
| Alternativas de computer use de ~4B | no disponible | no disponible | no disponible | no disponible | No se han identificado en la información proporcionada |

No se conocen modelos comparables adicionales en la información disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo.
- Riesgo de alucinación: no evaluado; no hay benchmarks que lo cuantifiquen.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada y los idiomas soportados no se listan.
- La prueba de conversión solo verificó el reconocimiento de un rectángulo verde en CPU; no mide precisión en computer use ni diferencias de calidad entre cuantizaciones.
- No se ejecutó inferencia GGUF durante la verificación (Splash no estaba disponible en la máquina de prueba), por lo que el funcionamiento en producción no está validado por el autor de esta cuantización.
- Se requiere un build de llama.cpp con soporte de visión de Qwen3.5 para usar el modelo con imágenes.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base Qwen3.5-4B y del LoRA original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y poco validada por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF/blob/main/docs/pt.md
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- LoRA original Cua-S1 4B 0.2: https://huggingface.co/cua-ai/cua-s1-4b-0.2
- Repositorio MLX de origen: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX
- Licencia: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF/blob/main/LICENSE
