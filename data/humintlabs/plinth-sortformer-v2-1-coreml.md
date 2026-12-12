# humintlabs/plinth-sortformer-v2.1-coreml

## Resumen

Plinth Sortformer v2.1 CoreML es un espejo (mirror) del export a Core ML del modelo de diarizacion de hablantes en streaming Sortformer v2.1 de NVIDIA. Lo publica Humint Labs y su unico proposito es ofrecer los ficheros del export Core ML en formato fp16 para su uso en dispositivos Apple. No se trata de un modelo de lenguaje ni de un modelo generativo: es un sistema de segmentacion de audio que responde a la pregunta "quien habla y cuando", con soporte para hasta cuatro hablantes simultaneos.

El modelo original, `nvidia/diar_streaming_sortformer_4spk-v2.1`, es un modelo de diarizacion en streaming desarrollado por NVIDIA. La conversion a Core ML la realizo FluidInference, y Humint Labs se limita a replicar byte a byte la variante `v3/fp16` del modelo de alta latencia. El repositorio ocupa 0,3 GB y contiene exclusivamente artefactos Core ML (`.mlmodelc`), sin pesos en safetensors ni GGUF.

Su relevancia es practica: permite ejecutar diarizacion de hablantes en local sobre hardware Apple (CPU, GPU o Neural Engine) a traves del framework Core ML, sin depender de infraestructura en la nube. Es util para transcripcion con atribucion de hablante, analisis de reuniones y pipelines de audio en tiempo real en macOS e iOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sortformer (modelo de diarizacion de hablantes en streaming, exportado a Core ML) |
| Parametros totales | no disponible (el mayor fichero de pesos ronda los 243 MB en fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio en streaming; no se especifica en la informacion disponible) |
| Tipos de cuantizacion | fp16 (unica variante espejada) |
| Idiomas soportados | no disponible (independiente del idioma; opera sobre senal de audio) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | Core ML (`.mlmodelc`, fp16) |

## Arquitectura y entrenamiento

El modelo subyacente es Sortformer, una arquitectura disenada especificamente para diarizacion de hablantes en streaming, capaz de asignar segmentos de audio a hasta cuatro hablantes de forma incremental. La exportacion a Core ML conserva la logica del modelo original en un grafo compilado para el runtime de Apple, con pesos en fp16. El artefacto espejado corresponde a la variante de alta latencia (`High_v2.1`).

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de audio, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de ajuste como RLHF o DPO; la model card remite a la documentacion de NVIDIA para la descripcion del modelo, los datos de entrenamiento y la evaluacion. La innovacion tecnica relevante es el propio caracter streaming del diarizador y su empaquetado para ejecucion local en el ecosistema Apple.

## Capacidades

- Diarizacion de hablantes en streaming: identifica quien habla y cuando, con hasta cuatro hablantes.
- Deteccion de actividad de voz (voice activity detection), segun el pipeline declarado.
- Procesamiento incremental de audio, adecuado para flujos en tiempo real.
- Ejecucion local en dispositivos Apple mediante Core ML (CPU, GPU y Neural Engine).
- Independiente del idioma en tanto que opera sobre caracteristicas acusticas, aunque no se documenta el soporte linguistico.
- No incluye generacion de texto, razonamiento, codigo, vision ni tool calling: es un modelo de audio especializado.

## Casos de uso

- Transcripcion de reuniones con atribucion de hablante: se combina el diarizador con un modelo ASR para etiquetar cada fragmento de transcripcion con su interlocutor, aprovechando el caracter streaming para procesar la reunion a medida que avanza.
- Analisis de llamadas de atencion al cliente: permite separar la voz del agente y del cliente en grabaciones o flujos en vivo, facilitando metricas de tiempo de habla y turnos de palabra.
- Subtitulado y actas en directo en macOS/iOS: al ejecutarse via Core ML en local, se integra en aplicaciones nativas que necesitan etiquetar hablantes sin enviar audio a la nube.
- Investigacion cualitativa con entrevistas: diarizacion de grabaciones multihablante para segmentar y anotar entrevistas de forma automatica antes del analisis.
- Sistemas de reuniones y videoconferencia: deteccion de turnos de palabra para resaltar al hablante activo o generar resumenes por participante.
- Pipelines de audio en el borde (edge computing): procesamiento en dispositivos Apple sin conexion, util en entornos con requisitos de privacidad o conectividad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la documentacion de NVIDIA para la evaluacion del modelo original.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el mayor fichero de pesos ocupa unos 243 MB en fp16, por lo que el modelo es muy ligero en memoria.
- Hardware recomendado: dispositivos Apple con soporte Core ML (Mac con Apple Silicon, iPhone, iPad), pudiendo aprovechar CPU, GPU y Neural Engine.
- GPU dedicadas (A100, H100, RTX 4090): no es el objetivo de este artefacto; esta pensado para el runtime Core ML de Apple.
- Despliegue: framework Core ML; no se distribuyen pesos en GGUF ni safetensors, por lo que no aplica llama.cpp, Ollama, vLLM ni TGI para este artefacto concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada; la variante espejada es la de alta latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Hablantes | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Plinth Sortformer v2.1 CoreML (este) | Diarizacion streaming, export Core ML | Hasta 4 | Core ML fp16 | NVIDIA Open Model License | Hugging Face (mirror) |
| nvidia/diar_streaming_sortformer_4spk-v2.1 | Diarizacion streaming (original) | Hasta 4 | Pesos originales de NVIDIA | NVIDIA Open Model License | Hugging Face (NVIDIA) |
| FluidInference/diar-streaming-sortformer-coreml | Export Core ML (fuente del mirror) | Hasta 4 | Core ML | CC BY 4.0 segun metadatos de origen | Hugging Face |

## Limitaciones y advertencias

- Es un mirror sin modificaciones: no aporta mejoras ni correcciones respecto al export original de FluidInference.
- Solo se espeja la variante `v3/fp16` del modelo de alta latencia; no hay otras variantes ni cuantizaciones.
- Limitado a un maximo de cuatro hablantes; no se documenta el comportamiento con mas interlocutores.
- No es un modelo de lenguaje: no genera texto ni responde a instrucciones.
- Riesgo de confusion en solapamientos de voz, ruido de fondo o hablantes con timbres similares, inherente a la diarizacion (no cuantificado en la informacion disponible).
- Restricciones de licencia: NVIDIA Open Model License; los nombres y marcas de NVIDIA no estan licenciados. Verificar los terminos antes de uso comercial.
- La metadata del repositorio de origen lista CC BY 4.0, mientras que este mirror adopta la licencia de NVIDIA; conviene revisar la atribucion en `NOTICE`.
- Solo ejecutable en el ecosistema Core ML de Apple; no es portable a otros runtimes sin conversion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/humintlabs/plinth-sortformer-v2.1-coreml
- Modelo original de NVIDIA: https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2.1
- Repositorio fuente del export Core ML: https://huggingface.co/FluidInference/diar-streaming-sortformer-coreml
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Contacto: plinth@humintlabs.com.au
