# mu2solutions/Molmo2-8B-GGUF

## Resumen

Molmo2-8B-GGUF es la conversión al formato GGUF del modelo multimodal Molmo2-8B desarrollado por el Allen Institute for AI (Ai2). Se trata de un modelo de visión-lenguaje que combina un codificador visual SigLIP con un proyector de cross-attention con pooling sobre un backbone de texto Qwen3-8B. Esta conversión, publicada por Mu2 Solutions, permite ejecutar el modelo mediante llama.cpp, aunque con importantes limitaciones que se detallan a continuación.

El modelo base tiene 8.190.817.280 parámetros y está publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. La relevancia de esta conversión radica en que facilita el despliegue local del modelo sin necesidad de infraestructura de GPU de datacenter, si bien el soporte de llama.cpp para Molmo2 es experimental y no está integrado en el repositorio upstream.

Es crítico señalar que la generación de visión en esta conversión concreta del modelo de 8B presenta un fallo no resuelto: el modelo no describe imágenes, emitiendo únicamente tokens de relleno. El texto funciona correctamente, pero la funcionalidad multimodal está rota en esta variante específica. Para visión, el autor recomienda usar las variantes de 4B o O-7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: SigLIP ViT (vision) + pooling cross-attention projector + Qwen3-8B (texto) |
| Parametros totales | 8.190.817.280 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (texto); F16 para el proyector multimodal |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos); MIT (runtime y conversor del fork) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Molmo2-8B emplea una arquitectura multimodal compuesta por tres elementos: un codificador visual SigLIP ViT, un proyector de cross-attention con pooling y un backbone de texto basado en Qwen3-8B (arquitectura `qwen3`). El proyector multimodal (`mmproj`) es de tipo `clip` con 315 tensores e incluye el ViT SigLIP, la cross-attention con pooling y un proyector SwiGLU, con una `projection_dim` de 4096. La frecuencia base de RoPE es de 1.000.000, leída de la configuración del modelo fuente y verificada contra el `config.json` publicado por Ai2.

La conversión a GGUF se realizó desde la revisión `e28fa28597e5` de `allenai/Molmo2-8B` (congelada el 2026-01-23), usando el conversor HF-to-GGUF de llama.cpp con el conversor de visión Molmo2 propio de Mu2 en el commit `c3d25ece9`. La plantilla de chat está embebida desde el repositorio fuente. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto: verificado funcionalmente mediante el endpoint de completado de `llama-server`.
- Generación multimodal (visión): el grafo de codificación de imagen se ejecuta hasta completarse, pero la generación de descripciones está rota en esta variante de 8B (ver limitaciones).
- Capacidad de conversación multi-turno: el modelo incluye plantilla de chat embebida y tag `conversational`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidad especial: entrada de imagen con vistas de 378x378 píxeles procesadas por el codificador SigLIP.

## Casos de uso

- Generación de texto en local: el modelo puede usarse como LLM de texto de 8B parámetros con cuantización Q4_K_M (5,03 GB), adecuado para despliegue en hardware modesto mediante `llama-server -m Molmo2-8B-text-Q4_K_M.gguf --jinja -c 8192`.
- Investigación sobre arquitecturas multimodales: sirve como referencia para estudiar la integración de codificadores SigLIP con backbones Qwen3 en el ecosistema llama.cpp, especialmente para desarrolladores que trabajen en el fork de Mu2.
- Reproducción y depuración del fallo de visión: el comando de reproducción del bug se conserva explícitamente para que la comunidad pueda diagnosticar la interfaz entre los embeddings de imagen y el modelo de texto.
- Procesamiento de texto con contexto de 8192 tokens: útil para tareas de resumen, extracción de información o generación de contenido donde no se requiera entrada visual.
- Desarrollo de conversores GGUF: el conversor `conversion/molmo2.py` y las notas sobre el layout de tokens de imagen (`docs/molmo2-image-token-layout.md`) son material de referencia para quienes conviertan otros modelos multimodales.
- Evaluación comparativa de cuantizaciones: al ofrecer F16, Q8_0 y Q4_K_M del mismo modelo de texto, permite medir el impacto de la cuantización en calidad y rendimiento sobre una arquitectura Qwen3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento medidos son de verificación funcional en el "OG Rig" de Mu2 (Intel i3-2100, sin GPU, sin F16C):

