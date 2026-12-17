# csukuangfj/sherpa-onnx-voxnexus-mt-0.6b

## Resumen

VoxNexus MT 0.6B es un modelo de traducción automática multilingüe de tipo encoder-decoder con arquitectura t5gemma2 y aproximadamente 0,6 mil millones de parámetros, desarrollado por voxnexusai. Este repositorio concreto es una exportación a ONNX realizada por csukuangfj para su uso con sherpa-onnx, con grafos separados de encoder y decoder, batch dinámico y cachés KV explícitas.

El modelo resuelve el problema de traducción neuronal multilingüe en entornos donde se requiere inferencia ligera y portable, sin depender de frameworks de deep learning completos. Es relevante porque ofrece variantes en FP32, INT8 e INT4 dentro del mismo paquete, lo que permite desplegarlo desde servidores hasta dispositivos con recursos limitados mediante ONNX Runtime.

La exportación incluye un fichero compartido de pesos (`shared_weights.data`) que almacena los inicializadores idénticos una sola vez y los referencia desde ambos grafos, reduciendo el tamaño total del repositorio a 6,9 GB. El modelo soporta las 33 variantes de idioma y escritura listadas por la model card original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (t5gemma2) |
| Parametros totales | 0,6B (aproximadamente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32, INT8, INT4 (blockwise) |
| Idiomas soportados | 33 variantes de idioma y escritura (segun la model card original) |
| Licencia | VoxNexus MT Community License 1.0 + Gemma Terms of Use |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx, shared_weights.data) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder de tipo t5gemma2, con aproximadamente 0,6B de parámetros totales. La exportación a ONNX genera grafos dinámicos de encoder y decoder con cachés KV explícitas, lo que permite decodificación autorregresiva eficiente con batch variable. Los inicializadores idénticos entre ambos grafos se almacenan una sola vez en `shared_weights.data` y se referencian desde encoder y decoder.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card original referencia la arquitectura t5gemma2, lo que sugiere una base derivada de la familia Gemma 2 adaptada a un esquema encoder-decoder, pero no se detallan innovaciones técnicas adicionales en la información disponible.

## Capacidades

- Traducción automática multilingüe entre las 33 variantes de idioma y escritura soportadas.
- Arquitectura encoder-decoder con batch dinámico, adecuada para procesar múltiples segmentos en paralelo.
- Decodificación autorregresiva con cachés KV explícitas para reducir el coste computacional por token generado.
- Inferencia mediante ONNX Runtime, sin necesidad de PyTorch ni de frameworks de deep learning completos.
- Integración nativa con sherpa-onnx para pipelines de traducción en producción.
- Tres precisiones disponibles (FP32, INT8, INT4) para ajustar el equilibrio entre calidad y recursos.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, visión, audio o modo thinking.

## Casos de uso

- Traducción de documentación técnica en pipelines de CI/CD: el modelo puede integrarse vía sherpa-onnx para traducir ficheros Markdown o cadenas de recursos antes de publicar releases, aprovechando el batch dinámico para procesar múltiples segmentos en una sola pasada.
- Subtitulado y localización de vídeo en tiempo casi real: la variante INT8 reduce el coste de inferencia lo suficiente para ejecutar traducción de segmentos cortos en CPU o GPU de gama media dentro de un pipeline de transcripción y traducción.
- Atención al cliente multilingüe en entornos embebidos: al ser un modelo de 0,6B exportado a ONNX, puede desplegarse en dispositivos con recursos limitados para traducir mensajes entrantes y salientes en centros de contacto con varios idiomas.
- Traducción de contenido en aplicaciones móviles o de escritorio: la disponibilidad de pesos INT4 permite empaquetar el modelo en aplicaciones cliente que necesitan traducción offline sin depender de servicios en la nube.
- Procesamiento de corpus multilingües para investigación: investigadores pueden ejecutar traducción masiva en clústeres con ONNX Runtime, eligiendo FP32 para máxima fidelidad o INT8 para mayor throughput.
- Traducción de consultas en sistemas de búsqueda multilingüe: el modelo puede normalizar consultas de usuario a un idioma común antes de pasarlas al motor de búsqueda, con latencia baja gracias a la caché KV explícita.
- Localización de interfaces de usuario en herramientas de software: integración en scripts de build que traducen ficheros de recursos entre las 33 variantes de idioma soportadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 0,6B, la variante FP32 requiere aproximadamente 2,4 GB de pesos más overhead de cachés KV, la INT8 alrededor de 0,6-1 GB y la INT4 por debajo de 0,5 GB, aunque estos valores son estimaciones basadas en el tamaño de parámetros y no datos publicados.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU consumer: por el tamaño del modelo (0,6B), es probable que quepa en GPUs consumer como RTX 3060, RTX 4060 o superiores en cualquiera de las precisiones, aunque no se confirma en la documentación.
- Opciones de despliegue: sherpa-onnx y ONNX Runtime son las opciones soportadas explícitamente. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| VoxNexus MT 0.6B (esta exportacion) | ~0,6B | no disponible | VoxNexus MT Community 1.0 + Gemma Terms | ONNX (FP32/INT8/INT4) | Hugging Face (csukuangfj) |
| Modelo original VoxNexus-MT-0.6B | ~0,6B | no disponible | VoxNexus MT Community 1.0 + Gemma Terms | no disponible en esta ficha | Hugging Face (voxnexusai) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con modelos de traducción de tamaño similar (por ejemplo, NLLB-200 distilled o M2M-100 418M) más allá de la referencia al modelo original del mismo autor.

## Limitaciones y advertencias

- La licencia no es Apache-2.0: los pesos están sujetos a la VoxNexus MT Community License 1.0 y a los Gemma Terms of Use, incluida la Gemma Prohibited Use Policy. No heredan la licencia Apache-2.0 de sherpa-onnx.
- El uso comercial por organizaciones con ingresos anuales de hasta 1.000.000 USD requiere registro previo; por encima de ese umbral se necesita una Enterprise License.
- Los productos y servicios comerciales deben mostrar la atribución "Powered by VoxNexus" según lo especificado en la licencia.
- La redistribución debe incluir copias de la licencia VoxNexus, los Gemma Terms y el NOTICE original, añadiendo únicamente el aviso de modelo derivado.
- No se dispone de información sobre sesgos conocidos del modelo.
- No se dispone de información sobre la tasa de alucinación en tareas de traducción.
- La longitud de contexto no está documentada, lo que limita la planificación de despliegues con segmentos largos.
- No se detallan los 33 idiomas concretos soportados en esta ficha; deben consultarse en la model card original.
- Al ser una exportación ONNX, las opciones de despliegue están restringidas a ONNX Runtime y sherpa-onnx; no hay soporte documentado para otros motores de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-voxnexus-mt-0.6b
- Modelo original: https://huggingface.co/voxnexusai/VoxNexus-MT-0.6B
- Licencia VoxNexus MT Community 1.0: https://huggingface.co/voxnexusai/VoxNexus-MT-0.6B/blob/main/LICENSE
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
