# client-onnx-hub/opus-mt-en-nl

## Resumen

`client-onnx-hub/opus-mt-en-nl` es una exportación a formato ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-nl`, desarrollado originalmente por el grupo Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS. Se trata de un modelo Marian de tipo encoder-decoder orientado a traducción de inglés a neerlandés, empaquetado específicamente para su uso con Transformers.js (`@huggingface/transformers`), lo que permite ejecutar la inferencia directamente en el navegador o en entornos JavaScript/Node.js sin necesidad de un backend Python.

El modelo resuelve la tarea de traducción automática neuronal (NMT) bidireccional en un único sentido (en→nl) con un tamaño de repositorio de 0,4 GB, lo que lo hace adecuado para despliegues ligeros en cliente. La relevancia de esta variante concreta radica en que incluye artefactos ONNX pre-cuantizados en dos precisiones (`q8` INT8 para WASM/CPU y `fp16` para WebGPU), eliminando la necesidad de conversión manual y facilitando la integración en aplicaciones web.

Al estar basado en la arquitectura Marian original, hereda las características técnicas del modelo upstream: un transformer encoder-decoder entrenado sobre corpus paralelos del proyecto OPUS, con licencia Apache 2.0 y soporte para tokenización SentencePiece.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`q8`) para WASM/CPU, FP16 (`fp16`) para WebGPU |
| Idiomas soportados | Ingles (origen) y neerlandes (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/` layout) + `tokenizer.json` |
| Tamano del repositorio | 0,4 GB |
| Libreria | transformers.js |
| Modelo base | Helsinki-NLP/opus-mt-en-nl |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder estándar diseñado para traducción automática neuronal. El modelo upstream `Helsinki-NLP/opus-mt-en-nl` fue entrenado por el grupo Helsinki-NLP sobre corpus paralelos del proyecto OPUS, que agrega datos de múltiples fuentes (parlamento europeo, subtítulos, corpus web, etc.). No se dispone en la información proporcionada de detalles específicos sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

La variante aquí descrita no reentrena el modelo: se limita a exportar los pesos originales a ONNX, fusionar y deduplicar los grafos del decoder cuando corresponde, y cuantizar los artefactos para inferencia en cliente. Esta cuantización permite ejecutar el modelo en entornos con recursos limitados (navegador vía WASM o WebGPU) manteniendo la fidelidad de la traducción dentro de los márgenes esperados para cuantización INT8/FP16.

## Capacidades

- Traducción automática de inglés a neerlandés (dirección única en→nl).
- Generación de texto secuencial condicionada por la secuencia de entrada (text2text-generation).
- Ejecución en navegador mediante Transformers.js con backend WASM (variante `q8`) o WebGPU (variante `fp16`).
- Tokenización integrada mediante `tokenizer.json` incluido en el repositorio.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- No dispone de capacidades multimodales (visión, audio) ni de generación de código.
- Capacidad multilingüe limitada estrictamente al par inglés-neerlandés.

## Casos de uso

- Traducción en el navegador sin backend: aplicaciones web que necesitan traducir contenido en inglés a neerlandés pueden cargar el modelo ONNX directamente en el cliente con Transformers.js, evitando enviar texto a servidores externos y reduciendo la latencia de red.
- Procesamiento de formularios y documentos en cliente: un portal administrativo neerlandés podría traducir automáticamente campos o descripciones en inglés introducidas por usuarios antes de almacenarlas, usando la variante `q8` en WASM para máxima compatibilidad.
- Extensiones de navegador para traducción de páginas: la variante `fp16` con WebGPU permite traducir párrafos de sitios en inglés a neerlandés en tiempo real dentro de una extensión, sin depender de APIs de terceros.
- Atención al cliente en aplicaciones web: chatbots o widgets que reciben consultas en inglés de usuarios neerlandeses pueden pre-traducir el mensaje antes de pasarlo a un sistema de respuesta, usando el modelo como capa de normalización lingüística.
- Traducción de contenido editorial en pipelines ligeros: generadores de sitios estáticos o CMS con soporte de internacionalización pueden integrar el modelo en un paso de build en Node.js para producir versiones en neerlandés de artículos en inglés.
- Prototipado y evaluación de NMT en entornos JS: investigadores que quieran comparar modelos de traducción sin montar infraestructura Python pueden usar este repositorio como baseline reproducible en Transformers.js.
- Traducción offline en aplicaciones de escritorio: aplicaciones Electron o PWA que necesiten funcionar sin conexión pueden empaquetar el modelo ONNX y ofrecer traducción en→nl local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB, por lo que la huella en memoria de la variante `q8` es del orden de cientos de MB y la `fp16` aproximadamente el doble.
- GPU recomendadas: no se especifican; al ser un modelo pequeño orientado a cliente, no requiere GPU de datacenter.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con soporte WebGPU (por ejemplo, integradas recientes o dedicadas de gama baja y media) para la variante `fp16`. La variante `q8` está pensada para CPU/WASM y no requiere GPU.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; el formato ONNX también es compatible con ONNX Runtime en otros entornos, aunque el empaquetado está optimizado para Transformers.js.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-en-nl | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (ONNX, Transformers.js) |
| Helsinki-NLP/opus-mt-en-nl | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (PyTorch original) |
| Helsinki-NLP/opus-mt-nl-en | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (dirección inversa) |
| Otros modelos Marian OPUS en→nl | no disponible | no disponible | no disponible | Apache 2.0 (según variante) | Hugging Face |

La diferencia principal frente al modelo upstream es el formato: el original está en PyTorch y requiere un entorno Python, mientras que esta variante ofrece artefactos ONNX cuantizados listos para Transformers.js. Frente a la dirección inversa (`opus-mt-nl-en`), el par de idiomas es el opuesto y no son intercambiables.

## Limitaciones y advertencias

- El modelo solo traduce en una dirección (inglés a neerlandés); no soporta la dirección inversa ni otros pares de idiomas.
- No se han publicado métricas de calidad (BLEU, chrF, COMET) en la información disponible para esta variante cuantizada; la cuantización INT8 puede introducir degradación respecto al modelo original en PyTorch.
- Riesgo de alucinación y errores de traducción inherente a los modelos NMT, especialmente en frases largas, terminología especializada o dominios fuera del corpus OPUS.
- Sesgos potenciales heredados del corpus de entrenamiento (datos parlamentarios, subtítulos, web), que pueden reflejar sesgos de género, culturales o de dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la atribución del modelo upstream y las condiciones del proyecto OPUS.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es una exportación reciente o poco validada por la comunidad; conviene verificar la integridad de los artefactos antes de usarla en producción.
- Al ser un modelo orientado a cliente, no está pensado para servir cargas de alta concurrencia en servidor; para eso conviene usar el modelo upstream con un runtime de inferencia dedicado.
- No se dispone de información sobre la longitud máxima de secuencia soportada; las traducciones de documentos muy largos requerirán segmentación previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-nl
- Modelo base (upstream): https://huggingface.co/Helsinki-NLP/opus-mt-en-nl
- Transformers.js: https://github.com/huggingface/transformers.js
- Proyecto OPUS (Helsinki-NLP): https://opus.nlpl.eu/
