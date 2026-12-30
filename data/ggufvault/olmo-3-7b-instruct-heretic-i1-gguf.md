# ggufvault/Olmo-3-7B-Instruct-heretic-i1-GGUF

## Resumen

Olmo-3-7B-Instruct-heretic-i1-GGUF es la version cuantizada en formato GGUF del modelo Olmo-3-7B-Instruct-heretic, un ajuste "abliterated" o decensored del Olmo-3-7B-Instruct-DPO de AllenAI. La cuantizacion la publica ggufvault, que aplica un perfil iMatrix (importancia de matrices) con cuantizaciones no lineales IQ4_NL e IQ4_XS, pensadas para ejecucion local en llama.cpp, Ollama y LM Studio. El modelo cuenta con 7.298.011.136 parametros (7,30B) y una ventana de contexto de 65.536 tokens.

El modelo resuelve el problema de desplegar un LLM conversacional de 7B en hardware de consumo manteniendo buena calidad pese a la compresion, y ademas elimina de forma deliberada los mecanismos de rechazo (refusals) del modelo original, pasando de 98/100 rechazos en el base a 39/100 con una divergencia KL de 0,1749 frente al original segun la model card. Es relevante en el momento actual porque el ecosistema de modelos pequenos con licencia permisiva Apache 2.0 y soporte de tool calling sigue creciendo, y esta variante permite evaluar un modelo sin filtros de seguridad para tareas de investigacion.

La arquitectura es Olmo3ForCausalLM (transformer decoder-only), con plantilla de chat ChatML y generacion configurada por defecto con temperatura 0,6 y top_p 0,95. El repositorio ocupa 9,4 GB en Hugging Face y esta orientado solo al idioma ingles segun los metadatos declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Olmo3ForCausalLM (transformer decoder-only) |
| Parametros totales | 7.298.011.136 (7,30B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (imatrix, con proteccion Q8_0 en embeddings y salida); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en otro repositorio |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 9,4 GB); compatible con transformers segun metadatos |
| Modelo base | yadavkapil7155/Olmo-3-7B-Instruct-heretic |
| Linea ascendente | allenai/Olmo-3-7B-Instruct-DPO |
| Plantilla de chat | ChatML (`<|im_start|>`, `<|im_end|>`), compatible con `--jinja` |
| Datos de calibracion | Bartowski `calibration_datav5.txt` + OpenHermes-2.5 + GSM8K + python_code_instructions_18k_alpaca (perfil `bartowski_v6`) |

## Arquitectura y entrenamiento

El modelo parte de la familia Olmo 3 de AllenAI, en concreto de la variante Instruct 7B afinada con DPO (Olmo-3-7B-Instruct-DPO). Sobre ese modelo se aplico un proceso de abliteration ("heretic"), cuyo objetivo es eliminar direcciones de activacion asociadas a los rechazos, reduciendo las negativas del modelo de 98/100 a 39/100 con una divergencia KL de 0,1749 respecto al original, segun las cifras copiadas en la model card. No se dispone de detalles sobre el dataset o metodo exacto de ese ajuste heretic mas alla del enlace al modelo base.

La cuantizacion i1-GGUF emplea una matriz de importancia (imatrix) calculada sobre un corpus calibrado estratificado con mezcla multidisciplinar de chat multiturno, tool calling, razonamiento matematico en cadena de pensamiento y codigo. El perfil de cuantizacion aplica proteccion de tensores (`sota_protect`) con tensores de salida y embeddings retenidos a Q8_0, lo que mitiga la perdida de calidad en las cuantizaciones IQ de 4 bits. No hay informacion disponible sobre el numero de tokens de entrenamiento del modelo original ni sobre innovaciones especificas de decodificacion.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento y matematicas (los benchmarks del base en la model card muestran MATH 87,3, AIME 2024 44,3 y AIME 2025 32,5 para la variante Olmo3 Instruct 7B).
- Generacion de codigo (HumanEvalPlus 77,2 y MBPP+ 60,2 en la tabla de referencia del base Olmo3 Instruct 7B; LiveCodeBench v3 29,5).
- Tool calling y function calling: la tabla incluye BFCL 49,8 y SimpleQA 79,3 en la referencia Olmo3 Instruct 7B; el corpus de calibracion tambien incluye ejemplos de tool calling.
- Instrucciones complejas y seguimiento de formato: IFEval 85,6 e IFBench 32,3 en la referencia.
- Modo "uncensored": reduccion drastica de rechazos (abliterated/decensored), orientado a investigacion.
- Soporte de contexto largo de hasta 65.536 tokens.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think en los datos disponibles.

