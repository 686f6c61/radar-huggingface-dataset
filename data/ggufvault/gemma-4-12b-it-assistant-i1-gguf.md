# ggufvault/gemma-4-12B-it-assistant-i1-GGUF

## Resumen

`ggufvault/gemma-4-12B-it-assistant-i1-GGUF` es un repositorio de cuantizaciones GGUF en formato iMatrix (perfiles `IQ4_NL`, `IQ4_XS` e `IQ3_M`) del modelo `google/gemma-4-12B-it-assistant`, publicadas por el usuario ggufvault el 15 de diciembre de 2026. Su proposito es permitir el despliegue local del modelo base en runtimes de llama.cpp, Ollama, LM Studio, Jan y Open WebUI sin necesidad de GPU de datacenter.

Aunque la nomenclatura del repositorio indica "12B", los metadatos del Hub y la propia model card reportan 422.857.220 parametros de pesos completos, una cifra que no coincide con la designacion del nombre; esta ficha refleja ambos datos tal como aparecen, sin resolver la discrepancia. El modelo base pertenece a la familia Gemma 4 en su variante "Unified Assistant" con arquitectura `Gemma4UnifiedAssistantForCausalLM` y etiqueta `any-to-any`, lo que en la model card se traduce en evaluaciones de texto, vision y audio.

La relevancia practica de esta publicacion es que ofrece pesos cuantizados de 0,38-0,39 GB con proteccion de tensores de salida y embeddings en `Q8_0`, calibrados con un corpus hibrido de chat, tool calling, codigo y chain-of-thought, lo que reduce el requisito de memoria a aproximadamente 1 GB de RAM/VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedAssistantForCausalLM (`gemma4_unified_assistant`) |
| Parametros totales | 422.857.220 (segun metadatos del Hub y model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion del repositorio; la tabla de benchmarks del modelo base incluye evaluacion MRCR v2 a 128k |
| Tipos de cuantizacion | iMatrix no lineal: `IQ4_NL` (~4,50 bpw), `IQ4_XS` (~4,25 bpw), `IQ3_M`; proteccion de tensores de salida y embeddings en `Q8_0` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien etiquetado como `transformers` / `llama.cpp` / `ollama` / `lmstudio`) |

Datos adicionales del repositorio: tamano total del repo 1,1 GB, 5.151 descargas, 0 likes, creado el 2026-12-15 y actualizado el 2026-12-29. Defaults de generacion del modelo fuente: `temperature=1.0`, `top_p=0.95`, `top_k=64`.

## Arquitectura y entrenamiento

El modelo base es un transformer causal de la familia Gemma 4, en la variante "Unified Assistant" que la model card etiqueta como `any-to-any`, es decir, con entradas y salidas multimodales (texto, vision y audio segun las categorias de benchmarks reportadas). El repositorio no documenta el numero de capas, dimensiones de atencion, mecanismo de atencion (global/sliding window) ni detalles del entrenamiento del modelo original: no hay informacion sobre tokens de entrenamiento, composicion del dataset, ni sobre si se aplico RLHF, DPO u otra fase de alineamiento.

Lo que si documenta esta publicacion es el proceso de cuantizacion: se generaron ficheros GGUF con llama.cpp usando cuantizacion iMatrix no lineal y un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es un perfil estratificado multidominio que cubra conversacion multiturno, function/tool calling, matematicas con chain-of-thought y fragmentos de codigo. Se aplica ademas un perfil `sota_protect` para preservar tensores criticos (salida y embeddings) en `Q8_0`.

El prompt format es el turn format de Gemma 4, con tokens de parada `<turn|>` y `<eos>`:

```text
<bos><|turn>system
{system_prompt}<turn|>
<|turn>user
{prompt}<turn|>
<|turn>model
```

## Capacidades

