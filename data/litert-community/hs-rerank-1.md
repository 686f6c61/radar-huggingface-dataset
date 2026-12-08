# litert-community/hs-rerank-1

## Resumen

hs-rerank-1 (LiteRT) es la conversión al formato LiteRT/TFLite del reranker multilingüe hindsight-ai/hs-rerank-1, publicada por la comunidad litert-community. Su propósito es ejecutar la reordenación de pares consulta-documento directamente en teléfonos Android, aprovechando aceleradores NPU, GPU y CPU mediante el runtime ai-edge-litert. El modelo base es un reranker tipo cross-encoder (pipeline text-ranking) que asigna una probabilidad de relevancia a cada par, y esta versión lo empaqueta en archivos .tflite con ventanas fijas de tokens.

La relevancia actual del modelo reside en su enfoque de despliegue en dispositivo: en un Galaxy S26 con Snapdragon, un par de hasta 128 tokens se procesa en 3,3 ms en NPU, 3,6 ms en GPU a FP16 y 7,1 ms en CPU. Esto lo hace adecuado para búsqueda local sobre notas o datos privados sin enviar información a la nube. El repo ocupa 1,0 GB e incluye variantes con ventanas de 128, 256, 512 y 1024 tokens, además de dos estrategias de entrada (IDs de tokens o embeddings precalculados).

