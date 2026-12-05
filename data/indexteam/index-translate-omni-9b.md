# IndexTeam/Index-Translate-omni-9B

## Resumen

Index-Translate-Omni 9B es un modelo multimodal de traduccion desarrollado por IndexTeam, construido sobre la familia Index-Translate y con arquitectura derivada de Qwen3-Omni MoE (etiqueta `qwen3_omni_moe` en Hugging Face). Resuelve un problema concreto: unificar en un solo checkpoint la traduccion de texto multilingue con restricciones de terminologia y formato, la traduccion de imagenes (image-to-text) y el reconocimiento y traduccion de voz bidireccional chino-ingles, tareas que habitualmente requieren modelos separados.

El modelo se publica en dos variantes funcionales dentro de la misma ficha: una de 9B parametros y otra de 2B, ambas con resultados identicos en las pruebas de traduccion de texto, lo que sugiere que las capacidades de traduccion textual se heredan de la familia Index-Translate base y las capacidades omni (voz e imagen) se anaden mediante adaptadores. La variante 9B mejora de forma clara a la de 2B en tareas de seguimiento de instrucciones y en traduccion de imagen.

Es relevante ahora porque cubre el hueco de traduccion "todo en uno" con control fino de instrucciones (terminologia, formato, restricciones), algo poco comun en modelos abiertos de este tamano, y porque incluye traduccion de voz bidireccional chino-ingles con un unico codificador de audio compartido. La ficha no especifica la longitud de contexto ni la licencia, datos que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3-Omni MoE (etiqueta `qwen3_omni_moe`); incluye codificador de audio y codificador de vision |
| Parametros totales | 9B (variante principal); existe variante de 2B en la misma ficha |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria pytorch) |
| Tamano del repositorio | 21,5 GB |
| Modalidades de entrada | texto, imagen, audio |
| Modalidades de salida | texto |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `qwen3_omni_moe`, es decir, un transformer con mezcla de expertos (MoE) y capacidades omni (texto, vision y audio) sobre el que IndexTeam ha construido la familia Index-Translate. El modelo integra un codificador de audio y un conector compartidos para las cuatro tareas de voz (ASR en chino, ASR en ingles y traduccion de voz en ambos sentidos), y un codificador de imagen para la traduccion image-to-text. Los resultados de traduccion de texto de la variante 9B coinciden exactamente con los de Index-Translate 9B, lo que indica que el backbone textual es el mismo y las capacidades omni se anaden como extension.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal. La model card menciona un "native inference guide" (NATIVE_INFERENCE.md) para el uso, lo que sugiere un pipeline de inferencia propio en lugar de integracion directa con frameworks estandar.

## Capacidades

- Traduccion de texto multilingue chino-ingles con soporte de restricciones de terminologia y formato (instrucciones de traduccion).
- Traduccion de imagen (image-to-text): extrae y traduce texto presente en imagenes.
- Reconocimiento automatico de voz (ASR) en chino e ingles.
- Traduccion de voz bidireccional chino-ingles (speech-to-text translation).
- Seguimiento de instrucciones de traduccion (instruction following) medido con benchmarks propios instTrans e IFMTBench.
- Procesamiento multimodal combinado: texto, imagen y audio en un unico modelo.
- Capacidades multilingues limitadas a chino e ingles segun los metadatos.

## Casos de uso

- Localizacion de documentacion tecnica: el modelo aplica glosarios y restricciones de terminologia en la traduccion chino-ingles, adecuado para equipos que necesitan coherencia terminologica en manuales y fichas de producto.
- Traduccion de capturas y documentos escaneados: con image-to-text, permite traducir directamente carteles, menus o capturas de pantalla sin OCR externo.
- Subtitulado y transcripcion de reuniones chino-ingles: el ASR y la traduccion de voz permiten generar transcripciones y traducciones en una sola pasada sobre el audio.
- Atencion al cliente bilingue: la traduccion de voz bidireccional facilita conversaciones en tiempo real entre agentes y clientes de habla china e inglesa.
- Traduccion de contenido audiovisual: combinando ASR y traduccion de voz se pueden generar pistas de subtitulos traducidas para videos.
- Evaluacion de calidad de traduccion en pipelines de datos: el modelo puede usarse como traductor de referencia con control de formato para generar pares paralelos y comparar variantes.
- Integracion en herramientas de productividad: al aceptar instrucciones de formato, puede producir traducciones con estructura fija (tablas, listas, JSON) para su consumo programatico.

## Benchmarks y rendimiento

Resultados publicados en la model card (traduccion de texto; mayor es mejor salvo indicacion):

| Modelo | FLORES COMET22 | WMT24++ COMET22 | WMT26 Judge | MEME |
|---|---:|---:|---:|---:|
| Index-Translate-Omni 2B | 0.8655 | 0.8489 | 60.26 | 0.6443 |
| Index-Translate-Omni 9B | 0.8789 | 0.8601 | 75.35 | 0.7387 |
| Index-Translate-Omni 35BA3B | 0.8795 | 0.8593 | 78.01 | 0.7405 |

Seguimiento de instrucciones:

