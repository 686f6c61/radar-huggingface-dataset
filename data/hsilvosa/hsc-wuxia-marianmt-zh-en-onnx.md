# hsilvosa/hsc-wuxia-marianmt-zh-en-onnx

## Resumen

HSC Wuxia MarianMT zh-en (ONNX) es una exportación en formato ONNX del modelo de traducción chino-inglés `hsilvosa/hsc-wuxia-marianmt-zh-en`, afinado específicamente para texto de wuxia (literatura marcial china). Lo publica el usuario hsilvosa y está pensado para ejecutarse directamente en el navegador mediante Transformers.js, sin necesidad de backend.

El modelo deriva de la familia MarianMT (transformer encoder-decoder de traducción neuronal) y se distribuye cuantizado dinámicamente a int8, ocupando aproximadamente 113 MB en disco. Su relevancia radica en que permite traducción zh-en de temática wuxia en cliente, con un coste de despliegue mínimo y sin dependencias de servidor, algo útil para demos interactivas, extensiones o aplicaciones web de lectura de novelas chinas.

El repositorio ocupa 0,1 GB y se publica bajo licencia CC-BY-4.0, lo que permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica (`*_quantized.onnx`) |
| Idiomas soportados | chino a ingles (zh-en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (transformers.js) |

## Arquitectura y entrenamiento

El modelo es un MarianMT, la arquitectura de traducción neuronal seq2seq basada en transformer encoder-decoder desarrollada originalmente para tareas de machine translation. La model card no detalla el número de capas, dimensión oculta ni el número de tokens de entrenamiento del modelo base afinado.

El modelo original `hsilvosa/hsc-wuxia-marianmt-zh-en` fue afinado sobre datos de temática wuxia. La versión ONNX mantiene el tokenizador de `Xenova/opus-mt-zh-en`, cuyos ficheros SentencePiece son byte-idénticos a los del modelo afinado. La cuantización se aplica dinámicamente a int8 en los ficheros `onnx/*_quantized.onnx`. No se documenta en la información disponible si hubo RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Traducción de texto chino a inglés, con especialización en vocabulario y estilo wuxia.
- Ejecución en navegador mediante Transformers.js con el pipeline `translation`.
- Inferencia con decodificación por haz (`num_beams`, por ejemplo 4) y control de longitud (`max_new_tokens`).
- Cuantización int8 para reducir el tamaño del modelo (~113 MB) y facilitar el despliegue en cliente.
- Traducción frase a frase; la model card advierte que el batching con padding produjo salidas incorrectas en pruebas con Transformers.js.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Traducción interactiva de novelas wuxia en el navegador: el modelo puede traducir párrafos de texto chino a inglés directamente en cliente con Transformers.js, sin backend, lo que encaja con la demo pública `hsilvosa/wuxia-zh-en-translator`.
- Extensión de navegador para lectura de web novels chinas: al ser un ONNX de ~113 MB ejecutable en el navegador, puede integrarse en una extensión que traduzca capítulos al vuelo manteniendo la privacidad del texto.
- Procesamiento por lotes offline de corpus wuxia: el modelo puede usarse para pre-traducir capítulos o pasajes almacenados, aprovechando la decodificación por haz para mejorar la calidad.
- Aplicaciones educativas de estudio de chino clásico o vocabulario wuxia: sirve para generar traducciones de referencia de frases concretas con terminología específica del género.
- Prototipado rápido de pipelines de traducción zh-en: al ser un modelo pequeño y ligero, es adecuado para validar ideas antes de invertir en modelos de mayor tamaño.
- Demos web y portfolios: su reducido tamaño y la ausencia de servidor permiten incluirlo en páginas estáticas o Spaces de Hugging Face con coste mínimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo cuantizado ocupa aproximadamente 113 MB, por lo que la memoria necesaria es muy reducida.
- GPU recomendadas: no se especifican; al ejecutarse en navegador con Transformers.js, puede correr en CPU o en aceleración WebGPU/WASM según el entorno.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada, dado su tamaño reducido.
- Opciones de despliegue: Transformers.js (navegador), y potencialmente otros runtimes ONNX (ONNX Runtime, etc.), aunque la model card solo documenta Transformers.js.
- Latencia y throughput estimados: no disponibles. La model card recomienda traducir una frase por llamada y usar `num_beams: 4` y `max_new_tokens: 128` en el ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hsilvosa/hsc-wuxia-marianmt-zh-en-onnx | no disponible | no disponible | CC-BY-4.0 | Hugging Face (ONNX, transformers.js) |
| hsilvosa/hsc-wuxia-marianmt-zh-en (base) | no disponible | no disponible | CC-BY-4.0 | Hugging Face |
| Xenova/opus-mt-zh-en | no disponible | no disponible | no disponible en la informacion | Hugging Face (transformers.js) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en wuxia; su rendimiento fuera de ese dominio no está documentado y podría degradarse.
- La model card advierte que el batching con padding produce salidas incorrectas en Transformers.js, por lo que se debe traducir una frase por llamada.
- No se documentan sesgos conocidos, pero al ser un modelo de traducción entrenado con datos de un género concreto, puede arrastrar sesgos léxicos o estilísticos.
- Riesgo de alucinación en traducción no cuantificado en la información disponible.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario cumplir la condición de atribución.
- La longitud de contexto no está especificada, lo que limita saber de antemano cuánto texto se puede traducir por llamada más allá del ejemplo con `max_new_tokens: 128`.
- Al ser una exportación ONNX cuantizada a int8, puede haber pérdida de calidad frente al modelo original en punto flotante, aunque no se cuantifica en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hsilvosa/hsc-wuxia-marianmt-zh-en-onnx
- Modelo base: https://huggingface.co/hsilvosa/hsc-wuxia-marianmt-zh-en
- Demo: https://huggingface.co/spaces/hsilvosa/wuxia-zh-en-translator
- Repositorio GitHub: https://github.com/hsilvosa/hsc-mtl-wuxia
- Transformers.js: https://github.com/huggingface/transformers.js
- Tokenizador de referencia: https://huggingface.co/Xenova/opus-mt-zh-en
