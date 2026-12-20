# Jinseungjoon/MasterOfTranslate-Chinese-English-Translation-GGUF

## Resumen

MasterOfTranslate (MOT) es un modelo de traducción bidireccional chino-inglés derivado de Qwen3.5-4B mediante fine-tuning con LoRA. Lo desarrolla Jensen Tan (usuario Jinseungjoon) y se publica en diciembre de 2026 bajo licencia Apache 2.0, en formato GGUF para su uso con llama.cpp y Ollama. El objetivo es ofrecer traducción local de calidad con requisitos de hardware modestos, sin depender de servicios en la nube.

El punto técnico más destacable es el proceso de entrenamiento: el LoRA (rango 8, alpha 16) se aplicó sobre una base GGUF ya cuantizada a Q4_K_M, entrenada en una NVIDIA GeForce RTX 4060 Laptop con 8 GB de VRAM. Posteriormente se fusionaron los pesos y se exportaron a GGUF en dos variantes (Q8_0 y BF16). Conviene tener presente que la variante BF16 no recupera la precisión perdida en la cuantización Q4_K_M original, tal y como advierte el propio autor.

El modelo hereda de Qwen3.5-4B la arquitectura y el soporte multilingüe, pero está especializado en el par zh-en. Incluye además un proyector visual opcional (mmproj-F16.gguf) cuya calidad de traducción de imágenes no ha sido evaluada. El repositorio tiene 13,6 GB y, en el momento de la consulta, registra 0 descargas y 1 like.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B) |
| Parámetros totales | 4B (según el modelo base Qwen/Qwen3.5-4B; el recuento no está verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los ejemplos usan `-c 4096`) |
| Tipos de cuantización | Q8_0 (4,48 GB), BF16 (8,42 GB); base de entrenamiento Q4_K_M |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b11960), más proyector `mmproj-F16.gguf` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer de 4.000 millones de parámetros. El fine-tuning se realizó con LoRA de rango 8, alpha 16 y dropout 0, usando PyTorch, Unsloth y PEFT sobre una base en formato GGUF Q4_K_M. El entrenamiento se ejecutó en una NVIDIA GeForce RTX 4060 Laptop GPU con 8 GB de VRAM. Tras el ajuste se fusionaron los pesos y se exportaron con llama.cpp b11960, con conversión de compatibilidad sin MTP donde fue necesario.

Un detalle relevante para evaluar la calidad: al entrenar sobre una base ya cuantizada a Q4_K_M, el modelo arrastra la pérdida de información de esa cuantización. El autor lo indica explícitamente: la exportación BF16 describe el formato de almacenamiento de los pesos, no la precisión original de entrenamiento. No se han publicado datos sobre el volumen o la composición del dataset de traducción, ni sobre el uso de RLHF o DPO.

## Capacidades

