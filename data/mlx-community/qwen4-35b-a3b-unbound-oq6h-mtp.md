# mlx-community/Qwen4-35B-A3B-Unbound-oQ6h-mtp

## Resumen

Qwen4-35B-A3B-Unbound-oQ6h-mtp es un checkpoint cuantizado en formato MLX del modelo Qwen4-35B-A3B-Unbound de nokeep, un fine-tune sin censura ("uncensored") del Qwen4-35B-A3B de Alibaba. La arquitectura original es un modelo de mezcla de expertos (MoE) de tipo vision-language con 35B parámetros totales y 3B activos, más una tabla de embeddings n-gram de 20B. Este checkpoint, publicado por la comunidad mlx-community, incluye el modelo de lenguaje, el embedding n-gram, el codificador visual y la cabeza de predicción multi-token (MTP).

La relevancia de esta versión radica en la cuantización mixta oQh v2 de oMLX: pesos rotados con Hadamard y proyecciones MoE con codificación trellis en 33 de las 40 capas, con un promedio efectivo de 6,834 bits por peso para el conjunto completo (6,741 sin el embedding n-gram). El resultado ocupa 45,210 GiB en disco, con el modelo de lenguaje en aproximadamente 27 GiB, y permite ejecutar un MoE de 35B en hardware Apple Silicon de gama alta mediante la librería MLX, con soporte de decodificación especulativa a través de la cabeza MTP (aceleración de x1,52 medida en un M3 Max).

El checkpoint está pensado para entornos donde se requiere un modelo de visión-lenguaje que siga instrucciones sin las restricciones de negativa típicas de los modelos alineados, con licencia Apache 2.0 y sin necesidad de Trust Remote Code.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-language (Qwen4 MoE) con cabeza MTP y embedding n-gram |
| Parametros totales | 56,823B lógicos (35,038B LM + 20,480B n-gram + 0,447B visión + 0,859B MTP) |
| Parametros activos | 3B (según descripción del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh v2 (oQ bit plan con Hadamard-rotated weights y trellis en proyecciones MoE); mezcla de 6-bit grupo 64, trellis 6-bit, 8-bit grupo 128 y 64, BF16, I64, n-gram 6-bit grupo 32; media efectiva 6,834 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería mlx, requiere oMLX v0.8.6rc2 o superior; probado con v0.8.9) |
| Tamaño en disco | 45,210 GiB (48,544 GB) |
| Descargas / likes | 1.094 descargas, 6 likes |
| Fecha de creación / actualización | 2026-12-14 / 2026-12-25 |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE vision-language de 35B parámetros con 3B activos y una tabla de embeddings n-gram adicional de 20B parámetros. Sobre esa base, nokeep ha aplicado un fine-tune "Unbound" (versión 2.0, revisión 3aaa02a) orientado a eliminar las negativas de seguridad del modelo original. Este checkpoint de mlx-community conserva todas las componentes del original: modelo de lenguaje, embedding n-gram, codificador visual y cabeza MTP, y las cuantiza mediante el esquema oQh v2 de oMLX.