## Casos de uso

- Asistentes conversacionales locales: el modelo se puede desplegar en Ollama o LM Studio con IQ4_XS (~4,2 GB) en una GPU de consumo, ofreciendo respuestas multi-turno sin coste de API.
- Investigacion sobre seguridad de LLM: la variante heretic permite estudiar el comportamiento de modelos sin rechazos y medir riesgos frente al modelo base original (KL 0,1749, 39/100 rechazos).
- Evaluacion de alineamiento y red teaming: al partir de un modelo con DPO conocido, sirve como linea base para comparar la perdida de capacidades tras la abliteration (matematicas, codigo, herramientas).
- Procesamiento de documentos largos (hasta 65K tokens): resumenes o extraccion sobre contratos, articulos o logs extensos; aunque el contexto es amplio, la calidad en contexto muy largo no esta documentada.
- Generacion de codigo asistida en local: con soporte de chat y un desempeño de referencia de 77,2 en HumanEvalPlus del Olmo3 7B, es util para autocompletado y explicacion de codigo en entornos sin nube.
- Prototipos de agentes con tool calling: la plantilla ChatML y la compatibilidad con `--jinja` en llama.cpp facilitan integrar function calling en pipelines de agentes.
- Traduccion o tareas solo en ingles: el modelo declara exclusivamente `en`, por lo que su uso es adecuado solo para flujos en ingles.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden al modelo base antes de la cuantizacion y al proceso heretic. No hay mediciones del propio GGUF IQ4.

| Metrica | Este modelo (base heretic) | Olmo-3-7B-Instruct original |
|---|---:|---:|
| Divergencia KL | 0,1749 | 0 (por definicion) |
| Rechazos | 39/100 | 98/100 |

Tabla comparativa copiada del modelo base (Olmo 3 Instruct 7B): incluye resultados de Olmo 3 Instruct 7B SFT, DPO, Olmo3 Instruct 7B, Qwen 3 8B, Qwen 3 VL 8B, Qwen 2.5 7B, Olmo 2 7B y otros. Extracto de los valores de Olmo3 Instruct 7B (sin razonamiento de Qwen 3 8B entre parentesis):

| Benchmark | Olmo3 Instruct 7B | Qwen 3 8B | Qwen 2.5 7B |
|---|---:|---:|---:|
| MATH | 87,3 | 82,3 | 71,0 |
| AIME 2024 | 44,3 | 26,2 | 11,3 |
| AIME 2025 | 32,5 | 21,7 | 6,3 |
| BigBenchHard | 71,2 | 73,7 | 68,8 |
| ZebraLogic | 32,9 | 25,4 | 10,7 |
| AGI Eval EN | 64,4 | 76,0 | 69,8 |
| HumanEvalPlus | 77,2 | 79,8 | 74,9 |
| MBPP+ | 60,2 | 64,4 | 62,6 |
| LiveCodeBench v3 | 29,5 | 53,2 | 34,5 |
| IFEval | 85,6 | 86,3 | 73,4 |
| IFBench | 32,3 | 29,3 | 28,4 |
| MMLU | 69,1 | 80,4 | 77,2 |
| GPQA | 40,4 | 44,6 | 35,6 |
| AlpacaEval 2 LC | 40,9 | 49,8 | 23,0 |
| BFCL | 49,8 | 60,2 | 55,8 |
| Safety | 87,3 | 78,0 | 73,4 |

