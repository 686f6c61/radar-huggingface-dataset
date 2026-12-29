# benANONYMOUS/Qwen3.8-Flash-Next-177B-Uncensored-GGUF.MLX

## Resumen

Qwen 3.8 Flash Next 177B Uncensored es una distribucion comunitaria del modelo base Qwen/Qwen3.8-Flash-Next, publicada por el usuario benANONYMOUS en Hugging Face en formatos GGUF y MLX. Se trata de una variante "abliterated" y "uncensored", es decir, con las capas de rechazo del modelo original modificadas para reducir las negativas a peticiones sensibles. El checkpoint declara 176.943.899.520 parametros (unos 177B) y una arquitectura de mezcla de expertos (MoE) segun las etiquetas del repositorio, con pipeline image-text-to-text, lo que indica soporte multimodal de imagen y texto.

La relevancia de esta ficha radica en que el modelo combina un tamano de 177B con cuantizaciones agresivas (IQ1_M, IQ3_M, Q3_K_XL, Q5_K_XL) que permiten desplegarlo en GPUs de 80-128 GB de VRAM, o en Macs con 96-128 GB de RAM unificada mediante MLX. El repositorio ocupa 1103,2 GB e incluye dos disposiciones distintas: una copia "stock" en la raiz con GGUFs autocontenidos para llama.cpp y una copia "Strata" con packs troceados para colocacion jerarquica en VRAM, RAM y NVMe. La licencia declarada es qwen-community-1.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) segun etiquetas del repositorio; detalles exactos no disponibles |
| Parametros totales | 176.943.899.520 (~177B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de Strata usa `--max-context 16384`) |
| Tipos de cuantizacion | IQ1_M, IQ3_M, IQ3_XXS, Q3_K_XL, Q5_K_XL, BF16 (GGUF); IQ3_XXS, Q3_K_XL, Q5_K_XL, BF16 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiqueta `license: other`) |
| Formato de pesos | safetensors, GGUF, MLX |
| Modelo base | Qwen/Qwen3.8-Flash-Next |
| Tamano del repositorio | 1103,2 GB |
| Pipeline | image-text-to-text (multimodal) |
| Descargas / likes | 35.561 descargas, 7 likes |

## Arquitectura y entrenamiento

La model card identifica el modelo como una build MoE de la familia Qwen3.8 Flash Next, con 177B de parametros totales y etiquetas que apuntan a "reasoning", "efficient-thinking", "token-efficient", "post-training" y "Strata". No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El proceso de "abliteration" (eliminacion de direcciones de rechazo en los pesos) es el que da lugar a la variante "uncensored", pero el autor no detalla la metodologia empleada.

Un detalle tecnico destacable es la construccion de las cuantizaciones hibridas 1/3/5: los GGUFs IQ1_M e IQ3_M se generaron con llama.cpp a partir del BF16 del repositorio usando su imatrix, con expertos gate/up en IQ1_M o IQ3_XXS, expertos down y tensores pequenos protegidos en Q3/Q5, embeddings de tokens en IQ3_S y salida en Q5_K. Se documentan excepciones forzadas por forma: los expertos down y el experto compartido down van en IQ4_NL (su forma de 640 columnas no admite tipo de bloque 256), la tabla PLE (n-gram) va en Q4_0 (160 columnas, solo tipos de bloque 32) y `ple_conv1d` en F16. La disposicion Strata separa un fichero Engram compartido de 54,4 GB (q8_0) y un proyector visual BF16 de 0,9 GB (`mmproj-qwen3.8-flash-next-177b-uncensored-bf16.gguf`).

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Razonamiento con modo de pensamiento eficiente en tokens (etiquetas think, segun las etiquetas "reasoning", "efficient-thinking" y "token-efficient").
- Procesamiento de imagen y texto (pipeline image-text-to-text), con proyector visual separado en GGUF.
- Capacidades de codigo y matematicas inferidas de la familia Qwen3, aunque no se detallan en la model card.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).
- Variante sin censura (abliterated) que reduce los rechazos del modelo base.

## Casos de uso

