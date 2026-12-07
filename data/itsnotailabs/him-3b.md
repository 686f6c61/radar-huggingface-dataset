# ItsnotAilabs/HIM-3B

## Resumen

HIM-3B (Hybrid Intelligence Model 3B) es un ajuste fino del modelo meta-llama/Llama-3.2-3B-Instruct desarrollado por MedinaMemorySystems y publicado en Hugging Face bajo el identificador ItsnotAilabs/HIM-3B. El modelo se presenta como un LLM orientado a la orquestacion de agentes autonomos, con un paradigma propietario denominado "razonamiento bi-hemisferico" que, segun el autor, permite alternar entre operaciones logicas ("Cortex") y generacion creativa ("Subcortex"), ademas de comprender una sintaxis propia llamada CortexScript.

Tecnicamente es un transformer denso de la familia Llama 3.2, con 28 capas, 24 cabezas de atencion con Grouped-Query Attention (8 cabezas KV), dimension oculta de 3072 y una ventana de contexto de 8192 tokens. El entrenamiento parte del modelo instruct de Meta y se complementa con Dolly-15k, ShareGPT, un corpus privado ("Sovereign Corpus") y transcripciones de debates entre agentes.

Su relevancia es limitada pero concreta: se posiciona como un modelo pequeno (3B) ejecutable en GPUs de consumo con 8 GB de VRAM, pensado para prototipar arquitecturas multiagente y sistemas de debate estructurado. La licencia Apache 2.0 y el formato estandar de chat de Llama 3 facilitan su integracion, aunque la mayor parte de las capacidades diferenciales dependen de convenciones y sintaxis definidas por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2), RoPE, SwiGLU, Grouped-Query Attention |
| Parametros totales | 3,2 mil millones (model card); 165.850.112 segun safetensors del repo |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | FP16, INT8, GGUF Q4_K_M (segun model card) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; compatible con transformers y text-generation-inference |

## Arquitectura y entrenamiento

HIM-3B reutiliza la arquitectura de Llama 3.2: 28 capas, 24 cabezas de atencion con 8 cabezas KV (GQA), dimension oculta de 3072, embeddings posicionales rotatorios (RoPE) y activacion SwiGLU. No incorpora mecanismos de mezcla de expertos ni atencion lineal; el caracter "hibrido" es una convencion de prompting y de comportamiento, no una modificacion estructural del transformer. El modelo usa la plantilla de chat estandar de Llama 3 con cabeceras de sistema, usuario y asistente.

El ajuste fino parte de meta-llama/Llama-3.2-3B-Instruct y combina cuatro fuentes: el corpus privado Sovereign Corpus (grafo de conocimiento interno), Dolly-15k para seguimiento de instrucciones, ShareGPT para flujo conversacional y alineamiento, y transcripciones de debates entre agentes para modelado de personas y sintesis multi-turno. La model card no especifica el numero de tokens de entrenamiento, la mezcla exacta de datos ni si se aplicaron tecnicas de RLHF o DPO adicionales. Tampoco se documenta ninguna innovacion de inferencia como decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones en ingles.
- Orquestacion de agentes: gestion de roles multiples y mantenimiento de contexto entre turnos.
- Emulacion de personas (Analyst, Creative, Cortex) y sintesis de puntos de vista contradictorios.
- Comprension de CortexScript, una sintaxis propietaria definida por el autor para directivas cognitivas.
- Razonamiento estructurado para debates y toma de decisiones en escenarios multiagente.
- Soporte de plantilla de chat Llama 3 con mensajes de sistema, usuario y asistente.
- Integracion con text-generation-inference y endpoints compatibles.
- No se documenta soporte nativo de tool calling, function calling, vision, audio ni modo thinking explicito.

## Casos de uso

- Prototipado de sistemas multiagente: el modelo puede actuar como cerebro central que asigna roles y coordina subagentes en flujos de trabajo, aprovechando su entrenamiento con transcripciones de debate.
- Simulacion de paneles de expertos: genera argumentos estructurados desde personas distintas (analista, creativo) y sintetiza una conclusion, util para lluvia de ideas o evaluacion de decisiones.
- Investigacion en alineamiento y debate: sirve como banco de pruebas para estudiar consistencia de personas y deriva contextual en conversaciones largas.
- Asistentes conversacionales de dominio acotado: con 8192 tokens de contexto y plantilla Llama 3, cubre dialogos multi-turno en ingles para soporte interno.
- Generacion de contenido creativo controlado: la alternancia entre modo logico y creativo permite producir narrativa o copy con estructura impuesta por el prompt de sistema.
- Despliegue en hardware modesto: con cuantizacion Q4_K_M (~2,2 GB) puede ejecutarse en portatiles o GPUs de gama media para demos y pruebas de integracion.
- Evaluacion comparativa de ajustes finos: al derivar de Llama 3.2 3B Instruct, permite medir el efecto del ajuste en tareas de instruccion y debate frente al modelo base.

