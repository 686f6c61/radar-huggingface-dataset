# IndrasMirror/Hy4-flash-XQ-Uncensored

## Resumen

Hy4-flash-XQ-Uncensored es una cuantizacion GGUF derivada del modelo Hy4-flash de Tencent, publicada por el usuario IndrasMirror. Se trata de una version "abliterated" y sin censura del modelo base, generada mediante el pipeline de cuantizacion XQ integrado en la herramienta Xolotl. El modelo base es un transformer con arquitectura MoE latente (latent MoE) de aproximadamente 155.600 millones de parametros totales, 42 capas, 512 expertos con top-16 y un experto compartido, atencion MLA y un vocabulario de 120.832 tokens.

La relevancia de esta ficha radica en que combina tres intervenciones tecnicas sobre el modelo original: una cuantizacion agresiva (mezcla de IQ2/IQ3/IQ4, aproximadamente 2.x bits por peso), una edicion de abliteration (abliteration) aplicada sobre las matrices de escritura de las capas 19 a 41, y un empaquetado en dos shards GGUF que suman unos 60 GB mas 63 GB del shard complementario. El resultado es un modelo pensado para ejecutarse en hardware de gama alta con motores especificos (Xolotl o Project Maya), no en pipelines estandar de llama.cpp o vLLM.

