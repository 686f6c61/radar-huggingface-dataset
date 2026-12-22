# basecompute/Muse-Glimmer-1.5-30B-BaseQuant-V1

## Resumen

Muse-Glimmer-1.5-30B-BaseQuant-V1 es una cuantizacion de la familia Muse-Glimmer-1.5-30B de Meta, un modelo denso de 27.854.794.240 parametros segun los metadatos del Hub (la model card del autor de la cuantizacion cita 29,6B) con capacidad multimodal de entrada: texto, imagen y video. El modelo original esta publicado por `meta-models` y esta ficha corresponde al build de cuantizacion de `basecompute`, distribuido en dos formatos: un bundle `.base` para el runtime baseRT (backend Metal) y un GGUF para llama.cpp.

La relevancia de esta version reside en que cuantiza el checkpoint BF16 manteniendo la torre de vision en 16 bits (integrada en el bundle `.base` o como archivo `mmproj` separado en el caso de llama.cpp), lo que permite ejecutar un modelo multimodal de ~28B en hardware de consumo con una perdida de calidad medida frente al BF16 original. El autor publica una evaluacion de divergencia KL sobre 32.340 tokens en diez categorias, con un valor global de 0,01101 en el bundle `.base` y 0,01113 en GGUF, frente a 0,02710 de una cuantizacion de referencia de Unsloth del mismo tamano.