- Traducción bidireccional chino-inglés: el pipeline declarado es `translation` y los ejemplos de la model card muestran respuestas correctas en ambos sentidos (`你好` → `{Hello}`, `Good morning.` → `{早上好。}`).
- Generación de texto conversacional, ya que hereda las capacidades del modelo base Qwen3.5-4B.
- Modo razonamiento desactivable: los ejemplos usan `--reasoning off`, lo que sugiere que el modelo base incorpora etiquetas think que pueden desactivarse para traducción directa.
- Soporte de plantilla de chat embebida, necesaria para el formato de entrada con llaves `{texto}`.
- Capacidad visual experimental: el proyector `mmproj-F16.gguf` carga correctamente en llama-server, pero la calidad de traducción de imágenes no ha sido evaluada.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue local vía llama.cpp y Ollama.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Traducción local de documentos zh-en en entornos sin conexión: el modelo puede ejecutarse íntegramente en local con llama.cpp u Ollama, lo que lo hace adecuado para organismos o empresas que no pueden enviar texto a servicios externos.
- Traducción de correos y mensajes en tiempo real: con Q8_0 (4,48 GB) cabe en GPUs de consumo como la RTX 4060 del propio autor, permitiendo un servicio de traducción de baja latencia en un portátil.
- Integración en pipelines de localización de software: mediante la API local de llama-server (puerto 8080) se pueden traducir cadenas de interfaz o documentación de forma programática con los scripts de ejemplo incluidos.
- Atención al cliente bilingüe: el modelo puede gestionar conversaciones multi-turno en chino e inglés usando la plantilla de chat embebida, aunque la ventana de contexto efectiva no está documentada.
- Traducción de subtítulos o transcripciones: el formato de entrada con llaves y la generación acotada (`-n 128`) permiten procesar segmentos cortos de texto de forma reproducible con temperatura 0.
- Evaluación comparativa de cuantizaciones: el repositorio incluye dos variantes (Q8_0 y BF16) pensadas para comparar el impacto de la cuantización en la calidad de traducción, útil en investigación sobre despliegue eficiente.
- Traducción de imágenes (experimental): con el proyector visual opcional se puede intentar traducir texto en imágenes, aunque el autor advierte que no hay evaluación de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye un archivo `benchmark.json` y un directorio `evaluation/` con experimentos comparativos, pero no se han proporcionado sus cifras. Los únicos resultados observados son cualitativos: en Q8_0 con llama.cpp b11960, `你好` devuelve `{Hello}` y `Good morning.` devuelve `{早上好。}`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB para Q8_0 y 8,4 GB para BF16, más memoria de runtime (el autor indica que los tamaños excluyen la memoria adicional).
- GPU recomendadas: el propio autor entrenó en una RTX 4060 Laptop (8 GB), por lo que Q8_0 cabe en GPUs de consumo de 8 GB o superiores. Para BF16 se recomienda al menos 12 GB. No hay datos para A100 o H100, aunque son sobradamente suficientes.
- Cabe en GPU de consumo: sí, Q8_0 en RTX 4060 o superior; BF16 requiere una GPU de gama media-alta.
- Opciones de despliegue: llama.cpp (b11960 o superior con soporte Qwen3.5), llama-server, llama-cli, Ollama (probado con 0.40.24) y el lanzador `start.py` incluido.
- Latencia y throughput: no disponibles. El ejemplo de CLI limita la generación a 128 tokens por turno; no se publican métricas de velocidad.
- Nota de disco: el repositorio ocupa 13,6 GB; Ollama puede duplicar los pesos al importar, por lo que hay que reservar espacio adicional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| MasterOfTranslate (Qwen3.5-4B) | 4B | No disponible | zh, en | Apache 2.0 | GGUF |
| Qwen3.5-4B (base) | 4B | No disponible | Multilingüe | No disponible | Múltiple |
| Alternativas de traducción zh-en de 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de traducción. La comparación más directa es con el modelo base Qwen3.5-4B: MOT es un ajuste especializado en traducción zh-en, pero parte de una base cuantizada a Q4_K_M, por lo que su calidad en tareas generales puede ser inferior a la del original. No se han identificado en la información proporcionada otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- La base de entrenamiento estaba cuantizada a Q4_K_M: la variante BF16 no recupera la precisión perdida, tal y como advierte el autor.
- Solo cubre chino e inglés; no hay soporte documentado para otros idiomas.
- La calidad de traducción de imágenes no ha sido evaluada; el proyector visual es experimental.
- El modelo puede retener las llaves `{` `}` de la plantilla de entrada en la respuesta, según indica la model card.
- No hay datos publicados sobre el dataset de entrenamiento, sesgos, tasas de alucinación ni evaluación cuantitativa.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5-4B conviene verificar las condiciones del modelo base (no disponibles en la información proporcionada).
- El repositorio tiene 0 descargas y 1 like: es un modelo recién publicado y sin validación comunitaria.
- El lanzador `start.py` solo se ha probado en Windows; Linux y macOS están sin probar según el autor.
- La longitud de contexto efectiva no está documentada; los ejemplos usan 4096 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/Jinseungjoon/MasterOfTranslate-Chinese-English-Translation-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Changelog (referenciado en la model card): CHANGELOG.md
- Evaluación (referenciada en la model card): evaluation/README.md
- Parámetros de entrenamiento (referenciado): TRAINING.md
- Checksums (referenciado): SHA256SUMS
- Estado de benchmarks (referenciado): benchmark.json
- Ejemplos de código (referenciado): examples/README.md
- Lanzador local (referenciado): start.py
- Modelfiles de Ollama (referenciado): ModelFile/Modelfile.Q8
