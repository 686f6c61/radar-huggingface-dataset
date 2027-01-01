# hanzoai/zen7-coder-35b-a3b-mlx-4bit

## Resumen

Zen 7 Coder 35B-A3B MLX 4-bit es la edicion de Hanzo AI de un modelo especializado en codigo y flujos de trabajo agenticos, distribuido en formato MLX cuantizado a 4 bits para Apple Silicon. Deriva del paquete canonico `zenlm/zen7-coder-35b-a3b-mlx-4bit`, que a su vez se declara un fine-tune de `zenlm/zen7-35b-a3b`; el identificador del modelo sugiere una arquitectura MoE de 35.000 millones de parametros totales con unos 3.000 millones activos por token ("35B-A3B"), aunque la model card no lo confirma de forma explicita.

La ficha tecnica documenta una arquitectura hibrida de mezcla de expertos con 40 capas, 8 expertos enrutados por token sobre un total de 256, y una ventana de posiciones de 1.048.576 (el propio autor advierte de que el limite de posiciones no garantiza la calidad de recuperacion en esa longitud). El paquete ocupa 31,4 GB repartidos en 8 archivos, con un index de pesos que mapea 2.271 tensores en 7 shards.

Su relevancia practica es acotada pero concreta: es una distribucion empresarial pensada para Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`, orientada a ejecucion local en equipos Apple via MLX. La model card es inusualmente transparente sobre los problemas de integridad del paquete (desajustes de checksums frente al manifiesto de release y una advertencia sobre el calculo de bytes del indice), lo que convierte esta ficha en una evaluacion util para quien deba decidir si confia en los pesos antes de llevarlos a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (familia `qwen4_moe` segun tags; 40 capas, 8 expertos enrutados de 256 por token, `ple_layer_ids = [2]`) |
| Parametros totales | No disponible de forma verificada; el identificador "35B-A3B" sugiere 35.000 millones totales, dato no confirmado en la model card |
| Parametros activos | No disponible de forma verificada; el identificador sugiere unos 3.000 millones activos por token |
| Longitud de contexto | 1.048.576 posiciones (calidad de recuperacion no garantizada por el autor) |
| Tipos de cuantizacion | 4 bits en 586 modulos indexados y 8 bits en 76 modulos, todos con grupo de 64 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX en safetensors (7 shards, index `model.safetensors.index.json`); pesos de recurrencia en `extras/zen7_loop_weights.safetensors` |

Metadatos adicionales del repositorio: tamano total 31.416.349.343 bytes en 8 archivos; el index reporta 31.391.799.519 bytes, de los cuales 284.655 son cabeceras de shard y 31.391.514.864 son bytes de tensores; los pesos de recurrencia anaden 24.549.824 bytes; se registran 57 tensores fusionados; version de release `v20261222-v2g-hardortho-a085`. Libreria `mlx`, pipeline `text-generation`.

## Arquitectura y entrenamiento

La configuracion publicada describe un modelo hibrido de mezcla de expertos: 40 capas, enrutado de 8 expertos de un total de 256 por token y un limite de 1.048.576 posiciones. La model card menciona ademas `ple_layer_ids = [2]` y un archivo de pesos de recurrencia (`zen7_loop_weights.safetensors`, 24,5 MB), lo que apunta a un mecanismo recurrente o de bucle anadido sobre el transformer base; el documento no detalla como se combina con la atencion estandar. Los tags del repositorio declaran la familia `qwen4_moe`, etiqueta que describe la topologia pero no procede de un paper enlazado.

No hay informacion sobre volumen o composicion del dataset de entrenamiento, numero de tokens, tecnicas de alineacion (RLHF, DPO, RLHF con verificadores) ni proceso de destilacion. La cuantizacion es mixta: 586 modulos indexados a 4 bits y 76 a 8 bits, con grupos de 64, presumiblemente para preservar capas sensibles (posiblemente las de enrutado o las de recurrencia). El paquete declara 57 tensores fusionados, lo que indica fusiones de operaciones previas a la exportacion MLX. El autor advierte explicitamente de que la revision actual no incluye informe de benchmarks y de que la certificacion de formato emparejado ("paired-format certification") queda sin verificar.

## Capacidades

- Generacion de texto orientada a codigo: el tag de pipeline es `text-generation` y el modelo se presenta como "coding specialist" de la familia Zen 7.
- Codigo agentico: los tags incluyen `agentic-coding`, `code` y `moe`, lo que indica que el ajuste se ha orientado a tareas de programacion con autonomia.
- Conversacion: el tag de tarea incluye `conversational` en los metadatos de Hugging Face.
- Ejecucion en Apple Silicon: formato MLX nativo, cuantizacion de 4 bits disenada para memoria unificada de chips M de Apple.
- Integracion con la plataforma Hanzo: la model card la vincula explicitamente a Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`.
- Tool calling y function calling: no disponible.
- Modo de razonamiento extendido o etiquetas think: no disponible.
- Capacidades multimodales (vision, audio): no disponible; el pipeline es solo de texto.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Asistencia de programacion local en un Mac: ejecutar el modelo via MLX Library en un MacBook o Mac Studio con memoria unificada, para autocompletado, explicacion de codigo y generacion de tests sin salida a la nube; el formato MLX y la cuantizacion de 4 bits estan disenados precisamente para ese escenario.
- Revision de codigo en pipelines internos: como generador de comentarios de revisión sobre diffs, explotando la ventana declarada de 1.048.576 posiciones para pasar ficheros completos; conviene validar antes que la recuperacion a esa distancia es util en la practica.
- Agente de codigo con pasos multiples: el tag `agentic-coding` sugiere que el modelo esta ajustado para tareas de tipo editar-compilar-corregir; seria el nucleo de un bucle de agente que modifica un repositorio y verifica el resultado con la suite de tests.
- Integracion en Hanzo Cloud o `hanzo-engine`: la edicion se distribuye para esa plataforma y su API, por lo que su caso de uso principal es servir peticiones de generacion de codigo dentro de ese ecosistema.
- Generacion de scripts de automatizacion y tareas DevOps: dada la orientacion a codigo y el caracter agentico, para producir scripts de despliegue o de analisis de logs a partir de descripciones en ingles.
- Banco de pruebas de cuantizacion en Apple Silicon: comparar la perdida de calidad de la cuantizacion mixta (4 bits en 586 modulos, 8 bits en 76) frente al maestro en 16 bits, para calibrar el impacto en tareas de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica de forma explicita que no acompan a los pesos ningun informe de evaluacion ("No benchmark report for this package accompanies the weights"). No hay datos de MMLU, HumanEval, SWE-bench ni similares, ni mediciones de latencia o throughput.

