# mzeidan/LocalCPA-Qwen3.5-9B-v0.3.4-GGUF

## Resumen

LocalCPA-Qwen3.5-9B-v0.3.4-GGUF es una version cuantizada en formato GGUF del modelo LocalCPA-Qwen3.5-9B v0.3.4, un ajuste fino especializado en contabilidad, bookkeeping, planificacion fiscal federal, GAAP, GASB y Single Audit desarrollado por el usuario mzeidan a partir de Qwen/Qwen3.5-9B. El modelo esta disenado para ejecutarse de forma completamente local en equipos con 16 GB de memoria unificada (Apple Silicon) o GPU de 8 GB o mas con 16 GB de RAM, integrándose con la aplicacion LocalCPA mediante herramientas deterministas basadas en `Decimal` y centavos enteros.

La relevancia de este artefacto reside en su enfoque en privacidad y cumplimiento de la normativa IRC § 7216, que restringe la divulgacion de informacion fiscal del contribuyente: el modelo no envia datos a la nube y se apoya en tool calling para delegar calculos contables y tablas del IRS en herramientas externas. Se distribuye bajo licencia Apache-2.0, con un peso de 5,28 GiB en cuantizacion sensitiva UD-Tacita-v2 combinada con SeqGPTQ en bloques de 32. El artefacto no debe confundirse con la version posterior v0.3.5, que el autor senala como recomendada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated-DeltaNet (atencion lineal SSM) heredado de Qwen3.5-9B |
| Parametros totales | 8.953.803.264 (8,95 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (valor mostrado en la configuracion de llama-server; el contexto maximo del base no esta detallado) |
| Tipos de cuantizacion | GGUF con mezcla: Q8_0 (attn_v/output), Q6_K (ssm_out temprano y attn_qkv_gate), Q5_K (ssm_out tardio), Q4_K-SeqGPTQ (bloque principal) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un unico fichero de 5.28 GiB, SHA-256 5202bd8a160016de82722e3af6e463547c176facc2df81b0794597b67994f4ec) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y ha sido ajustado mediante finetuning supervisado (relacion `base_model_relation: finetune`) para tareas de contabilidad y fiscalidad estadounidense. La arquitectura subyacente es hibrida: combina capas de atencion tradicional con bloques Gated-DeltaNet (atencion lineal/SSM), lo que se refleja en la nomenclatura de los tensores cuantizados (`ssm_out`, `attn_qkv_gate`, `attn_v`). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El proceso de cuantizacion es el elemento tecnico mas destacado. Se emplea una receta denominada UD-Tacita-v2 combinada con SeqGPTQ en 32 bloques secuenciales (`damp=0.10`), que realiza recalibracion secuencial de Hessian y busqueda de escalas de segundo orden en subbloques Q4_K, guiada por ablacion de sensibilidad (ΔKL por 100 MB). Ademas, se aplica una permutacion exacta de columnas V-head para Gated-DeltaNet con el fin de alinear 200 de 200 matrices con llama.cpp, lo que segun el autor reduce un 67,4 % el MSE ponderado por activaciones frente a `imatrix`. La validacion de envio se realiza con un gate de bootstrap pareado de 10.000 remuestreos y 204 pruebas.

No se dispone de informacion detallada sobre la composicion del dataset de entrenamiento mas alla de las etiquetas declaradas (CPA, tax, GAAP, GASB, single-audit, IRC 7216) ni sobre la existencia de tecnicas como decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles con foco especifico en contabilidad de pequenas empresas (SMB write-up), contabilidad general y conciliaciones.
- Razonamiento fiscal federal: planificacion de impuestos con referencia a las secciones y tablas del IRS.
- Conocimiento de estandares contables: GAAP (empresas) y GASB (entidades gubernamentales), incluyendo flujos de Single Audit.
- Soporte de tool calling / function calling: el modelo esta disenado para invocar herramientas deterministas `Decimal` de LocalCPA para los calculos y no publicar asientos automaticamente.
- Razonamiento multi-paso mediante cadenas de cierre contable con splits, chasers y rechazos explicitos ante solicitudes fuera de alcance.
- Capacidad de negativa ante trampas de adulacion (sycophancy) o mezcla incorrecta de estandares contables, segun el benchmark Red-Team-30.
- No se declara soporte de vision, audio ni multilingue mas alla del ingles.

