# mradermacher/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-i1-GGUF

## Resumen

`Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-i1-GGUF` es una distribucion de pesos cuantizados en formato GGUF de la familia Qwen3 generada por mradermacher a partir del modelo base `applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1`, un derivado de Qwen3.8 con fusión de LoRA, orientado a escritura creativa, roleplay y contenido NSFW sin restricciones, con tags que identifican variantes heretic (ablación de rechazos) e i1 (cuantizaciones con imatrix). El modelo cuenta con 27.320.697.856 parametros en precision completa (bfloat16), lo que lo situa en la gama de 27B, y se distribuye con licencia Apache 2.0.

Su relevancia radica en que permite ejecutar localmente un modelo de 27B en hardware de consumo gracias a cuantizaciones muy agresivas (desde IQ1_S de 8,3 GB hasta Q5_K_M de 19,9 GB) calibradas mediante una imatrix generada especificamente. El repositorio ocupa 316,2 GB en el Hub por el elevado numero de variantes publicadas. La model card no detalla arquitectura interna, datos de entrenamiento, longitud de contexto ni resultados de benchmarks, por lo que esta ficha recoge solo los datos verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pertenece a la familia Qwen3.5/Qwen3.8; detalles tecnicos no publicados en la model card) |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_M, IQ3_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_0, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M; disponibles tambien variantes estaticas en el repo hermano `-GGUF` |
| Idiomas soportados | ingles (en); idiomas adicionales no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion de tipo i1 con imatrix, derivada de pesos bfloat16/transformers) |

## Arquitectura y entrenamiento

La model card es minimalista: identifica el modelo base (`applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1`), los tags `lora-merged`, `heretic`, `qwen3_5` y `qwen3_8`, y confirma que los pesos provienen de un modelo de transformers originalmente en bfloat16. Los comentarios internos de la plantilla de mradermacher indican `convert_type: hf` y `output_tensor_quantised: 1`, lo que confirma que la cuantizacion se hizo a partir de pesos Hugging Face con una imatrix calibrada (`Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1.imatrix.gguf`, 0,1 GB).

No se publican datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni detalles arquitectonicos internos. El tag `lora-merged` indica que al menos parte del comportamiento se consiguio fusionando uno o varios LoRA sobre el modelo Qwen3 original, y `heretic` sugiere una variante orientada a eliminar o reducir rechazos en generacion creativa.

## Capacidades

- Generacion de texto conversacional, con enfasis en roleplay y escritura creativa.
- Contenido NSFW y tematicas adultas sin restricciones de rechazo (tag `uncensored`).
- Especializacion en tematicas de vore, segun el nombre y el tag correspondiente.
- Compatible con SillyTavern (tag `sillytavern`), entorno habitual para roleplay con modelos locales.
- Condiciones de conversacion multi-turno con plantillas compatibles con transformers y con motores GGUF.
- Funcionamiento offline en local mediante llama.cpp o derivados.
- No se documentan capacidades de tool calling, codigo, matematicas, vision, audio ni agentes.

## Casos de uso

- Roleplay con personajes en local: el modelo esta afinado para conversacion multi-turno y `sillytavern`, por lo que puede cargarse en una RTX 4090 o similar con cuantizacion Q4_K_M (~17 GB) y mantener personajes con alto nivel de sumersion.
- Escritura creativa de ficcion adulta: el tag `uncensored` y la fusion heretic evitan los rechazos tipicos de modelos alineados, lo que facilita generar narrativa con tematicas adultas sin filtros automaticos.
- Servidor de personajes para comunidades privadas: la licencia Apache 2.0 permite desplegar el modelo en un servidor interno con Ollama o llama.cpp y exponerlo a un grupo reducido de usuarios mediante una API compatible con OpenAI.
- Prototipado de pipelines de roleplay con LoRA: al estar los LoRA ya fusionados en el modelo base, los desarrolladores pueden pasar directamente a probar prompts y flujos sin reentrenamiento previo.
- Experimentacion con cuantizaciones i1 para evaluar la degradacion de calidad en modelos de 27B: el repositorio ofrece diez niveles entre IQ1_S (8,3 GB) y Q5_K_M (19,9 GB), lo que sirve para estudiar el compromiso tamaño/calidad en un modelo del mismo linaje.
- Generacion de dialogos sinteticos para datasets creativos: el modelo admite generacion por lotes desde Python con `llama-cpp-python` o `llama-server`, permitiendo producir corpus creativos en ingles para investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos; sumar KV cache y buffers):
  - IQ1_S: ~8,3 GB
  - IQ2_M: ~11,0 GB
  - IQ3_S: ~13,2 GB
  - Q4_K_M: ~17,3 GB
  - Q5_K_M: ~19,9 GB