## Benchmarks y rendimiento

La model card declara los siguientes resultados, sin publicar la metodologia ni los prompts de evaluacion:

| Benchmark | Resultado | Nota |
|---|---|---|
| MT-Bench | 6,8 | Capacidad de chat general |
| AlpacaEval 2.0 LC | 18,2 % | Win rate controlado por longitud |
| IFEval | 62,1 | Seguimiento de instrucciones |
| CouncilDebate (custom) | 71,5 % | Consistencia de personas multiagente (metrica propia) |

El model-index oficial del repositorio no contiene resultados (`results: []`). Las metricas de produccion declaradas por el autor (40 tokens/s, 15 ms/token, ~450 MB de RAM base, 96,5 % de precision en tareas) no incluyen el hardware ni el conjunto de evaluacion empleados, por lo que no son verificables de forma independiente.

## Requisitos de hardware

- VRAM estimada en FP16: ~6,5 GB; en INT8: ~3,5 GB; en GGUF Q4_K_M: ~2,2 GB.
- GPU recomendadas: A100 o H100 para servicio de alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en FP16.
- Cabe en GPUs de consumo con 8 GB de VRAM en FP16 y en tarjetas de 4-6 GB con cuantizacion INT8 o Q4_K_M.
- Opciones de despliegue: transformers, text-generation-inference (TGI), llama.cpp y Ollama para GGUF, y vLLM para FP16/INT8.
- Latencia declarada por el autor: 25-35 ms/token en FP16, 18-25 ms/token en INT8 y 12-18 ms/token en Q4_K_M; throughput de 40 tokens/s en el entorno de referencia no especificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| HIM-3B | 3,2 B | 8192 | Apache 2.0 | Ajuste fino orientado a orquestacion de agentes y CortexScript |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 8192 (128K en variantes mayores) | Llama 3.2 Community License | Modelo base; capacidades generales de instruccion y codigo |
| Qwen2.5-3B-Instruct | 3,1 B | 32768 | Apache 2.0 | Multilingue, tool calling nativo y contexto cuatro veces mayor |
| Phi-3.5-mini-instruct | 3,8 B | 128K | MIT | Razonamiento y contexto largo, sin soporte nativo de agentes |

No se han publicado comparaciones directas de HIM-3B frente a estos modelos en la informacion disponible; los datos de las alternativas corresponden a sus fichas publicas.

## Limitaciones y advertencias

- Deriva contextual: en debates multiagente cercanos al limite de 8192 tokens el modelo puede confundir personas, segun reconoce el propio autor.
- Degradacion en codigo generico: la especializacion en CortexScript puede reducir el rendimiento en tareas de programacion frente al modelo base.
- Solo ingles: la model card declara unicamente el idioma `en`; no hay evidencia de calidad en castellano.
- Riesgo de alucinacion: al ser un ajuste fino sobre un modelo de 3B, la precision factual es limitada, especialmente en dominios no cubiertos por el corpus de entrenamiento.
- Sesgos heredados: conserva los sesgos y el perfil de seguridad de Llama 3.2, modulados por el ajuste con ShareGPT.
- Metricas no verificables: los benchmarks y las cifras de produccion los declara el autor sin metodologia publica ni evaluacion independiente.
- Ambiguedad en el recuento de parametros: el repo safetensors indica 165,8 M parametros frente a los 3,2 B de la model card; conviene verificar los pesos antes de desplegar.
- Ecosistema propietario: CortexScript y el paradigma "bi-hemisferico" son convenciones del autor sin especificacion publica, lo que limita la portabilidad.
- Adopcion muy baja (59 descargas, 1 like en el momento de la consulta): escasa validacion por parte de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Llama 3.2 esta sujeto a la Llama 3.2 Community License, cuyos terminos deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ItsnotAilabs/HIM-3B
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset Dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset ShareGPT Vicuna unfiltered: https://huggingface.co/datasets/anon8231489123/ShareGPT_Vicuna_unfiltered
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
