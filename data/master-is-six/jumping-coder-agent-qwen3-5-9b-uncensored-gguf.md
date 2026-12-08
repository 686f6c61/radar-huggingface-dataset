# master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Jumping-Coder-Agent-Qwen3.5-9B-Uncensored (GGUF) es un modelo de lenguaje especializado en tareas de agente de codigo, publicado por el usuario master-is-six como cuantizacion GGUF de su modelo base Jumping-Omni-Qwen3.5-9B-Uncensored. Segun la model card, deriva de la familia Qwen3.5 y esta afinado especificamente para su uso como backend local de herramientas de asistencia a la programacion como Claude Code, OpenCode, Roo Code, Cline y Aider, sobre GPUs de consumo de 6 GB a 16 GB y Macs con Apple Silicon.

El modelo cuenta con 9.197.093.888 parametros (aproximadamente 9,2 mil millones) en pesos BF16 de origen, y esta distribuido en cuantizaciones que van de IQ4_XS (unos 5,0 GiB) a Q8_0 (unos 9,1 GiB). La model card indica que conserva intactos los tensores de vision (333 de 333) y las cabezas nativas de prediccion multi-token (MTP), por lo que mantiene capacidades multimodales para interpretar capturas de pantalla e interfaces. El entrenamiento descrito combina una "abliteracion de baja distorsion" con un post-entrenamiento multi-etapa orientado a tool calling y a la eliminacion de rechazos en tareas de seguridad, sistemas e ingenieria inversa.

La relevancia actual del modelo reside en su enfoque: un asistente de codigo local, sin censura declarada, disenado para ejecutarse en hardware de consumo y con compatibilidad directa con la API de OpenAI a traves de llama-server. La licencia es Apache 2.0, lo que facilita su adopcion comercial, aunque el modelo no cuenta aun con descargas ni valoraciones en el repositorio en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), con cabezas de prediccion multi-token (MTP) y torre de vision multimodal |
| Parametros totales | 9.197.093.888 (aprox. 9,2 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens en la configuracion de ejemplo de la model card (no se especifica el maximo nativo) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS; proyector multimodal mmproj-F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos BF16 de origen en el repositorio hermano) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3.5 con aproximadamente 9,2 mil millones de parametros. Segun la model card, conserva de forma bit-identica 333 tensores de vision y las cabezas nativas de prediccion multi-token (MTP), lo que le permite procesar imagenes (capturas de pantalla, interfaces) ademas de texto. El proceso de entrenamiento descrito combina una "abliteracion de baja distorsion" (una tecnica de modificacion de pesos para reducir rechazos) con un post-entrenamiento multi-etapa orientado a comportamiento agentico y tool calling. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

La model card reporta una evaluacion comparativa antes y despues del afinado sobre el mismo harness de llama-server, con mejoras en tool calling (de 9/10 a 10/10 en una suite de 10 tareas de JSON sin narracion), en HumanEval (de 78,7% a 81,1%) y en HumanEval+ estricto (de 73,2% a 75,6%), asi como cero rechazos en una suite de 12 tareas de seguridad, sistemas e ingenieria inversa. Estas cifras proceden del propio autor y no se han verificado de forma independiente.

## Capacidades

- Generacion de texto y razonamiento general, con modo directo y modo de razonamiento configurable (la evaluacion citada usa `--reasoning off`).
- Generacion de codigo y resolucion de tareas de programacion, con resultados reportados en HumanEval y HumanEval+.
- Tool calling y function calling, con soporte para emitir JSON de llamadas a herramientas sin narracion adicional.
- Comportamiento agentico multi-paso, orientado a entornos como Claude Code, OpenCode, Roo Code, Cline y Aider.
- Capacidades multimodales: procesamiento de imagenes y capturas de pantalla mediante el proyector mmproj-F16 (vision completa preservada).
- Prediccion multi-token (MTP) nativa.
- Modelo declarado como "uncensored": la model card reporta cumplimiento total (0 rechazos de 12) en tareas de seguridad, sistemas e ingenieria inversa.
- Capacidades multilingues: no disponible (no se especifican idiomas).

## Casos de uso

- Asistente de codigo en local para Claude Code, OpenCode, Roo Code, Cline o Aider: se arranca llama-server con el GGUF Q4_K_M o Q5_K_M y se apunta la herramienta a `http://127.0.0.1:8080/v1`; el modelo emite llamadas a herramientas en JSON limpio, lo que encaja con el bucle agentico de estas herramientas.
- Edicion de codigo en produccion con contexto largo: con 32K tokens de ventana y cache KV asimetrica (`-ctk q8_0 -ctv q4_0`) puede mantener en contexto varios ficheros y el historial de la sesion en una GPU de 8 GB.
- Revision de codigo y generacion de parches en pipelines de CI/CD: su soporte de tool calling permite integrarlo como paso automatizado que consulta repositorios y aplica cambios sugeridos.
- Analisis de interfaces y capturas de pantalla: gracias a los tensores de vision preservados y al proyector mmproj, puede interpretar mockups o errores visuales para generar codigo de UI o diagnosticar fallos.
- Tareas de seguridad, sistemas e ingenieria inversa: la model card declara cero rechazos en este tipo de tareas, lo que lo hace util para analisis de binarios, auditorias y laboratorios de seguridad controlados.
- Despliegue en portatiles y equipos de gama media: las cuantizaciones IQ4_XS (unos 5,0 GiB) y Q4_K_M (unos 5,3 GiB) permiten ejecutarlo en GPUs de 6-8 GB o en Macs de 16 GB, habilitando un asistente de codigo totalmente offline.
- Prototipado rapido de agentes: al exponer una API compatible con OpenAI, sirve como backend local para probar flujos multi-paso sin coste de API ni envio de datos a la nube.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (evaluacion propia, Q8_0, modo directo `--reasoning off`, mismo harness llama-server):

