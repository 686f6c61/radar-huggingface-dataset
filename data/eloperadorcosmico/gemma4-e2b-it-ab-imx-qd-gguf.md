# eloperadorcosmico/Gemma4-E2B-IT-AB-IMX-QD.gguf

## Resumen

Gemma4-E2B-IT-AB-IMX-QD es una cuantización GGUF personalizada del modelo multimodal `google/gemma-4-E2B-it` de Google, publicada por el usuario eloperadorcosmico. Se trata de una variante "abliterated" (se han neutralizado las direcciones de rechazo mediante proyección ortogonal de activaciones) y cuantizada dinámicamente con una matriz de importancia (imatrix) bilingüe español/inglés, con el objetivo de maximizar el rendimiento en GPUs NVIDIA y caber en tarjetas de 4-6 GB de VRAM.

El modelo conserva la arquitectura, el formato de chat y las capacidades de seguimiento de instrucciones del Gemma 4 E2B original, e incorpora un proyector visual de alta precisión (`mmproj`) que habilita entrada de imágenes y OCR. La cuantización híbrida mantiene las capas de atención en Q8_0 y comprime las capas feed-forward y embeddings con esquemas K-quants/Q4 guiados por imatrix, lo que permite descargar todas las capas a GPU con `-ngl 99` y Flash Attention.

Es relevante para desarrolladores que necesitan desplegar un modelo multimodal pequeño (4.628 millones de parámetros) en hardware de consumo con CUDA, manteniendo coherencia bilingüe y un formato compatible con llama.cpp. La licencia Apache 2.0 facilita su uso comercial, aunque la naturaleza "abliterated" introduce consideraciones éticas y de seguridad que conviene evaluar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Gemma 4 E2B) con proyector visual |
| Parámetros totales | 4.628.575.779 |
| Parámetros activos | no disponible |
| Longitud de contexto | 8192 tokens (configurado en los ejemplos de uso; el máximo nativo del modelo base no se especifica) |
| Tipos de cuantización | GGUF con cuantización dinámica híbrida: atención en Q8_0, feed-forward y embeddings en K-quants/Q4 guiados por imatrix |
| Idiomas soportados | español e inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo principal 2,64 GB; proyector visual 557 MB; imatrix 5,64 MB) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E2B-it` es un transformer multimodal de aproximadamente 4.628 millones de parámetros que combina un codificador de texto con un proyector visual para tareas de image-text-to-text. La variante aquí descrita no reentrena el modelo, sino que aplica tres transformaciones: abliteration mediante proyección ortogonal de activaciones para eliminar direcciones de rechazo, cuantización dinámica guiada por una matriz de importancia bilingüe (español/inglés) y empaquetado GGUF optimizado para kernels CUDA de llama.cpp.

La cuantización híbrida preserva las capas de atención (`attn_q`, `attn_k`, `attn_v`, `attn_output`) en Q8_0 para evitar deriva semántica en ventanas de contexto extensas, mientras que las capas feed-forward y los embeddings se comprimen con esquemas K-quants/Q4 guiados por imatrix. El archivo `imatrix-e2b.gguf` se incluye para auditoría y recuantización. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base, ya que la model card no los detalla.

## Capacidades

- Generación de texto conversacional con seguimiento estricto de instrucciones (formato de chat nativo con `--jinja`).
- Entrada de imágenes y texto (image-text-to-text) mediante el proyector visual `mmproj`, incluyendo lectura de texto y diagramas (OCR).
- Razonamiento lógico y redacción preservados tras la abliteration, según el autor.
- Soporte bilingüe español/inglés, con calibración imatrix específica para ambos idiomas.
- Compatibilidad con llama.cpp en modo texto (`llama-cli`) y multimodal (`llama-mtmd-cli`).
- Descarga total de capas a GPU con `-ngl 99` y Flash Attention (`-fa`).
- No se especifica soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Asistente conversacional bilingüe en hardware de consumo: el modelo cabe en GPUs de 4-6 GB de VRAM y mantiene coherencia español/inglés gracias a la calibración imatrix, lo que lo hace adecuado para chatbots locales en estaciones de trabajo modestas.
- OCR y extracción de texto de imágenes: con el proyector visual incluido, se puede usar `llama-mtmd-cli` para leer documentos escaneados, diagramas o capturas y convertirlos en texto estructurado.
- Descripción de imágenes técnicas: el modelo puede analizar diagramas o fotografías y generar descripciones detalladas, útil en entornos de documentación o soporte.
- Prototipado rápido de aplicaciones multimodales: la licencia Apache 2.0 y el formato GGUF permiten integrar el modelo en pipelines de llama.cpp sin restricciones comerciales.
- Despliegue en GPUs NVIDIA antiguas (Pascal, Turing) o de gama baja: la cuantización dinámica y el soporte CUDA permiten ejecutar inferencia multimodal en tarjetas con 4-6 GB de VRAM.
- Investigación sobre abliteration y cuantización: el repositorio incluye la imatrix y documenta el esquema de cuantización híbrida, lo que facilita reproducir o auditar el proceso.
- Generación de texto asistida en local para entornos con requisitos de privacidad: al ejecutarse íntegramente en GPU local, no requiere enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 4-6 GB para el modelo completo más el proyector visual, según la model card.
- GPU recomendadas: NVIDIA con arquitecturas Pascal, Turing, Ampere, Ada Lovelace y Blackwell (el autor menciona soporte CUDA para todas ellas).
- Cabe en GPUs de consumo: sí, en tarjetas con 4-6 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060 en configuraciones ajustadas).
- Opciones de despliegue: llama.cpp con CUDA (`llama-cli` para texto, `llama-mtmd-cli` para multimodal), con `-ngl 99` y `-fa`.
- Latencia y throughput: no disponibles; el autor indica que la cuantización busca maximizar tokens por segundo, pero no proporciona cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4-E2B-IT-AB-IMX-QD (este) | 4.628 M | 8192 (configurado) | Texto + visión | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-E2B-it (base) | 4.628 M | no disponible | Texto + visión | Apache 2.0 | Pesos originales en Hugging Face |
| Otras cuantizaciones GGUF de Gemma 4 E2B | 4.628 M | depende de la configuración | Texto + visión | Apache 2.0 | GGUF en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina direcciones de rechazo, lo que puede reducir las salvaguardas del modelo y aumentar el riesgo de generar contenido inapropiado; requiere evaluación adicional antes de uso en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje pequeños; la cuantización agresiva de capas feed-forward puede acentuarlo en tareas de razonamiento complejo.
- El contexto máximo nativo del modelo base no se especifica; los ejemplos usan 8192 tokens, pero no se confirma si es el límite real.
- Idiomas soportados limitados a español e inglés según la model card; el rendimiento en otros idiomas no está garantizado.
- La licencia Apache 2.0 permite uso comercial, pero la variante abliterated puede no cumplir las políticas de uso responsable del modelo original de Google; conviene revisar los términos de Gemma.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.
- El modelo está optimizado para CUDA; el rendimiento en CPU u otras plataformas no se detalla.

## Enlaces

- Hugging Face: https://huggingface.co/eloperadorcosmico/Gemma4-E2B-IT-AB-IMX-QD.gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- llama.cpp (repositorio): no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