- Generacion de texto en formato conversacional multiturno con roles system/user/model.
- Razonamiento y matematicas: el modelo base reporta resultados en AIME 2026 sin herramientas (77,5% en la variante 12B Unified) y en BigBench Extra Hard (53,0%).
- Generacion y resolucion de codigo: LiveCodeBench v6 (72,0%) y Codeforces ELO 1659 en la variante 12B Unified.
- Tool calling y function calling: inferido de la evaluacion Tau2 (69,0% de media en la variante 12B Unified) y del corpus de calibracion con ejemplos de herramientas.
- Capacidades de agente y razonamiento multi-paso, evaluadas parcialmente mediante Tau2.
- Capacidades multimodales declaradas por la etiqueta `any-to-any` y las secciones de vision y audio de la tabla de benchmarks del modelo base (MMMU Pro 69,1%, MATH-Vision 79,7%, OmniDocBench 1,5 con 0,164 de distancia de edicion, CoVoST 38,5 y FLEURS 0,069).
- Contexto largo: MRCR v2 con 8 needles a 128k reporta 43,4% en la variante 12B Unified.
- Multilingue: el modelo base reporta MMMLU de 83,4% en la variante 12B Unified; la lista concreta de idiomas no esta disponible.
- Modo de razonamiento: la comparativa del modelo base incluye explicitamente una columna "Gemma 3 27B (no think)", lo que sugiere que la familia Gemma 4 soporta un modo de pensamiento; la model card no detalla su funcionamiento ni las etiquetas think concretas.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo: con pesos `IQ4_XS` de 0,38 GB y ~1 GB de RAM/VRAM, el modelo puede ejecutarse en portatiles sin GPU dedicada mediante llama.cpp u Ollama, gestionando conversaciones multiturno con el turn format de Gemma 4.
- Generacion de codigo en entornos sin conexion: el modelo base obtiene 72,0% en LiveCodeBench v6 y el corpus de calibracion incluye instrucciones de codigo Python, por lo que es adecuado para autocompletado y generacion de scripts en IDE locales integrados via LM Studio o extensiones de llama.cpp.
- Automatizacion de agentes con tool calling: la puntuacion Tau2 de 69,0% en la variante 12B Unified indica capacidad para seguir instrucciones de herramientas; la cuantizacion iMatrix con proteccion de tensores `Q8_0` preserva mejor las capas de salida que una cuantizacion K-quant estandar del mismo tamano.
- Procesamiento de documentos y OCR en local: el modelo base reporta 0,164 de distancia de edicion en OmniDocBench 1,5 y 69,1% en MMMU Pro, lo que permite extraccion de texto y comprension de documentos escaneados siempre que el runtime GGUF utilizado soporte el proyector multimodal correspondiente.
- Clasificacion y analisis de audio en dispositivo: el modelo base reporta 38,5 en CoVoST y 0,069 en FLEURS (menor es mejor) para la variante 12B Unified, util para transcripcion y traduccion de voz en local si el runtime expone la modalidad de audio.
- Resolucion de problemas matematicos paso a paso: con 77,5% en AIME 2026 sin herramientas y calibracion sobre GSM8K, el modelo es adecuado para tutoria o generacion de cadenas de razonamiento verificables en entornos educativos offline.
- Prototipado rapido y evaluacion de pipelines: el tamano reducido del repo (1,1 GB) y las tres variantes de cuantizacion permiten comparar calidad frente a memoria en un mismo equipo antes de escalar a modelos mayores de la familia Gemma 4 (26B A4B o 31B).

## Benchmarks y rendimiento

Los datos siguientes estan copiados en la model card del repositorio desde `google/gemma-4-12B-it-assistant` y corresponden al modelo base antes de la cuantizacion; no son mediciones de los ficheros GGUF.

| Benchmark | Gemma 4 12B Unified | Gemma 4 26B A4B | Gemma 4 31B | Gemma 3 27B (no think) |
|---|---|---|---|---|
| MMLU Pro | 77,2% | 82,6% | 85,2% | 67,6% |
| AIME 2026 no tools | 77,5% | 88,3% | 89,2% | 20,8% |
| LiveCodeBench v6 | 72,0% | 77,1% | 80,0% | 29,1% |
| Codeforces ELO | 1659 | 1718 | 2150 | 110 |
| GPQA Diamond | 78,8% | 82,3% | 84,3% | 42,4% |
| Tau2 (media de 3) | 69,0% | 68,2% | 76,9% | 16,2% |
| HLE no tools | 5,2% | 8,7% | 19,5% | - |
| HLE with search | - | 17,2% | 26,5% | - |
| BigBench Extra Hard | 53,0% | 64,8% | 74,4% | 19,3% |
| MMMLU | 83,4% | 86,3% | 88,4% | 70,7% |
| MMMU Pro (vision) | 69,1% | 73,8% | 76,9% | 49,7% |
| OmniDocBench 1.5 (menor es mejor) | 0,164 | 0,149 | 0,131 | 0,365 |
| MATH-Vision | 79,7% | 82,4% | 85,6% | 46,0% |
| MedXPertQA MM | 48,7% | 58,1% | 61,3% | - |
| CoVoST (audio) | 38,5 | - | - | - |
| FLEURS (menor es mejor) | 0,069 | - | - | - |
| MRCR v2 8 needle 128k | 43,4% | 44,1% | 66,4% | 13,5% |

