# GYyxjsj/Ternary-Bonsai-2-9B-NInfer-v3

## Resumen

Ternary-Bonsai-2-9B-NInfer-v3 es un artefacto de conversión de formato para Bonsai 2 Ternary 9B, un modelo de visión y lenguaje de 9B parámetros desarrollado por PrismML con pesos transformer ternarios (aproximadamente 2,16 bits por peso, esquema PQ2_0). El autor de esta publicación, GYyxjsj, no entrena ni ajusta nada: empaqueta el checkpoint GGUF original de PrismML junto con su torre de visión y su capa MTP en un único contenedor `.ninfer` v3 para el motor de inferencia NInfer-all. La arquitectura subyacente es Qwen3.5-9B, con atención híbrida (8 capas de atención completa y 24 de atención lineal GDN), contexto de 262.144 tokens y vocabulario de 248.320 entradas.

El interés de esta ficha es doble. Por un lado, documenta una técnica de cuantización extrema (ternaria, ~2 bits por peso) que reduce un modelo de 9B a un artefacto de 2,95 GB, viable en hardware de consumo. Por otro, expone un caso práctico de portabilidad de motores: el contenedor solo produce salidas correctas con una rama específica de NInfer-all que aplica una rotación Hadamard de 4096 puntos, frente a los 1024 puntos fijos del motor estándar. Con la configuración incorrecta, la rotación es ortogonal y las magnitudes parecen correctas, pero la semántica se pierde y la salida sale corrupta.

El modelo combina pesos de lenguaje ternarios, una torre de visión de 0,46B parámetros cuantizada en Q8_0 y una capa de decodificación especulativa MTP (multi-token prediction) incluida en el mismo contenedor. La licencia es Apache-2.0 en toda la cadena de procedencia (arquitectura Qwen, pesos PrismML y motor NInfer). El artefacto lleva 44 descargas y ninguna interacción social, lo que sugiere una publicación reciente y de nicho, orientada a reproducibilidad más que a uso generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (model_type: qwen3_5_text), transformer híbrido con atención completa y atención lineal GDN |
| Parametros totales | ~8,95 B (lenguaje) + ~0,46 B (torre de visión) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Ternaria PQ2_0 (~2,16 bits/peso) en pesos de lenguaje; Q8_0 en MTP y torre de visión; mezcla q4_g64/q5_g64/q6_g64/q8_g32/bf16 en visión; fp32 en normas y estado de atención lineal |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor NInfer v3 (`.ninfer`); origen GGUF (PQ2_0-MTP y mmproj Q8_0) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido de 32 capas: 8 de atención completa y 24 de atención lineal con mecanismo GDN (gated delta network), intercaladas con una capa de atención completa cada cuatro. El tamaño oculto es 4096, el intermedio 12288, con 16 cabezas de consulta y 4 de clave/valor de dimensión 256. Las capas lineales usan 16 cabezas de clave de 128 dimensiones y 32 de valor de 128, con kernel de convolución 4. El RoPE emplea theta 1e7 con `partial_rotary_factor` 0,25 (64 de 256 dimensiones rotadas) y `mrope_section` [11, 11, 10], lo que indica soporte de RoPE multimodal para visión. La normalización es RMSNorm con epsilon 1e-6 y el embedding y la cabeza LM no están atados (248.320 entradas).

No hay entrenamiento nuevo en esta publicación: es una conversión de contenedor de un checkpoint existente. Los pesos ternarios proceden del checkpoint PQ2_0 de PrismML, con valores agrupados de 128 en 128 y una escala fp16 por grupo, almacenados en dos planos (todos los códigos de 2 bits de una fila primero, luego las escalas). La innovación técnica destacable es la rotación de pesos `W · diag(s) · H` con un bloque Hadamard de 4096 puntos, aplicada en conversión, que el runtime debe replicar sobre las activaciones. La capa MTP (`blk.32.*`) actúa como borrador para decodificación especulativa y viene incluida en el mismo fichero que el modelo de lenguaje, no como adaptador separado.

## Capacidades