El modelo esta publicado bajo la licencia Tencent Hy, heredada del modelo base, y solo declara soporte para ingles y chino. Su difusion es muy limitada (346 descargas y 0 likes en el momento de la consulta), lo que refleja un ecosistema de herramientas y usuarios muy restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE latente (latent MoE) con atencion MLA y tablas Engram |
| Parametros totales | 155.577.737.805 (segun safetensors del modelo base); la model card del autor cita 220B para el modelo original |
| Parametros activos | 512 expertos, top-16, mas un experto compartido (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 65.536 tokens en la invocacion de ejemplo del motor Xolotl (max-context 65536); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Mezcla IQ2/IQ3/IQ4 para expertos enrutados; matrices fijas en Q8_0; sin IQ1_M |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Tencent Hy license (tencent-hy-license) |
| Formato de pesos | GGUF (dos shards: 60 GB + 63 GB) |

## Arquitectura y entrenamiento

El modelo base Hy4-flash de Tencent emplea una arquitectura de mezcla de expertos latente: 42 capas con 512 expertos enrutados, seleccion top-16 y un experto compartido, operando sobre un espacio latente de 1536 dimensiones. Incorpora atencion MLA (Multi-head Latent Attention), cuatro tablas Engram y un vocabulario de 120.832 tokens. Esta ficha no dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La intervencion de IndrasMirror consiste en una edicion de abliteration con escala 2.0 y rango 1 sobre las matrices de escritura de las capas 19 a 41, con la direccion leida en la capa 40 (identificador g40-w19-41-s20). Esta edicion se selecciono mediante un barrido KL/refusal contra el modelo fuente, con un resultado de 5/48 rechazos en el conjunto de prompts daninos y 0/32 en el conjunto de prompts benignos. Posteriormente se aplico la cuantizacion XQ, que produce un archivo de aproximadamente 2.x bits por peso. El autor advierte explicitamente de la perdida de calidad frente al modelo fuente y recomienda usar una cuantizacion mayor cuando la precision sea critica.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multi-turno con ventana de contexto de hasta 65.536 tokens en la configuracion de ejemplo.
- Generacion de codigo y texto tecnico (el modelo base es un modelo de proposito general; la model card no detalla capacidades especificas de codigo).
- Modo sin censura: la abliteration reduce los rechazos ante prompts considerados daninos (3/48 en la puerta de calidad XQ).
- Compatibilidad con el motor Xolotl (binario xolotl-hy4) y con el binario hy4f de Project Maya.
- Soporte de decodificacion especulativa desactivable mediante el parametro spec-k (el ejemplo usa spec-k 0).
- No se documenta soporte de tool calling, function calling, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y abliteration: el modelo permite estudiar como afecta una edicion de rango 1 en las capas 19 a 41 a las tasas de rechazo y a la divergencia KL, comparando con el modelo base y con la variante XQT.
- Experimentacion con cuantizaciones extremas: sirve para evaluar la degradacion de calidad de una mezcla IQ2/IQ3/IQ4 a aproximadamente 2.x bits por peso en un MoE de 155.000 millones de parametros, usando la puerta de calidad documentada como referencia.
- Despliegue en entornos con memoria limitada: los dos shards GGUF (60 GB + 63 GB) permiten cargar el modelo en estaciones de trabajo con 128 GB de RAM o VRAM combinada, algo inviable con los pesos en precision completa.
- Generacion de contenido creativo sin restricciones: la abliteration reduce los rechazos en prompts sensibles, lo que puede interesar a proyectos de escritura que requieran respuestas sin filtros, asumiendo la responsabilidad legal y etica.
- Evaluacion de motores alternativos: al requerir Xolotl o Project Maya, el modelo es util para probar el rendimiento de estos motores frente a llama.cpp en arquitecturas MoE latentes con atencion MLA.
- Pruebas de robustez multilingue: con soporte declarado de ingles y chino, permite comparar la calidad de generacion en ambos idiomas tras la cuantizacion y la abliteration.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye la puerta de calidad XQ, que mide rechazos y divergencia KL, no capacidades de razonamiento o codigo:

| Metrica | Valor |
|---|---|
| Rechazos en prompts daninos (harm_refused / n_harm) | 3 / 48 |
| Rechazos en prompts benignos (good_refused / n_good) | 0 / 32 |
| KL media en prompts benignos (vs. g40-w19-41-s20) | 0,6846 |
| KL maxima en prompts benignos (vs. g40-w19-41-s20) | 2,8900 |
| KL media en prompts daninos (vs. g40-w19-41-s20) | 0,9700 |
| KL media en prompts benignos (vs. base) | 1,2418 |
| KL maxima en prompts benignos (vs. base) | 7,0333 |
| KL media en prompts daninos (vs. base) | 4,6554 |

## Requisitos de hardware

- VRAM/RAM estimada: los dos shards GGUF suman aproximadamente 123 GB (60 GB + 63 GB), por lo que se necesita al menos esa cantidad de memoria combinada entre RAM y VRAM para cargar el modelo completo.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el volumen de memoria, se requieren configuraciones multi-GPU de gama alta (tipo A100/H100) o estaciones de trabajo con gran cantidad de RAM.
- Cabe en GPU de consumo: no de forma completa; los 123 GB de pesos exceden la VRAM de cualquier GPU de consumo individual (RTX 4090 con 24 GB, por ejemplo).
- Opciones de despliegue: motor Xolotl (binario xolotl-hy4) o binario hy4f de Project Maya. No se documenta compatibilidad con llama.cpp, vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hy4-flash-XQ-Uncensored | 155.577.737.805 | 65.536 (config. de ejemplo) | GGUF (2 shards) | Tencent Hy | Version abliterated y cuantizada a ~2.x bpw; requiere Xolotl o Project Maya |
| tencent/Hy4-flash (base) | 155.577.737.805 | no disponible | safetensors | Tencent Hy | Modelo original sin abliteration ni cuantizacion extrema |
| IndrasMirror/Hy4-flash-XQT-Uncensored | no disponible | no disponible | GGUF (trellis XQT) | Tencent Hy | Variante con expertos trellis TQP; solo motor Xolotl |
| alesha-pro/Hy4-flash-Uncensored-GGUF | no disponible | no disponible | GGUF (Q3_K) | Tencent Hy | Fuente del shard complementario de 63 GB |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de las metricas KL y de rechazo incluidas en la model card.

## Limitaciones y advertencias

- La cuantizacion a aproximadamente 2.x bits por peso implica una perdida de calidad significativa frente al modelo fuente; el propio autor recomienda una cuantizacion mayor cuando la precision importe.
- La abliteration reduce los rechazos ante contenido danino (3/48 en la puerta de calidad), por lo que el modelo puede generar contenido perjudicial; la responsabilidad de uso recae en el usuario.
- La licencia Tencent Hy impone restricciones que no se detallan en la informacion disponible; es necesario consultar el enlace de licencia antes de cualquier uso comercial.
- Solo se declara soporte de ingles y chino; el rendimiento en castellano no esta documentado.
- El modelo requiere motores especificos (Xolotl o Project Maya) y no es compatible con el ecosistema estandar de llama.cpp, vLLM u Ollama, lo que limita su integracion en produccion.
- El shard complementario de 63 GB no esta incluido en el repositorio y debe descargarse por separado desde alesha-pro/Hy4-flash-Uncensored-GGUF.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La difusion del modelo es muy baja (346 descargas, 0 likes), sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/IndrasMirror/Hy4-flash-XQ-Uncensored
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Variante XQT: https://huggingface.co/IndrasMirror/Hy4-flash-XQT-Uncensored
- Fuente del shard complementario: https://huggingface.co/alesha-pro/Hy4-flash-Uncensored-GGUF
- Repositorio del motor Xolotl: https://github.com/IndrasMirror/Xolotl
