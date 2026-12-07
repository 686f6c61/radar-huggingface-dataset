# james58899/Hy-MT2-7B-ONNX

## Resumen

Hy-MT2-7B-ONNX es la conversión al formato ONNX del modelo de traducción automática Hy-MT2-7B, desarrollado originalmente por Tencent y convertido por el usuario james58899. El modelo base es un transformer denso de 7.000 millones de parámetros especializado en traducción multilingüe, y esta versión lo empaqueta en dos variantes ONNX (fp16 y q4f16) listas para ejecutarse con ONNX Runtime, incluyendo una ruta optimizada para WebGPU.

La relevancia de esta ficha radica en que permite desplegar un modelo de traducción de 7B en entornos donde el stack de PyTorch no es viable: navegadores mediante WebGPU, aplicaciones de escritorio con ONNX Runtime o servicios ligeros en CPU. La variante q4f16 deriva de la cuantización int4 AutoRound de Intel, lo que reduce el peso del repositorio a 22,6 GB en total para ambas variantes.

El autor advierte explícitamente de que los scripts de conversión fueron generados por Claude y que deben revisarse antes de su uso en producción. No se dispone de información sobre idiomas soportados, datos de entrenamiento ni benchmarks en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (tipo `hunyuan_v1_dense`), decoder con KV cache (`GroupQueryAttention`) |
| Parámetros totales | 7B (según el nombre del modelo base) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16 (bf16 convertido a fp16) y q4f16 (int4 simétrico AutoRound, grupo 128, como `MatMulNBits`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (archivos `embed_tokens` y `decoder_model_merged` separados; datos externos para el `lm_head` atado) |

## Arquitectura y entrenamiento

El modelo base Hy-MT2-7B es un transformer denso de 7.000 millones de parámetros con arquitectura identificada como `hunyuan_v1_dense`, orientado a traducción automática. La conversión ONNX separa el modelo en dos grafos: el embedding de tokens y el decoder con caché KV implementada mediante el operador `GroupQueryAttention` de ONNX Runtime. Las activaciones y la caché KV se mantienen en fp16, y el `lm_head` atado reutiliza el archivo de datos externos del embedding.

La variante q4f16 parte de la cuantización int4 AutoRound de Intel (`Intel/Hy-MT2-7B-int4-AutoRound`), con rejilla simétrica de grupo 128 escrita como cuatro bloques de 32 que comparten escala, un formato pensado para la ruta rápida de prefill en WebGPU. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la documentación proporcionada.

## Capacidades

- Traducción automática: tarea principal del modelo (`pipeline_tag: translation`).
- Generación de texto condicionada por plantilla de chat (se incluye el chat template del checkpoint original).
- Inferencia con caché KV, lo que permite decodificación autoregresiva eficiente en conversaciones multi-turno.
- Ejecución en ONNX Runtime, con soporte de CPU y de WebGPU (esta última con menor exactitud en fp16 por acumulación en fp16 del operador `MatMul`).
- Cuantización int4 para despliegue con menor huella de memoria.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Traducción por lotes en servidores sin GPU: la variante q4f16 con ONNX Runtime en CPU permite procesar documentos completos con un consumo de memoria reducido respecto al checkpoint original en bf16.
- Traducción en el navegador: la variante q4f16 está preparada para la ruta rápida de prefill en WebGPU, lo que habilita traducción local en aplicaciones web sin enviar texto a un servidor.
- Aplicaciones de escritorio: integración mediante ONNX Runtime en herramientas nativas de traducción, con el modelo empaquetado como recurso local.
- Servicios de traducción de baja latencia en edge: al no requerir PyTorch, el modelo puede desplegarse en contenedores ligeros con ONNX Runtime y aceleración por CPU o GPU integrada.
- Traducción de documentación técnica en pipelines de CI/CD: el formato ONNX facilita la inclusión del modelo en flujos automatizados de localización.
- Prototipado e investigación: la separación en dos grafos y los scripts de exportación incluidos permiten estudiar y modificar el proceso de conversión para experimentar con otras cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 22,6 GB e incluye ambas variantes. La variante fp16 requiere aproximadamente el doble de memoria que la q4f16.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende de que ONNX Runtime soporte los operadores del grafo en el hardware concreto.
- Opciones de despliegue: ONNX Runtime (CPU y WebGPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos de traducción.

## Limitaciones y advertencias

- Los scripts de conversión fueron escritos por Claude y el autor recomienda revisarlos antes de su uso; se ofrece el modelo tal cual, sin garantías.
- En WebGPU, la variante fp16 es algo menos exacta que en CPU porque el operador `MatMul` acumula en fp16.
- No se dispone de información sobre sesgos, riesgo de alucinación, cobertura idiomática ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base Hy-MT2-7B mantiene la misma licencia y condiciones.
- El repositorio incluye dos variantes en un solo paquete de 22,6 GB, lo que puede complicar el despliegue si solo se necesita una de ellas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/james58899/Hy-MT2-7B-ONNX
- Modelo base: https://huggingface.co/tencent/Hy-MT2-7B
- Checkpoint cuantizado de Intel: https://huggingface.co/Intel/Hy-MT2-7B-int4-AutoRound