| Prueba | Resultado |
|---|---|
| Codificación de imagen (378x378, 1 vista) | 493.673 ms y 502.118 ms en dos ejecuciones (CPU i3-2100) |
| Codificación de imagen (Intel Arc A770) | ~0,6 s por vista (referencia del autor) |
| Generación de texto (`The capital of France is`) | ` Paris. The capital of France is Paris. The capital of France is Paris.` |

## Requisitos de hardware

- VRAM estimada para inferencia (solo texto): Q4_K_M ~5 GB, Q8_0 ~8,7 GB, F16 ~16,4 GB. El proyector multimodal F16 añade ~943 MB.
- GPU recomendadas: no se especifican en la información; el autor verificó con CPU (i3-2100) y con Intel Arc A770 para la codificación visual.
- Cabe en GPU de consumo: sí, las cuantizaciones Q4_K_M y Q8_0 del texto caben en GPUs consumer con 8-12 GB de VRAM; F16 requiere ~16 GB o más.
- Opciones de despliegue: `llama-server` y `llama-mtmd-cli` del fork `MuataSr/llama.cpp`, rama `molmo2-frozen-b11936` (basada en el build upstream `b11936`). No es compatible con llama.cpp upstream (verificado en v1.0.0, build 12359: cero coincidencias de `molmo2` en el árbol de código).
- Latencia y throughput: la codificación visual es intensiva en CPU (~8 minutos por vista de 378x378 en i3-2100 sin F16C; ~0,6 s en Intel Arc A770). No hay datos de throughput de generación de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Vision | Licencia | Estado en llama.cpp | Notas |
|---|---|---|---|---|---|
| Molmo2-8B-GGUF (este) | 8,19 B | Rota en generación | Apache 2.0 | Solo fork de Mu2 | Texto funcional; visión no describe |
| Molmo2-4B-GGUF | ~4 B (no confirmado) | Funcional | Apache 2.0 | Solo fork de Mu2 | Recomendado por el autor para visión |
| Molmo2-O-7B-GGUF | ~7 B (no confirmado) | Funcional | Apache 2.0 | Solo fork de Mu2 | Recomendado por el autor para visión |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Fallo crítico de visión: en esta variante de 8B, dada una imagen y el prompt `Describe this image in one sentence.`, el modelo emite `The image<im_patch><frame_start>` seguido de espacios en blanco hasta agotar el presupuesto de tokens (probado con 40 y 90 tokens). No describe la imagen.
- El fallo se ha aislado descartando la plantilla de chat (idéntica byte a byte a la del 4B, 3.169 caracteres), los metadatos del tokenizer, los metadatos del proyector (salvo `projection_dim`) y la presencia/forma/tipo de todos los tensores. Se atribuye a la interfaz entre los embeddings de imagen y el modelo de texto, y requiere comparación capa por capa contra una referencia de transformers.
- Soporte no upstream: el modelo solo carga en el fork experimental `MuataSr/llama.cpp` (rama `molmo2-frozen-b11936`), no en llama.cpp oficial.
- Proyector reemplazado el 2026-09-28: la versión anterior (`mm.pool.kv` fusionado, sin `mm.image_patch_add`) falla al cargar con `unable to find tensor mm.pool.k.weight`. Es necesario descargar la versión actual (943.346.336 bytes).
- Codificación visual intensiva en CPU: ~8 minutos por vista de 378x378 en hardware sin F16C; requiere GPU para uso práctico.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; aplicable el riesgo general de los LLM.
- Restricciones de licencia: pesos Apache 2.0 sin restricciones adicionales; runtime y conversor MIT. Uso comercial permitido.
- Idiomas soportados: no especificados; no se garantiza cobertura multilingüe.
- Longitud de contexto: no documentada; el ejemplo de uso fija `-c 8192`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mu2solutions/Molmo2-8B-GGUF
- Modelo base: https://huggingface.co/allenai/Molmo2-8B
- Fork de llama.cpp: https://github.com/MuataSr/llama.cpp (rama `molmo2-frozen-b11936`)
- Notas sobre layout de tokens de imagen: https://github.com/MuataSr/llama.cpp/blob/upstream-b11936/docs/molmo2-image-token-layout.md
- Variante recomendada para visión (4B): https://huggingface.co/mu2solutions/Molmo2-4B-GGUF
- Variante recomendada para visión (O-7B): https://huggingface.co/mu2solutions/Molmo2-O-7B-GGUF
