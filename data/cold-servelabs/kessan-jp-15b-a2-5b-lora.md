# Cold-ServeLabs/Kessan-JP-15B-A2.5B-LoRA

## Resumen

Kessan-15B-A2.5B (決算) es un adaptador LoRA desarrollado por Cold-Serve Labs sobre el modelo base openbmb/MiniCPM5-15B-A2.5B, una arquitectura MoE de 15B parametros totales con 2,5B activos por token. El adaptador esta especializado en la lectura de informes financieros corporativos japoneses (有価証券報告書, presentados via EDINET) y en analisis fundamental de acciones: cribado de valor, calculo de NCAV net-net, rendimiento de flujo de caja libre y modelos DCF a cinco anos. El repositorio pesa 0,1 GB y contiene unicamente los pesos del adaptador (8,6 millones de parametros entrenables en formato safetensors), no el modelo completo.

El modelo resuelve cuatro problemas concretos que el modelo base presenta en este dominio: fuga de caracteres chinos simplificados en la prosa financiera japonesa (40,0% de los informes en EDINET-Bench), bucles de razonamiento excesivamente largos (794-1.092 tokens de media, con timeouts en el 32,5% de los informes de prevision de resultados), invencion de cifras de mercado (PER, PBR, precios objetivo DCF) cuando no se le proporcionan, y dificultad para manejar cifras contables en yenes de hasta 14 digitos de forma auditable. Para ello, el autor incluye un kit de herramientas Python sin dependencias (tools/kessan_mcp_tools.py) con funciones de calculo deterministico (calc_edinet_metrics, calc_dcf_5y, run_python_math, fetch_jp_quote, read_ir_pdf, parse_minicpm5_tool_calls) que el modelo invoca mediante tool calling nativo en XML.

Su relevancia actual radica en que demuestra un patron de despliegue local especializado: un adaptador de 16,48 MB en GGUF o 33 MB en PEFT sobre un MoE de 2,5B activos permite ejecutar analisis financiero japones en una GPU de consumo de 12-16 GB (RTX 4070/4080/5070) o en un portatil con memoria unificada de 16 GB o mas, con velocidades de decodificacion medidas de 83-90 tok/s y prefill de hasta 1.585 tok/s en una iGPU AMD Radeon 8060S. El modelo base conserva su ventana de contexto nativa de 524K tokens, aunque las mediciones locales del autor se realizaron a 4.096-8.192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer, modelo base MiniCPM5-15B-A2.5B |
| Parametros totales | 15B en el modelo base; 8.626.176 parametros entrenables en el adaptador LoRA |
| Parametros activos | 2,5B por token (modelo base) |
| Longitud de contexto | 524K tokens nativos en el modelo base; benchmarks locales medidos a 4.096-8.192 tokens |
| Tipos de cuantizacion | GGUF Q3_K_M a Q8_0 (5 cuantizaciones publicadas en el repo hermano); PEFT en precision original |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF en repositorio separado |
| Tamano del adaptador | 16,48 MB (GGUF) / 33 MB (PEFT) |
| Libreria | peft |
| Modelo base | openbmb/MiniCPM5-15B-A2.5B |
| Tag de pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MiniCPM5-15B-A2.5B, un modelo de arquitectura Mixture of Experts con 15B parametros totales y 2,5B activos por token, que conserva intactos todos los expertos enrutados y los embeddings tras la aplicacion del LoRA. El adaptador modifica unicamente un subconjunto de pesos (8,6 millones de parametros entrenables), lo que explica su tamano reducido (16,48 MB en GGUF, 33 MB en PEFT) y permite distribuir la especializacion sin duplicar el modelo base. El modelo base incorpora tool calling nativo mediante etiquetas XML de funcion, capacidad que el adaptador preserva segun el autor (6/6 llamadas nativas correctas).

El entrenamiento se realizo mediante SFT (supervised fine-tuning) sobre un dataset propio denominado Kessan-EDINET-Quant-SFT, publicado de forma abierta y compuesto por 1.060 filas. La model card no detalla el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; estos datos figuran como no disponibles. La innovacion tecnica principal no reside en el entrenamiento sino en el diseno del sistema: el adaptador se concibe para operar conjuntamente con un kit de herramientas Python deterministas que realizan los calculos aritmeticos exactos (conversiones de yenes, ratios de valoracion, DCF a cinco anos), delegando en el modelo unicamente la comprension del documento y la orquestacion de llamadas. El autor reporta que esta combinacion eleva el rendimiento en tareas duras de valoracion EDINET del 45,9% al 73,0% en modo estricto y al 78,4% en matematica exacta, con cero errores de ejecucion de herramientas.

## Capacidades