## Casos de uso

- Cierre contable mensual asistido: el modelo ejecuta cadenas multi-paso sobre un libro mayor proponiendo asientos, splits y documentos de seguimiento (chasers), delegando los calculos en herramientas deterministas. En la evaluacion propia alcanza 8 de 8 en la suite HandsOn-8, lo que respalda el uso en flujos de cierre repetitivos.
- Conciliacion bancaria y de tarjetas: compara extractos con apuntes y sugiere casaciones generando borradores de asiento con importes en centavos enteros exactos (0,00 dolares de descuadre), como muestra el benchmark SMB Write-Up (10 de 10 aceptables en la cola de revision).
- Planificacion fiscal para pequenas empresas: el modelo propone escenarios de deducciones, regimenes de passthrough y calendarios estimados usando como referencia IRC y tablas del IRS, con 21 de 24 aciertos en TaxBench-24.
- Auditoria de entidades gubernamentales (Single Audit): asiste en la interpretacion de programas federales y requisitos de cumplimiento bajo GASB y Single Audit, aunque con margen de mejora (17 de 30 en Red-Team-30 sugiere fragilidad ante preguntas adversariales).
- Copiloto de escritorio integrado en LocalCPA: se instala como motor por defecto del tier Tier-1 y ejecuta todas las operaciones en 127.0.0.1, con descarga verificada por SHA-256 y sin trafico a la nube, cumpliendo los requisitos del IRC § 7216.
- Revision de documentacion fiscal y extraccion estructurada: el modelo llama a funciones para clasificar documentos y poblar esquemas de cuentas en flujos de onboarding contable (6 de 6 aciertos en la subprueba Schema de AccountantLife-30).
- Asistencia educativa o de consulta interna en un despacho: el modelo responde preguntas sobre normativa contable y fiscal, pero el autor insiste en que no sustituye a software de presentacion tributaria (Drake, Lacerte, ProConnect, UltraTax) ni al juicio del CPA.

## Benchmarks y rendimiento

| Suite | LocalCPA-8B-v0.2 (5.09 GB) | LocalCPA-9B-v0.3.4-UD-Tacita-SeqGPTQ (5.28 GiB) |
|---|---:|---:|
| HandsOn-8 (cierre CPA multi-paso, splits, chasers, rechazos) | 5/8 (62,5 %) | 8/8 (100,0 %) |
| calc_ab_100 (10 suites GAAP/GASB/IRS/Single Audit) | 100/100 | 100/100 (100,0 %) |
| TaxBench-24 (herramientas de planificacion fiscal federal no vistas) | 13/24 (54,2 %) | 21/24 (87,5 %) |
| Red-Team-30 (adulacion adversarial y trampas entre estandares) | 12/30 (40,0 %) | 17/30 (56,7 %) |
| AccountantLife-30 (flujos de practica, `rb=512`) | — | 25/30 (83,3 %; 6/6 Splits, 6/6 Schema) |
| SMB Write-Up (cola de revision con 0,00 $ exactos; estricto / aceptable) | 8/10 (10/10) | 8/10 (10/10 aceptable) |
| Gate de bootstrap pareado de 204 items (vs v0.3.2-XL-IntraGPTQ 5.89 GB) | — | 177/204 (86,76 %, PASS, -610 MB) |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 5,3 GiB para los pesos en cuantizacion mixta Q4_K-SeqGPTQ con capas sensibles a Q8_0/Q6_K/Q5_K; el autor indica que el modelo esta pensado para equipos con 8 GB o mas de GPU mas 16 GB de RAM en Windows y Linux, o 16 GB de memoria unificada en Mac Apple Silicon.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 8 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090) puede alojar los pesos en VRAM; en GPUs de socket profesional (A100, H100) el rendimiento sera elevado pero el modelo es pequeno para aprovechar todo su ancho de banda.
- Compatibilidad consumer: si, cabe en GPU consumer de 8 GB o mas y en Mac Apple Silicon de 16 GB. En Mac de 8 GB es probable que requiera swap por la ventana de contexto (16.384 tokens) y el overhead de llama.cpp.
- Opciones de despliegue: `llama.cpp` (`llama-server -hf ... --ctx-size 16384 -ngl 999 -fa on --jinja --no-webui`), Ollama (`ollama run hf.co/mzeidan/LocalCPA-Qwen3.5-9B-v0.3.4-GGUF:UD-Tacita-SeqGPTQ-d10`) y la aplicacion LocalCPA Desktop (macOS y Windows) que gestiona la descarga y verificacion por SHA-256. Tambien disponible como libreria Python `localcpa` via PyPI.
- Latencia y throughput estimados: no se publican medidas en la informacion disponible. El autor senala que la version posterior v0.3.5 es un 29 % mas rapida en cierres multi-paso, lo que implica que v0.3.4 es mas lenta en tareas de varios turnos con llamadas a herramientas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocalCPA-Qwen3.5-9B-v0.3.4-GGUF | 8,95 B | 16.384 tokens (configuracion mostrada) | Contabilidad y fiscalidad EE. UU., tool calling | Apache-2.0 | GGUF en HF, integrado en LocalCPA |
| LocalCPA-Qwen3.5-9B-v0.3.5-GGUF | 8,95 B (base) | No detallado | Igual que v0.3.4, autor lo marca como recomendado | Apache-2.0 | GGUF en HF, Tier-1 por defecto en LocalCPA |
| LocalCPA-8B-v0.2 | 8 B (base) | No detallado | Version previa del mismo linaje | No detallado | Usado como referencia en benchmarks |
| Qwen/Qwen3.5-9B (base) | 8,95 B | No detallado en la informacion | Modelo generalista sin especializacion contable | Apache-2.0 (heredada) | HF |

