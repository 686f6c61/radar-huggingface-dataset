# mu2solutions/Molmo2-O-7B-GGUF

## Resumen

Molmo2-O-7B es un modelo multimodal abierto desarrollado por el Allen Institute for AI (Ai2), compuesto por un codificador visual SigLIP acoplado a un backbone de texto de 7B parámetros de la familia OLMo2 mediante un proyector de cross-attention con pooling. El modelo resuelve tareas de imagen-a-texto: descripción de imágenes, lectura de texto en pantalla (OCR), respuesta a preguntas visuales y conversación multi-turno con soporte de imágenes. Su relevancia radica en que es completamente abierto bajo licencia Apache 2.0, tanto en pesos como en datos de entrenamiento, lo que permite reproducibilidad e inspección completa.

Esta ficha documenta la conversión a GGUF publicada por Mu2 Solutions, que permite ejecutar el modelo en llama.cpp. Es importante señalar que el soporte de Molmo2 **no está en el repositorio upstream** de llama.cpp: la conversión requiere un fork experimental mantenido por Mu2 (`MuataSr/llama.cpp`, rama `molmo2-frozen-b11936`, fijada al build upstream `b11936`). El repositorio incluye dos ficheros: el quant de texto en Q4_K_M (4,47 GB) y el proyector visual en F16 (927 MB), que deben cargarse conjuntamente para obtener un modelo multimodal funcional.

El modelo base cuenta con 7.298.093.056 parámetros y se distribuye en un repo de 5,4 GB. La verificación publicada por el autor se realizó en CPU (Intel i3-2100 sin F16C), con un tiempo de codificación visual de aproximadamente 8 minutos por vista de 378x378, lo que evidencia que el cuello de botella es el codificador visual y no el backbone de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal: codificador visual SigLIP ViT + proyector de cross-attention con pooling y SwiGLU + backbone de texto OLMo2 (transformer, QK-norm por cabeza) |
| Parametros totales | 7.298.093.056 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (texto) y F16 (proyector visual mmproj) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos); runtime y conversor del fork bajo MIT |
| Formato de pesos | GGUF (texto Q4_K_M + mmproj F16) |

## Arquitectura y entrenamiento

El modelo base `allenai/Molmo2-O-7B` combina tres componentes: un codificador visual SigLIP ViT, un proyector de cross-attention con pooling que incluye tensores separados `mm.pool.k` y `mm.pool.v`, y un proyector SwiGLU, todo ello conectado a un backbone de texto de arquitectura `olmo2` con QK-norm por cabeza. El mmproj de la conversión GGUF contiene 315 tensores e incluye una fila precalculada `mm.image_patch_add` para el tratamiento de parches de imagen.

La conversión se realizó desde la revisión `784410650d12` del modelo original (congelada el 2026-01-23), usando el conversor HF-to-GGUF de llama.cpp con el conversor visual de Molmo2 de Mu2 en el commit `c3d25ece9`. La plantilla de chat se incrustó desde el repositorio de origen. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text): descripción de escenas, objetos, colores y disposición espacial.
- Lectura de texto en imágenes (OCR) y transcripción de rótulos, logotipos y señalización, con verificación publicada sobre un wordmark corporativo real.
- Conversación multi-turno con imágenes intercaladas, gracias a la plantilla de chat embebida y al pipeline conversacional.
- Razonamiento visual básico: respuesta a preguntas sobre el contenido de una imagen.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, audio, vídeo): no disponible en la información proporcionada.

## Casos de uso

