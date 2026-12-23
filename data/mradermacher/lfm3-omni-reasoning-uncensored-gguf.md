# mradermacher/LFM3-Omni-Reasoning-Uncensored-GGUF

## Resumen
LFM3-Omni-Reasoning-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo LFM3-Omni-Reasoning-Uncensored, un modelo multimodal de la familia LFM3 (Liquid Foundation Model 3) desarrollado originalmente por Liquid AI y ajustado por el usuario mrzenin para eliminar los filtros de seguridad. La cuantizacion la realiza mradermacher, un conocido generador de quants GGUF para el ecosistema llama.cpp.

El modelo base integra capacidades de audio, vision y speech-to-speech en un unico modelo de aproximadamente 1.728 millones de parametros (1,73B) disenado para despliegue en el edge. Su nombre indica que incorpora un modo de razonamiento (reasoning) con etiquetas think, y que ha sido sometido a un proceso de "uncensoring" para reducir rechazos en conversaciones sensibles. La cuantizacion GGUF permite ejecutarlo en hardware de consumo, desde portatiles hasta GPUs de gama media, con tamanos que van de 0,9 GB (Q2_K) a 3,6 GB (f16).

La relevancia actual radica en la combinacion de tres factores: modelo pequeno (1,7B), multimodal completo (texto, audio, vision) y disponibilidad en GGUF con soporte para llama.cpp, lo que lo hace accesible para prototipos de asistentes conversacionales por voz en local sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas indican liquid, lfm3, lfm3-omni; probable arquitectura hibrida de Liquid AI, no confirmado) |
| Parametros totales | 1.728.801.600 (aprox. 1,73B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj Q8_0 y f16 para la parte multimodal |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl, da, el, fi, he, nl, sv, tr (23 idiomas) |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |

## Arquitectura y entrenamiento
No se dispone de informacion detallada sobre la arquitectura interna en la documentacion proporcionada. Las etiquetas del repositorio indican que pertenece a la familia LFM3 de Liquid AI, con soporte multimodal (audio, vision, speech-to-speech) y capacidad de razonamiento. El modelo base es mrzenin/LFM3-Omni-Reasoning-Uncensored, que a su vez deriva del LFM3-Omni original de Liquid AI.

El proceso de cuantizacion realizado por mradermacher es de tipo estatico (quantize_version: 2, output_tensor_quantised: 1, convert_type: hf). No se indica que se hayan generado cuantizaciones con imatrix o ponderadas en el momento de la publicacion. No hay informacion sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF o DPO. El ajuste "Uncensored" sugiere un proceso de fine-tuning para reducir los rechazos, pero no se documenta el metodo.

## Capacidades
- Generacion de texto y razonamiento, con modo de razonamiento indicado por el sufijo "Reasoning" (etiquetas think).
- Procesamiento multimodal: audio, vision y speech-to-speech segun las etiquetas del repositorio.
- Conversacion multi-turno orientada a casos de uso conversacionales.
- Soporte multilingue en 23 idiomas, incluido espanol.
- Disenado para despliegue en edge (edge tag), lo que implica optimizacion para dispositivos con recursos limitados.
- No se documenta explicitamente soporte de tool calling ni function calling.
- No se documenta explicitamente soporte de agentes o multi-step reasoning mas alla del modo de razonamiento.

## Casos de uso
- Asistente conversacional por voz en local: el modelo soporta speech-to-speech y audio, por lo que puede integrarse en un pipeline de reconocimiento de voz, inferencia y sintesis para asistentes de voz sin conexion en dispositivos edge.
- Prototipos de agentes multimodales en portatil: con cuantizaciones Q4_K_M de 1,2 GB, cabe en cualquier GPU consumer y permite experimentar con entrada de imagen y audio en local.
- Transcripcion y comprension de audio en tiempo real: la capacidad de audio permite procesar clips de voz y responder en texto o voz en aplicaciones de notas o accesibilidad.
- Analisis de imagenes en entornos con privacidad: al ejecutarse localmente, es adecuado para procesar imagenes medicas, documentos o capturas sin enviar datos a la nube.
- Chat multilingue para atencion al cliente en mercados europeos: los 23 idiomas soportados, incluido espanol, permiten atender consultas en varios idiomas con un unico modelo pequeno.
- Investigacion sobre modelos "uncensored": util para estudios de alineacion y seguridad que comparan el comportamiento del modelo base frente a la version sin filtros.
- Despliegue en Raspberry Pi o dispositivos de bajo consumo: las cuantizaciones Q2_K (0,9 GB) y Q3_K_S (1,0 GB) permiten ejecucion en hardware muy limitado con llama.cpp.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 0,9 GB (Q2_K) y 3,6 GB (f16) para los pesos; anadir aproximadamente 0,6-1,0 GB adicionales si se usa la parte multimodal (mmproj).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060) para cuantizaciones Q4-Q8; para f16 se recomienda 6 GB o mas. En GPUs de datacenter (A100, H100) el modelo queda sobredimensionado por su pequeno tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base en transformers puede servirse con vLLM o TGI, pero la version GGUF esta orientada a llama.cpp y derivados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-Omni-Reasoning-Uncensored-GGUF | 1,73B | no disponible | audio, vision, speech-to-speech | lfm1.0 | GGUF |
| Qwen2.5-Omni-3B | 3B | no disponible | audio, vision | Apache 2.0 (segun conocimiento general, no verificado en esta busqueda) | safetensors, GGUF |
| Llama 3.2 3B | 3B | 128K (segun conocimiento general) | solo texto | Llama 3.2 Community | safetensors, GGUF |
| Phi-3.5-mini | 3,8B | 128K (segun conocimiento general) | solo texto | MIT | safetensors, GGUF |

La comparativa se ofrece como referencia de categoria; los datos de los modelos alternativos no provienen de la informacion proporcionada en esta busqueda y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias
- El ajuste "Uncensored" implica que el modelo puede generar contenido que otros modelos rechazarian; no es adecuado para aplicaciones en produccion sin una capa de moderacion adicional.
- Riesgo de alucinacion: al ser un modelo de 1,73B, la precision factual y el razonamiento complejo son limitados en comparacion con modelos de mayor tamano.
- La licencia lfm1.0 (license: other) debe revisarse antes de uso comercial; no se detallan las restricciones en la informacion proporcionada.
- No se documenta la longitud de contexto, lo que dificulta planificar casos de uso con conversaciones largas.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- No hay informacion sobre sesgos especificos ni sobre el proceso de entrenamiento del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion muy reciente y sin validacion de la comunidad.
- La parte multimodal requiere cargar el archivo mmproj correspondiente; no todos los runtimes de GGUF soportan audio y vision de forma completa.

## Enlaces
- Hugging Face (modelo cuantizado): https://huggingface.co/mradermacher/LFM3-Omni-Reasoning-Uncensored-GGUF
- Modelo base: https://huggingface.co/mrzenin/LFM3-Omni-Reasoning-Uncensored
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#LFM3-Omni-Reasoning-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
