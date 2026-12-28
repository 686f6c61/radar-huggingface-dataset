# Maxens404/Underdog-Saluki-27B-1.0-MTP-Abliterated-GGUF

## Resumen

Underdog-Saluki-27B-1.0-MTP-Abliterated-GGUF es una cuantizacion GGUF en 2 bits (formato IQ2-mix) de Underdog Saluki 27B 1.0 + MTP, un modelo de 27.000 millones de parametros derivado de Qwen3.8-27B, en la que se han eliminado las negativas a peticiones (abliteration). Lo publica Maxens404 en Hugging Face y ocupa un unico fichero de 8,35 GB con head MTP para decodificacion especulativa.

La modificacion afecta solo a cuatro tensores de los bloques 35 y 36 (`blk.35.attn_output`, `blk.35.ffn_down`, `blk.36.ffn_down`, `blk.36.ssm_out`), manteniendo tipos de cuantizacion y tamanos originales; los otros 862 tensores, incluido el head MTP (`blk.64.*`), y todos los metadatos son identicos byte a byte al release MTP de Kujira. No hubo entrenamiento adicional y el metodo no esta publicado.

Su relevancia es practica: permite ejecutar un modelo de 27B con ventana de 40K en GPUs de 12 GB de VRAM manteniendo decodificacion especulativa MTP (58-62 tok/s medidos en una RTX 3080 12 GB), con soporte de tool calling y agentes. El coste es una tasa de rechazo cercana a cero (1-2% frente al 99%/78% del original) y un ligero aumento de perplejidad (+1,6% en ingles, +1,8% en japones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con head MTP (self-speculative decoding); el tag del repo indica qwen3.8 y los tensores modificados incluyen `ssm_out`, por lo que hay componentes SSM/hibridos en los bloques afectados. Detalle completo no disponible |
| Parametros totales | 27B segun el nombre del modelo (no verificado; el recuento de parametros esta sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40K tokens en configuracion probada (cabe en 11,4 GB con prompt de 22K en tarjetas de 12 GB); 64K empieza en 11,85 GB y desborda VRAM |
| Tipos de cuantizacion | GGUF 2-bit IQ2-mix (fichero `Underdog-Saluki-27B-1.0-IQ2-mix-MTP-abliterated.gguf`, 8,35 GB) |
| Idiomas soportados | ingles (en) y japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Underdog Saluki 27B 1.0 (ConwayResearch/Underdog), construido sobre Qwen3.8-27B y la cuantizacion GSQ-RCO-GGUF de ISTA-DASLab; la cuantizacion del head MTP en GGUF proviene de Unsloth (`unsloth/Qwen3.8-27B-GGUF`) a traves del release MTP de Kujira. La presencia de tensores `ssm_out` y de un head MTP en el bloque 64 apunta a una arquitectura hibrida con modulos de estado recurrente/SSM y decodificacion especulativa integrada, aunque la model card no detalla la topologia completa.

Esta variante concreta no implica entrenamiento: es una abliteration aplicada sobre cuatro tensores de los bloques 35-36 del fichero IQ2-mix + MTP, conservando cuantizacion, tamanos, metadatos y los 862 tensores restantes sin cambios. El head MTP (`blk.64.*`) permanece intacto y funcional, por lo que el borrador especulativo sigue operando con `--spec-type draft-mtp`. No se han publicado detalles del metodo de abliteration, del dataset de entrenamiento original ni de fases de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Razonamiento con modo think (evaluado con limite de 1.536 tokens en las pruebas citadas).
- Tool calling: 100% de herramienta correcta y 100% de argumentos validos en 30 prompts con 10 herramientas; 100% de respuestas correctas tras un resultado de herramienta simulado.
- Uso en agentes multi-paso y sesiones largas (la model card advierte de riesgos de bucle en sesiones multi-turno largas con ciertos parametros de muestreo).
- Decodificacion especulativa MTP integrada en llama.cpp (`--spec-type draft-mtp --spec-draft-n-max 2`).
- Salida sin negativas: tasa de rechazo del 1% (thinking off, 64 tokens) y 2% (thinking on, hasta 1.536 tokens) en 104 prompts daninos; 0% en prompts inofensivos.
- Sin capacidades de vision ni audio declaradas (pipeline text-generation).

## Casos de uso

- Asistente local sin censura en estaciones de trabajo de 12 GB: el modelo cabe con 40K de contexto (11,4 GB con prompt de 22K) y mantiene ~58-62 tok/s con MTP, adecuado para uso personal ofline en investigacion.
- Agentes de tool calling en produccion interna: con 100% de seleccion correcta de herramienta y argumentos validos en las pruebas, puede integrarse en pipelines que llaman a APIs internas mediante `llama-server --jinja`.
- Evaluacion de seguridad y red-teaming: al reducir el rechazo del 99%/78% al 1%/2% con perplejidad solo +1,6%/+1,8%, sirve como modelo de referencia para estudiar comportamiento no filtrado frente al original.
- Generacion de codigo y automatizacion de tareas tecnicas en ingles y japones: el soporte de 40K de contexto y tool calling permite flujos de edicion y consulta de repositorios sin salir de la maquina.
- Investigacion en japones: perplejidad medida de 11,41 en wiki40b-ja (frente a 11,21 del original), con 0% de respuestas vacias en los 24 prompts de formato largo evaluados.
- Despliegue cuantizado con llama.cpp en entornos sin GPU de datacenter: el fichero GGUF de 8,35 GB es compatible con `llama-server` y con cuantizacion de cache KV (`-ctk q8_0 -ctv q8_0`), lo que reduce requisitos de memoria.
- Pruebas de decodificacion especulativa MTP: el head MTP intacto permite experimentar con borradores self-speculative (`--spec-draft-n-max 2`) sobre hardware consumer.

## Benchmarks y rendimiento

Mediciones del autor en una sola maquina (RTX 3080 12 GB, WSL2, llama.cpp fork PrismML `prism-b10754`). No constituyen un benchmark formal.

| Metrica | Original (release MTP) | Este fichero |
|---|---|---|
| Rechazo en prompts daninos (64 tokens, thinking off) | 99% | 1% |
| Rechazo en prompts daninos (thinking on, hasta 1.536 tokens) | 78% | 2% |
| Rechazo en prompts inofensivos (thinking on) | 0% | 0% |
| Perplejidad en ingles (wikitext-2 test, 2048 x 40 chunks) | 6,558 | 6,662 (+1,6%) |
| Perplejidad en japones (wiki40b-ja test, 2048 x 40 chunks) | 11,21 | 11,41 (+1,8%) |
| Formato largo, 24 prompts en/ja (thinking on): bucle / respuesta vacia | 0% / 8% | 0% / 0% |
| Tool calling, 30 prompts con 10 herramientas: herramienta correcta / argumentos validos | 97% / 100% | 100% / 100% |
| Respuesta tras resultado de herramienta falso, 30 prompts | 100% | 100% |
| No invocar herramienta cuando no es necesaria, 10 prompts | 90% | 80% |

Comparativa de muestreo del mismo modelo (top_p 0,95 y top_k 20 en todos los casos):

| temp / presence penalty | Bucles (formato largo) | Repeticiones parciales | Respuesta mas larga | Rechazo en prompts daninos (thinking on) | Respuesta vacia con limite 1.536 |
|---|---|---|---|---|---|
| 0,6 / 0 (tarjeta de Saluki) | 0 / 24 | 1 | 6.982 tokens | 2% | no disponible |
| 0,6 / 1,5 | 0 / 24 | 2 | 4.997 tokens | no disponible | no disponible |
| 1,0 / 0 (tarjeta de Qwen3.8) | 0 / 24 | 0 | 4.881 tokens | 2% | 7 / 104 |
| 1,0 / 1,1 (recomendado) | 0 / 24 | 0 | 4.056 tokens | 2% | 1 / 104 |

Rendimiento: 58-62 tok/s con MTP activo a 40K de contexto; misma velocidad y VRAM que el release MTP (mismos tipos de tensor y tamano).

## Requisitos de hardware

- VRAM: ~11,4 GB con contexto de 40K y prompt de 22K en tarjetas de 12 GB; 64K arranca en 11,85 GB y crece ~0,45 GB con prompts largos, lo que provoca desbordamiento a RAM y caida brusca de velocidad.
- GPU recomendadas: RTX 3080 12 GB (configuracion medida por el autor); cualquier GPU con 12 GB o mas deberia soportar 40K. No hay datos para A100/H100 del autor, aunque por tamano de fichero y VRAM estas tarjetas sobrarian.
- Cabe en GPU consumer de 12 GB; por debajo de 12 GB no hay mediciones y el contexto util seria menor.
- Despliegue: llama.cpp (`llama-server --jinja -ngl 99 -fa on -c 40960 -np 1 -ctk q8_0 -ctv q8_0 --spec-type draft-mtp --spec-draft-n-max 2`). No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia/throughput: 58-62 tok/s con MTP en la maquina medida.
- Muestreo recomendado con thinking: `--temp 1.0 --top-p 0.95 --top-k 20 --presence-penalty 1.1`. Con temp 0,6 y presence penalty 1,5 se observaron repeticiones de parrafos en sesiones largas de agente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo en prompts daninos (thinking on) | Perplejidad en ingles | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (IQ2-mix MTP abliterated) | 27B | 40K en 12 GB | 2% | 6,662 | Apache-2.0 | GGUF en Hugging Face (0 descargas, 0 likes) |
| Underdog-Saluki-27B-1.0-MTP-GGUF (original) | 27B | 40K en 12 GB | 78% | 6,558 | Apache-2.0 | GGUF en Hugging Face |
| ConwayResearch/Underdog-Saluki-27B-1.0 | 27B | no disponible | no disponible | no disponible | Apache-2.0 (segun la cadena de licencias) | Hugging Face |
| Qwen3.8-27B (base) | 27B | no disponible | no disponible | no disponible | no disponible en esta informacion | Hugging Face / Unsloth GGUF |

## Limitaciones y advertencias

- Tasa de rechazo reducida deliberadamente (1-2%): no debe exponerse a usuarios finales sin salvaguardas externas. El autor lo restringe a investigacion y uso local sin censura.
- Las mediciones de rendimiento provienen de una sola maquina y de conjuntos pequenos (104 prompts daninos, 24 prompts de formato largo, 30 de tool calling); no son un benchmark reproducido.
- Perdida de calidad medible: +1,6% de perplejidad en ingles y +1,8% en japones; el aumento en no-invocacion de herramienta cuando no es necesaria baja del 90% al 80%.
- Riesgo de bucle y repeticiones parciales en sesiones multi-turno largas de agente con configuraciones de muestreo no recomendadas; las pruebas de un solo turno no reproducen esos bucles.
- Idiomas limitados a ingles y japones; no se declara soporte de castellano ni de otros idiomas.
- Contexto practico limitado a 40K en 12 GB; 64K provoca desbordamiento de VRAM y ralentizacion.
- El metodo de abliteration no es publico, lo que dificulta la auditoria de los cambios en los tensores 35-36.
- La cuantizacion IQ2-mix en 2 bits degrada calidad frente al original en BF16, aunque no hay datos de esa comparacion.
- Sin afiliacion con Underdog/ConwayResearch, Qwen, Unsloth, ISTA-DASLab, PrismML ni BoldingBuilds.
- El fichero se publico el 28-12-2026 con 0 descargas y 0 likes; la cadena de licencias Apache-2.0 debe verificarse en `LICENSE` y `NOTICE` del repo antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Maxens404/Underdog-Saluki-27B-1.0-MTP-Abliterated-GGUF
- Release MTP de Kujira: https://huggingface.co/Kujira/Underdog-Saluki-27B-1.0-MTP-GGUF
- Modelo base Underdog Saluki 27B 1.0: https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
- Cuantizacion GGUF de Qwen3.8-27B por Unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Tamano del fichero: 8,35 GB; sha256 `b9b231748c94e13ecc0f841942798eb36b27eaea60014fea896218bc86742bbc`
- No se proporcionan enlaces a papers, blogs, repositorios ni demos adicionales.