La licencia declarada en el Hub es Apache 2.0, aunque la model card remite a la politica de uso de Meta para el modelo base, lo que conviene revisar antes de un despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto, imagen y video de entrada); detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (metadatos del Hub); 29,6B segun la model card |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-server con `-c 32768`); no se indica el maximo oficial |
| Tipos de cuantizacion | Build "Medium" (bundle `.base` de 19,54 GB; GGUF de 15,69 GB); torre de vision en 16 bits (F16 en `mmproj`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 en el Hub; la model card remite a la politica de uso de Meta para el modelo base |
| Formato de pesos | `.base` (baseRT) y GGUF (llama.cpp) + `mmproj` F16 para vision |
| Tamano del repositorio | 39,1 GB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 28B parametros con entrada multimodal: acepta texto, imagenes y video. La ficha no proporciona detalles sobre el numero de capas, dimensiones de atencion, mecanismo de atencion ni sobre el proceso de entrenamiento del modelo original (tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO). Tampoco se documentan innovaciones tecnicas especificas mas alla de la propia multimodalidad.

Lo que si documenta esta version es el proceso de cuantizacion: tanto el bundle `.base` como el GGUF se generaron a partir del checkpoint BF16 del modelo original, y la torre de vision se mantiene en 16 bits en ambos formatos. El bundle `.base` requiere baseRT 0.6.2 o superior con backend Metal; el GGUF requiere llama.cpp b13489 o superior. La evaluacion de calidad se realizo mediante divergencia KL de la distribucion de siguiente token respecto al BF16 sobre 58 prompts en diez categorias y 32.340 tokens puntuados, sin que esos datos se usaran para construir los archivos cuantizados.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational` en el Hub).
- Entrada de imagenes y video, con salida en texto (pipeline `image-text-to-text`).
- Razonamiento, codigo, matematicas y uso de herramientas: el autor evalua el modelo en categorias especificas de agentic coding, code, math, tool use, research, science, long context, multilingual, chat y prose.
- Capacidad multilingue: la evaluacion incluye una categoria "Multilingual" con 4.036 tokens, aunque no se enumeran los idiomas concretos.
- Contexto largo: se evalua una categoria "Long context" y el ejemplo de llama.cpp usa 32.768 tokens de contexto.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de audio, modo de razonamiento explicito ni etiquetas think en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada con imagenes: el modelo acepta texto e imagen de entrada y mantiene conversaciones multi-turno, por lo que puede gestionar consultas de soporte en las que el usuario adjunta capturas de pantalla o fotos de producto, con hasta 32.768 tokens de contexto.
- Analisis de documentos y capturas en pipelines internos: al soportar image-text-to-text, puede extraer informacion de facturas, formularios o capturas y devolver texto estructurado, ejecutandose en local via llama.cpp o baseRT.
- Asistente de codigo y agentes de programacion: la evaluacion incluye categorias de agentic coding y tool use con divergencia KL baja (0,00306 y 0,00695 en el bundle `.base`), lo que indica que la cuantizacion preserva bien el comportamiento en tareas de codigo y llamadas a herramientas.
- Procesamiento de video para resumenes o descripcion: el modelo acepta video como entrada, lo que permite generar descripciones, resumenes o extraccion de eventos en flujos de analisis de contenido.
- Razonamiento matematico y cientifico en entornos sin conexion: con divergencia KL de 0,00464 en math y 0,00552 en science, es adecuado para asistentes de resolucion de problemas desplegados en local donde no se puede enviar datos a la nube.
- Despliegue en estaciones de trabajo con GPU de consumo: el GGUF de 15,69 GB mas el `mmproj` de 3,85 GB cabe en GPUs de 24 GB de VRAM, permitiendo un asistente multimodal local para desarrollo y prototipado.
- Investigacion y evaluacion de cuantizaciones: el repositorio publica la metodologia de divergencia KL por categoria, lo que lo convierte en una referencia util para comparar tecnicas de cuantizacion sobre un modelo multimodal de ~28B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente divergencia KL de la distribucion de siguiente token respecto al modelo BF16, sobre 32.340 tokens en diez categorias:

| Categoria | Tokens | BaseQuant `.base` | BaseQuant GGUF | Unsloth `UD-Q4_K_XL` | `.base` vs `UD-Q4_K_XL` |
|---|---:|---:|---:|---:|---:|
| Agentic coding | 2.124 | 0,00306 | 0,00305 | 0,00984 | 3,22x |
| Chat | 3.584 | 0,01385 | 0,01400 | 0,03601 | 2,60x |
| Code | 2.784 | 0,01282 | 0,01301 | 0,03763 | 2,94x |
| Long context | 2.048 | 0,01615 | 0,01653 | 0,03647 | 2,26x |
| Math | 4.270 | 0,00464 | 0,00464 | 0,01463 | 3,15x |
| Multilingual | 4.036 | 0,00250 | 0,00258 | 0,00836 | 3,34x |
| Prose | 3.939 | 0,03763 | 0,03802 | 0,07893 | 2,10x |
| Research | 2.231 | 0,00377 | 0,00376 | 0,00872 | 2,31x |
| Science | 4.339 | 0,00552 | 0,00561 | 0,01558 | 2,82x |
| Tool use | 2.985 | 0,00695 | 0,00687 | 0,01772 | 2,55x |
| **Total** | 32.340 | 0,01101 | 0,01113 | 0,02710 | **2,46x** |

Nota del autor: la comparacion con Unsloth `UD-Q4_K_XL` sobrestima la perdida de calidad de esa cuantizacion, porque sus pesos INT4 fueron entrenados con QAT alejandose deliberadamente del BF16. La divergencia KL mas baja es mejor (mas cercana a BF16).

## Requisitos de hardware

- VRAM estimada: el GGUF "Medium" ocupa 15,69 GB y el `mmproj` F16 anade 3,85 GB, por lo que se necesitan aproximadamente 19,5 GB solo para pesos; con cache KV para 32.768 tokens hay que anadir varios GB adicionales segun el lote y la implementacion.
- El bundle `.base` "Medium" ocupa 19,54 GB con la torre de vision incluida, y requiere baseRT 0.6.2 o superior con backend Metal (macOS con Apple Silicon).
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, el GGUF de ~19,5 GB con `mmproj` cabe en GPUs de 24 GB de VRAM (por ejemplo, RTX 4090) con contexto reducido, y con mayor holgura en A100 40/80 GB o H100.
- GPU de consumo: si cabe en tarjetas de 24 GB; en tarjetas de 16 GB no cabria con la torre de vision en F16 y contexto de 32.768 tokens.
- Opciones de despliegue: llama.cpp (`llama-server` con `-m`, `--mmproj`, `-c 32768`, `-ngl 99`, `-fa on`), baseRT (`basert serve`), y SuperFluid (`superfluid serve ... --runtime basert`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-BaseQuant-V1 (esta ficha) | 27,85B (metadatos) / 29,6B (model card) | 32.768 tokens en el ejemplo de uso | `.base` + GGUF + `mmproj` F16 | Apache 2.0 (con politica de uso de Meta) | KL global 0,01101 (`.base`) / 0,01113 (GGUF) frente a BF16 |
| Unsloth `UD-Q4_K_XL` del mismo modelo base | Mismo modelo base | No disponible | GGUF | No disponible | Pesos INT4 con QAT; KL global 0,02710 frente a BF16, pero el autor advierte que la metrica sobrestima su perdida |
| Meta `INT4-Q4_K` GGUF del mismo modelo base | Mismo modelo base | No disponible | GGUF | No disponible | Mismo layout INT4 con QAT que la version de Unsloth |
| Modelo base BF16 `meta-models/Muse-Glimmer-1.5-30B` | ~29,6B | No disponible | BF16 (safetensors presumiblemente) | No disponible en esta ficha | Referencia de calidad; requiere mucho mas espacio y VRAM |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La model card remite a la politica de uso de Meta para el modelo base; aunque el Hub declara Apache 2.0, conviene verificar las condiciones reales de uso comercial del modelo original antes de desplegarlo en produccion.
- La cuantizacion introduce divergencia respecto al BF16: el autor mide KL de 0,01101 en `.base` y 0,01113 en GGUF, con valores mas altos en prosa (0,03763) y chat (0,01385) que en math o multilingual.
- La torre de vision permanece en 16 bits, por lo que el ahorro de memoria de la cuantizacion se aplica solo al modelo de lenguaje; en llama.cpp hay que cargar el `mmproj` adicional de 3,85 GB.
- Riesgo de alucinacion: no se documenta en la informacion disponible; al ser un modelo de ~28B cuantizado, se recomienda validar salidas en tareas criticas.
- Idiomas soportados: no disponibles; la evaluacion incluye una categoria multilingue pero no enumera los idiomas cubiertos.
- No se documentan sesgos conocidos ni limitaciones especificas de contexto o de modalidad en la informacion proporcionada.
- Dependencias de version estrictas: baseRT 0.6.2 o superior (con Metal) para el bundle `.base`, y llama.cpp b13489 o superior para el GGUF.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- El contexto de 32.768 tokens aparece en el ejemplo de llama-server; no se indica si es el maximo oficial del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/basecompute/Muse-Glimmer-1.5-30B-BaseQuant-V1
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Politica de uso de Meta (referenciada en la model card): USAGE_POLICY.md dentro del repositorio
- Instalador de SuperFluid (mencionado en la model card): https://superfluid.sh/install.sh