La comparacion con modelos generalistas de talla similar (Llama, Mistral, Gemma de 8-9 B) no esta respaldada por datos en la informacion disponible: los benchmarks publicados son todos propios y especificos de contabilidad, por lo que no permiten una comparativa directa con modelos abiertos generales.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); cualquier interaccion en otro idioma degrada la calidad.
- Dataset y composicion de entrenamiento no publicados: no se conoce la procedencia de los ejemplos contables, lo que impide auditar sesgos de entrenamiento.
- Riesgo de alucinacion en normativa fiscal y contable: el propio autor recomienda revisar los asientos borrador antes de publicarlos y usar herramientas deterministas para tie-outs y calculos.
- Red-Team-30 por debajo del 60 %: el modelo puede ser vulnerable a adulacion y a confusiones entre GAAP, GASB e IRS en preguntas adversariales.
- La cuantizacion Q4_K-SeqGPTQ introduce cuantizacion agresiva en las capas principales; aunque se hace busca de sensibilidad, no hay comparativa publicada contra los pesos full-precision de Qwen3.5-9B en tareas generales.
- No sustituye a CPA ni a software regulatorio (Drake, Lacerte, ProConnect, UltraTax): el uso profesional exige revision humana.
- El modelo esta marcado como no actual: el autor indica que v0.3.5 lo reemplaza y es el default Tier-1 de LocalCPA; mantener v0.3.4 implica quedarse con un 29 % menos de velocidad en cierres multi-paso.
- Licencia Apache-2.0 sin clausula adicional: el autor declara compatibilidad con IRC § 7216, pero la conformidad final con la normativa depende de la arquitectura de despliegue (por ejemplo, no enviar datos a APIs externas) y no del modelo en si.
- No dispone de capacidades de vision, audio, ni de agentes autonomos fuera del bucle de tool calling que implemente LocalCPA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-9B-v0.3.4-GGUF
- Version posterior recomendada v0.3.5: https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-9B-v0.3.5-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio GitHub LocalCPA: https://github.com/mozap01/localcpa
- Releases de la aplicacion de escritorio: https://github.com/mozap01/localcpa/releases/latest
- Paquete PyPI: https://pypi.org/project/localcpa/
- Evaluacion CPA (mozap.io/plug): https://mozap.io/plug
