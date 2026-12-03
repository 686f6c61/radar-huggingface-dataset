# callensxavier/jepa-physlm-sundials-v1

## Resumen

JEPA-PhysLM v1 es un adaptador LoRA sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct, desarrollado por el autor independiente callensxavier dentro del proyecto HiveMind. Su proposito es especializar el modelo base en fisica computacional y resolucion de ecuaciones diferenciales ordinarias (ODE), en concreto en el ecosistema SUNDIALS (CVODE/IDA) y en la verificacion de leyes de conservacion, sin degradar las capacidades de prosa del modelo original. La innovacion central es un entrenamiento "null-space": todas las actualizaciones del adaptador se proyectan ortogonalmente contra un subespacio de referencia V_0 mediante una capa `ThinProjectedLoRALinear` (Delta W = B A P_0, con P_0 = I - V_0^T V_0), de modo que las direcciones de prosa originales quedan algebraicamente invariantes.

El modelo combina tres ingredientes: vistas JEPA (Joint Embedding Predictive Architecture) con uniformidad hiperesferica, un bucle de GRPO "oracle" donde las recompensas se calculan ejecutando codigo real contra rusty-SUNDIALS, SymPy y SciPy, y una verificacion formal en Lean 4 de las propiedades del adaptador (teoremas T1-T24, sin `sorry`). El autor reporta cero olvido de prosa medido como deriva en WikiText y LAMBADA, y una mejora en Pass@8 sobre tareas de fisica retenidas (50,0 % frente al 37,5 % del base).

El modelo es relevante para quien necesite un asistente de codigo cientifico que genere y valide integradores ODE rigurosos, pero conviene tratarlo con cautela: es un artefacto de investigacion con cero descargas, metricas auto-reportadas y sin validacion independiente. El repositorio pesa solo 0,1 GB, lo que sugiere que contiene unicamente los pesos del adaptador y artefactos auxiliares, no el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct) con adaptador LoRA proyectado en null-space (`ThinProjectedLoRALinear`, Delta W = B A P_0) |
| Parametros totales | 7B (modelo base); tamano del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-Coder-7B-Instruct, valor no confirmado) |
| Tipos de cuantizacion | no disponible (se menciona un artefacto GGUF en la release, sin detallar variantes) |
| Idiomas soportados | no disponibles |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF (artefacto de release) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7B parametros, y le superpone un adaptador LoRA de bajo rango cuya actualizacion se restringe al complemento ortogonal de un subespacio de referencia V_0. La proyeccion P_0 = I - V_0^T V_0 garantiza que el adaptador no modifique las direcciones asociadas a las capacidades de prosa del modelo base; el autor reporta una norma de intrusion ||B A V_0^T||_F de 3,60e-07, muy por debajo del umbral de 1e-5 que declara como garantia. Las actualizaciones de multiples especialistas de dominio pueden componerse linealmente segun el autor (teorema T23 de la verificacion en Lean 4).

El entrenamiento usa GradCache con batch B=16 y una perdida de uniformidad hiperesferica sobre las vistas JEPA (RankMe=99,4, recall@5 de verbos y simetrias del 93,8 %). El ajuste fino se realiza con GRPO "oracle": las recompensas no provienen de un modelo juez sino de ejecutar el codigo generado contra rusty-SUNDIALS (CVODE/IDA, con conservacion de Robertson medida en 2,89e-15), SymPy 1.14 y SciPy (BDF/DOP853). Los datos de entrenamiento citados son los datasets SciCode1/SciCode, DualScaleSimulator y K3-DarkMatter, aunque no se especifica el numero de tokens ni la composicion exacta del corpus. El entrenamiento se ejecuto en una NVIDIA Tesla T4 con al menos 4.300 MiB de VRAM libre, segun el autor.

## Capacidades

- Generacion de codigo cientifico en Python orientado a fisica computacional, en particular integradores ODE con SUNDIALS (CVODE/IDA), SciPy (BDF, DOP853) y manipulacion simbolica con SymPy.
- Verificacion de leyes de conservacion en simulaciones (por ejemplo, conservacion de masa en el sistema de Robertson).
- Razonamiento multi-paso guiado por oraculos: el modelo fue entrenado con recompensas de ejecucion real, lo que favorece soluciones que compilan y pasan tests.
- Capacidades de prosa preservadas del modelo base (el autor reporta deriva casi nula en WikiText y LAMBADA).
- Soporte de tool calling y function calling: no documentado explicitamente en la informacion proporcionada, aunque el modelo base Qwen2.5-Coder-Instruct lo soporta de origen.
- Capacidades de agente: no documentadas de forma especifica; el pipeline de entrenamiento es multi-paso, pero no se describe un modo agente en inferencia.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: modo "thinking" no documentado; no hay vision ni audio.

## Casos de uso

