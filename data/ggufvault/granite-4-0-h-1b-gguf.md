# ggufvault/granite-4.0-h-1b-GGUF

## Resumen

`ggufvault/granite-4.0-h-1b-GGUF` es la version cuantizada en formato GGUF del modelo `ibm-granite/granite-4.0-h-1b`, publicado por el usuario ggufvault (tercero, no IBM) el 21 de diciembre de 2026. Se trata de una conversion estatica mediante K-Quants de llama.cpp, disponible en Q8_0, Q6_K, Q5_K_M y Q4_K_M, pensada para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, entre otros. El modelo base lo desarrolla IBM como parte de la familia Granite 4.0.

El modelo tiene 1.461.538.368 parametros (unos 1,46B) con arquitectura `GraniteMoeHybridForCausalLM` —hibrida entre capas MoE y atencion/Mamba— con una ventana de contexto maxima de 131.072 tokens (128K). Su relevancia radica en que, dentro de la familia Granite 4.0, la variante "h" (hybrid) busca mantener el rendimiento de modelos MoE con un coste de memoria reducido, lo que la hace apta para despliegue en portatil o GPU de consumo con cuantizaciones de 4-8 bits. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

El repositorio incluye un chat template Jinja2 completo con soporte explicito de tool calling y documentos (tags XML `<tools>`, `<tool_call>`, `<documents>`), lo que convierte a esta variante en objetivo directo de aplicaciones agente y RAG ejecutadas en local. El repo ocupa 5,4 GB y acumula 4.359 descargas con 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `GraniteMoeHybridForCausalLM` (hibrida MoE + atencion/SSM segun nombre de arquitectura; sin detalle de ratio en la informacion disponible) |
| Parametros totales | 1.461.538.368 (~1,46B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); iQuants en repo separado `granite-4.0-h-1b-i1-GGUF` (IQ4_NL, IQ4_XS, IQ3_M, ...) |
| Idiomas soportados | no disponibles en la metadata; la model card no los detalla |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo derivado); safetensors original en el modelo base `ibm-granite/granite-4.0-h-1b` |

## Arquitectura y entrenamiento

La arquitectura es `GraniteMoeHybridForCausalLM`, una variante hibrida de la familia Granite 4.0 con mezcla de expertos (etiquetas del repo `granitemoehybrid`, `granite-4.0`, `granite-4.0-h-1b`). El checkpoint tiene 1,46B parametros totales. La model card no detalla el numero de capas Mamba frente a capas de atencion, ni el ratio de enrutamiento MoE (numero de expertos y expertos activos por token), ni el numero de tokens de entrenamiento del modelo base.