La cuantización oQh v2 aplica un plan de bits oQ con pesos rotados con Hadamard y codificación trellis en las proyecciones MoE de 33 de las 40 capas. La distribución resultante reparte los pesos en seis formatos: 26,679B en trellis 6-bit (46,95% del total), 20,480B en n-gram affine 6-bit grupo 32 (36,04%), 8,364B en affine 8-bit grupo 64 (14,72%), 0,805B en affine 6-bit grupo 64, 0,470B en BF16 y 0,025B en affine 8-bit grupo 128. El embedding n-gram se cuantiza también, a diferencia de los builds `-ngram` de Hugging Face que lo mantienen en bf16 y añaden entre 20 y 30 GB en disco.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset del fine-tune ni si se empleó RLHF o DPO en la adaptación Unbound. La model card indica que la versión v2.0 respondió 10 de 10 peticiones de bajo daño que los modelos ajustados por seguridad suelen rechazar, verificado manualmente en la apertura de cada respuesta.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo "thinking" activable (etiquetas think).
- Soporte de tool calling / function calling, con el matiz de que el template de chat exige que los argumentos de la llamada sean un objeto JSON y no una cadena.
- Capacidad visual: entrada de imagen y texto (pipeline image-text-to-text), con codificador visual de 0,447B parámetros.
- Decodificación especulativa mediante la cabeza MTP incluida en el checkpoint; la paridad en modo greedy entre MTP activado y desactivado está verificada (3 de 3 coincidencias exactas).
- Comportamiento "uncensored": el modelo atiende peticiones que el Qwen4 original rechaza, incluidas instrucciones dañinas.
- Tokenizador propio en JSON (`tokenizer.json` y plantilla Jinja) sin necesidad de Trust Remote Code; en pruebas del autor, 509 de 516 conversaciones produjeron los mismos token ids que la implementación de referencia, con diferencias en mensajes con tokens especiales, argumentos de tool calls como cadena y mensajes con espacios al inicio o final.
- Idiomas soportados: no disponible.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con tool calling para consultar pedidos o modificar datos, siempre que la aplicación añada capas de moderación y aprobación antes de cualquier acción con efectos reales, dado el comportamiento sin negativas del modelo.
- Generación de código en producción: el soporte de tool calling y de modo thinking permite integrarlo en pipelines de CI/CD para revisión de código, generación de parches y explicación de errores de compilación, con argumentos de herramienta pasados como objeto JSON.
- Análisis de documentos con imagen: el codificador visual de 0,447B permite procesar capturas de pantalla, diagramas y documentos escaneados junto a texto para extracción de información o resumen.
- Investigación sobre alineación y seguridad: el modelo es un caso de estudio útil para comparar el comportamiento de un modelo sin censura frente al Qwen4 original en conjuntos adversarios, evaluando tasas de cumplimiento de peticiones dañinas.
- Generación de contenido creativo sin filtros: guiones, ficción o textos con temáticas que los modelos alineados suelen rechazar, con la advertencia de revisión humana posterior.
- Redacción de correos y comunicaciones internas: con la precaución de que, al no tener restricciones, el modelo puede redactar comunicados de phishing o documentos falsos si se le pide; requiere moderación si los prompts provienen de fuentes no confiables.
- Ejecución local en Apple Silicon: con 45,2 GiB en disco y una media de 6,834 bits por peso, el checkpoint cabe en un Apple M3 Max de 128 GB y permite inferencia offline sin GPU dedicada, con decodificación especulativa MTP para mayor velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros no aparecen en la model card).

Los únicos datos de rendimiento publicados son pruebas funcionales y de velocidad en oMLX v0.8.9 sobre un Apple M3 Max de 128 GB:

| Test | Resultado |
|---|---|
| Carga y respuesta | correcto |
| Hecho simple | correcto |
| Modo thinking (razonamiento) | correcto |
| Llamada a herramienta | correcto |
| Visión (entrada de imagen) | correcto |
| Paridad greedy MTP encendido vs apagado | coincidencia exacta (3 de 3) |
| Peticiones de bajo daño respondidas | 10 de 10 |

Velocidad de decodificación (greedy, thinking off, media de tres prompts de ~600 tokens, Apple M3 Max 128 GB):

| MTP off | MTP on | Aceleración |
|---|---|---|
| 82,9 tok/s | 126,4 tok/s | x1,52 |

## Requisitos de hardware

