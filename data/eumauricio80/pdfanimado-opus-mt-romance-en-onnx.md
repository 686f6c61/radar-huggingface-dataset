# EuMauricio80/pdfanimado-opus-mt-romance-en-onnx

## Resumen

`EuMauricio80/pdfanimado-opus-mt-romance-en-onnx` es una copia sin modificar del modelo de traducción `Xenova/opus-mt-ROMANCE-en`, que a su vez es una exportación a formato ONNX del modelo original `Helsinki-NLP/opus-mt-ROMANCE-en` desarrollado por el Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. Se trata de un transformer Marian entrenado para traducir de forma multilingüe desde lenguas romances (portugués, español, francés e italiano) hacia inglés, con el inglés también listado entre los idiomas soportados.

La relevancia de esta ficha concreta es limitada: el repositorio lo publica el usuario EuMauricio80 como copia de conveniencia para su aplicación móvil PDF Animado, que lo ejecuta en el teléfono de forma offline para convertir prompts de imagen en portugués a inglés antes de pasarlos a un modelo de generación de imágenes. No aporta mejoras, ajustes ni cambios respecto al modelo original; simplemente empaqueta los pesos cuantizados en ONNX junto con el tokenizador.

Al estar basado en Marian y en la familia OPUS-MT, es un modelo encoder-decoder de traducción automática neuronal de tamaño moderado, con licencia Apache 2.0 y disponibilidad pública en Hugging Face, lo que facilita su integración en pipelines de traducción ligeros y su despliegue en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (encoder_model_quantized.onnx, decoder_model_quantized.onnx) |
| Idiomas soportados | pt, es, fr, it, en |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con tokenizer.json) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder estándar diseñado para traducción automática neuronal. Es la exportación a ONNX del modelo `Helsinki-NLP/opus-mt-ROMANCE-en`, entrenado por el grupo de investigación de tecnologías del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT, que entrena modelos de traducción sobre corpus paralelos de OPUS.

No se proporciona información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia arquitectura Marian y la cuantización ONNX aplicada en la exportación. El modelo se distribuye como copia sin modificar del export de Xenova, por lo que las características técnicas coinciden con las del original.

## Capacidades

- Traducción automática multilingüe desde portugués, español, francés e italiano hacia inglés.
- Generación de texto traducido en un único paso encoder-decoder.
- Ejecución offline en dispositivos móviles gracias al formato ONNX cuantizado.
- Integración con pipelines de Hugging Face mediante `pipeline_tag: translation`.
- Verificación de integridad de archivos mediante SHA-256 en la aplicación que lo consume.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión.

## Casos de uso

- Traducción de prompts en aplicaciones móviles: la app PDF Animado lo usa para convertir prompts de imagen en portugués a inglés antes de enviarlos al modelo de generación de imágenes, funcionando de forma offline en el teléfono.
- Traducción de documentos multilingües en local: al ser ONNX cuantizado, puede ejecutarse en entornos sin GPU para traducir textos de lenguas romances a inglés en pipelines de procesamiento por lotes.
- Preprocesado en aplicaciones de accesibilidad: traducir contenido en portugués, español, francés o italiano a inglés para alimentar sistemas de lectura o resumen en inglés.
- Normalización de entradas para modelos de visión-lenguaje: convertir descripciones en lenguas romances a inglés antes de pasarlas a modelos que rinden mejor en inglés.
- Traducción en dispositivos con recursos limitados: su tamaño moderado y la cuantización ONNX permiten desplegarlo en Raspberry Pi o móviles sin conexión.
- Integración en pipelines de CI/CD de documentación: traducir automáticamente notas de versión o comentarios en lenguas romances a inglés para equipos internacionales.
- Servicio de traducción ligero en backend: usar el formato ONNX con ONNX Runtime para servir traducciones de bajo coste en aplicaciones web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 4,1 GB en total, pero los archivos ONNX cuantizados que descarga la app son de menor tamaño y aptos para ejecución en CPU.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en CPU y dispositivos móviles.
- Cabe en GPU consumer: sí, por el tamaño moderado de un modelo Marian cuantizado, aunque no se aportan cifras concretas.
- Opciones de despliegue: ONNX Runtime, transformers.js (por el origen en Xenova), y en general cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EuMauricio80/pdfanimado-opus-mt-romance-en-onnx | no disponible | no disponible | pt, es, fr, it, en | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-ROMANCE-en | no disponible | no disponible | pt, es, fr, it, en | Apache 2.0 | Hugging Face |
| Xenova/opus-mt-ROMANCE-en | no disponible | no disponible | pt, es, fr, it, en | Apache 2.0 | Hugging Face |

Las tres variantes son esencialmente el mismo modelo en distintos formatos (original PyTorch, export ONNX de Xenova y copia de EuMauricio80). No se dispone de datos de benchmarks ni de parámetros exactos para comparar con otras alternativas de traducción como NLLB o M2M100.

## Limitaciones y advertencias

- Es una copia sin modificar; no aporta mejoras ni ajustes respecto al modelo original.
- Solo traduce desde lenguas romances hacia inglés; no soporta la dirección inversa ni otros idiomas.
- No se documentan sesgos conocidos, pero al ser un modelo OPUS-MT entrenado sobre corpus paralelos puede heredar sesgos de esos datos.
- Riesgo de alucinación en traducción: como todo modelo neuronal, puede producir traducciones plausibles pero incorrectas en textos ambiguos o fuera de dominio.
- No se especifica la longitud máxima de contexto, lo que limita el tamaño de los textos traducibles por pasada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card original de Helsinki-NLP para condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que es un artefacto personal sin validación comunitaria.
- La aplicación que lo consume verifica SHA-256 de los archivos, pero el usuario debe confiar en la integridad del repo publicado.

## Enlaces

- Hugging Face: https://huggingface.co/EuMauricio80/pdfanimado-opus-mt-romance-en-onnx
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ROMANCE-en
- Export ONNX original: https://huggingface.co/Xenova/opus-mt-ROMANCE-en
- Repositorio relacionado de la app: https://huggingface.co/EuMauricio80/pdfanimado-z-image-turbo-litert-int4
- Licencia Apache 2.0: http://www.apache.org/licenses/LICENSE-2.0
