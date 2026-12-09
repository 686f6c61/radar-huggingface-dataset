# masahiroid/japanese-reranker-xsmall-v2-coreai

## Resumen

`masahiroid/japanese-reranker-xsmall-v2-coreai` es una conversión no oficial del reranker japonés `hotchpotch/japanese-reranker-xsmall-v2` al runtime Core AI de Apple, el sucesor de Core ML para ejecución de modelos en dispositivo en iOS y macOS 27 o superior. El modelo original, basado en ModernBERT-Ja con unos 37 millones de parámetros, resuelve el problema de reordenar (reranking) pares de consulta y documento según su relevancia semántica, una pieza habitual en pipelines de búsqueda y RAG.

La relevancia de esta conversión es que traslada un reranker ligero al Neural Engine y a la GPU de los dispositivos Apple, con pesos en float16 y longitudes de secuencia fijas de 128, 256 y 512 tokens. La salida es un logit crudo al que hay que aplicar una sigmoide para obtener una puntuación de relevancia entre 0 y 1. El autor valida la conversión contra la referencia PyTorch en fp32 y reporta una diferencia absoluta de 0,0078 en el logit en las tres longitudes.

El repositorio ocupa 0,2 GB e incluye el script `reranker_xsmall_ane.py`, necesario para entender o reproducir la conversión. Está publicado bajo licencia MIT y soporta japonés e inglés, lo que lo hace útil para aplicaciones de búsqueda bilingüe en el ecosistema Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-Ja (transformer encoder), conversión a Core AI con layout BC1S, proyecciones basadas en Conv2d y atención explícita por cabeza |
| Parametros totales | ~37 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | secuencias fijas de 128, 256 y 512 tokens (tres variantes empaquetadas) |
| Tipos de cuantizacion | float16 (único formato empaquetado) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | MIT |
| Formato de pesos | `.aimodel` (Core AI), con script Python `reranker_xsmall_ane.py` para reproducción |

## Arquitectura y entrenamiento

El modelo subyacente es un encoder ModernBERT en su variante japonesa, con aproximadamente 37 millones de parámetros, adaptado como clasificador de pares: la consulta y el documento se tokenizan conjuntamente como una secuencia de par, y la cabeza de salida aplica pooling sobre el token CLS seguido de una capa de clasificación que produce un logit de relevancia. La conversión a Core AI reescribe el modelo desde cero para el Neural Engine, siguiendo el mismo enfoque que la conversión previa `masahiroid/ruri-v3-130m-coreai`: layout BC1S, proyecciones implementadas como Conv2d y atención con cabezas explícitas. La cabeza de salida se sustituye respecto al modelo de embeddings (que usaba mean-pooling y normalización L2) por el pooling de CLS y la capa de clasificación propia del reranker.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si el modelo original empleó RLHF o DPO; esos datos corresponden al modelo base `hotchpotch/japanese-reranker-xsmall-v2` y no se detallan en la información proporcionada. La innovación técnica destacable de esta ficha es la propia conversión: implementación orientada a Neural Engine con validación numérica frente a la referencia PyTorch, y empaquetado de tres longitudes de secuencia fijas para evitar recompilaciones en tiempo de ejecución.

## Capacidades

- Puntuación de relevancia consulta-documento: devuelve un logit que, tras aplicar sigmoide, se interpreta como probabilidad de relevancia en el rango [0, 1].
- Reranking en pipelines de recuperación: reordena una lista candidata de documentos recuperados por un buscador de primera fase.
- Procesamiento bilingüe japonés-inglés en pares de consulta y documento.
- Ejecución en dispositivo en Neural Engine y GPU de Apple, validada en ambas unidades de cómputo.
- Tres ventanas de entrada fijas (128, 256 y 512 tokens) para ajustar coste y cobertura según la longitud del par.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades de agente: es exclusivamente un modelo de ranking.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica en aplicaciones iOS y macOS: tras una recuperación inicial por embeddings, el reranker reordena los candidatos localmente en el Neural Engine, sin enviar consultas ni documentos a un servidor.
- RAG en dispositivo para asistentes japoneses: dado un contexto recuperado, el modelo puntúa cada fragmento frente a la pregunta del usuario y selecciona los más relevantes antes de pasarlos a un modelo generador.
- Filtrado de prompt injection en demos y prototipos: la demo Ruri Atlas muestra cómo un prompt inyectado cae en una zona del mapa de embeddings, y el reranker permite puntuar la relevancia de fragmentos sospechosos.
- Atención al cliente bilingüe: reordenar respuestas candidatas de una base de conocimiento en japonés e inglés según la consulta del usuario, con latencia baja al ejecutarse en dispositivo.
- Moderación y priorización de contenido: puntuar pares consulta-documento para ordenar colas de revisión o destacar resultados relevantes en aplicaciones de lectura.
- Evaluación offline de sistemas de recuperación: usar el logit como métrica de relevancia para comparar configuraciones de indexado o de chunking sin depender de servicios externos.
- Aplicaciones de privacidad estricta: al ejecutarse íntegramente en el dispositivo, encaja en escenarios donde el texto no puede salir del terminal del usuario.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros). El único dato de rendimiento disponible es la comparación numérica frente a la referencia PyTorch en fp32:

| Objetivo | Diferencia absoluta de logit seq128 | seq256 | seq512 |
|---|---|---|---|
| Especialización GPU | 0,0078 | 0,0078 | 0,0078 |
| Especialización Neural Engine | 0,0078 | 0,0078 | 0,0078 |

Las puntuaciones tras sigmoide coinciden: 0,99949 en PyTorch frente a 0,999 en Core AI, sobre un par real de consulta y documento japonés con relleno hasta 26 tokens reales de 128. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Ejecución prevista en dispositivos Apple con iOS o macOS 27 o superior, con Neural Engine o GPU compatibles.
- El modelo base tiene unos 37 millones de parámetros en float16, por lo que el peso de los pesos ronda los 75 MB; el repositorio completo ocupa 0,2 GB.
- No se especifican requisitos de VRAM ni de memoria unificada; al ser un modelo en dispositivo, la restricción relevante es la memoria disponible en el terminal Apple.
- No se documenta compatibilidad con GPU de escritorio NVIDIA (A100, H100, RTX 4090) ni con aceleradores no Apple.
- Opciones de despliegue: runtime `coreai.runtime` con el paquete `coreai-core==1.0.0b3`, junto con `transformers`, `torch`, `sentencepiece`, `protobuf` y `numpy`; el ejemplo se ejecuta con `uv run`.
- No se publican datos de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| masahiroid/japanese-reranker-xsmall-v2-coreai | ~37 M | 128 / 256 / 512 tokens fijos | `.aimodel` (Core AI) | MIT | Hugging Face, ejecución en dispositivo Apple |
| hotchpotch/japanese-reranker-xsmall-v2 (modelo base) | ~37 M | no disponible en la información | safetensors (PyTorch) | no disponible en la información | Hugging Face |
| masahiroid/ruri-v3-130m-coreai | ~130 M | no disponible en la información | `.aimodel` (Core AI) | no disponible en la información | Hugging Face, modelo de embeddings, no reranker |

La comparativa se limita a los modelos citados en la información disponible; no se dispone de datos de otros rerankers japoneses ligeros para contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Es una conversión comunitaria, no una publicación oficial del autor del modelo original; la responsabilidad sobre la calidad del modelo base recae en `hotchpotch`.
- Solo se empaqueta en float16 y con longitudes de secuencia fijas; pares más largos que 512 tokens quedan truncados.
- El modelo no genera texto ni razona: cualquier uso fuera del ranking de pares es inadecuado.
- No se documentan sesgos conocidos, pero al estar entrenado principalmente para japonés e inglés, su comportamiento en otros idiomas no está garantizado.
- Riesgo de alucinación no aplica en sentido generativo, pero la puntuación de relevancia puede ser poco fiable en dominios alejados de los datos de entrenamiento del modelo base.
- La licencia MIT permite uso comercial, aunque conviene verificar la licencia del modelo base y de los datos de entrenamiento originales antes de desplegarlo en producción.
- Requiere iOS o macOS 27 o superior y el runtime Core AI, lo que limita su uso a dispositivos Apple recientes.
- El repositorio incluye auditoría de seguridad con `model-audit-lite` y un ML-BOM reproducible; se recomienda revisar `SECURITY.md` antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/japanese-reranker-xsmall-v2-coreai
- Modelo base: https://huggingface.co/hotchpotch/japanese-reranker-xsmall-v2
- Conversión previa del mismo autor: https://huggingface.co/masahiroid/ruri-v3-130m-coreai
- Demo Ruri Atlas: https://huggingface.co/spaces/masahiroid/ruri-atlas
- Documentación de Core AI de Apple: https://developer.apple.com/documentation/coreai
- Herramienta de auditoría: https://github.com/masahiroid/model-audit-lite
