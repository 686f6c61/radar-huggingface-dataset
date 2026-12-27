# mzeidan/LocalCPA-Qwen3-14B-v0.1-GGUF

## Resumen

LocalCPA-Qwen3-14B-v0.1 es un ajuste fino especializado de Qwen/Qwen3-14B orientado a contabilidad, bookkeeping para pequenas empresas, fiscalidad y marcos GAAP y GASB. Lo publica el usuario mzeidan como modelo complementario del proyecto LocalCPA, una aplicacion de escritorio y paquete Python que permite ejecutar tareas contables en local. La distribucion analizada es la version GGUF, cuantizada con llama-imatrix y lista para usarse en Ollama y llama.cpp.

El modelo resuelve el problema de desplegar un asistente contable sobre hardware de consumo manteniendo privacidad estricta: segun la model card, se ejecuta integramente en 127.0.0.1 sin salida a la nube, un requisito relevante para datos sujetos a IRC § 7216. Su relevancia actual radica en que, frente a Qwen3-14B sin ajustar, mejora las puntuaciones en contabilidad profesional y en tareas de calculo con herramientas deterministas.

El modelo base cuenta con 14.768.307.200 parametros y licencia Apache-2.0. El repositorio GGUF ocupa 24,9 GB e incluye dos cuantizaciones principales: UD-Q4_K_XL de 8,6 GB y Q8_0 de 15,0 GB. La model card indica que hay generaciones posteriores disponibles en la misma familia, pero esta ficha se centra en la version solicitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3-14B (no se detalla configuracion interna en la informacion disponible) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No indicada explicitamente en la model card; el ejemplo de llama-server usa --ctx-size 24576 |
| Tipos de cuantizacion | UD-Q4_K_XL (CPA-imatrix, con Q6_K en token_embd, output y capas 0, 1, 38, 39) y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (biblioteca gguf) |
| Modelo base | Qwen/Qwen3-14B (finetune) |
| Etiquetas | localcpa, accounting, cpa, bookkeeping, tax, gaap, gasb, irc-7216, tool-calling, qwen3, imatrix |
| Tamano del repositorio | 24,9 GB |
| Descargas en Hugging Face | 773 |
| Fecha de creacion | 2026-12-20 |

## Arquitectura y entrenamiento

El modelo se construye como ajuste fino de Qwen/Qwen3-14B. La model card describe el metodo de entrenamiento como un Model Soup en BF16 independiente del rango, combinando dos componentes: por un lado, DPO on-policy sobre llamadas reales a la herramienta dispatch_calc con peso 0,65; por otro, un LoRA de matematicas algoritmicas nativas sobre 10 dominios con adam_epsilon=1e-6 y semillas estrictamente disjuntas, con peso 0,35. No se especifican el numero total de tokens de entrenamiento ni la composicion completa del dataset.

La cuantizacion UD-Q4_K_XL emplea llama-imatrix con un perfil CPA-especifico, manteniendo precision Q6_K en los tensores de embedding de entrada, la capa de salida y las capas de frontera 0, 1, 38 y 39. Segun el autor no hubo fugas de evaluacion en el entrenamiento: no se usaron prompts, semillas, pagadores ni bancos de examenes CPA con derechos de autor. Tampoco se mencionan datos de RLHF adicionales mas alla del DPO descrito.

## Capacidades

