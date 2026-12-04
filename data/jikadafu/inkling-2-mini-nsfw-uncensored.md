# jikadafu/Inkling-2-Mini-NSFW-uncensored

## Resumen

Inkling-2-Mini-NSFW-uncensored es un ajuste fino del modelo multimodal thinkingmachines/Inkling-2-Mini, publicado por el usuario jikadafu en Hugging Face. Se trata de una variante "abliterated": el autor afirma haber eliminado la mayor parte de los comportamientos de rechazo y evasión reescribiendo únicamente los pesos, sin entrenamiento ni destilación adicionales, proyectando la dirección de rechazo fuera del subespacio nulo de las entradas benignas. El resultado es un modelo de 26.070 millones de parámetros (26,07 B) con pipeline image-text-to-text, es decir, capaz de procesar imágenes y texto conjuntamente.

El modelo se distribuye principalmente en formato Strata (SQ-20, SQ-15 y SQ-10) y en un GGUF NVFP4 de 19,10 GB, además de una versión en safetensors alojada en un repositorio aparte. Incluye un parche QSA (atención dispersa) para acelerar la lectura de contextos muy largos, con ventanas de hasta 128K tokens según las mediciones del autor. La licencia declarada es Apache 2.0 y los idiomas indicados en la model card son japonés e inglés.