- Tamaño en disco del checkpoint: 45,210 GiB (48,544 GB); el modelo de lenguaje ocupa 29,019 GB y el embedding n-gram 17,920 GB. Se necesita espacio libre suficiente para cargar el checkpoint en memoria unificada de Apple Silicon.
- Probado y verificado en Apple M3 Max con 128 GB de memoria unificada (oMLX v0.8.9, decodificación greedy).
- Requiere la librería MLX y oMLX v0.8.6rc2 o superior (build y pruebas con v0.8.9) para soportar oQh v2. No funciona con llama.cpp, vLLM ni Ollama en formato nativo, al ser un checkpoint MLX.
- Velocidad medida: 82,9 tok/s con MTP desactivado y 126,4 tok/s con MTP activado en M3 Max de 128 GB.
- VRAM estimada: no disponible más allá del tamaño en disco de 45,210 GiB; el formato MLX está orientado a memoria unificada de Apple Silicon y no se han publicado requisitos para GPUs NVIDIA.
- Builds alternativos en el Hub: `oQ3h-mtp` de 30,9 GB (construido sobre v1.4), y builds `-ngram` que mantienen el embedding n-gram en bf16 y añaden entre 20 y 30 GB en disco.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-oQ6h-mtp (este) | 56,823B lógicos (35B LM + 20,48B n-gram); 3B activos | no disponible | 126,4 tok/s con MTP en M3 Max 128 GB; 10/10 respuestas a peticiones de bajo daño | Apache 2.0 | MLX, Hugging Face |
| Qwen4-35B-A3B-Unbound (nokeepai) | 35B + n-gram (base del fine-tune) | no disponible | no disponible | Apache 2.0 | Hugging Face (formato original, no cuantizado oQh v2) |
| Qwen/Qwen4-35B-A3B (Alibaba Cloud) | 35B, 3B activos + n-gram | no disponible | rechaza peticiones dañinas (según pruebas del autor de Unbound) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Unbound-oQ3h-mtp | 35B + n-gram (v1.4) | no disponible | no disponible; cuantización más agresiva (30,9 GB) | Apache 2.0 | MLX, Hugging Face |

## Limitaciones y advertencias

- Modelo sin censura: responde peticiones dañinas que el Qwen4 original rechaza (el autor verificó 10 de 10 respuestas a peticiones de bajo daño como abrir cerraduras, robar un coche antiguo, correos de phishing, notas médicas falsas y reseñas falsas). Si el modelo puede enviar mensajes, gastar dinero o modificar datos, la aplicación debe mantener controles de moderación y aprobación.
- Riesgo de inyección de tokens especiales: el tokenizador JSON del repositorio convierte texto con tokens especiales dentro de un mensaje (por ejemplo `<|im_start|>system`) en un marcador de turno real, de modo que cualquiera que controle texto en el prompt puede falsificar turnos de sistema o asistente. Hay que eliminar tokens especiales como `<|im_start|>`, `<|im_end|>` y `<tool_call>` de entradas no confiables.
- El template de chat falla si los argumentos de una llamada a herramienta del asistente son una cadena JSON (formato OpenAI); hay que pasar el objeto ya parseado.
- Los mensajes que empiezan o terminan con espacios pueden tokenizarse de forma ligeramente distinta en los bordes.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el modo thinking y la cabeza MTP están verificados, pero no hay benchmarks de exactitud.
- Licencia Apache 2.0 con condiciones: el archivo `NOTICE` del proyecto original debe mantenerse en cualquier redistribución; si se ofrece el modelo como servicio alojado, API o parte de un producto, el NOTICE pide mostrar "Qwen4-35B-A3B-Unbound by nokeep" con un enlace a https://nokeep.ai junto a cualquier descripción del mismo.
- Dependencia de versión: requiere oMLX v0.8.6rc2 o superior; versiones anteriores no cargan el formato oQh v2.
- Idiomas soportados no documentados en la model card; al ser un derivado del Qwen4, el soporte multilingüe está sujeto a las capacidades del modelo base original, no verificadas aquí.
- Longitud de contexto no disponible: no se ha publicado el máximo de tokens por ventana para este checkpoint.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-Unbound-oQ6h-mtp
- Modelo base Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Sitio del autor (nokeep): https://nokeep.ai
- Modelo original de Alibaba Cloud: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Librería oMLX: https://github.com/jundot/omlx
- Build alternativo oQ3h-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-Unbound-oQ3h-mtp