## Requisitos de hardware

- Diseno nativo para Apple Silicon via MLX; no esta pensado para CUDA.
- Tamano del repositorio: 31,4 GB en 8 archivos; el almacenamiento debe contar con ese margen mas espacio temporal durante la descarga y la verificacion de checksums.
- Memoria: no disponible. El autor advierte de no inferir el tamano de pesos ni la VRAM a partir del recuento de parametros sin verificar; a partir del tamano real de pesos en disco se puede deducir que un equipo con al menos 32 GB de memoria unificada es el minimo razonable para carga completa, sin cifra oficial confirmada.
- GPU recomendadas: chips Apple M de gama alta con memoria unificada amplia (M2/M3/M4 Max o Ultra). Para CUDA (A100, H100, RTX 4090) no hay soporte declarado en este formato.
- Opciones de despliegue: libreria MLX (`mlx-lm` y su servidor); no se declaran paquetes GGUF, Ollama, vLLM ni TGI para esta revision.
- Verificacion recomendada: descarga en directorio limpio y comprobacion con `shasum -a 256 -c SHA256SUMS`; el propio index advierte de que un cargador que valide bytes de tensores contra el tamano del index puede rechazar la revision.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de los modelos comparables en la informacion proporcionada, por lo que no puede establecerse una comparativa de rendimiento cuantitativa.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Zen 7 Coder 35B-A3B MLX 4-bit (hanzoai) | No verificado (identificador sugiere 35B totales / 3B activos) | 1.048.576 posiciones | MLX safetensors, 4 bits | Apache-2.0 | Edicion empresarial de Hanzo AI; solo ingles; sin benchmarks publicados |
| `zenlm/zen7-35b-a3b` | No disponible | No disponible | No disponible | No disponible | Base declarada de este paquete |
| `zenlm/zen7-coder-35b-a3b-mlx-4bit` | No disponible | No disponible | MLX safetensors, 4 bits | Apache-2.0 | Paquete canonico del que deriva esta edicion; los checksums del manifiesto no coinciden con config y tokenizer de esta revision |
| Otros modelos de la misma categoria | No disponible | No disponible | No disponible | No disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Sin benchmarks: no existe informe de evaluacion publicado para este paquete, por lo que las afirmaciones sobre capacidad de codigo no estan cuantificadas.
- Integridad de la release: el manifiesto `zen_release_manifest.json` no coincide con los checksums actuales de `config.json` y `tokenizer_config.json`, lo que rompe la trazabilidad entre los archivos publicados y la estampa `v20261222-v2g-hardortho-a085`.
- Validacion de carga: el index reporta 31.391.799.519 bytes incluyendo 284.655 bytes de cabeceras; un cargador que compare solo bytes de tensores rechazara la revision.
- Certificacion de formato emparejado: queda sin verificar segun la propia model card.
- Contexto largo: 1.048.576 posiciones es el limite declarado, pero el autor indica que eso no implica buena recuperacion en toda la longitud.
- Idioma: solo ingles declarado; no hay garantia de comportamiento correcto en castellano ni en otros idiomas.
- Plataforma: dependencia de Apple Silicon y de la libreria MLX; no hay pesos GGUF ni soporte CUDA publicado en esta revision.
- Licencia: Apache-2.0 permite uso comercial siempre que se respeten las obligaciones de atribucion y avisos (`NOTICE` y `LICENSE` en el repositorio).
- Riesgo de alucinacion: no hay evaluacion publicada especifica para tareas de codigo; conviene validar con tests propios antes de uso en produccion.
- Sesgos: no disponible.
- Trazabilidad del paquete base: el tag `base_model` apunta a `zenlm/zen7-coder-35b-a3b-mlx-4bit` con relacion de finetune, mientras la card declara `zenlm/zen7-35b-a3b` como base; la cadena de ascendencia no es del todo coherente en la documentacion del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hanzoai/zen7-coder-35b-a3b-mlx-4bit
- Paquete canonico: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit
- Modelo base declarado: https://huggingface.co/zenlm/zen7-35b-a3b
- Checksums: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit/raw/main/NOTICE
- Organizacion Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Hanzo Cloud: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Perfil de Antje Worring (CEO): https://www.linkedin.com/in/antje-worring/
- Perfil de Zach Kelling (CTO fundador): https://www.linkedin.com/in/zeekay/