| Modelo | instTrans Quality / IFscore | instTrans_minor Quality / IFscore / Off-target | IFMTBench XCOMET-XXL / IFscore |
|---|---:|---:|---:|
| Index-Translate-Omni 2B | 0.5391 / 0.7569 | 0.3050 / 0.6586 / 3.97% | 0.7712 / 0.7584 |
| Index-Translate-Omni 9B | 0.6771 / 0.8209 | 0.5222 / 0.7725 / 3.47% | 0.7957 / 0.8760 |
| Index-Translate-Omni 35BA3B | 0.6867 / 0.8371 | 0.5163 / 0.7843 / 3.62% | 0.7934 / 0.9070 |

Voz (CER en porcentaje, menor es mejor; BLEU / chrF2 / CER objetivo, mayor es mejor salvo CER):

| Modelo | ASR chino CER | ASR ingles CER | Ingles → Chino | Chino → Ingles |
|---|---:|---:|---:|---:|
| Index-Translate-Omni 2B | 13.8113 | 34.2560 | 36.982 / 30.357 / 43.3452 | 30.747 / 51.152 / 48.0670 |
| Index-Translate-Omni 9B | 17.8917 | 14.4097 | 43.507 / 36.312 / 41.3767 | 34.656 / 55.376 / 46.3720 |
| Index-Translate-Omni 35BA3B | 13.0053 | 15.4950 | 40.074 / 32.862 / 44.8097 | 32.411 / 53.452 / 46.1700 |

Traduccion de imagen (COMET22 x 100; mayor es mejor), comparado con el baseline Qwen3.5:

| Modelo | MMTIT | FLORES-rendered | Vistra |
|---|---:|---:|---:|
| Qwen3.5-9B | 73.814 | 67.804 | 68.963 |
| Index-Translate-Omni 9B | 77.604 | 68.438 | 71.815 |
| Index-Translate-Omni 35BA3B | 77.011 | 69.891 | 71.482 |

Nota: los benchmarks de voz usan 30 muestras fijas por tarea y los recuentos varian entre tamanos de modelo; un caso ingles → chino alcanzo el limite de 256 tokens sin traduccion y se mantiene en la puntuacion.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 21,5 GB en safetensors; en precision completa (bf16/fp16) la inferencia requiere aproximadamente 18-20 GB de VRAM solo para pesos, mas el codificador de audio e imagen y el KV cache. Con cuantizacion a 8 bits se puede reducir a unos 10-12 GB; a 4 bits, a unos 6-8 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para precision completa y despliegues concurrentes. Una RTX 4090 (24 GB) puede alojar el modelo en bf16 de forma ajustada.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en bf16 con contexto corto; en GPUs de 12-16 GB requeriria cuantizacion, no documentada oficialmente.
- Opciones de despliegue: la model card remite a una guia de inferencia nativa (NATIVE_INFERENCE.md); no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI. Dado el formato safetensors y la arquitectura Qwen3-Omni MoE, la integracion con vLLM o TGI dependeria de soporte upstream de dicha arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Index-Translate-Omni 9B | 9B | no disponible | zh, en | no disponible | Texto + imagen + voz; COMET22 FLORES 0.8789 |
| Index-Translate 9B | 9B | no disponible | zh, en | no disponible | Solo texto; mismos resultados de texto |
| Index-Translate-Omni 35BA3B | 35B (MoE, A3B) | no disponible | zh, en | no disponible | Mayor calidad (WMT26 Judge 78,01); requiere mas VRAM |
| Qwen3.5-9B (baseline) | 9B | no disponible | multilingue | no disponible | Peor en traduccion de imagen (MMTIT 73,814 frente a 77,604) |

## Limitaciones y advertencias

- Idiomas limitados a chino e ingles; no se documenta soporte de otras lenguas.
- La licencia no esta publicada, lo que impide confirmar si se permite uso comercial; es un bloqueo para produccion hasta aclararlo.
- El modelo esta especializado en traduccion; no se documentan capacidades generales de razonamiento, codigo o matematicas.
- Riesgo de alucinacion en traduccion de imagen y voz cuando el texto fuente es ambiguo o el audio tiene ruido; la propia model card reporta un caso de voz truncado por limite de tokens.
- Los benchmarks de voz se basan en solo 30 muestras fijas por tarea, con recuentos distintos entre tamanos de modelo, lo que limita la significacion estadistica.
- El ASR en chino de la variante 9B (CER 17,89) es peor que el de la 2B (13,81), lo que sugiere un comportamiento irregular segun la tarea.
- No hay datos publicados sobre longitud de contexto, cuantizaciones oficiales ni soporte en frameworks de despliegue estandar.
- El repositorio ocupa 21,5 GB, lo que complica su uso en entornos con almacenamiento o ancho de banda limitados.

## Enlaces

- Hugging Face: https://huggingface.co/IndexTeam/Index-Translate-omni-9B
- Guia de inferencia nativa: NATIVE_INFERENCE.md (referenciada en la model card)
- Benchmarks publicados de Index-Translate 9B: https://huggingface.co/IndexTeam/Index-Translate-9B#evaluation