No obstante, la informacion del repo si describe el **corpus de calibracion** usado para generar los K-Quants, no el entrenamiento del modelo base: se llama `bartowski_v6` ("GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)") y mezcla `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. Es decir, la calibracion cubre chat multi-turno, tool calling, matemáticas con razonamiento y codigo Python, lo cual reduce el sesgo de calibracion puramente conversacional tipico de cuantizaciones heuristicas.

No hay informacion disponible sobre si el modelo base uso RLHF, DPO, RLVR ni sobre innovaciones concretas como decodificacion especulativa o atencion lineal, mas alla de la naturaleza hibrida que sugiere el nombre `GraniteMoeHybridForCausalLM`. La etiqueta `conversational` indica ajuste para uso conversacional, pero el proceso no se documenta en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Tool calling / function calling explicito via tags XML `<tools>` y `<tool_call>` en el chat template: el modelo emite objetos JSON con `name` y `arguments` para invocar funciones.
- Uso de documentos dentro del prompt (tags `<documents>` y `<documents></documents>`) para respuestas ancladas a un conjunto de documentos dados, con instruccion de declinar si la informacion no aparece — soporte directo para RAG.
- Ventana de contexto de 128K tokens, que permite procesar libros completos, bases de codigo pequeñas o transcripts extensos de conversacion.
- Capacidad potencial de codigo y matematicas, sugerida por la calibracion (gsm8k y python_code_instructions) y por el ecosistema Granite; la model card del repo GGUF no lo verifica con benchmarks.
- Modo de razonamiento ("thinking"): la calibracion incluye CoT, pero la model card no documenta etiquetas think en el template visible; no confirmado.
- Multilingue: tags indican `language` pero no se listan idiomas; no disponible para confirmar cobertura.
- No hay indicios de vision, audio ni multimodalidad en esta variante (tags unicamente de texto).

## Casos de uso

- **Asistente de atencion al cliente en local**: desplegado via Ollama o llama.cpp en una estacion de trabajo, el modelo puede sostener conversaciones multi-turno extensas gracias a su ventana de 128K y a un template que define un system prompt profesional y seguro. Apropiado porque evita enviar datos a terceros.
- **Agente con tool calling sobre APIs internas**: el chat template soporta `<tools>` y `<tool_call>` de forma nativa, por lo que se puede conectar a endpoints REST internos (consulta de pedidos, creacion de tickets) sin ingenieria adicional de formateo. Adecado para entornos con requisitos de soberania del dato.
- **RAG sobre documentacion corporativa**: usando los tags `<documents>` del template, el modelo responde anclado a fragmentos recuperados y se instruye para admitir cuando no hay informacion suficiente, reduciendo alucinacion en dominios acotados.
- **Autocompletado y revision de codigo en IDE**: con Q4_K_M o Q5_K_M se obtiene un modelo de 1,46B lo bastante pequeno para ejecutarse junto al editor en GPU de 8 GB, respondiendo a prompts de refactorizacion o explicacion de funciones sin salir del portatil.
- **Asistente para principiantes en matematicas escolares**: la calibracion incluye gsm8k y razonamiento CoT, por lo que la cuantizacion preserva mejor las cadenas de razonamiento aritmetico; util en aplicaciones educativas offline.
- **Prototipado rapido en LM Studio o Jan**: para investigadores que quieren evaluar el comportamiento de la familia Granite 4.0 antes de escalar a variantes mayores, este GGUF permite probar con un simple clic sin configurar infraestructura.
- **Preprocesado y etiquetado de datos**: clasificacion de correos, extraccion de entidades o generacion de resumenes en pipelines offline; 1,46B con 128K de contexto cubre documentos largos a bajo coste.
- **Chatbot embebido en aplicaciones de escritorio**: al ser un GGUF K-Quant, se integra en apps Electron o nativas mediante llama.cpp sin dependencias de GPU dedicadas (corre por CPU con Q4_K_M).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card se limita a documentar la calibracion (`bartowski_v6`, con OpenHermes-2.5, GSM8K y Python Code Instructions), pero no reporta puntuaciones de MMLU, HumanEval, GSM8K ni perplejidad para el modelo cuantizado ni para el base.

## Requisitos de hardware

- **VRAM estimada para inferencia en Q4_K_M**: alrededor de 0,9-1,1 GB de pesos (1,46B a ~4,5 bits efectivos) mas overhead de contexto KV. Cabe comodamente en cualquier GPU de consumo con 4 GB o mas.
- **Q5_K_M**: ~1,1-1,3 GB de pesos; cabe con holgura en GPU de 6-8 GB.
- **Q6_K**: ~1,3-1,6 GB de pesos; apto para GPU de 8 GB.
- **Q8_0**: ~1,7-1,9 GB de pesos; apto para GPU de 8 GB y CPU con RAM moderada.
- **Contexto 128K**: el coste dominante no sera el peso sino el cache KV; para ventanas maximales puede requerir 3-6 GB adicionales segun implementacion y cuantizacion de KV, no especificado en la model card.
- **GPU recomendadas**: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y superiores; tambien A10G, L4, A5000, A100/H100 si se opta por servidores, aunque su capacidad esta sobradimensionada para 1,46B.
- **Consumer GPU**: si, incluso iGPU modernas y CPU-only con Q4_K_M; el modelo es uno de los casos claros de "cabe en cualquier equipo".
- **Opciones de despliegue**: llama.cpp (referencia, con `--jinja` para el template), Ollama, LM Studio, Jan, Open WebUI (tags del repo). vLLM, TGI y transformes sobre safetensors tambien son posibles partiendo del checkpoint original `ibm-granite/granite-4.0-h-1b`.
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada. Por tamano, se espera decenas de tokens/s en CPU moderna y >100 tokens/s en GPU de consumo, pero son estimaciones externas al repo y no verificables con la informacion dada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ggufvault/granite-4.0-h-1b-GGUF (esta ficha) | 1,46B | 128K | Apache 2.0 | GGUF, Ollama/llama.cpp/LM Studio |
| ibm-granite/granite-4.0-h-1b (modelo base) | 1,46B | 128K | Apache 2.0 | Safetensors original |
| Qwen2.5-1.5B-Instruct (referencia de categoria) | ~1,5B | 32K | Apache 2.0 | Safetensors, GGUF en terceros |
| Llama 3.2 1B Instruct (referencia de categoria) | ~1,2B | 128K | Llama 3.2 Community License | Safetensors, GGUF |
| SmolLM2 1.7B Instruct (referencia de categoria) | ~1,7B | 8K | Apache 2.0 | Safetensors, GGUF |

Notas: los tres modelos "de referencia" aparecen como contexto de mercado; sus cifras (parametros, contexto, licencia) son conocidas por el autor de la ficha y no forman parte del material entregado sobre este repositorio. No hay datos de benchmarks que permitan comparar rendimiento de forma cuantitativa entre ellos y esta variante.

## Limitaciones y advertencias

- **Sesgos conocidos**: no documentados en la model card; como modelo conversacional instruction-tuned, heredara sesgos del entrenamiento de Granite 4.0, pero no se especifican.
- **Riesgo de alucinacion**: alto en tareas factuales abiertas, tipico de modelos de 1,46B. La existencia de tags de documentos permite mitigarlo, pero el modelo solo declina correctamente si el prompt sigue el schema.
- **Contexto util frente a contexto nominal**: aunque el limite es de 128K, la perdida de calidad en contextos muy largos en modelos de 1,46B es un riesgo no medido en este repo.
- **Idiomas**: no disponibles en la metadata; no se garantiza un rendimiento multilingue fuera del ingles, y en castellano la calidad puede degradarse.
- **Licencia**: Apache 2.0, permite uso comercial sin restricciones adicionales, pero el modelo base debe respetar tambien su propia licencia (Apache 2.0 en el Hub). La responsabilidad de la cuantizacion recae en ggufvault, no en IBM.
- **Repositorio de terceros**: esta es una conversion comunitaria; no existe garantia de paridad numerica con el checkpoint original ni de reproducibilidad de la calibracion. No hay tests ni issues documentados en la informacion disponible.
- **Calibracion**: el corpus `bartowski_v6` puede sesgar los cuantizados hacia chat/code/mate y penalizar ligeramente otros dominios (legal, medico, idiomas no ingleses) en Q4_K_M.
- **K-Quant Q4_K_M**: en un modelo de solo 1,46B con arquitectura MoE hibrida, la cuantizacion a 4 bits puede degradar mas de lo habitual el enrutamiento de expertos; se recomienda validar con Q5_K_M o Q6_K si la calidad es critica.
- **Produccion**: 1,46B no es adecuado para tareas de razonamiento complejo, agentes autonomous multi-paso largos ni codigo de produccion sin supervision; usar como capa auxiliar o prototipo.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/ggufvault/granite-4.0-h-1b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-1b
- Linea de ascendencia (base pre-entrenado): https://huggingface.co/ibm-granite/granite-4.0-h-1b-base
- Repositorio de iQuants complementario: https://huggingface.co/ggufvault/granite-4.0-h-1b-i1-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- Herramienta de conversion: https://github.com/ggml-org/llama.cpp
- Datasets de calibracion citados:
  - https://huggingface.co/datasets/teknium/OpenHermes-2.5
  - https://huggingface.co/datasets/openai/gsm8k
  - https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Branding del autor GGUFVault: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
