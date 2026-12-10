# kjarni-ai/opus-mt-fr-en

## Resumen

`kjarni-ai/opus-mt-fr-en` es un empaquetado del modelo de traducción automática `Helsinki-NLP/opus-mt-fr-en`, desarrollado originalmente por el Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo traduce de francés a inglés y está construido sobre la arquitectura Marian NMT, una arquitectura transformer encoder-decoder específicamente diseñada para traducción automática neuronal. Cuenta con 75.193.466 parámetros y un tamaño de repositorio de 0,3 GB.

La relevancia de este repositorio no reside en el modelo en sí (los pesos son idénticos al original), sino en el reempaquetado para el runtime Kjarni, que permite ejecutar la traducción de forma local sin necesidad de Python, servidor ni servicio en la nube. El autor ha convertido los pesos a safetensors, ha eliminado la duplicación del embedding compartido y ha unificado los dos tokenizadores SentencePiece en un único `tokenizer.json`. Todo ello mantiene la licencia Apache 2.0 del modelo original.

Este modelo está pensado para desarrolladores que necesitan traducción fr→en embebida en aplicaciones nativas (Rust, C++, C#, Go, Python) con una única librería y sin dependencias de infraestructura pesada. Es una dirección única: para en→fr existe el repositorio hermano `opus-mt-en-fr`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian NMT (transformer encoder-decoder) |
| Parámetros totales | 75.193.466 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | fr (origen), en (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería de ejecución | kjarni (>= 0.8.9) |
| Tamaño del repositorio | 0,3 GB |
| Modelo base | Helsinki-NLP/opus-mt-fr-en |

## Arquitectura y entrenamiento

El modelo subyacente es Marian NMT, una arquitectura transformer encoder-decoder desarrollada por el equipo de Helsinki-NLP y descrita en el paper de OPUS-MT presentado en EAMT 2020. Está especializada en traducción automática y entrena sobre corpus paralelos del proyecto OPUS. Los detalles concretos sobre número de tokens de entrenamiento, composición del dataset y uso de RLHF o DPO no están disponibles en la información proporcionada; deben consultarse en la model card original de `Helsinki-NLP/opus-mt-fr-en`.

El empaquetado de Kjarni introduce dos cambios técnicos respecto al original: (1) los pesos se almacenan en safetensors con el embedding compartido guardado una sola vez en lugar de duplicado, y (2) los dos tokenizadores SentencePiece se convierten en un único `tokenizer.json`. Según el autor, en 10 frases de prueba la salida de Kjarni en CPU y GPU coincide palabra por palabra con transformers ejecutando el modelo original, tanto con beam search propio del modelo como con decodificación greedy.

## Capacidades

- Traducción de texto de francés a inglés en una única dirección.
- Ejecución local sin Python, servidor ni servicio en la nube.
- API nativa en múltiples lenguajes: Python, Rust, C# (C++23), Go y línea de comandos.
- Beam search propio del modelo y decodificación greedy.
- Salida equivalente palabra por palabra a transformers sobre el modelo original (verificado en 10 frases de prueba).
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-step.
- Capacidad multilingüe limitada a un par de idiomas (fr→en).

## Casos de uso

- Traducción embebida en aplicaciones de escritorio: integrar la traducción fr→en dentro de una app nativa en Rust, C# o C++ mediante la librería Kjarni, sin empaquetar un runtime de Python ni depender de una API externa.
- Procesamiento por lotes de documentación francófona: traducir corpus de documentos, manuales o artículos al inglés con un binario de línea de comandos (`kjarni translate`), adecuado para pipelines de preprocesamiento.
- Traducción en el borde (edge) o en entornos sin conectividad: al ejecutarse localmente con un modelo de ~300 MB, puede desplegarse en máquinas aisladas o con restricciones de red donde no es viable llamar a un servicio en la nube.
- Localización de contenido web o de producto: traducir cadenas de interfaz, textos de marketing o fichas de producto del francés al inglés dentro del propio flujo de build.
- Traducción en herramientas de desarrollo: integrar la API de Kjarni en un plugin o extensión (por ejemplo, para IDE o editores) que traduzca comentarios y documentación en francés.
- Procesamiento de correspondencia o soporte en francés: traducir tickets, correos o mensajes de clientes francófonos a inglés para su triaje por equipos que trabajan en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del empaquetado solo reporta una verificación de equivalencia funcional: en 10 frases de prueba, la salida coincide palabra por palabra con transformers ejecutando el modelo original, tanto con beam search como con decodificación greedy. Para métricas de calidad de traducción (BLEU, chrF, etc.) debe consultarse la model card original de `Helsinki-NLP/opus-mt-fr-en`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 75,2 M de parámetros y pesos en safetensors, el modelo ocupa aproximadamente 0,3 GB en disco, por lo que la huella en memoria es muy reducida.
- GPU recomendadas: no disponible. El autor indica que la salida en CPU y GPU coincide con transformers, pero no especifica modelos de GPU concretos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna dada la baja huella de memoria, aunque no se detallan modelos concretos.
- Opciones de despliegue: runtime Kjarni (librería nativa) con bindings para Python, Rust, C#, C++ y Go, además de la CLI `kjarni translate`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| kjarni-ai/opus-mt-fr-en | 75,2 M | no disponible | fr→en | Apache 2.0 | safetensors / Kjarni |
| Helsinki-NLP/opus-mt-fr-en | no disponible en la información | no disponible | fr→en | Apache 2.0 | PyTorch / transformers |
| kjarni-ai/opus-mt-en-fr | no disponible en la información | no disponible | en→fr | Apache 2.0 (según repositorio hermano) | safetensors / Kjarni |

La comparación directa más relevante es con el modelo original de Helsinki-NLP, del que este repositorio es un reempaquetado con pesos idénticos. La diferencia está en el runtime y el formato: Kjarni evita la dependencia de Python y transformers, mientras que el original se distribuye para su uso con la librería transformers.

## Limitaciones y advertencias

- Traducción en una sola dirección: solo fr→en; para en→fr hay que usar el repositorio hermano `opus-mt-en-fr`.
- No es un modelo nuevo: los pesos son idénticos a `Helsinki-NLP/opus-mt-fr-en`; las limitaciones de calidad, sesgos y datos de entrenamiento del original aplican íntegramente.
- Sesgos conocidos: no disponible en la información proporcionada; deben consultarse en la model card original.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo de traducción neuronal, puede producir traducciones fluidas pero incorrectas en dominios especializados o con terminología técnica.
- Limitaciones de contexto o idioma: no se especifica la longitud máxima de contexto; el modelo solo cubre el par fr→en.
- Requiere Kjarni 0.8.9 o posterior; no es compatible con transformers directamente en este formato.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo original y la atribución a la Universidad de Helsinki.
- El autor declara no estar afiliado ni respaldado por la Universidad de Helsinki.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kjarni-ai/opus-mt-fr-en
- Modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-fr-en
- Repositorio hermano en→fr: https://huggingface.co/kjarni-ai/opus-mt-en-fr
- Documentación de Kjarni: https://kjarni.ai
- Instalación de Kjarni (script): https://kjarni.ai/install.sh
- Instalación de Kjarni (Windows): https://kjarni.ai/install.ps1
- Repositorio Kjarni en GitHub: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni (headers y librerías): https://github.com/kjarni-ai/kjarni/releases/latest
- Bindings Go: https://github.com/kjarni-ai/kjarni-go
- transformers: https://github.com/huggingface/transformers
- Paper OPUS-MT (EAMT 2020): Tiedemann, J. y Thottingal, S. (2020), Proceedings of the 22nd Annual Conference of the European Association for Machine Translation, Lisboa.