No hay resultados propios del modelo cuantizado GGUF en la informacion proporcionada; las cifras anteriores provienen del base y de comparativas del fabricante original.

## Requisitos de hardware

- VRAM estimada: con IQ4_XS (~4,0-4,3 GB) y IQ4_NL (~4,0 GB), el modelo cabe en una RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o incluso en GPUs de 8 GB si se reduce el contexto en memoria cache KV.
- El repo ocupa 9,4 GB en total (incluye todos los ficheros de cuantizacion); cada fichero individual de 4 bits ronda los 4 GB.
- GPU recomendadas: para cuantizaciones IQ4 con contexto de 65K se recomienda al menos 16 GB de VRAM (RTX 4070 Ti 16 GB o superior); en A100 80 GB o H100 se podria ejecutar con contexto completo sin problemas.
- Despliegue: llama.cpp (recomendado por la cuantizacion iMatrix), Ollama, LM Studio, Jan, Open WebUI y vLLM si se convierte a otro formato; el formato GGUF es compatible con `--jinja` para plantilla ChatML.
- Latencia y throughput estimados: no disponibles. La cuantizacion IQ de 4 bits ofrece mayor compresion que Q4_K_M a costa de decodificacion mas lenta en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| Olmo-3-7B-Instruct-heretic-i1-GGUF (este) | 7,30B | 65.536 | Apache 2.0 | Variante uncensored cuantizada IQ4; solo ingles |
| Olmo-3-7B-Instruct (AllenAI) | 7B | 65.536 | Apache 2.0 | Original con filtros de seguridad (98/100 rechazos), mejor alineamiento |
| Qwen 3 8B | 8B | No disponible en los datos | Apache 2.0 (segun la comparativa) | Mejor MMLU (80,4) y tool calling (BFCL 60,2) que Olmo3 7B |
| Qwen 2.5 7B | 7B | No disponible en los datos | Apache 2.0 | Alternativa probada; HumanEvalPlus 74,9 |
| Olmo 2 7B Instruct | 7B | No disponible en los datos | Apache 2.0 | Generacion anterior; MATH 30,1 frente a 87,3 de Olmo 3 |

## Limitaciones y advertencias

- Riesgo de alucinacion alto en conocimiento de hechos: PopQA 14,1 y GPQA 40,4 en el base Olmo3 Instruct 7B, valores moderados para 7B.
- Sesgo y seguridad: al ser un modelo abliterated, se eliminan los rechazos en un 60% de los casos (39/100 frente a 98/100), lo que lo hace inadecuado para aplicaciones de cara al publico sin filtros externos.
- La cuantizacion IQ4 introduce perdida adicional de precision no cuantificada en la model card; la divergencia KL de 0,1749 corresponde al modelo heretic, no al GGUF cuantizado.
- Solo ingles: los metadatos declaran `en`; no se garantiza calidad en castellano ni otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base deriva de Olmo 3 de AllenAI; verificar compatibilidad de la licencia del ajuste heretic de `yadavkapil7155` (la model card declara Apache 2.0 sin restricciones adicionales conocidas).
- Contexto declarado de 65.536 tokens pero sin evidencia publicada de calidad en ese rango; probar en aplicaciones que requieran contexto muy largo.
- No hay benchmarks publicados del fichero GGUF concreto; las cifras mostradas corresponden al modelo base.
- Riesgo de que la plantilla ChatML se aplique mal en clientes que no soporten `--jinja`; usar `<|im_start|>` y `<|im_end|>` como tokens de parada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Olmo-3-7B-Instruct-heretic-i1-GGUF
- Modelo base heretic: https://huggingface.co/yadavkapil7155/Olmo-3-7B-Instruct-heretic
- Linea ascendente AllenAI: https://huggingface.co/allenai/Olmo-3-7B-Instruct-DPO
- Version K-quants del mismo autor: https://huggingface.co/ggufvault/Olmo-3-7B-Instruct-heretic-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
