# kjarni-ai/Qwen2.5-1.5B-Instruct

## Resumen

Qwen2.5-1.5B-Instruct es un modelo de lenguaje conversacional de 1.500 millones de parámetros desarrollado por el equipo Qwen de Alibaba y publicado originalmente en septiembre de 2024 bajo licencia Apache 2.0. Este repositorio concreto, alojado por kjarni-ai, no modifica el modelo: redistribuye los pesos originales en safetensors y el GGUF de 4 bits del propio Qwen, empaquetados para ejecutarse con Kjarni, una librería nativa (sin runtime de Python) con enlaces en Python, Rust, C#, C++, Go y CLI.

El modelo resuelve el caso de uso de inferencia local en CPU de portátil con calidad de instrucciones razonable: según el autor, es notablemente mejor que la variante de 0,5B siguiendo instrucciones, y mantiene una ventana de contexto de 32.768 tokens con soporte declarado de más de 29 idiomas. Su relevancia práctica está en el despliegue sin servidor ni servicio en la nube, con pesos completos de unos 3,1 GB y una alternativa cuantizada q4_k_m de una fracción de ese tamaño.

La arquitectura es un transformer decoder-only de la familia Qwen2, con 1.543.714.304 parámetros reales según los safetensors del repositorio (4,2 GB de tamaño total del repo). Es un modelo denso, no MoE, orientado a chat, generación de texto y salida estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Pesos completos en safetensors y GGUF q4_k_m (4 bits) incluido en el repo |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, vi, th, ar (la model card original declara más de 29 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen2, con 1,5 mil millones de parámetros. La información disponible en este repositorio no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni las etapas de alineación (RLHF/DPO); la model card remite explícitamente a la model card original de Qwen para datos de entrenamiento, benchmarks y uso previsto. Lo que sí se documenta es el resultado de la alineación: es un modelo Instruct, es decir, ajustado para seguir instrucciones, producir salida estructurada como JSON y mantener conversaciones multi-turno.

La innovación técnica relevante de este repositorio no está en el modelo sino en el runtime: Kjarni es una librería nativa que ejecuta el modelo sin runtime de Python, servidor ni servicio en la nube, con API en varios lenguajes y soporte de GPU mediante `--gpu` o `device="gpu"`. El repositorio verifica la integridad del artefacto: todos los ficheros son idénticos byte a byte a `Qwen/Qwen2.5-1.5B-Instruct` en la revisión `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`, salvo el README y el GGUF q4_k_m, que proviene de `Qwen/Qwen2.5-1.5B-Instruct-GGUF` en la revisión `91cad51170dc346986eccefdc2dd33a9da36ead9`.

## Capacidades

- Generación de texto conversacional multi-turno en modo chat.
- Seguimiento de instrucciones, incluida la producción de salida estructurada como JSON.
- Comprensión y generación en 13 idiomas declarados en los tags (inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, vietnamita, tailandés y árabe), con más de 29 idiomas según la model card original.
- Lectura de contextos de hasta 32.768 tokens.
- Ejecución local en CPU de portátil con pesos completos o cuantizados, y en GPU mediante el flag correspondiente del runtime.
- Integración programática mediante API en Python, Rust, C#, C++, Go y CLI, además de un servidor compatible con la API de OpenAI (`kjarni serve`).
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) para esta variante de 1,5B.

## Casos de uso