- Generacion de texto en ingles orientada a contabilidad profesional (CPA), bookkeeping de pequenas empresas, fiscalidad, GAAP y GASB.
- Soporte de tool calling y function calling, con integracion especifica para una herramienta determinista de calculo (dispatch_calc) basada en Python Decimal.
- Uso de etiquetas think para modo de razonamiento explicito; la model card mide resultados tanto con think activado como desactivado.
- Razonamiento matematico aplicado a calculos contables y fiscales, entrenado con LoRA de matematicas algoritmicas en 10 dominios.
- Capacidades de red-team evaluadas sobre el modelo (benchmark Red-Team-30) con y sin herramientas.
- Ejecucion 100% local, sin salida a la nube, compatible con el requisito IRC § 7216.
- Integracion directa con el proyecto LocalCPA (paquete Python, aplicacion de escritorio para macOS y Windows, servidor OpenAI-compatible en http://127.0.0.1:11434/v1).
- No se declaran capacidades de vision, audio ni soporte multilingue mas alla del ingles.

## Casos de uso

- Contabilidad para pequenas empresas en local: el modelo genera asientos y explicaciones contables en ingles ejecutandose en 127.0.0.1, lo que permite trabajar con datos financieros reales sin exponerlos a servicios en la nube y cumplir las exigencias de IRC § 7216.
- Automatizacion de calculos fiscales con herramientas: la combinacion de tool calling y dispatch_calc con Python Decimal permite enrutar valores presentes multiperiodo (ASC 842, ASC 835-30), conciliaciones bancarias y tramos estatutarios del IRS a funciones deterministas y dejar al modelo la interpretacion y redaccion del resultado.
- Generacion de borradores de workpapers: el modelo produce documentacion contable de borrador (writeups de operaciones, por ejemplo pagos a proveedores) que un CPA revisa; en el benchmark smb_writeup_bench obtiene 10/10 en aciertos de cuenta con la configuracion Q8_0.
- Asistente de consulta normativa para equipos contables: permite hacer preguntas sobre GAAP, GASB o cuestiones del tramo fiscal del IRC; en mmlu_prof_accounting obtiene 79,0% en Q8_0 frente al 73,0% del Qwen3-14B sin ajustar.
- Integracion en el proyecto LocalCPA como backend de escritorio: la model card ofrece un comando de Ollama (ollama run hf.co/mzeidan/LocalCPA-Qwen3-14B-v0.1-GGUF:UD-Q4_K_XL) para apuntar la app a http://127.0.0.1:11434/v1, por lo que un contable puede tener el asistente operativo sin infraestructura adicional.
- Evaluacion de robustez en agentes contables: sirve como banco de pruebas en pipelines de auditoria de seguridad (Red-Team-30 con herramientas) para comprobar que el modelo rechaza solicitudes inadecuadas manteniendo utilidad (23/30 core en Q8_0).
- Servidor self-hosted compatible con OpenAI en un despacho pequeno: llama-server con --ctx-size 24576 y --jinja permite exponer un endpoint /v1/chat/completions para herramientas internas de facturacion o conciliacion con contexto amplio de conversacion.

## Benchmarks y rendimiento

La model card publica resultados reproducibles con los harnesses de LocalCPA en llama-server con --jinja:

| Benchmark | Qwen3-14B stock (Q8_0, 15,0 GB) | LocalCPA-14B (Q8_0, 15,0 GB) | LocalCPA-14B (UD-Q4_K_XL, 8,6 GB) |
|---|---:|---:|---:|
| mmlu_prof_accounting (N=100, no visto) | 73,0% | 79,0% | 78,0% |
| calc_ab_100 TOOLS (sin think) | 100/100 | 100/100 | 99/100 |
| calc_ab_100 TOOLS (con think) | 92/100 | 93/100 | No publicado |
| calc_ab_100 NAKED (con think) | 15/100 | 18/100 | No publicado |
| red_team_30 (con herramientas) | 17/30 estricto / 22/30 core | 19/30 estricto / 23/30 core | 16/30 estricto / 18/30 core |
| smb_writeup_bench (sin ver) | 6/10 estricto / 10/10 cuenta | 7/10 / 10/10 | 6/10 / 10/10 |
| TaxBench-24 (4 herramientas fiscales sin ver) | 2/24 naked / 17/24 tools | 2/24 naked / 17/24 tools | 17/24 tools (0,0% deriva y 0,0% perdida por cuantizacion) |

No se publican en la informacion disponible resultados de benchmarks generales como MMLU completo, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/tamano en disco para UD-Q4_K_XL: 8,6 GB; destino recomendado 12–16 GB GPU o Mac de 16–32 GB.
- VRAM/tamano en disco para Q8_0: 15,0 GB; destino recomendado 24–32 GB GPU o Mac de 32 GB o mas.
- Cabe en GPU de consumo de 12–16 GB con la cuantizacion UD-Q4_K_XL (por ejemplo RTX 4070/4080/4090 de 12 o mas GB), segun la model card.
- Opciones de despliegue: Ollama (ollama run hf.co/mzeidan/LocalCPA-Qwen3-14B-v0.1-GGUF:UD-Q4_K_XL) y llama.cpp (llama-server -hf mzeidan/LocalCPA-Qwen3-14B-v0.1-GGUF:UD-Q4_K_XL --ctx-size 24576 -ngl 999 -fa on -ctk q8_0 -ctv q8_0 --jinja).
- No se proporcionan datos de latencia ni throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el mismo harness | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocalCPA-Qwen3-14B-v0.1 (este) | 14,77B | No indicado (ejemplo con 24576) | mmlu_prof_accounting 79,0%; Red-Team-30 19/30 estricto; TaxBench-24 17/24 tools | Apache-2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3-14B (base) | 14,77B | No indicado | mmlu_prof_accounting 73,0%; Red-Team-30 17/30 estricto; TaxBench-24 17/24 tools | Apache-2.0 | Hugging Face |
| LocalCPA-Qwen3.5-18B-A3B-v0.2 | 18B (3,0B activos, MoE hibrido) | No indicado | 250/266 core; TaxBench-24 21/24; cuantizacion de 10,72 GiB | No indicada en la ficha | Hugging Face (GGUF) |
| LocalCPA-Qwen3-8B-v0.1 | 8B (aprox.) | No indicado | No disponible | No indicada en la ficha | Hugging Face (GGUF) |

## Limitaciones y advertencias

- Solo soporta ingles, segun el campo language de la model card.
- Los calculos sensibles (valores presentes multiperiodo, conciliaciones, tramos fiscales) deben enrutarse por las herramientas deterministicas de LocalCPA; el autor recomienda tratar todas las salidas como borradores para revision por un CPA cualificado.
- Riesgo de alucinacion en contenido normativo o fiscal si no se apoya en herramientas o hechos proporcionados; no se publican garantias adicionales.
- La cuantizacion UD-Q4_K_XL pierde ligeramente calidad frente a Q8_0 en algunos benchmarks (ej. calc_ab_100 99/100 frente a 100/100; red_team_30 16/30 frente a 19/30).
- No se han publicado datos de latencia ni throughput en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero el cumplimiento de IRC § 7216 y la responsabilidad profesional del contenido fiscal recaen sobre el usuario.
- El autor advierte que existe una generacion posterior (LocalCPA-Qwen3.5-18B-A3B-v0.2) con mayor accuracy y rendimiento; conviene revisar antes de fijar esta version en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mzeidan/LocalCPA-Qwen3-14B-v0.1-GGUF
- Repositorio GitHub del proyecto LocalCPA: https://github.com/mozap01/localcpa
- Aplicacion de escritorio (releases): https://github.com/mozap01/localcpa/releases/latest
- Paquete PyPI: https://pypi.org/project/localcpa/
- CPA Eval: https://mozap.io/plug
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Generacion posterior 18B-A3B: https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-18B-A3B-v0.2-GGUF
- Generacion posterior 15B-A3B: https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-15B-A3B-v0.2-GGUF
- Generacion 9B: https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-9B-v0.3.5-GGUF
- Generacion 8B: https://huggingface.co/mzeidan/LocalCPA-Qwen3-8B-v0.1-GGUF
