# moltherm4/chem_sage_32b_v5

## Resumen

ChemSage 32B v5 es un asistente especializado en quimica para descubrimiento de farmacos, obtenido mediante QLoRA sobre `mlx-community/Qwen2.5-32B-Instruct-4bit` y entrenado con MLX-LM en Apple Silicon. El modelo razona sobre moleculas pequenas, emite llamadas a herramientas RDKit y PyMOL verificables y se apoya en una capa RAG sobre un corpus curado de quimioinformatica. Esta es la version "Round 5 fused", el checkpoint de produccion actual, fusionado desde la iteracion 1600 (mejor val loss disponible, 0.055).

La relevancia del modelo radica en su enfoque de evaluacion por clases de comportamiento: 78 clases de comportamiento, 19 nuevas respecto a la ronda 4, con 16.000 ejemplos de entrenamiento procedentes de un total de 20.000 (split 80/10/10). El autor reporta una tasa global de acierto del 95% en una evaluacion comparativa de cinco rondas sobre 100 ejemplos de test compartidos, con mejoras notables en ejecutabilidad de herramientas (95%) y validez de SMILES y SMARTS (100% en ambos).

El modelo esta pensado para flujos de trabajo de quimioinformatica y biologia estructural en los que la salida debe ser codigo ejecutable y no solo texto descriptivo. Su licencia Apache 2.0 y su formato MLX lo orientan a despliegue local en hardware Apple Silicon, aunque el repo ocupa 16,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune QLoRA con RSLoRA |
| Parametros totales | 32,8B (modelo base Qwen2.5-32B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit (base cuantizado MLX); adaptador QLoRA en rank 64 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (repo de 16,1 GB; modelo fusionado ~17,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/Qwen2.5-32B-Instruct-4bit`, un transformer decoder-only cuantizado a 4 bits en formato MLX. El ajuste se realizo con QLoRA usando RSLoRA con rank 64 y escala 90,0, adaptando 32 de las 64 capas del transformer. Los parametros entrenables ascienden a 268M, un 0,82% de los 32,8B totales, el doble que en la ronda 4.

El entrenamiento utilizo 16.000 ejemplos (de 20.000 totales, split 80/10/10) distribuidos en 78 clases de comportamiento, 19 de ellas nuevas respecto a la ronda anterior. Se ejecutaron 2.000 iteraciones de 3.000 previstas con parada temprana por meseta de validacion en 0,055 a partir de la iteracion 1600. La perdida final de entrenamiento fue 0,054, con un pico de memoria de 30,3 GB y una duracion aproximada de 37 horas (27 a 29 de junio de 2026). Las nuevas clases cubren drills de ejecucion de Python, ADMET/SAR (herg_liability, selectivity_profile, prodrug_bcs, sar_delta), quimioinformatica (mdanalysis, conformer_3d, mcs_search, reaction_smarts, recap_fragmentation), biologia estructural (dssp, ppi_interface, electron_density, biological_assembly), familias de dianas terapeuticas (kinasas, GPCR, NHR) y la API de UniProt.

## Capacidades

- Generacion de texto tecnico en ingles orientado a quimica y descubrimiento de farmacos.
- Razonamiento sobre moleculas pequenas y representaciones SMILES y SMARTS (100% de validez reportada en la evaluacion R5).
- Emision de llamadas a herramientas RDKit y PyMOL ejecutables (95% de ejecutabilidad de herramientas en R5).
- Generacion de codigo Python extendido (99% en R5) y patron "code-then-quote" (61% en R5).
- Fidelidad numerica en calculos multi-paso (89% en R5) y precision de redondeo (99%).
- Capacidad de rechazo controlado ante peticiones fuera de dominio (100% de precision de rechazo en R5).
- Analisis ADMET y SAR: liability hERG, perfil de selectividad, prodrug BCS, delta SAR.
- Quimioinformatica estructural: analisis MD, conformeros 3D, busqueda MCS, SMARTS de reaccion, fragmentacion RECAP.
- Biologia estructural: asignacion DSSP, interfaz proteina-proteina, densidad electronica, ensamblado biologico.
- Integracion con API externas (UniProt) y familias de dianas terapeuticas (kinasas, GPCR, receptores nucleares).
- Soporte de chat multi-turno heredado del modelo base Qwen2.5-32B-Instruct.
- No se menciona soporte explicito de tool calling generico ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Diseno asistido de moleculas en pipelines de drug discovery: el modelo genera SMILES validos al 100% y puede encadenar su salida con RDKit para calcular descriptores, filtros de Lipinski o busquedas de similitud sin intervencion manual.
- Evaluacion ADMET temprana: las clases herg_liability, selectivity_profile y prodrug_bcs permiten obtener analisis estructurados de liability cardiaca, selectividad frente a dianas y clasificacion BCS de candidatos antes de sintesis.
- Automatizacion de scripts de quimioinformatica: con un 99% de codigo Python extendido y 95% de ejecutabilidad de herramientas, el modelo puede redactar y validar scripts de RDKit o MDAnalysis para analisis de librerias.
- Analisis de biologia estructural: las clases dssp, ppi_interface, electron_density y biological_assembly permiten interpretar resultados de PDB y preparar comandos PyMOL (90% de sintaxis valida en R5) para visualizacion y analisis de interfaces.
- Generacion de SMARTS de reaccion y fragmentacion RECAP: util para construir reglas de transformacion en sintesis asistida por ordenador y para descomponer moleculas en fragmentos con fines de SAR.
- Consulta integrada con UniProt y familias de dianas: la clase uniprot_api y drug_target_family permiten recuperar y contextualizar informacion de dianas (kinasas, GPCR, NHR) dentro de conversaciones tecnicas.
- Asistente de laboratorio con RAG: la capa RAG sobre corpus de quimioinformatica permite responder preguntas tecnicas con grounding documental, reduciendo alucinaciones en dominios regulados.
- Control de rechazo en entornos sensibles: la precision de rechazo del 100% en R5 lo hace adecuado para flujos donde debe negarse a responder fuera de dominio quimico.

## Benchmarks y rendimiento

Evaluacion comparativa de cinco rondas sobre 100 ejemplos de test compartidos (seed=42), metrica por ejemplo pass/fail:

| Metrica | R1 | R2 | R3 | R4 | R5 (este modelo) |
|---|---|---|---|---|---|
| Validez SMILES | 100% | 100% | 100% | 100% | 100% |
| Validez SMARTS | N/A | 0% | 100% | 55% | 100% |
| Ejecutabilidad de herramientas | 0% | 28% | 79% | 71% | 95% |
| Codigo intentado | 14% | 41% | 100% | 97% | 100% |
| Python extendido | 36% | 34% | 78% | 69% | 99% |
| Code-then-quote | N/A | 0% | 47% | 19% | 61% |
| Fidelidad numerica | N/A | 18% | 57% | 47% | 89% |
| Precision de redondeo | 100% | 100% | 98% | 98% | 99% |
| Precision de rechazo | 98% | 98% | 97% | 98% | 100% |
| Rango QED | 100% | 100% | 100% | 100% | 100% |
| Validez PDB ID | 100% | 100% | 100% | 100% | 100% |
| Sintaxis PyMOL | 77% | 97% | 89% | 89% | 90% |
| Libre de degeneracion | 93% | 96% | 91% | 98% | 100% |
| Global | 72% | 63% | 87% | 80% | 95% |

Historial de perdida de validacion por ronda:

| Ronda | Val loss | Mejora |
|---|---|---|
| Round 1 (7B) | 0,389 | — |
| Round 2 (32B) | 0,347 | 10,8% sobre R1 |
| Round 3 (32B) | 0,054 | 6,4x sobre R2 |
| Round 4 (32B) | 0,041 | 24% sobre R3 |
| Round 5 (32B, este modelo) | 0,055 | parada temprana; tarea mas dificil (78 clases, 20k ejemplos) |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo fusionado ocupa ~17,2 GB en 4-bit MLX; se requiere memoria unificada suficiente para cargar el checkpoint completo mas el contexto de generacion (el autor reporta un pico de 30,3 GB durante el entrenamiento, no durante la inferencia).
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente para ~17-24 GB; el modelo esta en formato MLX y no hay soporte nativo CUDA documentado en la informacion disponible.
- Cabe en consumer GPU: no en GPUs NVIDIA de consumo en su formato MLX actual; en Apple Silicon de gama alta (Mac Studio, MacBook Pro con 32 GB o mas) es viable.
- Opciones de despliegue: `mlx_lm.server --model models/chem_sage_32b_v5 --port 8081` y `scripts/chat.py` del propio repo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChemSage 32B v5 | 32,8B (268M entrenables) | no disponible | 95% global en evaluacion interna R5 | Apache 2.0 | Hugging Face (repo MLX) |
| Qwen2.5-32B-Instruct | 32,8B | 128K (segun Qwen) | no comparable (modelo general, sin evaluacion quimica) | Apache 2.0 | Hugging Face |
| Qwen2.5-32B-Instruct-4bit (MLX) | 32,8B cuantizado 4-bit | igual que base | no comparable (modelo base del fine-tune) | Apache 2.0 | Hugging Face |

La comparativa con alternativas especializadas en quimica no esta disponible en la informacion proporcionada. El modelo solo puede compararse con su base Qwen2.5-32B-Instruct y con la version cuantizada de MLX, sin metricas publicas de benchmarks quimicos para esos modelos de referencia.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La evaluacion reportada es interna (100 ejemplos, seed=42) y no se ha validado frente a benchmarks publicos estandar como MMLU, HumanEval o GSM8K.
- La val loss de R5 (0,055) es peor que la de R4 (0,041) por la mayor dificultad de la tarea; no debe interpretarse como regresion de capacidad, pero tampoco como mejora directa en todas las metricas.
- El repo ocupa 16,1 GB y el modelo fusionado ~17,2 GB, lo que exige hardware con memoria unificada considerable.
- Dependencia de MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni safetensors para servidores CUDA documentados.
- La capa RAG sobre corpus de quimioinformatica no se distribuye en el repo; sin ella, el grounding del modelo no esta garantizado.
- Riesgo de alucinacion en dominios fuera de quimica; el modelo esta entrenado para rechazar peticiones fuera de dominio (100% de precision de rechazo en R5), pero no hay garantia fuera de la distribucion de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-32B-Instruct tiene su propia licencia (enlazada en la model card como LICENSE de Qwen) que debe revisarse.
- El autor indica que el mejor val loss real (0,054 en iteraciones 1650/1950) cayo entre checkpoints guardados; el checkpoint fusionado es la iteracion 1600.
- El identificador del repo en el ejemplo de descarga (`Dellboy/chem_sage_32b_v5`) difiere del ID publico (`moltherm4/chem_sage_32b_v5`); debe usarse el ID de Hugging Face actual.

## Enlaces

- Hugging Face: https://huggingface.co/moltherm4/chem_sage_32b_v5
- Modelo base: https://huggingface.co/mlx-community/Qwen2.5-32B-Instruct-4bit
- Licencia Qwen2.5-32B-Instruct: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct/blob/main/LICENSE
- Sitio del autor: https://marcdeller.com
- Contacto del autor: marc@marcdeller.com
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada.