- Generación de texto y razonamiento en un modelo de 9B con contexto de 262.144 tokens.
- Comprensión de imágenes: pipeline `image-text-to-text` con torre de visión de 0,46B parámetros y RoPE multimodal (`mrope_section`).
- Decodificación especulativa mediante capa MTP integrada, que acelera la generación al proponer tokens borrador.
- Conversación multi-turno con plantilla de chat de Qwen3.5-9B.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware de consumo: con 2,95 GB de artefacto, el modelo cabe en GPUs de 8-12 GB de VRAM, lo que permite ejecutar un modelo de 9B con visión en estaciones de trabajo modestas o portátiles con GPU dedicada.
- Procesamiento de documentos con imagen: al combinar torre de visión y contexto de 262.144 tokens, se pueden introducir páginas escaneadas o capturas y hacer preguntas sobre su contenido en una sola pasada.
- Reproducción y verificación de cuantizaciones ternarias: el artefacto incluye un `conversion.json` de 317 KB con procedencia, métodos y fuentes por tensor, útil para investigadores que auditen esquemas de cuantización de 2 bits.
- Investigación en decodificación especulativa: la capa MTP empaquetada permite medir la ganancia de throughput frente a decodificación autoregresiva estándar en el mismo contenedor.
- Asistentes conversacionales de contexto largo: con 262.144 tokens se pueden mantener conversaciones o sesiones de análisis sobre corpus extensos sin truncamiento agresivo.
- Desarrollo de motores de inferencia alternativos: sirve como caso de prueba para validar implementaciones de rotación Hadamard y almacenamiento ternario en dos planos, comparando salidas contra la rama de referencia `bonsai9b-hadamard-block`.
- Evaluación de licencias permisivas: toda la cadena es Apache-2.0, lo que facilita su integración en productos comerciales sin obligaciones de copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto ocupa 2,95 GB en disco; con overhead de runtime, caché KV y activaciones, se estima un consumo de 4-6 GB para contexto moderado, aunque no hay cifras oficiales publicadas.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más de VRAM, dado el tamaño del artefacto.
- Opciones de despliegue: motor NInfer-all, concretamente la rama `bonsai9b-hadamard-block`; el motor estándar en `b38f001` carga el fichero pero produce salida corrupta. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este contenedor.
- Latencia y throughput: no disponibles. La capa MTP está pensada para decodificación especulativa, pero no se publican métricas.
- Variables de entorno requeridas: `NINFER_FORCE_KV_HEADS=4` y `NINFER_HADAMARD_BLOCK=4096`; ejemplo de arranque con `--max-context 32768 --default-max-tokens 8192`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ternary-Bonsai-2-9B-NInfer-v3 | ~8,95 B + 0,46 B | 262.144 | Ternaria ~2,16 bits | Sí | Apache-2.0 | Hugging Face (44 descargas) |
| prism-ml/Ternary-Bonsai-2-9B-gguf | ~9 B | no disponible | Ternaria PQ2_0 en GGUF | Sí (mmproj separado) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B | ~9 B | no disponible | BF16 original | no disponible | Apache-2.0 | Hugging Face |

La comparativa con alternativas de otros autores no está disponible en la información proporcionada; los tres modelos listados pertenecen a la misma cadena de procedencia.

## Limitaciones y advertencias

- El motor NInfer-all estándar en el commit `b38f001` produce salida corrupta con este artefacto por el desajuste entre la rotación Hadamard de 1024 y 4096 puntos; es imprescindible usar la rama `bonsai9b-hadamard-block`.
- La cuantización ternaria de ~2,16 bits por peso implica una pérdida de precisión considerable frente al modelo en BF16; no se han publicado evaluaciones que cuantifiquen esa degradación.
- Riesgo de alucinación inherente a modelos de lenguaje de 9B, no mitigado ni documentado en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; la plantilla de chat proviene de Qwen3.5-9B, pero no se confirma cobertura multilingüe.
- Soporte de tool calling y agentes no confirmado; no asumir su disponibilidad en producción.
- El modelo base es un artefacto de nicho con 44 descargas y sin validación comunitaria amplia; conviene verificar el SHA256 (`fe66e131...829a4a`) antes de desplegar.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del checkpoint original de PrismML y de la arquitectura Qwen3.5.
- El contexto máximo de 262.144 tokens exige memoria KV proporcional; el ejemplo de arranque limita a 32.768 tokens por defecto.

## Enlaces

- [Hugging Face: GYyxjsj/Ternary-Bonsai-2-9B-NInfer-v3](https://huggingface.co/GYyxjsj/Ternary-Bonsai-2-9B-NInfer-v3)
- [Checkpoint fuente: prism-ml/Ternary-Bonsai-2-9B-gguf](https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf)
- [Arquitectura y tokenizer: Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
- [Motor NInfer-all (rama bonsai9b-hadamard-block)](https://github.com/GYyxjsj/ninfer-all/tree/bonsai9b-hadamard-block)
- [Repositorio base: iamwavecut/ninfer-all](https://github.com/iamwavecut/ninfer-all)