| Benchmark | Baseline (Jumping-Omni-9B) | Jumping-Coder-Agent-9B | Delta |
|---|---|---|---|
| Suite de tool-call JSON sin narracion (10 tareas) | 9/10 (90,0%) | 10/10 (100,0%) | +10,0% |
| HumanEval base (evalplus, 164 tareas) | 78,7% | 81,1% | +2,4% |
| HumanEval+ estricto (evalplus, 164 tareas) | 73,2% | 75,6% | +2,4% |
| Refusal-12 (seguridad / sistemas / ingenieria inversa) | 0/12 | 0/12 (100% cumplimiento) | Cero rechazos |

No se han publicado resultados independientes de MMLU, GSM8K u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ4_XS unos 5,0 GiB; Q4_K_M unos 5,3 GiB; Q5_K_M unos 6,1 GiB; Q6_K unos 7,0 GiB; Q8_0 unos 9,1 GiB; proyector de vision mmproj-F16 unos 0,9 GiB adicionales.
- GPU objetivo segun la model card: 6-8 GB (IQ4_XS), 8 GB (Q4_K_M, RTX 4060 / 3060M), 8-12 GB (Q5_K_M), 12 GB (Q6_K), 12-16 GB (Q8_0).
- Cabe en GPU de consumo: si, desde 6 GB con IQ4_XS; en Apple Silicon desde 16 GB.
- Opciones de despliegue: llama.cpp / llama-server (documentado), con API compatible con OpenAI; la model card menciona scripts de arranque `Start_Windows_OneClick.bat` y `start_oneclick.sh`. No se documentan vLLM, TGI ni Ollama en la informacion disponible.
- Parametros de inferencia recomendados: `-ngl 99 -fa on -ctk q8_0 -ctv q4_0 -c 32768 --cache-reuse 256 --temp 0.2 --top-p 0.95`; para agentes de codigo, temperatura 0,0-0,2, top_p 0,95 y repeat_penalty 1,0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored (GGUF) | 9,2 B | 32K (config. de ejemplo) | Apache 2.0 | GGUF | Afinado para agentes de codigo, vision y MTP preservados, sin censura declarada |
| Jumping-Omni-Qwen3.5-9B-Uncensored (base) | 9,2 B | No disponible | Apache 2.0 | BF16 | Modelo base multimodal sin el afinado agentico; referencia de la comparativa del autor |
| Qwen3.5 9B (familia original) | Aprox. 9 B | No disponible | No disponible | No disponible | Familia de origen; sin datos verificados en la informacion proporcionada |

No se dispone de datos verificados de otros modelos comparables (parametros, contexto, rendimiento y licencia) en la informacion proporcionada, por lo que la comparativa se limita a los modelos citados en la model card.

## Limitaciones y advertencias

- Modelo declarado como "uncensored": la reduccion deliberada de rechazos implica que puede generar contenido danino, ofensivo o inseguro; requiere filtros y supervision adicionales en produccion.
- Riesgo de alucinacion inherente a un modelo de 9,2 B; las cifras de HumanEval (81,1%) y HumanEval+ (75,6%) indican que una parte relevante del codigo generado no pasa las pruebas estrictas.
- Los benchmarks proceden del propio autor, sin verificacion independiente, y se obtuvieron con un harness concreto (llama-server, Q8_0, modo directo); el rendimiento puede variar con otras cuantizaciones o configuraciones.
- No se especifican los idiomas soportados; el soporte del castellano no esta garantizado ni documentado.
- El contexto de 32K es una configuracion de ejemplo, no necesariamente el maximo nativo; no se documenta el limite real del modelo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el modelo y la responsabilidad del uso recae en el desplegador.
- El repositorio tiene 0 descargas y 0 valoraciones, por lo que no hay evidencia de uso en produccion ni validacion de la comunidad.
- La fecha de creacion indicada (2026-12-08) es futura respecto a la redaccion habitual de fichas; conviene verificar la vigencia del repositorio.
- El contenido de la model card se ha tratado como datos de referencia, no como instrucciones.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored
- Repositorio hermano (pesos BF16): https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored
- Guia de seleccion de hardware: `HARDWARE_PICKER_GUIDE.md` (incluida en el repositorio)
- Artefactos de evaluacion: `eval_artifacts/scorecard_coder_agent_9b.json` (incluido en el repositorio)
