# kurianmelvin/Qwen4-35B-Q8_0-GGUF-MK

## Resumen

Repositorio de cuantizacion GGUF del modelo Qwen4-35B-A3B (arquitectura `qwen4exp`, variante MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura A3B), publicado por el usuario `kurianmelvin` el 20 de diciembre de 2026. Se trata de una derivacion no oficial del modelo base `Qwen/Qwen4-35B-A3B` de Alibaba Qwen, distribuida bajo licencia Apache-2.0.

El contenido principal es un unico archivo GGUF cuantizado en Q8_0 del orden de 59 GB, acompanado de `mmproj-F32.gguf` (proyector de vision en F32) para permitir el uso multimodal en llama.cpp y en el motor Splash. Segun la model card, el GGUF ha sido generado con 1.022 tensores, `file_type` 7 y una ventana de contexto declarada de 1.048.576 tokens.

Su relevancia radica en que ofrece una via de despliegue local y autoalojable de un modelo Qwen4 mediante GGUF, compatible con llama.cpp, junto con un borrador de decodificacion especulativa DFlash2 (copia literal del repositorio de RadixArk) para acelerar la inferencia. El repositorio es reciente, con muy pocas descargas (454) y 0 likes, y no incluye informacion sobre idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura GGUF `qwen4exp`; no se detalla la estructura completa, unicamente se menciona una tabla de embeddings de token por capa, denominada engram) |
| Parametros totales | 55.518.065.792 (metadatos del Hub para los pesos completos); el nombre del modelo indica 35B |
| Parametros activos | 3B activos por token (deducido de la nomenclatura A3B) |
| Longitud de contexto | 1.048.576 tokens (declarada en la model card) |
| Tipos de cuantizacion | Q8_0 (`file_type` 7); proyector de vision en F32; borrador DFlash2 en BF16 safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (archivo unico `Qwen4-35B-A3B-Q8_0-v2.gguf`, 1.022 tensores) y safetensors BF16 para el borrador DFlash2 |

## Arquitectura y entrenamiento

La model card indica que el modelo base Qwen4-35B-A3B emplea una arquitectura de tipo mixto de expertos (MoE) con 3.000 millones de parametros activos, y que la arquitectura GGUF identificada en el archivo es `qwen4exp`. Se menciona que Qwen4 utiliza una tabla de embeddings de token por capa, denominada engram, y que existe documentacion de Qwen4 sobre configuraciones de streaming desde SSD, lo que sugiere un diseno pensado para reducir la huella de memoria mediante almacenamiento en disco.

El repositorio no aporta informacion sobre el entrenamiento del modelo: numero de tokens, composicion del dataset, procesos de RLHF o DPO ni innovaciones adicionales no son disponibles en la informacion proporcionada. Como elemento tecnico anadido, el repositorio incluye `dflash2-drafter/`, un borrador de decodificacion especulativa DFlash2 en BF16 safetensors con 395.158.784 parametros, 5 capas causales GQA y `block_size` 8, orientado a servir el modelo con SGLang. La model card advierte que la especulacion MTP no esta incluida en el archivo.

## Capacidades

- Generacion de texto y razonamiento de tipo conversacional (el tag `conversational` esta presente en el repositorio).
- Capacidades multimodales de tipo imagen-texto-a-texto (tag `image-text-to-text`), soportadas mediante el proyector `mmproj-F32.gguf` en llama.cpp y Splash.
- Contexto extenso de hasta 1.048.576 tokens declarados, adecuado para documentos largos y conversaciones multi-turno prolongadas.
- Inferencia local comprimida en Q8_0 con hasta 8 bits por peso, a cambio de una reduccion moderada de calidad respecto a BF16.
- Decodificacion especulativa opcional mediante el borrador DFlash2 incluido, que permite acelerar la generacion en configuraciones compatibles.
- Soporte de cuantizacion presupuestada para entornos con memoria limitada en comparacion con pesos BF16.
- No se documenta soporte de tool calling, funcion calling, agentes, audio, modo thinking ni capacidades multilenguajes especificas en la informacion disponible.

## Casos de uso