- GPU recomendadas: una RTX 4090 (24 GB) ejecuta comodamente Q4_K_M y Q5_K_M; una RTX 3090 (24 GB) o RTX 4080 (16 GB) admiten IQ3 a IQ4_XS; A100/80 GB y H100 permiten cargar variantes de alta precision con contexto largo.
- Cabe en GPU de consumo: si, desde una GPU de 12 GB con cuantizaciones IQ2/IQ3, y con 16-24 GB para Q4 o Q5 usables a velocidad razonable.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), llama-server, KoboldCpp y LM Studio. Al ser GGUF tambien puede cargarse con vLLM en modo experimental o TGI si se convierte de vuelta a safetensors (menos habitual).
- Latencia y throughput: no disponibles; dependen de la cuantizacion y de la GPU. En una RTX 4090 con Q4_K_M es razonable esperar decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-i1-GGUF (este) | 27,3B | no disponible | Apache 2.0 | Variante heretic/uncensored cuantizada con imatrix |
| Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1 (base) | 27,3B | no disponible | Apache 2.0 | Pesos originales en bfloat16/HF, referencia para el GGUF |
| Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-GGUF (mradermacher, static) | 27,3B | no disponible | Apache 2.0 | Cuantizaciones estaticas del mismo base |
| Qwen3-27B oficial (si existe) | 27B aprox. | no disponible | Apache 2.0 (segun familia Qwen3) | Modelo de referencia sin fusion LoRA heretic |

Comparativa de benchmarks: no disponible. No se han publicado metricas para el modelo base ni para las variantes cuantizadas.

## Limitaciones y advertencias

- Contenido NSFW y tematicas adultas explicitas por diseno; no apto para productos comerciales orientados a publico general sin filtros adicionales.
- La cuantizacion IQ1/IQ2 causa degradacion notable de calidad; el propio autor anota comentarios como "for the desperate" en IQ1_S y "very low quality" en Q2_K_S.
- Las cuantizaciones heretic suelen incrementar sesgos y alucinaciones al eliminar mecanismos de rechazo, por lo que requieren evaluacion cuidadosa antes de produccion.
- Sesgos desconocidos en temas sensibles; no hay evaluacion de seguridad publicada.
- Idioma principal solo ingles; el soporte multilingue (castellano incluido) no esta documentado.
- La model card no especifica longitud de contexto; conviene asumirla conservadora hasta verificarla en el config del base.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado debe cumplir las politicas de la plataforma donde se publique.
- Repositorio muy grande (316 GB); la descarga de variantes innecesarias puede consumir espacio significativo. Se recomienda seleccionar solo el archivo GGUF deseado.
- No hay garantias de exactitud en tareas tecnicas (codigo, matematicas); el modelo esta orientado a generacion creativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-i1-GGUF
- Modelo base: https://huggingface.co/applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1
- Cuantizaciones estaticas del mismo base: https://huggingface.co/mradermacher/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-GGUF
- Listado y vista general de cuantizaciones mradermacher: https://hf.tst.eu/model#Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-i1-GGUF
- Guia de uso de GGUF referenciada por el autor: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
