# ElytronSystems/Nemotron-3.5-Parse-pulsar-f32

## Resumen

Nemotron-3.5-Parse-pulsar-f32 es un contenedor de pesos en precisión completa (F32) para el motor de inferencia pulsar, que empaqueta el modelo nvidia/Nemotron-3.5-Parse. Se trata de un modelo de image-to-text especializado en parsing de documentos y OCR: recibe la imagen de una página y devuelve su texto junto con clases de layout y cajas delimitadoras (bounding boxes). Lo publica ElytronSystems, no NVIDIA, como distribución lista para su motor pulsar.

El modelo combina un codificador visual RADIO y un decodificador mBART, con 718.027.248 parámetros de pesos completos según los metadatos del Hub. El contenedor incluye además el drafter DFlash2 de NVIDIA en BF16 para decodificación especulativa, lo que acelera la fase de decodificación sin alterar el texto generado. El repositorio ocupa 5,2 GB.

Su relevancia radica en que ofrece los pesos originales de NVIDIA sin redondear, con verificación SHA256 de todos los ficheros, para casos en los que se requiere fidelidad numérica exacta respecto a la ejecución de referencia con transformers. La licencia es OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual RADIO + decodificador mBART (image-to-text) |
| Parametros totales | 718.027.248 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32 (pesos completos); el drafter DFlash2 en BF16; kernels de atención en f16 (encoder) y bf16 (decoder) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (tokenizer MIT) |
| Formato de pesos | safetensors (contenedor pulsar, F32) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de image-to-text compuesto por un codificador visual RADIO que procesa la imagen de la página y un decodificador mBART que genera el texto con clases de layout y cajas. El contenedor almacena todos los tensores del modelo Parse en F32 con los valores originales de NVIDIA; la segunda convolución del neck se guarda en el orden que lee pulsar. Se incluye el drafter DFlash2 en BF16 como uno de los shards del modelo, activado por defecto y desactivable con `--no-drafter`. No se incluye la cabeza MTP de un paso.

El motor pulsar ejecuta las capas Lineares en f32, mientras que sus kernels de atención aceptan entradas de 16 bits: f16 en el codificador visual y bf16 en el decodificador. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es la decodificación especulativa mediante el drafter DFlash2, que según las pruebas del autor multiplica por 2,8 la velocidad de decodificación sin cambiar los tokens generados.

## Capacidades

- Parsing de documentos: convierte la imagen de una página en texto estructurado con clases de layout y cajas delimitadoras.
- OCR: extracción de texto a partir de imágenes de páginas.
- Salida en Markdown: el contenedor expone una API (`POST /v1/parse`) que devuelve Markdown, según la model card del contenedor f16.
- Decodificación especulativa integrada mediante el drafter DFlash2, con opción de desactivarla.
- Procesamiento página a página mediante imagen en línea en la petición.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Digitalización de documentación técnica: el modelo procesa páginas de manuales y estándares (las pruebas del autor usan MIL-HDBK-217F y MIL-STD-461H) y devuelve texto con layout, adecuado para convertir documentación impresa o escaneada en texto estructurado.
- Extracción de contenido de datasheets: al preservar clases de layout y cajas, permite recuperar tablas y campos de fichas técnicas de componentes con su posición en la página.
- Conversión de presentaciones a Markdown: las pruebas incluyen diapositivas; el modelo puede transformar slides en Markdown para su indexación o publicación.
- Pipeline de ingesta documental para RAG: integrado vía `POST /v1/parse`, convierte cada página en Markdown que alimenta un índice de búsqueda o un sistema de recuperación aumentada.
- Procesamiento por lotes en GPU de gama media: con 4,8 GB de memoria GPU en una Quadro RTX 5000 (Turing) y 3,5 s por página con drafter, es viable en equipos con GPUs de consumo para volúmenes moderados.
- Archivado con fidelidad numérica: cuando se requiere reproducir exactamente la salida de NVIDIA en f32 con transformers, este contenedor mantiene los pesos sin redondear y ofrece sumas SHA256 para verificación de integridad.
- Verificación de integridad en entornos regulados: `SHA256SUMS` cubre todos los ficheros, lo que facilita auditorías de artefactos en despliegues con requisitos de trazabilidad.

## Benchmarks y rendimiento

