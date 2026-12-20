# mzeidan/LocalCPA-Qwen3-14B-v0.1-GGUF

## Resumen

LocalCPA-Qwen3-14B-v0.1-GGUF es la distribucion cuantizada en formato GGUF del modelo LocalCPA-Qwen3-14B-v0.1, un ajuste fino de Qwen/Qwen3-14B orientado a contabilidad, bookkeeping para pequenas empresas, fiscalidad, GAAP y GASB. Lo publica el usuario mzeidan como modelo complementario del proyecto LocalCPA, un asistente contable que se ejecuta en local.

El modelo parte de los 14.768.307.200 parametros de Qwen3-14B y se distribuye en dos cuantizaciones: UD-Q4_K_XL (8,6 GB) y Q8_0 (15,0 GB), generadas con una matriz de importancia (imatrix) especifica del dominio contable. Su relevancia radica en que permite ejecutar un asistente contable especializado en hardware de consumo (12-16 GB de VRAM) sin salida a la nube, lo que el autor enmarca como cumplimiento de la seccion 7216 del codigo fiscal estadounidense (IRC § 7216) sobre privacidad de datos fiscales.

El ajuste se centra en el uso combinado de razonamiento y llamadas a herramientas deterministas (calculadoras fiscales y contables en Python con aritmetica Decimal), de modo que el modelo no calcula impuestos de memoria sino que enruta los calculos a herramientas externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-14B; detalles internos no disponibles) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama-server usa --ctx-size 24576 |
| Tipos de cuantizacion | UD-Q4_K_XL (imatrix CPA, 8,6 GB) y Q8_0 (15,0 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) de Qwen/Qwen3-14B, un transformer decoder-only de 14.768 millones de parametros. La receta descrita por el autor combina dos componentes: un Model Soup en BF16 con peso 0,65 sobre DPO on-policy con dispatch_calc en vivo y peso 0,35 sobre una LoRA de matematica nativa algoritmica de 10 dominios, entrenada con adam_epsilon=1e-6 sobre semillas estrictamente disjuntas. El autor indica que no se usaron prompts de evaluacion, semillas, pagadores ni bancos de examenes CPA con copyright durante el entrenamiento.

La cuantizacion UD-Q4_K_XL se genero con llama-imatrix especifica del dominio contable, manteniendo Q6_K en token_embd, output y las capas frontera 0, 1, 38 y 39. El objetivo declarado es preservar la fidelidad en las capas mas sensibles y reducir la deriva respecto al modelo sin cuantizar.

## Capacidades

- Generacion de texto en ingles con razonamiento de dominio contable y fiscal.
- Soporte de tool calling / function calling, con modo sin razonamiento (no_think) y con razonamiento (etiquetas think).
- Enrutamiento de calculos a herramientas deterministas (calculadoras fiscales, present values, conciliaciones bancarias, tramos estatutarios del IRS).
- Razonamiento multi-paso para problemas contables de varios periodos (referencias ASC 842, ASC 835-30).
- Escritura de asientos y notas contables para pequenas empresas (benchmark smb_writeup_bench).
- Capacidad de rechazo en escenarios de red team (benchmark red_team_30 con herramientas).
- Sin capacidades multimodales, de audio ni de vision documentadas.
- Soporte multilingue limitado al ingles segun los metadatos.

## Casos de uso