- Generacion de integradores ODE en produccion cientifica: el modelo puede producir codigo CVODE/IDA o SciPy para sistemas de ecuaciones diferenciales acopladas, y su entrenamiento con oraculos de ejecucion reduce la probabilidad de codigo que no compila o no converge.
- Verificacion de leyes de conservacion en simulaciones: util para generar y comprobar invariantes (masa, energia, momento) en pipelines de simulacion fisica, ya que fue entrenado contra comprobaciones reales de conservacion.
- Asistencia en fisica de materia condensada y cosmologia: los datasets DualScaleSimulator y K3-DarkMatter sugieren especializacion en simulaciones de escala dual y materia oscura tipo K3, adecuado para investigadores que trabajen en esos dominios.
- Prototipado rapido de scripts de algebra simbolica: generacion de expresiones SymPy para derivar o simplificar ecuaciones de movimiento y comprobar resultados numericamente.
- Investigacion sobre olvido catastrofico: el adaptador sirve como caso de estudio reproducible de entrenamiento en null-space con garantias formales, util para quienes investiguen composicion de especialistas y edicion de modelos.
- Composicion de especialistas en un enjambre HiveMind: segun el autor, varios adaptadores de dominio pueden fusionarse linealmente sin interferencia, lo que permite construir un asistente multi-dominio a partir de especialistas independientes.
- Educacion y docencia en metodos numericos: el modelo puede explicar y generar ejemplos de integracion rigida (stiff) con verificacion de conservacion, aunque requiere supervision por las limitaciones descritas.

## Benchmarks y rendimiento

Los unicos datos disponibles son los reportados por el autor en la model card. No hay validacion independiente.

| Metrica | JEPA-PhysLM v1 | Base (Qwen2.5-Coder-7B-Instruct) |
|---|---|---|
| Pass@8 en tareas de fisica retenidas (16 tareas) | 50,0 % | 37,5 % |
| SelfJEPA1 vs Rand1 (held-out) | 37,5 % vs 31,2 % | no disponible |
| RankMe / recall@5 verbos / recall@5 simetrias | 99,4 / 93,8 % / 93,8 % | no disponible |
| Deriva WikiText | +0,00040 | referencia |
| Deriva LAMBADA | -0,00012 | referencia |
| Intrusion maxima en P_0 (||BAV_0^T||) | 3,60e-07 | no aplica |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA es pequeno (repositorio de 0,1 GB) y se aplica sobre el modelo base de 7B; la VRAM necesaria la determina el modelo base, no el adaptador.
- Inferencia en FP16 del modelo base de 7B: aproximadamente 14-16 GB de VRAM, mas overhead de contexto.
- Cuantizado a 4 bits (GGUF Q4): aproximadamente 4-5 GB de VRAM, cabe en GPUs consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- GPU recomendadas: cualquier GPU con al menos 16 GB para FP16 (RTX 4090, A100, H100); el autor entreno en una Tesla T4 con al menos 4.300 MiB libres, lo que sugiere que el ajuste fino del adaptador es viable en hardware modesto.
- Opciones de despliegue: llama.cpp/Ollama para el artefacto GGUF; vLLM o TGI para el modelo base con el adaptador en safetensors (compatibilidad no verificada en la informacion disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JEPA-PhysLM v1 | 7B (base) + adaptador | no disponible | Especialista en fisica/ODE con LoRA en null-space | AGPL-3.0 | Hugging Face (0 descargas) |
| Qwen2.5-Coder-7B-Instruct | 7B | 128K (segun modelo base original) | Codigo generalista | Apache-2.0 | Ampliamente disponible |
| Qwen2.5-Math-7B-Instruct | 7B | 4K-32K (segun variante) | Matematicas y razonamiento numerico | Apache-2.0 | Ampliamente disponible |
| CodeLlama-7B-Instruct | 7B | 16K | Codigo generalista | Llama 2 license | Ampliamente disponible |

La comparativa es orientativa: JEPA-PhysLM v1 no publica resultados en los benchmarks habituales, por lo que la comparacion de rendimiento con las alternativas no es posible con los datos disponibles.

## Limitaciones y advertencias

- Modelo de investigacion con cero descargas y cero likes en el momento de la ficha; no hay validacion independiente de las metricas auto-reportadas.
- Las metricas de Pass@8 (50,0 % frente a 37,5 %) se miden sobre 16 tareas de un benchmark propio del autor, lo que limita la generalizacion.
- La licencia AGPL-3.0 es copyleft fuerte: el uso comercial en servicios de red obliga a liberar el codigo fuente derivado, lo que puede ser incompatible con productos propietarios.
- El repositorio contiene solo el adaptador (0,1 GB); es necesario descargar y cargar el modelo base Qwen2.5-Coder-7B-Instruct por separado.
- Riesgo de alucinacion en fisica y matematicas: aunque el entrenamiento con oraculos reduce errores de ejecucion, no los elimina; el codigo generado debe validarse siempre en produccion.
- Sesgos conocidos: no documentados, pero hereda los sesgos del modelo base y de los datasets SciCode, DualScaleSimulator y K3-DarkMatter.
- Idiomas soportados no documentados; la especializacion parece orientada al ingles tecnico.
- La verificacion formal en Lean 4 cubre propiedades del adaptador (invariancia de prosa), no la correccion fisica de las respuestas.
- Fecha de creacion futura (2026-12-03) en los metadatos de Hugging Face, lo que sugiere posible manipulacion o error en el registro; conviene tratar la procedencia con escepticismo.

## Enlaces

- Hugging Face: https://huggingface.co/callensxavier/jepa-physlm-sundials-v1
- Repositorio GitHub del proyecto: https://github.com/xaviercallens/HiveMind
- Dataset de benchmark: https://huggingface.co/callensxavier/jepa-physlm-sundials-benchmark-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset SciCode: https://huggingface.co/datasets/SciCode1/SciCode
- SUNDIALS (documentacion oficial): https://sundials.readthedocs.io