- **Descripción automática de imágenes en catálogos de producto**: el modelo genera descripciones en una frase a partir de una imagen, útil para enriquecer fichas de e-commerce. Adecuado por su pipeline image-text-to-text nativo y su licencia Apache 2.0 sin restricciones comerciales.
- **Extracción de texto de documentos escaneados y capturas**: la verificación del autor demuestra lectura correcta de texto, colores y disposición en un logotipo corporativo, lo que lo hace apto para digitalización de rótulos y formularios simples.
- **Accesibilidad: generación de texto alternativo**: integrable en pipelines que procesen imágenes subidas por usuarios para producir descripciones para lectores de pantalla, con la salvedad de que requiere el fork de llama.cpp.
- **Moderación de contenido visual asistida**: clasificación y descripción de imágenes subidas a una plataforma para revisión humana posterior, aprovechando la conversación multi-turno para refinar consultas sobre la misma imagen.
- **Asistente de soporte con capturas de pantalla**: el usuario adjunta una captura de error y el modelo la describe o interpreta; el contexto de 4096 tokens empleado en la verificación es suficiente para una captura y una pregunta breve.
- **Prototipado e investigación en entornos sin GPU**: al poder ejecutarse en CPU con llama.cpp (aunque lento en la codificación visual), sirve para experimentación académica y validación de pipelines multimodales en hardware modesto.
- **Generación de metadatos para archivos de imágenes**: etiquetado semiautomático de bibliotecas fotográficas mediante descripciones cortas y consistentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento medidos son los de la verificación del autor en CPU (Intel i3-2100, sin F16C): codificación visual de 491.094 ms (unos 8 minutos) para una vista de 378x378, con generación de 40 tokens a temperatura 0 y 4 hilos. No se aportan cifras de throughput en GPU.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el quant de texto Q4_K_M ocupa 4,47 GB y el proyector F16 927 MB; en total, alrededor de 5,4 GB de pesos, más overhead de contexto KV. Con 8 GB de VRAM es viable mantener ambos componentes en GPU; con 6 GB conviene dejar el proyector en CPU.
- **GPU recomendadas**: no hay datos medidos en GPU en la información proporcionada. Cualquier GPU con soporte CUDA o Metal de llama.cpp debería acelerar drásticamente la codificación visual frente a la referencia CPU.
- **Cabe en GPU de consumo**: sí, en términos de tamaño de pesos (5,4 GB), en tarjetas de 8 GB o superiores (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, etc.). La viabilidad real depende del soporte del fork para el backend elegido.
- **Vulkan**: **roto** en el build actual. Desviar el codificador visual a una Intel Arc A770 provoca un segfault en `GGML_OP_GET_ROWS` dentro de `clip_image_batch_encode`; es obligatorio usar `--no-mmproj-offload` para mantener el proyector en CPU.
- **Opciones de despliegue**: únicamente `llama-mtmd-cli` del fork `MuataSr/llama.cpp`, rama `molmo2-frozen-b11936`. No hay soporte en vLLM, TGI, Ollama ni llama.cpp upstream en la fecha de la verificación (2026-12-05).
- **Latencia y throughput**: en CPU sin F16C, ~8 minutos por vista de 378x378. No se dispone de cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Soporte llama.cpp upstream |
|---|---|---|---|---|---|
| Molmo2-O-7B (esta ficha) | 7,3B | No disponible | Apache 2.0 | Q4_K_M + mmproj F16 | No (requiere fork de Mu2) |
| Molmo2-4B (misma familia, citado en la model card) | No disponible | No disponible | Apache 2.0 | GGUF de Mu2 | No (mismo fork) |
| Molmo2-8B (misma familia, citado en la model card) | No disponible | No disponible | Apache 2.0 | GGUF de Mu2 | No (mismo fork); visión sin resolver |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye datos de benchmarks ni especificaciones de modelos competidores de otros desarrolladores, por lo que no es posible una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- **Dependencia de un fork no oficial**: el modelo no funciona en llama.cpp upstream; requiere el fork `MuataSr/llama.cpp` en la rama `molmo2-frozen-b11936`. Esto implica riesgo de mantenimiento, falta de auditoría comunitaria amplia y posible divergencia con el upstream.
- **Backend Vulkan roto**: el offload del codificador visual a GPU Vulkan provoca segfault; hay que ejecutar con `--no-mmproj-offload`.
- **Codificación visual muy lenta en CPU antigua**: ~8 minutos por vista en un i3-2100 sin F16C. No apto para producción interactiva sin GPU o CPU moderna.
- **Fuga de marcadores de frame**: en la verificación aparecieron dos tokens literales `<frame_end>` tras la descripción. Es cosmético, pero requiere post-procesado en producción.
- **Aviso de tipo de token al cargar**: llama.cpp advierte que el token `</s>` no es de tipo control y lo sobrescribe; el mismo aviso aparece en las conversiones de Molmo2-4B y Molmo2-8B. Conviene validar el comportamiento de parada en cada pipeline.
- **Visión sin resolver en 8B**: la generación visual funciona en 4B y O-7B, pero sigue sin resolverse en 8B según la model card; no extrapolar el comportamiento entre tamaños.
- **Idiomas no documentados**: no se especifican los idiomas soportados; no asumir buen rendimiento en castellano sin evaluación propia.
- **Riesgo de alucinación**: no hay datos publicados de evaluación de fidelidad; la verificación se limita a una única imagen. En OCR y descripción de documentos conviene validación humana.
- **Sesgos**: no disponible en la información proporcionada.
- **Licencia**: los pesos son Apache 2.0 sin restricciones adicionales para uso comercial; el runtime y el conversor del fork son MIT. Verificar la licencia del modelo base en su repositorio de origen antes de un despliegue comercial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mu2solutions/Molmo2-O-7B-GGUF
- Modelo base: https://huggingface.co/allenai/Molmo2-O-7B
- Fork de llama.cpp con soporte Molmo2: https://github.com/MuataSr/llama.cpp (rama `molmo2-frozen-b11936`)
- Notas de disposición de tokens de imagen: https://github.com/MuataSr/llama.cpp/blob/upstream-b11936/docs/molmo2-image-token-layout.md
- Informe del fallo de Vulkan en visión: https://github.com/MuataSr/llama.cpp/blob/molmo2-v1/docs/molmo2-vulkan-vision-crash.md
- Guía de compilación del fork: https://github.com/MuataSr/llama.cpp/blob/upstream-b11936/docs/build.md