- Chat local en portátil sin conexión: el modelo se ejecuta en CPU con los pesos q4_k_m y responde consultas de una frase en tiempo interactivo, útil para asistentes personales o entornos sin red.
- Respuesta sobre documentos propios (RAG): el ejemplo `python-document-qa` de kjarni-examples demuestra cómo indexar documentos y responder preguntas usando la ventana de 32.768 tokens para inyectar contexto recuperado.
- Generación de salida estructurada: al estar ajustado para producir JSON, encaja en pipelines que necesitan extracción de campos o clasificación con formato fijo a partir de texto libre.
- Servicio compatible con OpenAI en local: mediante `kjarni serve` se expone el modelo con la API de OpenAI, lo que permite sustituir llamadas a la nube por inferencia local en prototipos y tests sin cambiar el código cliente.
- Atención al cliente de bajo volumen: conversaciones multi-turno con contexto largo para FAQs y soporte de primer nivel, donde el coste por token en la nube no está justificado.
- Preprocesamiento y etiquetado por lotes: tareas de resumen, reescritura o clasificación de textos en varios idiomas ejecutadas en local, con coste marginal nulo una vez desplegado.
- Integración en aplicaciones de escritorio o embebidas: los enlaces nativos en C++, C#, Go y Rust permiten incorporar el modelo directamente en binarios sin dependencia de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de este repositorio remite a la model card original de Qwen para benchmarks y datos de entrenamiento, pero no incluye cifras propias.

## Requisitos de hardware

- VRAM/RAM para pesos completos: aproximadamente 3,1 GB según la model card, más overhead de contexto y runtime; en la práctica conviene disponer de 4-6 GB libres.
- VRAM/RAM para cuantización q4_k_m: una fracción de los 3,1 GB (el GGUF incluido en el repo); el autor indica que genera más rápido en CPU.
- GPU: no se especifican modelos concretos recomendados; el runtime admite GPU mediante `--gpu` o `device="gpu"`. Por tamaño, cualquier GPU consumer con 4 GB o más de VRAM debería poder alojar la variante de 4 bits.
- CPU: el caso de uso declarado es un portátil con CPU, sin GPU.
- Opciones de despliegue: Kjarni (CLI, Python, Rust, C#, C++, Go) y `kjarni serve` como servidor compatible con OpenAI. El GGUF q4_k_m también es compatible con runtimes GGUF convencionales, aunque la información disponible no lo confirma explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct (este repo) | 1.543.714.304 | 32.768 | Apache 2.0 | Hugging Face, runtime Kjarni |
| Qwen2.5-0.5B-Instruct | No disponible en la información | No disponible | Apache 2.0 (original Qwen) | Hugging Face |
| Qwen2.5-1.5B-Instruct (original Qwen) | 1.500 millones (aprox.) | 32.768 | Apache 2.0 | Hugging Face, ecosistema estándar (transformers, vLLM, llama.cpp) |

La comparación con alternativas de otros fabricantes del mismo tamaño no está disponible en la información proporcionada. La diferencia práctica frente al repositorio original de Qwen es el empaquetado: mismo modelo y mismos pesos, pero con un runtime nativo y un GGUF de 4 bits incluido.

## Limitaciones y advertencias

- Con 1,5 mil millones de parámetros, la capacidad de razonamiento, matemáticas y código es limitada en comparación con modelos de mayor tamaño; no es adecuado para tareas que exijan razonamiento multi-paso complejo.
- Riesgo de alucinación inherente a los modelos de este tamaño, especialmente en preguntas factuales y contextos largos.
- La información disponible no detalla sesgos conocidos ni la composición del dataset; deben evaluarse empíricamente antes de un despliegue en producción.
- El soporte de 13 idiomas en los tags contrasta con los más de 29 declarados en la model card original; la calidad por idioma no está cuantificada.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que dependan de function calling.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero Kjarni y este alojamiento no están afiliados ni respaldados por Alibaba ni por el equipo Qwen.
- El repositorio depende del runtime Kjarni para su caso de uso principal; fuera de él, el modelo es equivalente al original de Qwen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Qwen2.5-1.5B-Instruct
- Modelo original: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- GGUF original de Qwen: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
- Web de Kjarni: https://kjarni.ai
- Instalador: https://kjarni.ai/install.sh
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Ejemplos: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo RAG en Python: https://github.com/kjarni-ai/kjarni-examples/tree/main/python-document-qa
- Ejemplo de servidor compatible con OpenAI: https://github.com/kjarni-ai/kjarni-examples/tree/main/openai-compatible-server
- SDK de Go: https://github.com/kjarni-ai/kjarni-go