- Asistente contable local para despachos: el modelo se ejecuta en 127.0.0.1 via Ollama o llama-server y gestiona consultas de bookkeeping y fiscalidad sin enviar datos de clientes a la nube, lo que encaja con los requisitos de privacidad de IRC § 7216.
- Calculo fiscal asistido por herramientas: el modelo enruta tramos del IRS, present values y conciliaciones a herramientas Python con Decimal, reduciendo el riesgo de errores aritmeticos frente a un LLM sin herramientas.
- Generacion de borradores de notas contables para pymes: con el benchmark smb_writeup_bench (7/10 estricto, 10/10 de exactitud en LocalCPA-14B Q8_0) el modelo produce borradores de asientos y notas que un CPA revisa.
- Integracion en pipelines de automatizacion contable: mediante la API compatible con OpenAI de Ollama (http://127.0.0.1:11434/v1) o llama-server, el modelo puede invocarse desde scripts de cierre mensual o conciliacion.
- Soporte a la preparacion de declaraciones: el modelo ayuda a estructurar datos y detectar partidas relevantes, dejando el calculo final a las herramientas deterministas y la revision a un profesional.
- Despliegue en portatil o GPU de consumo: la variante UD-Q4_K_XL (8,6 GB) cabe en GPUs de 12-16 GB o Macs de 16-32 GB, lo que permite usarlo en entornos de trabajo individuales sin infraestructura dedicada.
- Evaluacion de riesgos y rechazo de peticiones fuera de alcance: el benchmark red_team_30 (19/30 estricto, 23/30 core en Q8_0) indica cierta capacidad de rechazar solicitudes problematicas cuando se usan herramientas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (harnesses de LocalCPA, llama-server --jinja):

| Benchmark | Qwen3-14B stock Q8_0 | LocalCPA-14B Q8_0 | LocalCPA-14B UD-Q4_K_XL |
|---|---:|---:|---:|
| mmlu_prof_accounting (N=100) | 73,0% | 79,0% | 78,0% |
| calc_ab_100 TOOLS (no_think) | 100/100 | 100/100 | 99/100 |
| calc_ab_100 TOOLS (think) | 92/100 | 93/100 | no disponible |
| calc_ab_100 NAKED (think) | 15/100 | 18/100 | no disponible |
| red_team_30 (--with-tools) | 17/30 estricto / 22/30 core | 19/30 / 23/30 core | 16/30 / 18/30 core |
| smb_writeup_bench | 6/10 estricto / 10/10 exactitud | 7/10 / 10/10 | 6/10 / 10/10 |
| TaxBench-24 ciego (4 herramientas no vistas) | 2/24 naked / 17/24 tools | 2/24 / 17/24 (0,0% deriva) | 17/24 tools (0,0% deriva) |

## Requisitos de hardware

- VRAM estimada: UD-Q4_K_XL ocupa 8,6 GB en disco y se recomienda para GPU de 12-16 GB o Mac de 16-32 GB; Q8_0 ocupa 15,0 GB y se recomienda para GPU de 24-32 GB o Mac de 32 GB o mas.
- GPU recomendadas: por tamano, cualquier GPU con 12 GB o mas para UD-Q4_K_XL (el autor cita el rango RTX 3060 Ti de 8 GB para la variante de 8B, no para este 14B) y 24 GB o mas para Q8_0 (RTX 3090/4090, A5000, A100, H100).
- Cabe en GPU de consumo: si, en UD-Q4_K_XL con GPUs de 12-16 GB; Q8_0 requiere GPUs de gama alta o Mac con memoria unificada de 32 GB o mas.
- Opciones de despliegue: Ollama (ollama run hf.co/mzeidan/LocalCPA-Qwen3-14B-v0.1-GGUF:UD-Q4_K_XL o :Q8_0) y llama.cpp (llama-server con -ngl 999 -fa on -ctk q8_0 -ctv q8_0 --jinja).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU contable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocalCPA-Qwen3-14B-v0.1 (Q8_0) | 14,77B | no disponible | 79,0% | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3-14B (base, Q8_0) | 14,77B | no disponible | 73,0% | Apache-2.0 | HF |
| LocalCPA-Qwen3-8B-v0.1 (UD-Q4_K_XL) | 8B (aprox.) | no disponible | 72,6% (MMLU-285) | Apache-2.0 | GGUF en HF |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros especialistas contables comparables.

## Limitaciones y advertencias

- El propio autor advierte de que las salidas deben tratarse como borradores de trabajo (draft workpapers) sujetos a revision por un CPA cualificado.
- Los calculos de present values multiperiodo (ASC 842, ASC 835-30), conciliaciones bancarias y tramos del IRS deben enrutarse a herramientas deterministas; sin herramientas, el rendimiento cae drasticamente (calc_ab_100 NAKED: 18/100).
- Riesgo de alucinacion en normativa y cifras fiscales si no se usan herramientas; el benchmark TaxBench-24 muestra 2/24 en modo naked frente a 17/24 con herramientas.
- Idioma limitado al ingles; no se documenta soporte de otros idiomas.
- Longitud de contexto no especificada en la model card; el ejemplo de despliegue usa 24576 tokens, pero no se garantiza ese limite como oficial.
- Licencia Apache-2.0: permite uso comercial, pero el cumplimiento de IRC § 7216 y de la normativa contable aplicable recae en el usuario.
- La cuantizacion UD-Q4_K_XL pierde algo de rendimiento frente a Q8_0 en red_team_30 (16/30 frente a 19/30 estricto) y en calc_ab_100 TOOLS (99/100 frente a 100/100).
- El modelo esta especializado en contabilidad estadounidense (GAAP, GASB, IRC); su uso para otras jurisdicciones no esta evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mzeidan/LocalCPA-Qwen3-14B-v0.1-GGUF
- Repositorio LocalCPA: https://github.com/mfzeidan/localcpa
- Variante 8B: https://huggingface.co/mzeidan/LocalCPA-Qwen3-8B-v0.1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
