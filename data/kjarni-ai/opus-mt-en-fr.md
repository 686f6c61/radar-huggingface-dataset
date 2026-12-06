# kjarni-ai/opus-mt-en-fr

## Resumen

opus-mt-en-fr de kjarni-ai es un paquete de despliegue del modelo de traducción automática Helsinki-NLP/opus-mt-en-fr, desarrollado originalmente por el Language Technology Research Group de la Universidad de Helsinki. No se trata de un modelo nuevo: los pesos de traducción son idénticos al original y solo cambia el formato de empaquetado para ejecutarse localmente mediante Kjarni, una librería nativa que no requiere runtime de Python, servidor ni servicio en la nube. El modelo realiza traducción unidireccional de inglés a francés.

Arquitectura Marian (transformer encoder-decoder) con 75.193.466 parámetros totales y un tamaño de repositorio de 0,3 GB. Está pensado para integración embebida en aplicaciones mediante enlaces nativos para Python, Rust, C#, C++, Go y línea de comandos. Su relevancia radica en ofrecer traducción EN-FR de alta calidad en local, sin dependencias de infraestructura pesada, lo que facilita su inclusión en aplicaciones de escritorio, móviles o pipelines con requisitos de privacidad.

La licencia Apache 2.0, idéntica a la del modelo original, permite uso comercial sin restricciones adicionales. El paquete convierte los dos tokenizadores SentencePiece originales en un único tokenizer.json y almacena los pesos en safetensors con el embedding compartido una sola vez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | 75.193.466 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | en (origen), fr (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,3 GB |
| Libreria de ejecucion | kjarni (>= 0.8.9) |
| Modelo base | Helsinki-NLP/opus-mt-en-fr |
| Pipeline | translation |

## Arquitectura y entrenamiento

El modelo subyacente es Helsinki-NLP/opus-mt-en-fr, un transformer encoder-decoder de la familia Marian desarrollado por el grupo de investigación de tecnologías del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. La model card del paquete no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información debe consultarse en la model card original del modelo base.

La contribución de kjarni-ai es exclusivamente de empaquetado: los pesos se almacenan en safetensors con el embedding compartido almacenado una sola vez en lugar de duplicado, y los dos tokenizadores SentencePiece se convierten en un único tokenizer.json. Según el autor, en 11 frases de prueba la salida de Kjarni en CPU y GPU coincide palabra por palabra con la de transformers ejecutando el modelo original, tanto con la búsqueda por haz propia del modelo como con decodificación greedy. No se documentan innovaciones arquitectónicas adicionales.

## Capacidades

- Traducción de texto de inglés a francés, unidireccional.
- Ejecución local sin Python, sin servidor y sin servicios en la nube.
- API nativa en Python, Rust, C#, C++ (C++23) y Go, además de interfaz de línea de comandos.
- Decodificación con búsqueda por haz propia del modelo y decodificación greedy.
- Descarga automática del modelo en el primer uso (aproximadamente 300 MB).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo especializado exclusivamente en traducción.

## Casos de uso

- Traducción embebida en aplicaciones de escritorio: integración mediante la librería nativa de Kjarni en Rust, C++ o C# para traducir contenido EN-FR sin enviar datos a servicios externos, adecuado por su tamaño reducido de 300 MB y su licencia permisiva.
- Traducción en pipelines de datos sensibles: procesamiento local de documentación, correos o registros que no pueden salir de la infraestructura de la organización, gracias a la ejecución sin nube.
- Localización de interfaces y documentación: traducción de cadenas de IU y textos técnicos del inglés al francés dentro de flujos de CI/CD mediante la CLI `kjarni translate`.
- Traducción en aplicaciones móviles o de borde: al no requerir runtime de Python y caber en 300 MB, puede empaquetarse en aplicaciones con recursos limitados.
- Preprocesamiento multilingüe: normalización de corpus ingleses a francés antes de tareas posteriores de análisis o indexación.
- Herramientas de comunicación interna: traducción de mensajes y notas en entornos corporativos francófonos con requisitos de privacidad, usando la API de Python o Go.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del paquete remite a la model card original de Helsinki-NLP/opus-mt-en-fr para datos de entrenamiento, benchmarks y limitaciones. El único dato de validación aportado es la equivalencia palabra por palabra con transformers en 11 frases de prueba, en CPU y GPU, con búsqueda por haz y decodificación greedy.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 75 millones de parámetros y pesos en safetensors (aproximadamente 300 MB), la huella en memoria es reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de memoria libre; el modelo no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (por ejemplo, series RTX 20/30/40 o superiores).
- Opciones de despliegue: librería Kjarni (Python, Rust, C#, C++, Go) y CLI `kjarni translate`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| kjarni-ai/opus-mt-en-fr | 75.193.466 | no disponible | en→fr | Apache 2.0 | safetensors + kjarni | Empaquetado de Helsinki-NLP para ejecución nativa local |
| Helsinki-NLP/opus-mt-en-fr | 75.193.466 | no disponible | en→fr | Apache 2.0 | safetensors (transformers) | Modelo original; requiere transformers/PyTorch |
| kjarni-ai/opus-mt-fr-en | no disponible | no disponible | fr→en | Apache 2.0 | safetensors + kjarni | Dirección inversa del mismo empaquetado |
| Otros modelos de traducción EN-FR | no disponible | no disponible | en→fr | no disponible | no disponible | No hay datos de comparación en la información disponible |

## Limitaciones y advertencias

- Modelo unidireccional: solo traduce inglés a francés; para la dirección inversa debe usarse opus-mt-fr-en.
- No es un modelo nuevo: los pesos son los de Helsinki-NLP/opus-mt-en-fr, por lo que hereda sus sesgos y limitaciones, documentadas en la model card original.
- Riesgo de alucinación y errores de traducción inherentes a los modelos Marian, especialmente en textos largos, dominios especializados o lenguaje figurado.
- No dispone de ventana de contexto documentada en la información proporcionada; el rendimiento puede degradarse en textos muy largos.
- Soporte limitado a dos idiomas; no es multilingüe más allá del par en-fr.
- Requiere Kjarni 0.8.9 o posterior; no se documenta compatibilidad con otros runtimes de inferencia.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la model card original para condiciones adicionales del modelo base.
- El autor declara no estar afiliado ni respaldado por la Universidad de Helsinki.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kjarni-ai/opus-mt-en-fr
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-fr
- Dirección inversa (fr-en): https://huggingface.co/kjarni-ai/opus-mt-fr-en
- Documentación de Kjarni: https://kjarni.ai
- Repositorio de transformers: https://github.com/huggingface/transformers
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper OPUS-MT (Tiedemann y Thottingal, EAMT 2020): no disponible enlace directo en la información proporcionada