Pruebas del autor sobre 30 páginas (MIL-HDBK-217F, MIL-STD-461H, datasheets y diapositivas) en una Quadro RTX 5000 (Turing), comparadas con el modelo de NVIDIA ejecutado en f32 con transformers:

| Configuracion | Tokens identicos | Markdown identico | Similitud media de Markdown (peor) | Tiempo por pagina | Memoria GPU |
|---|---|---|---|---|---|
| Este contenedor (F32), con drafter | 23 / 30 | 24 / 30 | 0,9994 (0,9871) | 3,5 s | 4,8 GB |
| El mismo, `--no-drafter` | 23 / 30 | 24 / 30 | 0,9994 (0,9871) | 5,1 s | 4,5 GB |
| Contenedor f16 (sin drafter) | 21 / 30 | 25 / 30 | 0,9997 (0,9945) | 3,4 s | 2,7 GB |

El drafter no altera el texto: con y sin él, las 30 páginas produjeron los mismos tokens. La decodificación fue 2,8 veces más rápida; el resto del tiempo por página corresponde al codificador visual, que el drafter no acelera. El autor indica que las diferencias de precisión en 30 páginas son demasiado pequeñas para extraer conclusiones y que solo se ha probado en Turing, no en Ampere. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 4,8 GB con drafter y 4,5 GB sin drafter, medidos en una Quadro RTX 5000 (Turing) con este contenedor F32.
- GPU recomendadas: el autor indica compilación con `CUDA_ARCH=sm_86` (Ampere), `sm_80` para A100 y `sm_75` para Turing; solo hay pruebas publicadas en Turing.
- Cabe en GPU de consumo: sí, con 4,8 GB de memoria GPU en el caso medido; el contenedor f16 reduce el uso a 2,7 GB.
- Opciones de despliegue: motor pulsar (requiere v0.5.9-beta.4 o posterior), mediante `pulsar-server -m /path/to/repo --host 0.0.0.0 --port 8400` y API `POST /v1/parse`. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) para este contenedor.
- Latencia y throughput: 3,5 s por página con drafter y 5,1 s sin drafter en la Quadro RTX 5000; la decodificación es 2,8 veces más rápida con el drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Parse-pulsar-f32 (este) | 718.027.248 | No disponible | 3,5 s/página, 4,8 GB GPU (Turing) | OpenMDW-1.1 | Hugging Face, contenedor pulsar |
| Nemotron-3.5-Parse-pulsar-f16 | No disponible | No disponible | 3,4 s/página, 2,7 GB GPU (Turing) | OpenMDW-1.1 | Hugging Face, contenedor pulsar |
| nvidia/Nemotron-3.5-Parse | No disponible | No disponible | Referencia en f32 con transformers | OpenMDW-1.1 | Hugging Face |

El contenedor f16 es la alternativa recomendada por el propio autor para la mayoría de usos, con menor memoria y calidad de Markdown equivalente en las pruebas. El modelo base de NVIDIA es la referencia frente a la que se miden los contenedores. No se dispone de datos de otros modelos comparables de parsing de documentos en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha probado en GPU Turing; el comportamiento en Ampere no está verificado por el autor.
- Las métricas de calidad se basan en 30 páginas, una muestra demasiado pequeña para conclusiones firmes según el propio autor.
- No se incluye la cabeza MTP de un paso; el drafter DFlash2 cubre esa función.
- Los kernels de atención no operan en f32 (f16 en el encoder, bf16 en el decoder), por lo que la fidelidad F32 no es total en esa fase.
- Requiere pulsar v0.5.9-beta.4 o posterior; no hay soporte documentado en otros motores de inferencia.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; la model card remite a las secciones de sesgo, explicabilidad, privacidad y seguridad del modelo de NVIDIA incluidas como ficheros `.md`.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Licencia OpenMDW-1.1: conviene revisar sus términos antes de uso comercial; el tokenizer es MIT.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (21 de diciembre de 2026), por lo que carece de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ElytronSystems/Nemotron-3.5-Parse-pulsar-f32
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Contenedor f16 recomendado: https://huggingface.co/ElytronSystems/Nemotron-3.5-Parse-pulsar-f16
- Motor pulsar: https://github.com/tylerwagler/pulsar
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
