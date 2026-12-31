# ggufvault/granite-4.0-h-1b-i1-GGUF

## Resumen
Repositorio de cuantizaciones GGUF en formato "i1" (iMatrix) del modelo ibm-granite/granite-4.0-h-1b, publicado por el usuario ggufvault. Se trata de una version cuantizada para inferencia local mediante llama.cpp y sus derivados (Ollama, LM Studio, Jan, Open WebUI) de un modelo conversacional de 1,46 mil millones de parametros y arquitectura GraniteMoeHybridForCausalLM, con una ventana de contexto declarada de 131.072 tokens.

El interes practico reside en disponer de un modelo de tamano compacto, con licencia Apache 2.0, empaquetado en variantes IQ4_NL, IQ4_XS e IQ3_M calibradas con un corpus mixto (chat, tool calling, codigo y cadena de pensamiento) y con proteccion de tensores de embedding y salida en Q8_0. Esto permite ejecutar el modelo en CPU o GPUs de consumo con un consumo de memoria reducido, manteniendo el chat template Jinja2 del modelo original listo para su uso con `--jinja`.

El repositorio corresponde a una cuantizacion de terceros, no al modelo original de IBM: las capacidades, las adaptaciones y el entrenamiento provienen del modelo base ibm-granite/granite-4.0-h-1b, y esta ficha recoge unicamente los datos disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoeHybridForCausalLM (transformer hibrido-MoE, segun nomenclatura del autor) |
| Parametros totales | 1.461.538.368 (1,46 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (metodo imatrix / i1-GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

Metadatos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| ID en Hugging Face | ggufvault/granite-4.0-h-1b-i1-GGUF |
| Modelo base | ibm-granite/granite-4.0-h-1b |
| Linea de base | ibm-granite/granite-4.0-h-1b-base |
| Tamano del repositorio | 3,4 GB |
| Descargas | 4.388 |
| Likes | 0 |
| Fecha de creacion | 2026-12-21 |
| Ultima actualizacion | 2026-12-29 |
| Libreria declarada | transformers |
| Pipeline | text-generation |
| Corpus de calibracion | bartowski_v6 (GGUFVault v6 Hybrid: chat + tool + codigo + CoT) |
| Token de parada | `<\|end_of_text\|>` |
| Chat template | Jinja2 embebido en el GGUF, compatible con `--jinja` |

## Arquitectura y entrenamiento
El modelo base se identifica en los metadatos como `GraniteMoeHybridForCausalLM`, es decir, una arquitectura hibrida con componentes de mezcla de expertos segun la nomenclatura de Hugging Face. Con 1,46 B de parametros totales y techo de contexto de 131.072 tokens, esta pensado para cargas conversacionales con ventanas largas. No se dispone en la informacion proporcionada del detalle de capas, atencion, numero de expertos, parametros activos reales ni de la composicion exacta del entrenamiento del modelo base (tokens vistos, corpus, etapas de RLHF o DPO): esos datos deberian consultarse en la model card de ibm-granite/granite-4.0-h-1b.

En cuanto al proceso de cuantizacion, el autor aplica cuantizacion no lineal de la familia IQ con importancias calculadas por imatrix ("i1-GGUF"), protegiendo los tensores de embedding y de salida en Q8_0. La calibracion emplea un corpus denominado bartowski_v6 que combina `calibration_datav5.txt` de Bartowski, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo declarado de cubrir dialogo multiturno, function calling, razonamiento matematico y codigo. Tambien se ofrecen cuantizaciones K-quant estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en un repositorio hermano.

## Capacidades
- Generacion de texto conversacional en formato chat, con system prompt, turnos de usuario y de asistente.
- Soporte de tool calling / function calling integrado en el chat template mediante etiquetas XML `tools` y `tool_call`, con salida JSON de nombre de funcion y argumentos.
- Modo de respuesta basada en documentos: el chat template define un prefijo y sufijo para documentos en etiquetas XML `documents`, orientado a tareas de QA extractiva restringida al contexto aportado.
- Razonamiento paso a paso (cadena de pensamiento) fomentado via datos de calibracion; no se declara un modo "thinking" con etiquetas think propias en la informacion disponible.
- Generacion de codigo: la calibracion incluye instrucciones de codigo Python, aunque no hay benchmarks que cuantifiquen su rendimiento.
- Contexto largo de hasta 131.072 tokens, adecuado para documentos extensos o historiales conversacionales prolongados.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponible.

## Casos de uso
- Asistente local de bajo consumo: puede ejecutarse en portatiles o mini-PC con llama.cpp u Ollama usando IQ4_NL o IQ4_XS, ofreciendo un asistente de chat privado sin conexion y con 131.072 tokens de contexto para mantener historiales largos.
- Atencion al cliente automatizada: el chat template incluye gestion nativa de herramientas, de modo que el modelo puede decidir que funcion invocar (por ejemplo, consulta de pedidos) y devolver un objeto JSON dentro de etiquetas `tool_call` que el sistema interprete.
- Q&A sobre documentacion interna: el modo de documentos del template enmarca los fragmentos recuperados en etiquetas `documents` y fuerza al modelo a ceñirse a los hechos aportados, util en un patron RAG ligero.
- Agente simple con acceso a herramientas: integracion en flujos de un paso o dos con bucle de tool calling en Python (OpenAI-compatible endpoints o llama.cpp server), para tareas como consultar APIs de calendario o buscar en un almacen de datos.
- Prototipado de estudiantes y pruebas de concepto: su tamano de 1,46 B permite iterar rapido en CPU, probar prompts complejos con 128K de contexto y validar plantillas Jinja antes de migrar a modelos mayores.
- Generacion asistida de codigo en entornos sin red: con cuantizacion Q3_M o IQ3_M puede ofrecer autocompletado y explicacion de snippets Python en entornos aislados donde no se permiten servicios en la nube.
- Evaluacion de cuantizaciones: util como referencia para comparar la perdida de calidad entre IQ3_M, IQ4_XS e IQ4_NL en un modelo hibrido-MoE pequeno.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor describe el corpus de calibracion y la metodologia de cuantizacion, pero no aporta metricas (MMLU, HumanEval, GSM8K u otras) ni en el repositorio cuantizado ni en los datos proporcionados.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio completo ocupa 3,4 GB e incluye varias variantes; cada archivo individual IQ3_M o IQ4_XS deberia quedar aproximadamente entre 0,7 y 1,2 GB en disco. Los pesos en Q8_0 de embeddings y salida anaden requisitos no cuantificados, por lo que conviene consultar el tamano exacto de cada archivo GGUF.
- GPU recomendadas: no disponible como recomendacion explicita; por tamano, cabria en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090 con margen amplio, ademas de ser viable en CPU.
- Cabe en consumer GPU: si, con cuantizaciones IQ3_M o IQ4_XS suele ser suficiente una GPU con 4-8 GB de VRAM, y en CPU con 8 GB de RAM es usable a baja velocidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun el autor; tambien compatible con servidores con endpoints estilo OpenAI si se usa llama.cpp server con `--jinja`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/granite-4.0-h-1b-i1-GGUF (este) | 1,46 B | 131.072 tokens | Apache 2.0 | GGUF en Hugging Face | Quant iMatrix de terceros |
| ggufvault/granite-4.0-h-1b-GGUF | 1,46 B | 131.072 tokens | Apache 2.0 | GGUF en Hugging Face | K-quants estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| ibm-granite/granite-4.0-h-1b | 1,46 B | 131.072 tokens | Apache 2.0 | Pesos originales (safetensors) | Modelo base oficial |
| ibm-granite/granite-4.0-h-1b-base | no disponible | no disponible | no disponible | Hugging Face | Modelo prechat (linea base) |

No se dispone de comparaciones de rendimiento con alternativas de otros fabricantes (Llama, Qwen, Mistral) en la informacion proporcionada.

## Limitaciones y advertencias
- No se documentan sesgos conocidos del modelo base ni del cuantizado; al ser un modelo de 1,46 B, es previsible menor robustez frente a modelos de decenas de miles de millones de parametros.
- Riesgo de alucinacion inherente a generacion de texto con modelos pequenos, especialmente en tareas de razonamiento matematico y codigo no verificados.
- No consta la cobertura de idiomas; el autor no declara los idiomas soportados, por lo que hay que validar la calidad en castellano antes de usarlo en produccion.
- La cuantizacion IQ3_M degrada la precision mas que IQ4_XS o IQ4_NL; en tareas sensibles (codigo, tool calling) conviene usar cuantizaciones de 4 bits o superiores.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio es una cuantizacion de terceros: hay que verificar la procedencia del modelo base y las condiciones de la model card original.
- El chat template depende de `--jinja` en llama.cpp u Ollama; sin esa opcion las llamadas a herramientas y el formato de decisiones no funcionaran.
- El repositorio se creo el 2026-12-21 y tiene 0 likes: es muy reciente y con poca validacion social por parte de la comunidad.
- Los parametros activos del componente MoE no estan declarados: cualquier estimacion de throughput y de requisitos de memoria debe medirse con la cuantizacion concreta que se vaya a disponer.

## Enlaces
- Repositorio cuantizado: https://huggingface.co/ggufvault/granite-4.0-h-1b-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-1b
- Linea base: https://huggingface.co/ibm-granite/granite-4.0-h-1b-base
- Variante con K-quants estaticas: https://huggingface.co/ggufvault/granite-4.0-h-1b-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion bartowski: https://huggingface.co/datasets/bartowski/calibration_datav5
- Dataset de calibracion OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset de instrucciones Python: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