- Lectura y resumen de informes anuales de valores japoneses (有価証券報告書) presentados via EDINET, incluyendo tablas de cifras en millones de yenes (百万円).
- Analisis fundamental de acciones: cribado de valor profundo, calculo de NCAV net-net, rendimiento de flujo de caja libre y modelos DCF a cinco anos.
- Tool calling nativo mediante etiquetas XML de funcion, con invocacion de herramientas MCP incluidas (calc_edinet_metrics, calc_dcf_5y, run_python_math, fetch_jp_quote, read_ir_pdf, parse_minicpm5_tool_calls).
- Razonamiento multi-paso orientado a agentes de investigacion financiera, con sesiones extendidas gracias al contexto nativo de 524K tokens del modelo base.
- Generacion de prosa financiera en japones limpio, sin fuga de caracteres chinos simplificados (0/50 fugas en JFinQA segun el autor).
- Capacidades bilingues japones-ingles para lectura de documentos y generacion de analisis.
- Comprension de documentos PDF de relaciones con inversores mediante la herramienta read_ir_pdf.
- Ejecucion de calculo aritmetico exacto de hasta 14 digitos mediante run_python_math, evitando errores de computo en prosa.

## Casos de uso

- Analisis de informes anuales EDINET: el modelo lee el PDF completo del informe de valores, extrae las partidas contables y genera un resumen estructurado en japones, apoyandose en el contexto de 524K tokens del modelo base para documentos de varios ejercicios y en las herramientas de calculo para las conversiones exactas de yenes.
- Cribado de acciones de valor profundo: se le proporcionan los datos de balance de varias companias y el modelo aplica los ratios de valoracion (PER, PBR, NCAV, FCF yield) invocando calc_edinet_metrics, generando una lista priorizada de candidatos con las cifras auditables.
- Valoracion DCF a cinco anos: el modelo extrae los flujos de caja historicos del informe, aplica supuestos de crecimiento y descuento y ejecuta calc_dcf_5y para obtener el valor intrínseco, con cada cifra trazable a la herramienta que la produjo.
- Asistente de investigacion para analistas de renta variable japonesa: sesiones multi-turno donde el modelo mantiene el contexto de varias empresas y ejercicios, consulta cotizaciones via fetch_jp_quote y responde preguntas de seguimiento sobre la evolucion de los fundamentales.
- Generacion de informes de analisis internos: el modelo redacta en japones profesional el comentario de resultados y la tesis de inversion a partir de los datos extraidos, eliminando la fuga de caracteres chinos que el modelo base produce en el 40% de los informes.
- Automatizacion de pipelines de extraccion financiera: integrado como paso de comprension documental en un flujo que procesa lotes de informes EDINET, con las herramientas deterministas como paso de calculo posterior y validacion, reduciendo el tiempo de revision manual por informe.
- Despliegue en entorno local con requisitos de privacidad: al caber en una GPU de consumo de 12-16 GB con cuantizacion Q4_K_M (8,5 GiB mas 16,48 MB del adaptador), permite procesar informes confidenciales sin enviar datos a APIs externas y con coste marginal cero por token.

## Benchmarks y rendimiento

Los datos disponibles provienen de las mediciones del autor en la model card. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Benchmark / tarea | Modelo base | Kessan + herramientas | Notas |
|---|---|---|---|
| Fuga de caracteres chinos en EDINET-Bench | 40,0% de informes | 0/50 en JFinQA | Prosa japonesa limpia |
| Prevision de resultados EDINET-Bench (timeouts) | 32,5% | no disponible | Bucles de razonamiento largos en el base |
| JFinQA (tablas 百万円) | no disponible | 88,0% | Modo standalone |
| Tareas duras de valoracion EDINET (37 tareas), estricto | no disponible | 73,0% (desde 45,9% sin herramientas) | Con herramientas MCP |
| Tareas duras de valoracion EDINET, matematica exacta | no disponible | 78,4% | Con herramientas MCP |
| DCF a cinco anos | no disponible | 100,0% (5/5) | Desde 0,0% sin herramientas |
| NCAV en ingles | no disponible | 100,0% (5/5) | Desde 80% sin herramientas |
| Tool calling nativo | 6/6 | 6/6 preservado | Etiquetas XML de funcion |
| Invocacion de herramientas en 37 tareas de valoracion | no disponible | 34 invocaciones, 0 errores | Con herramientas MCP |
| Decodificacion (tok/s) | no disponible | 83-90 tok/s | iGPU AMD Radeon 8060S, Vulkan llama.cpp |
| Prefill (tok/s) | no disponible | hasta 1.585 tok/s | iGPU AMD Radeon 8060S, Vulkan llama.cpp |

## Requisitos de hardware