- Despliegue local de un modelo de 177B en estaciones de trabajo con GPU de 80-96 GB: la cuantizacion IQ1_M (82,8 GB, 3,74 bpw) permite cargar el modelo completo en una A100 80GB o H100 80GB con offload parcial, y la IQ3_M (85,0 GB) en GPUs de 96 GB.
- Inferencia en Apple Silicon de gama alta: las variantes MLX3 (81,6 GB) y MLX5 (125,8 GB) estan pensadas para Macs con 96 GB y 128 GB de RAM unificada respectivamente, lo que habilita ejecutar un MoE de 177B en un Mac Studio.
- Analisis multimodal de documentos e imagenes: al cargar el proyector `mmproj` de 0,9 GB, el modelo puede describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas dentro de un flujo conversacional.
- Generacion de texto sin filtros editoriales: la naturaleza "uncensored" lo hace adecuado para investigacion sobre seguridad de modelos, red-teaming y analisis de sesgos, donde se necesita observar las respuestas del modelo sin capas de rechazo.
- Experimentacion con decodificacion especulativa y colocacion jerarquica de memoria: los packs Strata permiten servir el modelo con `--spec 2` (suffix drafting) y cache de expertos automatico, util para investigar tecnicas de inferencia eficiente en MoE de gran tamano.
- Fine-tuning y evaluacion comparativa de cuantizaciones: al incluir BF16 junto a IQ1_M, IQ3_M y Q5_K_XL en el mismo repositorio, sirve como banco de pruebas para medir la perdida de calidad por cuantizacion en un MoE de 177B.
- Integracion en pipelines de investigacion con llama.cpp: los GGUFs de la raiz son autocontenidos (con la tabla PLE embebida), lo que simplifica su carga en entornos de laboratorio sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia segun la tabla del autor (offload completo, contexto moderado):
  - IQ1_M GGUF: 82,8 GB de peso, 80 GB de VRAM.
  - IQ3_M GGUF: 85,0 GB de peso, 96 GB de VRAM.
  - Q3_K_XL GGUF: 93,1 GB de peso, 96 GB de VRAM.
  - Q5_K_XL GGUF: 127,0 GB de peso, 128 GB de VRAM.
- MLX en Mac: MLX3 requiere 96 GB de RAM del sistema; MLX5 requiere 128 GB de RAM del sistema (incluye 6 GiB de sobrecarga de sistema y cache KV int8 a contexto maximo).
- Vision: anade el proyector `mmproj-qwen3.8-flash-next-177b-uncensored-bf16.gguf` de 0,9 GB.
- GPUs recomendadas: A100 80GB, H100 80GB para IQ1_M; GPUs de 96 GB o superiores para IQ3_M y Q3_K_XL; configuraciones de 128 GB para Q5_K_XL.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB) con offload completo; solo es viable con offload parcial a RAM del sistema, con la penalizacion de latencia correspondiente.
- Opciones de despliegue: llama.cpp (formatos GGUF), runtime MLX para Apple Silicon, y el motor Strata para los packs jerarquicos VRAM/RAM/NVMe.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Qwen 3.8 Flash Next 177B Uncensored (este) | ~177B (MoE) | no disponible | qwen-community-1.0 | GGUF, MLX, safetensors | Variante abliterated, multimodal |
| Qwen/Qwen3.8-Flash-Next (base) | ~177B (MoE) | no disponible | qwen-community-1.0 | safetensors | Modelo original sin modificacion de rechazo |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El proceso de abliteration elimina las capas de rechazo, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado; no es apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad del modelo tras la cuantizacion y la abliteration.
- La cuantizacion IQ1_M (3,74 bpw efectivos) implica una perdida de calidad significativa frente al BF16; el autor no publica evaluaciones comparativas entre cuantizaciones.
- Los datos de arquitectura (parametros activos, longitud de contexto, tokenizador) no estan documentados en la model card; el autor remite a los ficheros de configuracion del checkpoint.
- El modelo no incluye bloque NextN/MTP, por lo que no se pueden construir packs de drafting MTP en modo servidor con Strata; solo suffix drafting (`--spec`).
- La licencia qwen-community-1.0 impone restricciones de uso comercial que deben revisarse antes de desplegar en produccion; la etiqueta `license: other` del Hub indica que no es una licencia estandar.
- El repositorio ocupa 1103,2 GB, lo que exige almacenamiento considerable y descargas largas.
- El campo de idiomas esta vacio en el Hub, por lo que el soporte multilingue no esta verificado.
- El autor advierte que la ilustracion de arquitectura de la model card es conceptual y no un diagrama verificado capa por capa.

## Enlaces

- Hugging Face: https://huggingface.co/benANONYMOUS/Qwen3.8-Flash-Next-177B-Uncensored-GGUF.MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Discord de la comunidad: https://discord.gg/nW6XkHmd3W
- YouTube del autor: https://www.youtube.com/@frozennorthproductions