La licencia es MIT y el modelo cubre ocho idiomas (inglés, español, francés, alemán, portugués, japonés, coreano y chino). No se dispone de datos sobre el tamaño de parámetros del modelo base en la información proporcionada; solo se conoce la dimensión de embedding de la tabla de tokens (384) y el vocabulario (256.000 entradas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer para ranking de texto (base: hindsight-ai/hs-rerank-1), convertido a LiteRT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas fijas de 128, 256, 512 y 1024 tokens por par consulta-documento (incluyendo 3 tokens especiales) |
| Tipos de cuantizacion | FP16, INT8 (variantes `_fp16_int8emb` y `_embeds_fp16`) |
| Idiomas soportados | en, es, fr, de, pt, ja, ko, zh |
| Licencia | MIT |
| Formato de pesos | TFLite (LiteRT), tabla de embeddings en binario FP16 (`tok_embeddings_fp16.bin`) y tokenizer JSON |
| Dimension de embedding | 384 |
| Tamano del vocabulario | 256.000 |
| Tamano del repo | 1,0 GB |

## Arquitectura y entrenamiento

El modelo base es un reranker cross-encoder: recibe conjuntamente la consulta y el documento, y produce un logit que, tras aplicar sigmoide, se interpreta como probabilidad de relevancia. La conversión a LiteRT ofrece dos modos de entrada: uno que acepta `input_ids` directamente y otro que acepta `inputs_embeds` precalculados a partir de una tabla de embeddings FP16 de 256.000 × 384. Esta separación permite elegir entre menor latencia (embeddings precalculados) o menor huella de memoria (IDs con tabla externa).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La model card de esta conversión se centra en los detalles de despliegue y validación numérica, no en el proceso de entrenamiento. La innovación técnica destacable es la cuantización específica por acelerador: los archivos `_fp16_int8emb` están pensados para CPU y GPU a FP32, mientras que los `_embeds_fp16` se destinan a GPU a FP16 y NPU. La validación reportada mantiene las probabilidades dentro de 0,016 del modelo float32 del publicador en 8.002 pares de prueba.

## Capacidades

- Reordenación de pares consulta-documento con salida de probabilidad de relevancia calibrada.
- Procesamiento multilingüe en ocho idiomas, incluyendo español, con evaluación de ejemplo en castellano.
- Ejecución en dispositivo Android mediante LiteRT, con aceleración en NPU, GPU y CPU.
- Dos modos de inferencia: por IDs de tokens o por embeddings precalculados.
- Integración con el modelo de embeddings hs-embed-1 para pipelines de búsqueda en dos fases (recuperación y reordenación).
- Ventanas configurables de 128 a 1024 tokens para ajustar latencia y cobertura.
- No soporta tool calling, agentes ni generación de texto: es exclusivamente un modelo de ranking.
- No dispone de modo de razonamiento extendido ni capacidades de visión o audio.

## Casos de uso

- Búsqueda local en notas personales en Android: la app notes-rerank descarga hs-embed-1 y este reranker, recupera candidatos y los reordena en el dispositivo; el reranker aporta la precisión final sin salir del teléfono.
- Asistentes de productividad offline: reordenar resultados de búsqueda sobre documentos del usuario (correos, notas, PDFs locales) con latencias de milisegundos en NPU, preservando la privacidad.
- RAG en el borde para aplicaciones móviles: usar la variante L1024 para pares largos y reordenar los fragmentos recuperados antes de pasarlos a un LLM local o remoto.
- Filtrado de candidatos en sistemas de recomendación de contenido textual: puntuar pares consulta-artículo en tiempo real en el dispositivo para personalizar sin backend.
- Atención al cliente en apps móviles: priorizar respuestas de una base de conocimiento local según la consulta del usuario, con la ventana L256 como equilibrio entre cobertura y latencia.
- Moderación o triaje de contenido multilingüe: puntuar la relevancia de mensajes frente a políticas o categorías definidas, aprovechando el soporte de ocho idiomas.
- Evaluación de calidad de recuperación en pipelines de CI: ejecutar el reranker en CPU con la variante `_fp16_int8emb` para validar rankings en pruebas automatizadas sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible. La model card sí reporta métricas de latencia y fidelidad numérica:

| Metrica | Valor |
|---|---|
| Latencia NPU (Galaxy S26, par de 128 tokens) | 3,3 ms |
| Latencia GPU FP16 (Galaxy S26, par de 128 tokens) | 3,6 ms |
| Latencia CPU (Galaxy S26, par de 128 tokens) | 7,1 ms |
| Desviacion maxima vs. float32 (`_fp16_int8emb`, CPU y GPU FP32) | 0,016 en 8.002 pares |
| Desviacion maxima vs. float32 (`_embeds_fp16`, Galaxy S26) | 0,008 en 1.002 pares |

## Requisitos de hardware

- Despliegue principal en teléfonos Android con runtime ai-edge-litert 2.3.0; requiere tokenizers 0.23.3 y numpy 2.5.4 para la prueba en escritorio.
- En dispositivo: NPU (Snapdragon en Galaxy S26), GPU (FP16 o FP32 según variante) y CPU multihilo (4 hilos en el ejemplo).
- En escritorio: ejecutable en CPU con ai-edge-litert; no se especifican requisitos de VRAM porque el modelo está orientado a TFLite y no a GPUs de servidor.
- VRAM estimada para inferencia en GPU de escritorio: no disponible.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el runtime previsto es LiteRT.
- Huella de almacenamiento: repo de 1,0 GB, con múltiples variantes de ventana y estrategia de entrada.

## Comparativa con modelos similares

No se dispone de datos de parámetros ni de benchmarks del modelo base en la información proporcionada, por lo que la comparación cuantitativa con alternativas como bge-reranker, Cohere Rerank o cross-encoders de Sentence Transformers no puede realizarse con rigor.

| Modelo | Parametros | Contexto | Licencia | Despliegue en dispositivo |
|---|---|---|---|---|
| hs-rerank-1 (LiteRT) | no disponible | 128-1024 tokens | MIT | Sí (LiteRT, Android) |
| Alternativas de reranking tipo cross-encoder | no disponible | no disponible | variable | generalmente no |

## Limitaciones y advertencias

- Ventana fija por archivo: si el par supera la ventana, hay que usar una variante mayor o truncar; la model card advierte de ello con un error explícito.
- Solo ranking: no genera texto, no soporta tool calling ni agentes; su uso está acotado a puntuar pares.
- Sesgos del modelo base no documentados en la información disponible; al ser multilingüe, puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación no aplica en el sentido generativo, pero la calibración de probabilidades puede degradarse fuera del dominio de entrenamiento.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento originales.
- El rendimiento reportado se midió en hardware concreto (Galaxy S26, Pixel 11 Pro); en otros dispositivos la latencia y la fidelidad numérica pueden variar.
- La model card indica que la velocidad "sigue optimizándose", por lo que las cifras pueden cambiar en futuras revisiones.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/hs-rerank-1
- Modelo base: https://huggingface.co/hindsight-ai/hs-rerank-1
- Modelo de embeddings complementario: https://huggingface.co/litert-community/hs-embed-1
- App de ejemplo notes-rerank: https://github.com/john-rocky/LiteRT-Models/tree/main/notes-rerank