No se han publicado en la informacion disponible mediciones de perplejidad ni de calidad especificas de los ficheros `IQ4_NL`, `IQ4_XS` e `IQ3_M` frente a los pesos originales.

## Requisitos de hardware

- VRAM/RAM minima segun la model card: ~1,0 GB para `IQ4_NL` (0,39 GB en disco) y ~1,0 GB para `IQ4_XS` (0,38 GB en disco); la variante `IQ3_M` aparece en la tabla de ficheros pero su tamano y requisito de memoria no constan en el texto disponible.
- Cabe en cualquier GPU consumer actual (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB) con margen amplio, y tambien en CPU con 2-4 GB de RAM libre.
- La variante `IQ4_XS` se recomienda en la model card como mejor equilibrio entre precision, velocidad y memoria; `IQ4_NL` se indica como recomendada tambien y superior a `Q4_K_S` en tamano similar.
- Opciones de despliegue documentadas: llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Los K-quants estandar (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) se publican en un repositorio separado: `ggufvault/gemma-4-12B-it-assistant-GGUF`.
- Latencia y throughput estimados: no disponibles.
- Nota: las modalidades de vision y audio dependen de que el runtime GGUF empleado soporte los proyectores multimodales del modelo base; la model card no detalla ficheros de proyector en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ggufvault/gemma-4-12B-it-assistant-i1-GGUF` (esta ficha) | 422,9 M reportados (nombre "12B") | no disponible (evaluado a 128k en el base) | MMLU Pro 77,2%, LiveCodeBench v6 72,0%, Tau2 69,0% (base) | apache-2.0 | GGUF iMatrix en HF |
| `ggufvault/gemma-4-12B-it-assistant-GGUF` | mismos pesos base | no disponible | mismos datos del base | apache-2.0 | GGUF K-quant en HF |
| Gemma 4 26B A4B | 26B con 4B activos (MoE) | no disponible | MMLU Pro 82,6%, LiveCodeBench v6 77,1%, Tau2 68,2% | no disponible en esta informacion | familia Gemma 4 |
| Gemma 4 31B | 31B | no disponible | MMLU Pro 85,2%, LiveCodeBench v6 80,0%, Tau2 76,9% | no disponible en esta informacion | familia Gemma 4 |
| Gemma 3 27B (no think) | 27B | no disponible | MMLU Pro 67,6%, LiveCodeBench v6 29,1%, MRCR 128k 13,5% | no disponible en esta informacion | generacion anterior |

## Limitaciones y advertencias

- Discrepancia de parametros: el nombre del repositorio indica "12B", pero los metadatos del Hub y la model card reportan 422.857.220 parametros de pesos completos. Debe verificarse el modelo base antes de asumir capacidad o requisitos de memoria en produccion.
- La model card no documenta sesgos conocidos, composicion del dataset de entrenamiento ni filtros de seguridad del modelo original.
- Riesgo de alulcinacion no cuantificado: los benchmarks de razonamiento como HLE no tools son bajos en el base (5,2% en 12B Unified), lo que sugiere limites en conocimiento enciclopedico profundo; no hay datos de tasas de alucinacion.
- La cuantizacion introduce perdida de precision adicional; la model card no publica perplejidad ni degradacion medida de `IQ3_M` respecto a `IQ4_XS` o `Q4_K_M`.
- La licencia declarada en este repositorio es apache-2.0, pero la licencia original del modelo base no aparece en la informacion disponible; debe comprobarse en `google/gemma-4-12B-it-assistant` antes de uso comercial en produccion.
- Idiomas soportados: no disponibles. Aunque el base reporta 83,4% en MMMLU, no se garantiza cobertura de castellano ni de lenguas minoritarias.
- Contexto maximo: no disponible a nivel de repositorio; el dato de 128k proviene de una evaluacion del base y puede variar segun la configuracion de `n_ctx` en el runtime.
- Las capacidades de vision y audio (`any-to-any`) no se garantizan en esta distribucion GGUF si el runtime no carga los proyectores correspondientes.
- El nombre de fichero distingue variantes (`i1-IQ4_NL`, `i1-IQ4_XS`, `i1-IQ3_M`); no existen en este repo versiones K-quant, que estan en otro repositorio del mismo autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-assistant
- Repositorio de K-quants del mismo autor: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Fichero recomendado (IQ4_XS): https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-i1-GGUF/resolve/main/gemma-4-12B-it-assistant.i1-IQ4_XS.gguf
- Fichero IQ4_NL: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-i1-GGUF/resolve/main/gemma-4-12B-it-assistant.i1-IQ4_NL.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