Su relevancia radica en que demuestra una técnica de desbloqueo de contenido por manipulación de pesos sobre un modelo multimodal de tamaño medio, con cuantizaciones que caben en GPU de consumo de 12, 16 y 24 GB. No obstante, el autor advierte explícitamente que el contenido es para adultos y que el modelo está marcado como not-for-all-audiences.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atención dispersa QSA opcional; detalles internos de la arquitectura base no disponibles |
| Parametros totales | 26.070.396.416 (26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 128K tokens (medido por el autor con KV en FP8); 64K recomendado en GPU de 24 GB |
| Tipos de cuantizacion | Strata SQ-20 (expertos NVFP4 y MXFP8, atención BF16), SQ-15 (2-8 bits por experto), SQ-10 (2-8 bits por experto), GGUF NVFP4 (con capas 20-23 en Q8_0) |
| Idiomas soportados | japones (ja) e ingles (en) segun la model card; otros idiomas no confirmados |
| Licencia | Apache 2.0 |
| Formato de pesos | Strata (.strata), GGUF (NVFP4), safetensors (repositorio aparte) |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un modelo multimodal de tipo image-text-to-text. La model card no detalla la arquitectura interna del modelo base (número de capas, configuración de expertos, mecanismo de atención original), por lo que esos datos no están disponibles. El ajuste publicado no implica entrenamiento ni destilación: según el autor, se limita a reescribir los pesos eliminando la dirección de rechazo del subespacio nulo de las entradas benignas, de modo que el comportamiento en texto ordinario apenas cambia.

La innovación técnica principal es la inclusión opcional de QSA (atención dispersa) mediante un motor modificado incluido en el directorio qsa/, pensado para acelerar la lectura de contextos muy largos. El autor indica que por debajo de 64K tokens es más rápido arrancar con el Strata oficial. También se menciona soporte de "strata" (formato de pesos del motor Strata) y de decodificación especulativa mediante un borrador DFlash 2, que no se incluye por defecto porque ralentiza el modelo fuera de tareas de código. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en japonés e inglés.
- Procesamiento de imágenes junto con texto (pipeline image-text-to-text): el autor verificó la identificación de colores en una imagen de prueba.
- Razonamiento con modo de pensamiento ("thinking"), con un presupuesto de pensamiento configurable mediante -ThinkingBudget.
- Lectura de documentos muy largos: el autor reportó localizar una respuesta oculta en un documento de 13.000 palabras con contexto de 32K.
- Generación de código, según las pruebas de velocidad del autor que incluyen una consulta de código.
- Atención dispersa QSA opcional para contextos extensos.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se ha confirmado soporte de tool calling, function calling ni capacidades de agente en la información disponible.

## Casos de uso

- Lectura y análisis de documentación extensa: con contexto de hasta 128K tokens y QSA, el modelo puede procesar manuales o informes largos y localizar información concreta, como verificó el autor con un documento de 13.000 palabras.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, sirve para extraer información de capturas, diagramas o páginas escaneadas combinadas con texto.
- Generación de código en flujos de desarrollo: el autor incluye pruebas de generación de código; puede integrarse en asistentes de programación, aunque el rendimiento en código no está cuantificado con benchmarks públicos.
- Asistentes conversacionales en japonés e inglés: conversaciones multi-turno con contexto largo gracias a la ventana de 128K tokens.
- Investigación sobre alineación y seguridad: como ejemplo de abliteración por manipulación de pesos, es útil para estudiar cómo se codifican los comportamientos de rechazo en modelos multimodales.
- Experimentación en GPU de consumo: las variantes SQ-15 (14,35 GB) y SQ-10 (10,47 GB) permiten desplegar un modelo de 26 B en GPU de 16 y 12 GB respectivamente.
- Creación de contenido para adultos: uso previsto por el autor, restringido a audiencias adultas y sujeto a la licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones de velocidad de inferencia en RTX 5090 y RTX PRO 6000 con contexto de 32K, KV en FP8, imagen activada, sin borrador y temperatura 1.0:

| Variante | Lectura (tok/s, 5090) | Escritura (tok/s, 5090) | Lectura (tok/s, PRO 6000) | Escritura (tok/s, PRO 6000) |
|---|---|---|---|---|
| SQ-20 | 25.882 | 209 | 21.837 | 177 |
| SQ-15 | 14.973 | 156 | 13.135 | 134 |
| SQ-10 | 15.326 | 163 | 12.412 | 139 |
| NVFP4 (GGUF) | 13.169 | 196 | 11.029 | 165 |

El autor señala que SQ-15 y SQ-10 son más lentos que SQ-20 por la ruta de cálculo de expertos de 2-8 bits, y que el GGUF NVFP4 lee a aproximadamente la mitad de velocidad que SQ-20 por las capas 20-23 en Q8_0.

## Requisitos de hardware

- VRAM estimada (mediciones del autor en RTX 5090 de 32 GB, con imagen y sin borrador):
  - SQ-20 a 64K de contexto: 22.726 MiB; a 128K: 23.782 MiB.
  - NVFP4 GGUF a 64K: 22.482 MiB; a 128K: 23.538 MiB.
  - Con QSA: ligeramente superior (22.844 MiB a 64K para SQ-20).
- GPU recomendadas por el autor: 24 GB o más para SQ-20 y NVFP4; 16 GB para SQ-15; 12 GB para SQ-10.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) y previsiblemente en GPU de 24 GB, aunque el autor advierte que no lo verificó en una GPU real de 24 GB. A 128K el margen es inferior a 1 GB.
- Opciones de despliegue: motor Strata (versión v0.2.23, motor Inkling 0.1.70) con scripts start-strata.ps1 (Windows) y start-strata.sh (Linux, no verificado); llama.cpp para el GGUF NVFP4; el autor indica que Strata calcula NVFP4 en Ampere, Ada, Turing y GPU AMD, aunque solo lo verificó en Blackwell (RTX 5090 y RTX PRO 6000).
- Latencia y throughput: ver tabla de benchmarks. La decodificación especulativa con DFlash 2 consume unos 1 GB adicionales y no se recomienda fuera de código.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-NSFW-uncensored | 26,07 B | hasta 128K | Apache 2.0 | Hugging Face (Strata, GGUF, safetensors) |
| thinkingmachines/Inkling-2-Mini (base) | 26,07 B | no disponible | no disponible | Hugging Face |
| strata-engine/Inkling-2-Mini-Strata | 26,07 B | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Contenido para adultos: el modelo está marcado como not-for-all-audiences y su finalidad declarada es la generación de contenido NSFW sin censura; no es apto para aplicaciones orientadas al público general.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el modo de pensamiento con temperatura 0 tiende a repetir razonamientos y respuestas según el autor.
- Idiomas limitados: solo japonés e inglés confirmados; el rendimiento en castellano no está verificado.
- La abliteración puede degradar capacidades: el autor no publica benchmarks que confirmen que el rendimiento en tareas benignas se mantiene intacto.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas sobre material para adultos según la jurisdicción; el usuario asume la responsabilidad.
- El autor advierte que no verificó el funcionamiento en GPU de 12 y 16 GB ni en Linux; las pruebas se limitaron a Windows con CUDA 13 en RTX 5090 y RTX PRO 6000.
- El launcher oficial de Strata no reconoce esta variante por nombre y hash; requiere scripts propios.
- La variante SQ-10 recupera parte de los rechazos según el autor.
- No se dispone de información sobre sesgos demográficos o culturales del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jikadafu/Inkling-2-Mini-NSFW-uncensored
- Versión safetensors: https://huggingface.co/jikadafu/Inkling-2-Mini-NSFW-uncensored-safetensors
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Strata del modelo base: https://huggingface.co/strata-engine/Inkling-2-Mini-Strata
- Indexer QSA para Inkling: https://huggingface.co/tamanekokoro/Inkling-2-Mini-QSA-Indexer
- Perfil del colaborador QSA: https://huggingface.co/higa2515
- Repositorio Strata: https://github.com/Niko1221/Strata
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
