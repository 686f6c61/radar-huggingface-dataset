# hsilvosa/feishengmt-ONNX

## Resumen

feishengmt-ONNX es la exportación a formato ONNX del modelo hsilvosa/feishengmt, un ajuste fino de tencent/Hy-MT2-1.8B especializado en traducción del chino al inglés de ficción wuxia y xianxia. Lo desarrolla el usuario hsilvosa y se distribuye bajo licencia Apache 2.0. El modelo base Hy-MT2-1.8B pertenece a la familia Hunyuan de Tencent y emplea una arquitectura transformer densa (tag hunyuan_v1_dense) con aproximadamente 1.800 millones de parámetros.

La relevancia de esta versión concreta está en su orientación a la inferencia en navegador: la exportación se realizó con el ONNX Runtime GenAI model builder para el execution provider WebGPU, con pesos cuantizados a int4 y activaciones en fp16, lo que reduce el artefacto a 1,07 GB y permite ejecutar el modelo dentro de una pestaña del navegador mediante transformers.js. Está pensado principalmente para inglés, pero se ha adaptado para responder también en francés, portugués, español, indonesio, japonés y coreano.

La versión documentada es la 1.2, publicada como etiqueta del repositorio (por ejemplo, revision: "v1.2"). El autor advierte que se trata de una versión modificada de Hy-MT2-1.8B no respaldada por Tencent, y remite a la model card del modelo principal para los detalles de entrenamiento, resultados y límites.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (familia Hunyuan, tag hunyuan_v1_dense) |
| Parametros totales | aproximadamente 1,8 mil millones (heredados de Hy-MT2-1.8B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (la model card recomienda ventanas de hasta unos 400 caracteres) |
| Tipos de cuantizacion | int4 en pesos con activaciones fp16 (dtype q4f16 en transformers.js) |
| Idiomas soportados | zh, en, fr, pt, es, id, ja, ko (inglés como idioma principal) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (exportado con ONNX Runtime GenAI model builder para WebGPU) |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX de hsilvosa/feishengmt, que a su vez es un ajuste fino de tencent/Hy-MT2-1.8B, un transformer denso de unos 1.800 millones de parámetros. La exportación se generó con el ONNX Runtime GenAI model builder dirigida al execution provider WebGPU, con pesos en int4 y activaciones en fp16. Según el autor, los pesos son los mismos que los de la versión GGUF, pero cuantizados de otra forma, por lo que la calidad es cercana aunque no se midió por separado.

La model card de esta exportación no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información se remite a la model card del modelo principal. Como innovación destacable, el autor menciona que el planificador de ventanas, las comprobaciones de la respuesta y el Glossary v2 (175 términos curados del género, emparejamiento de spans sin solapamiento y reglas culturales de unidades de tiempo) residen en el pipeline en Python del repositorio principal y en el frontend del navegador, y funcionan directamente sobre estos pesos ONNX v1.2 sin necesidad de reexportar el modelo.

## Capacidades

- Traducción de texto del chino al inglés de ficción wuxia y xianxia, con envío de párrafos completos en ventanas de hasta unos 400 caracteres.
- Respuesta en francés, portugués, español, indonesio, japonés y coreano, indicando el nombre del idioma en el prompt (por ejemplo, 法语, 葡萄牙语, 西班牙语, 印尼语, 日语 o 韩语).
- Generación de texto mediante pipeline de text-generation de transformers.js con decodificación determinista (do_sample: false).
- Conservación de las comillas del texto de origen: el modelo escribe por sí mismo las comillas del texto en inglés.
- Ejecución en navegador mediante WebGPU, sin servidor.
- Integración con el Glossary v2 y las comprobaciones de respuesta del pipeline del repositorio principal.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Traducción de novelas wuxia y xianxia en el navegador: el modelo traduce párrafos completos del chino al inglés en ventanas de hasta unos 400 caracteres, por lo que encaja en lectores o editores web que necesitan traducción bajo demanda sin backend.
- Herramienta de traducción para aficionados y traductores de ficción china: al conservar las comillas del original y apoyarse en el Glossary v2 de 175 términos del género, reduce la inconsistencia terminológica en textos largos.
- Aplicación web estática de traducción: la exportación ONNX con WebGPU y 1,07 GB permite desplegar la traducción como parte de una página con transformers.js, sin infraestructura de servidor.
- Localización de contenido multilingüe: además del inglés, puede responder en francés, portugués, español, indonesio, japonés y coreano indicando el idioma en el prompt, útil para equipos que preparan versiones en varios mercados.
- Prototipado e investigación en traducción literaria: sirve para experimentar con pipelines de traducción de género sobre pesos ONNX sin reexportar el modelo, integrando el planificador de ventanas y las comprobaciones del repositorio principal.
- Demos interactivas y pruebas de concepto: al ejecutarse en una pestaña con WebGPU, permite mostrar traducción chino-inglés en ferias, tutoriales o entornos sin GPU dedicada accesible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El artefacto ONNX ocupa 1,07 GB (pesos int4, activaciones fp16); el repositorio completo ocupa 4,3 GB.
- Requiere un navegador con soporte de WebGPU; sin WebGPU no puede ejecutarse en el navegador.
- No se especifican GPU recomendadas ni VRAM estimada para esta exportación; el consumo vendrá determinado por el tamaño del artefacto y el backend WebGPU del navegador.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para estos pesos ONNX; la vía prevista es transformers.js con device: "webgpu".
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| feishengmt-ONNX | aproximadamente 1,8 mil millones | no disponible | Apache 2.0 | Hugging Face (ONNX para transformers.js) | Exportación int4/fp16 para WebGPU, especializada en wuxia/xianxia |
| hsilvosa/feishengmt | aproximadamente 1,8 mil millones | no disponible | Apache 2.0 | Hugging Face | Modelo principal del que deriva esta exportación; incluye pipeline en Python y Glossary v2 |
| tencent/Hy-MT2-1.8B | aproximadamente 1,8 mil millones | no disponible | no disponible en la información proporcionada | Hugging Face | Modelo base de traducción de Tencent sobre el que se hizo el ajuste fino |

## Limitaciones y advertencias

- El autor indica que es una versión modificada de Hy-MT2-1.8B y que no está respaldada por Tencent.
- La calidad de esta cuantización no se midió por separado; el autor solo afirma que es cercana a la versión GGUF.
- Requiere un navegador con WebGPU; no funciona en entornos sin ese soporte.
- Está construido principalmente para inglés; el resto de idiomas son una adaptación y no el objetivo principal.
- Se recomienda enviar ventanas de hasta unos 400 caracteres, lo que limita el contexto práctico por petición.
- La model card no detalla sesgos conocidos ni tasas de alucinación; no hay datos disponibles al respecto.
- La información de entrenamiento, dataset y resultados se remite a la model card del modelo principal y no se incluye aquí.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Hy-MT2-1.8B antes de un uso comercial en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hsilvosa/feishengmt-ONNX
- Modelo principal: https://huggingface.co/hsilvosa/feishengmt
- Modelo base: https://huggingface.co/tencent/Hy-MT2-1.8B
- transformers.js: https://github.com/huggingface/transformers.js