- Atender conversaciones de documentos largos y analisis de corpus: el contexto declarado de 1.048.576 tokens permite cargar manuales tecnicos, codigos legales o registros extensos sin trocear en exceso, y la variante MoE de 3B activos reduce el coste computacional por token frente a un modelo denso de tamano equivalente.
- Inferencia local en servidores sin GPU de gran memoria: los pesos Q8_0 caben en equipos con 64 a 80 GB de VRAM combinada, o en configuraciones de streaming desde SSD (la model card menciona specifically entornos de memoria reducida para Qwen4), ideal para entornos con requisitos de privacidad que no pueden usar APIs en la nube.
- Asistente multimodal con imagenes: combinando el GGUF y `mmproj-F32.gguf` en llama.cpp se puede construir una aplicacion que reciba imagenes y texto para describir imagenes tecnicas, diagramas o capturas de pantalla y responder preguntas sobre ellas.
- Generacion de codigo en entornos aislados: el conjunto de parametros y la cuantizacion Q8_0 permiten ejecutar modelos de 35B con calidad cercana a BF16 en una work station, y se puede integrar como backend de herramientas de autocompletado que requieran confidencialidad total del codigo.
- Aceleracion de inferencia en servidores con SGLang: el borrador DFlash2 incluido permite decodificacion especulativa con `block_size` 8, util en despliegues donde la latencia es critica y se puede ajustar el trade-off de aceptacion y calidad.
- Evaluacion y comparativa de cuantizaciones: este repositorio sirve como referencia reproducible (con checksums SHA-256 verificados) para comparar la calidad de Q8_0 frente a GGUF de menor precision o frente a los pesos BF16 del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 59.065.784.128 bytes (aproximadamente 55 GiB); el proyector de vision F32 anade 1,8 GB. Con overhead de kv-cache y runtime, hay que prever entre 64 y 80 GB de memoria total, dependiendo del contexto usado.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 o configuraciones multi-GPU (por ejemplo, 2 x RTX 6000 Ada o 2 x RTX 4090 de 24 GB con offload y streaming).
- En GPU de consumo: no cabe en una sola RTX 4090 (24 GB) ni en tarjetas de 16 GB; se requiere quantization inferior a Q8_0 o bien streaming de pesos desde SSD con llama.cpp, tal como sugiere la model card para Qwen4.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), motor Splash (segun la model card), SGLang con el borrador DFlash2 para decodificacion especulativa; no se menciona compatibilidad con vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. La variante MoE de 3B activos reduce el coste por token respecto a un denso de 35B, pero no hay datos medidos publicados en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-Q8_0-GGUF-MK (este repositorio) | 55.518.065.792 en pesos completos; 3B activos (MoE) | 1.048.576 tokens | No disponible | Apache-2.0 | GGUF Q8_0 + mmproj F32; repo de 61,6 GB |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B clasificados con 3B activos | No disponible en la informacion del repo | No disponible | Apache-2.0 | Modelo base oficial del que deriva |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 395.158.784 parametros (borrador) | No aplica | No disponible | Apache-2.0 | Draft de decodificacion especulativa |

No se dispone en la informacion proporcionada de datos sobre otros modelos comparables de la misma categoria ni de sus metricas, por lo que no se puede realizar una comparativa cuantitativa mas alla de los tres modelos citados.

## Limitaciones y advertencias

- El repositorio es de terceros (`kurianmelvin`), no oficial de Alibaba Qwen; conviene verificar los checksums SHA-256 incluidos antes de usar los archivos en produccion.
- La cuantizacion Q8_0 introduce perdida de precision respecto a los pesos BF16 originales; no se han publicado evaluaciones de calidad en este repositorio.
- No se informa de los idiomas soportados ni del nivel de multilingüismo, por lo que no se debe asumir un rendimiento concreto en castellano.
- Riesgo de alucinacion inherente a los modelos de lenguaje generativos; no se documentan tasas de error ni filtros de seguridad.
- El contexto de 1.048.576 tokens es el valor declarado; su funcionalidad real dependera del runtime, de la memoria disponible y de la implementacion de llama.cpp o Splash.
- La model card senala que la especulacion MTP no esta incluida en el archivo; la aceleracion especulativa requiere usar el borrador DFlash2 aparte.
- El requisito de memoria (en torno a 60 GB para el GGUF) limita su ejecucion a estaciones de trabajo o servidores; en equipos con menos de 64 GB habra que reducir la cuantizacion o usar streaming.
- La licencia Apache-2.0 permite uso comercial, pero debe respetarse la atribucion de los componentes incluidos, en particular el borrador de RadixArk.
- El valor de parametros de los metadatos del Hub (55,5B) no coincide con el nombre del modelo (35B); la documentacion no aclara la discrepancia.
- No se documenta el rendimiento en tareas de tool calling o agentes, por lo que no debe asumirse soporte de las mismas.

## Enlaces

- Repositorio HF: https://huggingface.co/kurianmelvin/Qwen4-35B-Q8_0-GGUF-MK
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
