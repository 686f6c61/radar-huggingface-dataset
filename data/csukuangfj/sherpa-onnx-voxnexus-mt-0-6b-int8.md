# csukuangfj/sherpa-onnx-voxnexus-mt-0.6b-int8

## Resumen

VoxNexus MT 0.6B es un modelo de traducción automática neuronal encoder-decoder de 0,6 mil millones de parámetros, desarrollado por VoxNexus AI y exportado a ONNX por el usuario csukuangfj para su uso con el runtime sherpa-onnx. Resuelve el problema de la traducción multilingüe en entornos de producción donde se requiere baja latencia y despliegue en CPU o dispositivos con recursos limitados, ofreciendo grafos ONNX con lotes dinámicos y cachés KV explícitas.

La arquitectura se basa en t5gemma2 (una variante encoder-decoder derivada de la familia Gemma 2) y está disponible en tres precisiones: FP32, INT8 e INT4 por bloques. El modelo soporta 33 variantes de idioma y escritura según la model card del modelo original. Su relevancia actual radica en que permite integrar traducción multilingüe en pipelines de sherpa-onnx sin necesidad de GPU, con pesos cuantizados que reducen el tamaño del repositorio a 0,8 GB.

La licencia es la VoxNexus MT Community License 1.0, complementada con los términos de uso de Gemma de Google, lo que impone restricciones comerciales y obligaciones de atribución que deben revisarse antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (t5gemma2) |
| Parametros totales | 0,6 mil millones (600M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32, INT8, INT4 por bloques |
| Idiomas soportados | 33 variantes de idioma y escritura (segun model card del modelo original) |
| Licencia | VoxNexus MT Community License 1.0 + Gemma Terms of Use |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx, shared_weights.data) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura encoder-decoder de tipo transformer basada en t5gemma2, una variante de la familia Gemma 2 adaptada para tareas seq2seq. La exportación a ONNX genera grafos separados para encoder y decoder con lotes dinámicos y cachés KV explícitas, lo que permite reutilizar los inicializadores compartidos entre ambos grafos mediante un único archivo `shared_weights.data`. Esta disposición reduce la duplicación de pesos y facilita la inferencia incremental en el decoder.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del export no detalla innovaciones técnicas adicionales más allá de la propia arquitectura t5gemma2 y la optimización de la exportación ONNX para sherpa-onnx.

## Capacidades

- Traducción automática multilingüe entre las 33 variantes de idioma y escritura soportadas por el modelo original.
- Generación de texto condicionada a una secuencia fuente mediante arquitectura encoder-decoder.
- Inferencia con lotes dinámicos, adecuada para servir múltiples peticiones concurrentes.
- Ejecución en CPU mediante el runtime sherpa-onnx, sin dependencia de GPU.
- Tres niveles de precisión (FP32, INT8, INT4) para ajustar el equilibrio entre calidad y recursos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Traducción de contenido web en tiempo real: el modelo puede traducir textos de páginas o aplicaciones en el servidor sin GPU, usando la variante INT8 para mantener latencia baja en entornos con CPU.
- Localización de documentación técnica: integrado en pipelines de CI/CD que traduzcan archivos Markdown o cadenas de recursos antes de publicar releases, aprovechando el lote dinámico para procesar varios segmentos a la vez.
- Subtitulado y transcripción multilingüe: combinado con un sistema de reconocimiento de voz en sherpa-onnx, el modelo traduce las transcripciones a otro idioma en la misma infraestructura de CPU.
- Atención al cliente multilingüe en dispositivos edge: despliegue en hardware con recursos limitados usando la variante INT4, donde el tamaño reducido de los pesos (0,8 GB en el repositorio) facilita la instalación.
- Traducción de correos y mensajes en aplicaciones de escritorio: integración como biblioteca ONNX local para traducir contenido sin enviar datos a servicios externos.
- Procesamiento por lotes de corpus en investigación: uso de la variante FP32 para evaluar calidad de traducción en estudios académicos, aprovechando la licencia que permite uso no comercial sin registro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ejecutarse en sherpa-onnx sobre CPU, no requiere VRAM dedicada. En GPU, el tamaño de los pesos (0,8 GB en el repositorio, con variantes FP32, INT8 e INT4) sugiere un consumo de memoria del orden de 0,6 a 2,4 GB según precisión, aunque no se confirma en la documentación.
- GPU recomendadas: no disponible; el modelo está orientado a inferencia en CPU mediante sherpa-onnx.
- Cabe en GPU consumer: previsiblemente sí en cualquier GPU con más de 2-3 GB de memoria, aunque no se documenta oficialmente.
- Opciones de despliegue: sherpa-onnx (runtime principal), onnxruntime. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| VoxNexus MT 0.6B (este) | 600M | No disponible | VoxNexus Community 1.0 + Gemma Terms | ONNX | Hugging Face |
| NLLB-200 distilled 600M | 600M | 512 tokens (aproximado, no confirmado en esta ficha) | CC-BY-NC 4.0 | PyTorch, ONNX | Hugging Face |
| M2M100 418M | 418M | 1024 tokens (aproximado, no confirmado en esta ficha) | MIT | PyTorch | Hugging Face |
| Opus-MT (Helsinki) | Variable (por par) | No disponible | CC-BY 4.0 | PyTorch, ONNX | Hugging Face |

Los datos de contexto y licencia de los modelos comparables se indican a modo orientativo y no provienen de la información proporcionada en esta búsqueda; deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al derivar de la familia Gemma, es previsible que herede sesgos de los datos de entrenamiento originales, pero no se confirma.
- Riesgo de alucinación: no cuantificado; en tareas de traducción, el riesgo se manifiesta como traducciones inventadas o omisiones, especialmente en idiomas de bajos recursos.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el soporte se limita a las 33 variantes de idioma y escritura del modelo original.
- Restricciones de licencia: la VoxNexus MT Community License 1.0 permite evaluación y uso no comercial personal, académico y de investigación sin registro. El uso comercial por organizaciones con ingresos anuales de hasta 1.000.000 USD requiere registro previo; por encima de ese umbral se necesita una licencia Enterprise. Los productos comerciales deben mostrar "Powered by VoxNexus". Además, aplican los Gemma Terms of Use y la Gemma Prohibited Use Policy.
- Redistribución: debe incluir copias de la licencia VoxNexus, los Gemma Terms y el NOTICE upstream, añadiendo únicamente el aviso de modelo derivado.
- Caveat para producción: los archivos ONNX no están bajo la licencia Apache-2.0 de sherpa-onnx; es obligatorio revisar LICENSE, GEMMA_TERMS y NOTICE antes de usar o redistribuir los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-voxnexus-mt-0.6b-int8
- Modelo original: https://huggingface.co/voxnexusai/VoxNexus-MT-0.6B
- Licencia VoxNexus MT Community 1.0: https://huggingface.co/voxnexusai/VoxNexus-MT-0.6B/blob/main/LICENSE
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Proyecto sherpa-onnx: no disponible en la información proporcionada
