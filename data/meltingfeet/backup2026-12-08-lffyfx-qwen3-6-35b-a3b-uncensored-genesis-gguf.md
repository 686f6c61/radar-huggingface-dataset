# meltingfeet/Backup2026-12-08-Lffyfx-Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF

## Resumen

Backup2026-12-08-Lffyfx-Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF es una publicacion derivada de la familia Qwen4, distribuida por el usuario meltingfeet en Hugging Face. Se trata de una cuantizacion GGUF de un modelo Mixture of Experts (MoE) de aproximadamente 34.660 millones de parametros totales, con un subconjunto de parametros activos por token (la nomenclatura "A3B" sugiere unos 3.000 millones activos). El modelo base declarado es unsloth/Qwen4-35B-A3B-GGUF, sobre el que se ha aplicado una variante etiquetada como "Uncensored" y "Genesis".

El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto. Los tags incluyen vision, multimodal, moe y qwen4_moe, junto con referencias a imatrix (calibracion de cuantizacion) y a endpoints_compatible. El repositorio ocupa 175,9 GB y esta sujeto a acceso restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de la descarga.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el modelo acumula 3 descargas y 0 likes, el autor no es el desarrollador original de la familia Qwen y la model card no aporta datos verificables sobre el proceso de ajuste "Uncensored" ni sobre el origen de la variante "Genesis". Se documenta aqui lo que la informacion publica permite afirmar, marcando como "no disponible" todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, segun tags qwen4_moe y moe; detalles de capas y atencion no disponibles |
| Parametros totales | 34.660.610.688 (34,66 B) |
| Parametros activos | No disponible con cifra exacta; la nomenclatura "A3B" sugiere aproximadamente 3 B activos por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones multiples no detalladas); se menciona calibracion imatrix |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 175,9 GB) |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo como un Mixture of Experts de la familia Qwen4, con 34,66 mil millones de parametros totales y una designacion "A3B" que apunta a unos 3 mil millones de parametros activos por token. El pipeline image-text-to-text y los tags vision y multimodal confirman que el modelo acepta imagenes ademas de texto, aunque no se detalla el encoder visual ni el mecanismo de fusion multimodal.

No consta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). El sufijo "Uncensored" indica un ajuste orientado a reducir rechazos o filtros de seguridad, pero no se documenta la metodologia ni el volumen de datos empleados en ese ajuste. La referencia arxiv:2605.29843 aparece en los tags, aunque no se ha verificado su contenido en la informacion proporcionada. La cuantizacion se ha realizado con calibracion imatrix, un metodo habitual para preservar calidad en formatos GGUF de baja precision.

## Capacidades

- Generacion de texto conversacional en ingles, chino y otros idiomas multilingues.
- Procesamiento de entrada multimodal imagen-texto (pipeline image-text-to-text declarado).
- Razonamiento y generacion de codigo: capacidades esperables en la familia Qwen, aunque no verificadas en esta publicacion.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere despliegue mediante APIs compatibles con el ecosistema Hugging Face.
- Modo "Uncensored": orientado a reducir negativas o filtros de seguridad en las respuestas, sin documentacion tecnica del ajuste.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Despliegue local con llama.cpp u Ollama: el formato GGUF y la calibracion imatrix permiten ejecutar el modelo en estaciones de trabajo con GPU de consumo, ajustando la cuantizacion al presupuesto de VRAM disponible.
- Procesamiento de documentos con imagenes: al aceptar entrada image-text-to-text, puede emplearse para extraer y resumir informacion de capturas, formularios o diagramas en flujos de digitalizacion.
- Experimentacion en investigacion sobre alineacion y seguridad: la variante "Uncensored" resulta util para estudiar el comportamiento de modelos sin filtros de rechazo, comparandolo con la version base.
- Generacion de texto multilingue ingles-chino: adecuado para prototipos de traduccion o atencion al cliente bilingue, aprovechando los idiomas declarados.
- Base para fine-tuning posterior: al ser una cuantizacion GGUF sobre un MoE de 34,66 B, sirve como referencia de evaluacion, aunque el fine-tuning directo sobre GGUF es limitado.
- Pruebas de integracion con APIs compatibles: el tag endpoints_compatible facilita conectar el modelo a infraestructuras de inferencia que expongan una API estilo OpenAI.
- Evaluacion comparativa de cuantizaciones: util para medir la degradacion de calidad entre distintos niveles GGUF con calibracion imatrix en un MoE multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con cifras oficiales. Como referencia orientativa para un MoE de 34,66 B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 20-25 GB, y las de 8 bits en torno a 35-40 GB, aunque estas cifras no estan confirmadas para este modelo concreto.
- GPU recomendadas: no disponible. Por tamano, cabria esperar viabilidad en A100 40/80 GB, H100 y RTX 4090 (24 GB) con cuantizaciones agresivas, pero no consta validacion.
- Cabe en GPU de consumo: probablemente en RTX 4090 o RTX 3090 con cuantizaciones de 4 bits, sujeto a verificacion; el repositorio de 175,9 GB sugiere que incluye multiples variantes de cuantizacion.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el tag endpoints_compatible apunta a servidores de inferencia con API compatible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Backup2026-12-08-Lffyfx-Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF | 34,66 B | ~3 B (segun nomenclatura) | No disponible | Apache 2.0 | Gated, 3 descargas |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 34,66 B (presumible) | ~3 B (presumible) | No disponible | No disponible | Publico en Hugging Face |
| Familia Qwen4 (modelos oficiales) | No disponible | No disponible | No disponible | No disponible | Publico en Hugging Face |

La comparacion con alternativas de la misma categoria no puede completarse con datos verificados: no se dispone de cifras de rendimiento, contexto ni parametros activos confirmados para este modelo ni para sus comparables directos en la informacion proporcionada.

## Limitaciones y advertencias

- Procedencia no oficial: el autor (meltingfeet) no es el desarrollador de la familia Qwen; se trata de una publicacion derivada sin aval del equipo original.
- Ajuste "Uncensored" sin documentacion: no se detalla el metodo, los datos ni los riesgos asociados; puede producir contenido inapropiado o inseguro en produccion.
- Ausencia de benchmarks: no hay evidencia publicada de calidad, por lo que no debe asumirse un rendimiento equivalente al modelo base.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion al despliegue automatizado.
- Riesgo de alucinacion: no cuantificado; como en cualquier LLM, debe validarse la salida en aplicaciones criticas.
- Sesgos conocidos: no documentados; los sesgos del modelo base y del ajuste "Uncensored" no estan analizados.
- Limitaciones de contexto e idioma: la longitud de contexto no consta; los idiomas declarados son en, zh y multilingue, sin garantias para el castellano.
- Licencia Apache 2.0 declarada, pero la trazabilidad del ajuste derivado no esta verificada; conviene revisar las condiciones del modelo base antes de uso comercial.
- Repositorio de gran tamano (175,9 GB): requiere almacenamiento y ancho de banda considerables para su descarga.

## Enlaces

- Hugging Face: https://huggingface.co/meltingfeet/Backup2026-12-08-Lffyfx-Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Referencia arXiv en tags: arxiv:2605.29843 (no verificado)