- VRAM estimada: aproximadamente 11,5 GiB en total a contexto de 8K con cuantizacion Q4_K_M (8,5 GiB del modelo base mas 16,48 MB del adaptador LoRA).
- GPU de consumo compatibles: RTX 4070, RTX 4080 y RTX 5070 (12-16 GB de VRAM) segun el autor; portatiles con memoria unificada de 16 GB o mas (Apple Silicon, AMD Strix Halo).
- GPU de datacenter: no especificadas en la informacion disponible; el modelo base de 15B con 2,5B activos cabe en A100, H100 y L40S con amplio margen, aunque el autor no publica mediciones en estas plataformas.
- Despliegue: llama.cpp con backend Vulkan (medido por el autor), GGUF compatible con Ollama y otras herramientas basadas en llama.cpp; el adaptador PEFT requiere transformers con peft sobre el modelo base. vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: 83-90 tok/s de decodificacion y hasta 1.585 tok/s de prefill medidos en iGPU AMD Radeon 8060S con Vulkan llama.cpp; no se publican mediciones en GPU dedicadas.
- Almacenamiento: el repositorio del adaptador ocupa 0,1 GB; el modelo base cuantizado Q4_K_M ocupa 8,5 GiB y debe descargarse por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kessan-15B-A2.5B (este) | 15B totales / 2,5B activos + LoRA 8,6M | 524K (base) | Finanzas japonesas EDINET y analisis fundamental | Apache 2.0 | Hugging Face, GGUF y PEFT |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos | 524K | Proposito general, tool calling XML | no disponible en la informacion | Hugging Face |
| Kessan-Tax-15B-A2.5B | 15B totales / 2,5B activos + LoRA | 524K (base) | Declaracion de renta personal japonesa (確定申告) | Apache 2.0 | Hugging Face, GGUF y LoRA |
| Modelos financieros japoneses de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al ecosistema del propio autor y al modelo base, ya que la informacion proporcionada no incluye datos de modelos de terceros especializados en finanzas japonesas con los que contrastar parametros, contexto o rendimiento. El modelo hermano Kessan-Tax comparte arquitectura y modelo base, diferenciandose unicamente en el dominio (fiscalidad personal frente a informes corporativos).

## Limitaciones y advertencias

- El adaptador no incluye los pesos del modelo base: requiere descargar openbmb/MiniCPM5-15B-A2.5B por separado y aplicar el LoRA, lo que anade complejidad al despliegue frente a un modelo completo.
- El rendimiento reportado depende criticamente de adjuntar el kit de herramientas MCP; sin ellas, el autor mide caidas notables (por ejemplo, DCF a cinco anos del 100% al 0% y valoracion estricta del 73,0% al 45,9%).
- Los benchmarks del autor se realizaron a contexto de 4.096-8.192 tokens, muy por debajo de los 524K nativos del modelo base; el rendimiento en contextos largos no esta verificado en la informacion disponible.
- No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones con modelos de terceros; las cifras disponibles son mediciones internas del autor y deben interpretarse con cautela.
- Los idiomas soportados son unicamente japones e ingles; el modelo no esta disenado para castellano ni otras lenguas.
- Riesgo de alucinacion en cifras de mercado: el autor documenta que el modelo base inventa PER, PBR y precios objetivo DCF cuando no dispone de datos, problema que el adaptador mitiga pero que exige validacion de toda cifra monetaria en produccion.
- El dataset de entrenamiento (1.060 filas) es reducido y de dominio muy acotado; el comportamiento fuera de informes EDINET y analisis fundamental japones no esta caracterizado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia que debe verificarse por separado (no disponible en la informacion proporcionada).
- El modelo no debe usarse como asesor financiero autonomo: las decisiones de inversion requieren supervision humana y validacion de los calculos, aunque estos se ejecuten con herramientas deterministas.
- El repositorio tiene 81 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria practicamente inexistente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Cold-ServeLabs/Kessan-JP-15B-A2.5B-LoRA
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GGUFs cuantizados del modelo Kessan: https://huggingface.co/Cold-ServeLabs/Kessan-15B-A2.5B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Cold-ServeLabs/Kessan-EDINET-Quant-SFT
- Coleccion Kessan: https://huggingface.co/collections/Cold-ServeLabs/kessan-6b12f752aebd9f0def6d16bd
- Modelo hermano de fiscalidad personal (GGUF): https://huggingface.co/Cold-ServeLabs/Kessan-Tax-15B-A2.5B-GGUF
- Modelo hermano de fiscalidad personal (LoRA): https://huggingface.co/Cold-ServeLabs/Kessan-Tax-LoRA
- Sitio del autor: https://coldservelabs.com
- GitHub del autor: https://github.com/Cold-Serve-Labs
- X del autor: https://x.com/Coldservelabs
- Apoyo al proyecto: https://ko-fi.com/coldservelabs
