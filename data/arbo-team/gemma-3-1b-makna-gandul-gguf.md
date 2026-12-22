# arbo-team/gemma-3-1b-makna-gandul-gguf

## Resumen

Gemma 3 1B Makna Gandul (GGUF) es un ajuste fino (full fine-tuning) del modelo `google/gemma-3-1b-it` de Google, desarrollado por el equipo `arbo-team` para la tarea especifica de generar *makna gandul* en javanes de pesantren: la traduccion interlineal al javanes de textos arabes de *kitab kuning* (textos clasicos de las escuelas islamicas indonesias), con marcadores gramaticales clasicos (`utawi`, `iku`, `sapa`, `apa`, etc.).

El modelo se distribuye unicamente en formato GGUF para su uso con llama.cpp y llama-server, y esta pensado para entornos con recursos muy limitados: la model card indica que la variante recomendada ocupa 973 MB y puede ejecutarse en GPU de 2 GB de VRAM como una NVIDIA GeForce MX150. La ultima version (`v7`) se entreno con 8.777 pares limpios y genera exclusivamente la salida en javanes, dejando al codigo de la aplicacion la tarea de emparejar el texto arabe con la traduccion.

Su relevancia actual radica en que demuestra que un modelo de 1B de parametros puede especializarse de forma util en una tarea linguistica muy concreta (arabe clasico a javanes con terminologia de pesantren) y desplegarse en hardware de consumo, como alternativa ligera al modelo hermano `gemma-4-e2b-makna-gandul-gguf` (3,24 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-3-1b-it); no se detalla en la model card |
| Parametros totales | 1B (indicado en el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens en el ejemplo de despliegue (`-c 2048`); contexto nativo de Gemma 3 1B no indicado en la informacion disponible |
| Tipos de cuantizacion | GGUF: Q6_K y Q8_0 (segun archivos publicados) |
| Idiomas soportados | Arabe (ar), javanes (jv), indonesio (id) |
| Licencia | Gemma (terminos de licencia de Google) |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it`, un transformer decoder-only de 1B de parametros de la familia Gemma 3 de Google. Sobre esa base, `arbo-team` realizo ajuste fino completo (full fine-tuning) en varias iteraciones: la version v4 uso LoRA con 6.242 pares (formato antiguo `arab : jawa`), mientras que las versiones v5, v6 y v7 emplearon full fine-tuning con 8.230, 8.529 y 8.777 pares respectivamente, con salida solo en javanes a partir de v5.

El dataset de entrenamiento es `arbo-team/makna-gandul-jawa-pesantren`, compuesto por pares de texto arabe de kitab kuning y su correspondiente makna gandul en javanes de pesantren. La model card documenta mejoras concretas de v7 sobre v6 en terminos arabes especificos (por ejemplo, `بألفي عام` -> `rong ewu taun`, `طوبى` -> `kabegjan`, `استصغر` -> `ngentengake`), lo que indica un proceso de pulido iterativo guiado por casos de prueba. No se menciona el uso de RLHF, DPO ni datos sinteticos en la informacion disponible.

## Capacidades

- Traduccion interlineal (makna gandul) de texto arabe clasico a javanes de pesantren, con marcadores gramaticales i'rab clasicos (`utawi`, `iku`, `sapa`, `apa`, `ing`, `saking`, `kelawan`, `marang`, `lamun`, `mangka`, etc.).
- Generacion de texto conversacional en javanes, arabe e indonesio (hereda las capacidades de `gemma-3-1b-it`).
- Manejo de numeros y expresiones arabes en javanes: `خمسين` -> `limang puluh`, `سبعين سنة` -> `pitung puluh taun`, `خمسة وعشرين` -> `selawe`.
- Terminologia religiosa y de pesantren: `طوبى` -> `kabegjan`, `مريد` -> `ngersakake`, `يحفظون` -> `ngapalake`, `دليل الاسم` -> `tandhane isim`.
- Despliegue via llama.cpp / llama-server con soporte de plantilla Jinja (`--jinja`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Transliteracion y traduccion de kitab kuning en aulas de pesantren: el modelo recibe un fragmento arabe y devuelve la makna gandul en javanes con marcadores i'rab, integrable en una aplicacion web o movil que empareja el texto original con la salida (`<teks arab> : <output model>`).
- Digitalizacion de manuscritos y libros clasicos: procesamiento por lotes de fragmentos extraidos por OCR de PDFs de Ihya, tasawuf o fiqh, generando traducciones interlineales para indexacion o busqueda.
- Asistencia al estudiante en entornos sin conexion: al ocupar 973 MB en Q6_K y caber en GPU de 2 GB (probado en MX150 con 1.047/2.048 MiB de VRAM), puede ejecutarse localmente en portatiles modestos.
- Herramientas educativas de nahwu y sharaf: la salida con marcadores gramaticales permite construir ejercicios de analisis sintactico arabe-javanes.
- Prototipado rapido de aplicaciones de traduccion arabe-javanes: el formato GGUF y llama-server con endpoint HTTP facilitan la integracion en servicios backend.
- Evaluacion comparativa de modelos pequenos especializados: sirve como linea base ligera frente a `gemma-4-e2b-makna-gandul-gguf` para determinar cuando un modelo de 1B es suficiente frente a uno mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta mediciones de velocidad y ejemplos cualitativos:

| Metrica | Valor |
|---|---|
| Velocidad v7 Q6_K en RTX 5060 Ti | 0,22 s/clausula |
| Velocidad v6 Q6_K en RTX 5060 Ti | 0,21 s/clausula |
| Velocidad v5 E2 Q8_0 en RTX 5060 Ti | 0,24 s/clausula |
| Velocidad v4 Q6_K en RTX 5060 Ti | 0,30-0,62 s/clausula |
| Velocidad v4 Q6_K en MX150 2 GB | 4,43 s/clausula (VRAM 1.047/2.048 MiB) |
| Tamano v7/v6/v4 Q6_K | 973 MB |
| Tamano v5 Q8_0 | 1,1 GB |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB para Q6_K (973 MB de pesos); 1,1 GB para Q8_0, mas overhead de contexto (el ejemplo usa `-c 2048`).
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; probado en NVIDIA GeForce MX150 (2 GB) y RTX 5060 Ti. Funciona tambien en CPU via llama.cpp.
- Cabe en GPU de consumo: si, en tarjetas de 2 GB como la MX150; con `-ngl 99` se descargan todas las capas a GPU.
- Opciones de despliegue: llama.cpp / llama-server (con `--jinja`), y cualquier runtime compatible con GGUF; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 0,22 s/clausula en RTX 5060 Ti y 4,43 s/clausula en MX150 para la version v4; throughput en tokens/s no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| `arbo-team/gemma-3-1b-makna-gandul-gguf` (v7 Q6_K) | 1B | GGUF | 973 MB | Gemma | Salida solo javanes; recomendado para 2 GB VRAM |
| `arbo-team/gemma-4-e2b-makna-gandul-gguf` | no disponible | GGUF | 3,24 GB | no disponible | Alternativa mayor para kitab largos y tasawuf pesado |
| `google/gemma-3-1b-it` | 1B | safetensors/GGUF | no disponible | Gemma | Modelo base generalista; sin especializacion en makna gandul |

La model card indica que el modelo mayor (`gemma-4-e2b-makna-gandul-gguf`) debe usarse para kitab largos o tasawuf pesado, donde el 1B comete mas errores.

## Limitaciones y advertencias

- Errores documentados por el autor en la version v7: `جوامع الكلم` se traduce como `jum'at kalam`, `خمسمائة` en probes cortos como `limalas wengi`, `بألفي عام` en frases cortas, homografos como `رُبّ تالٍ`, y `عبدة الأوثان` como `piro-piro kawula`.
- La salida de v7 es solo en javanes; el emparejamiento con el texto arabe debe hacerlo la aplicacion.
- Riesgo de alucinacion en terminos arabes poco frecuentes o en textos largos, dado el tamano reducido del modelo (1B) y el dataset de entrenamiento (8.777 pares).
- Sesgo hacia el dominio de pesantren javanes: no es adecuado para traduccion general arabe-javanes fuera de ese registro.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia de Google, que incluyen condiciones y restricciones de uso aceptable.
- Contexto de despliegue limitado a 2048 tokens en el ejemplo; textos largos deben trocearse por clausulas.
- El recuento de parametros de 1B proviene del nombre del modelo y no ha sido verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arbo-team/gemma-3-1b-makna-gandul-gguf
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset: https://huggingface.co/datasets/arbo-team/makna-gandul-jawa-pesantren
- Modelo hermano mayor: https://huggingface.co/arbo-team/gemma-4-e2b-makna-gandul-gguf
