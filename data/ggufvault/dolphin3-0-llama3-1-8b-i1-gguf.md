# ggufvault/Dolphin3.0-Llama3.1-8B-i1-GGUF

## Resumen

Dolphin3.0-Llama3.1-8B-i1-GGUF es la distribucion cuantizada en formato GGUF del modelo Dolphin3.0-Llama3.1-8B, desarrollado por el proyecto Dolphin (dphn) sobre la base de Llama-3.1-8B de Meta y publicada por el usuario ggufvault. El modelo original esta afinado para conversacion, instrucciones, razonamiento con cadena de pensamiento y llamadas a funciones, y esta version emplea cuantizacion no lineal con iMatrix (perfiles IQ4_NL e IQ4_XS) generada con llama.cpp.

El objetivo de esta publicacion es ofrecer una variante lista para inferencia local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, reduciendo un modelo de 8.030 millones de parametros a ficheros de entre 4,94 y 5,15 GB sin perder la ventana de contexto de 131.072 tokens del modelo base. La cuantizacion aplica proteccion de tensores de salida y embeddings en Q8_0 y utiliza un corpus de calibracion hibrido con chat multi-turno, tool calling, matematicas con CoT y codigo.

Es relevante porque permite desplegar un asistente conversacional con soporte de herramientas en hardware de consumo con unos 6 GB de memoria, y porque separa las cuantizaciones IQ de las K-quants estaticas (Q4_K_M, Q5_K_M, Q6_K, Q8_0), que se publican en otro repositorio del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.277.696 (8,03 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw, 5,15 GB) e IQ4_XS (~4,25 bpw, 4,94 GB); proteccion de tensores de salida y embeddings en Q8_0 |
| Idiomas soportados | Ingles (segun etiqueta `language: en` de la model card) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | GGUF (un fichero por cuantizacion) |
| Modelo base | dphn/Dolphin3.0-Llama3.1-8B |
| Linaje upstream | meta-llama/Llama-3.1-8B |
| Plantilla de chat | ChatML con `--jinja`; tokens de parada `<|im_end|>` y `<|im_start|>` |
| Muestreo por defecto | temperature=0.6, top_p=0.9 |
| Metodo de cuantizacion | IQ con iMatrix, perfil `sota_protect`, corpus de referencia `bartowski_v6` |
| Tiempo de creacion | 2026-12-22 (actualizado 2026-12-29) |
| Tamano del repositorio | 10,1 GB |
| Descargas / likes | 2.649 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo LlamaForCausalLM con 8,03 mil millones de parametros, heredado de Llama-3.1-8B y por tanto con atencion por grupos (GQA), tokenizador de Llama 3 y ventana nativa de 131.072 tokens. No es un modelo de mezcla de expertos ni hibrido SSM: toda la capacidad se activa en cada token.

El afinado del modelo base, Dolphin3.0-Llama3.1-8B, se realizo sobre un conjunto de datos de supervision explicita que la model card enumera: OpenCoder-LLM/opc-sft-stage1 y stage2 (codigo), microsoft/orca-agentinstruct-1M-v1 (instrucciones orientadas a agentes), microsoft/orca-math-word-problems-200k (matematicas escolares), NousResearch/hermes-function-calling-v1 (llamadas a funciones) y AI-MO/NuminaMath-CoT (matematicas con cadena de pensamiento). No se documenta en la informacion disponible el numero de tokens de entrenamiento, la presencia de RLHF o DPO ni detalles de hiperparametros.

La innovacion relevante de esta publicacion es la propia cuantizacion: se usan cuantizaciones IQ no lineales con matriz de importancia (iMatrix) y proteccion en Q8_0 de las capas de embedding y de salida. El corpus de calibracion es un hibrido estratificado de bartowski_v6 que combina `Bartowski calibration_datav5.txt`, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, cubriendo chat multi-turno, tool calling, matematicas con CoT y codigo. La plantilla Jinja2 de ChatML va embebida en la clave `tokenizer.chat_template` del GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno mediante plantilla ChatML y tokens de parada propios.
- Razonamiento con cadena de pensamiento, reforzado por el uso de AI-MO/NuminaMath-CoT en el afinado.
- Generacion de codigo e instrucciones de programacion (datasets OpenCoder SFT stage1 y stage2).
- Matematicas y problemas aritmeticos de estilo escolar y de competicion (Orca Math 200k y NuminaMath-CoT).
- Soporte de tool calling / function calling, entrenado con NousResearch/hermes-function-calling-v1.
- Instrucciones orientadas a agentes y flujos de varios pasos (microsoft/orca-agentinstruct-1M-v1).
- Ventana de contexto de 131.072 tokens, util para documentos extensos y conversaciones largas.
- Capacidad multilingue: la model card declara exclusivamente el ingles.
- No se documentan capacidades de vision, audio ni un modo de razonamiento separado con etiquetas think.

## Casos de uso

- Asistente conversacional local: puede gestionar conversaciones multi-turno mediante ChatML con hasta 131.072 tokens de contexto, lo que permite mantener sesiones extensas con historial completo en un equipo domestico de 6 GB de VRAM.
- Agente con acceso a herramientas: el afinado incluye hermes-function-calling-v1, de modo que el modelo puede emitir llamadas JSON a funciones externas en un bucle de agente ejecutado con llama.cpp u Ollama.
- Generacion de codigo en local: los datasets OpenCoder SFT refuerzan la escritura y explicacion de fragmentos de codigo, adecuado para autocompletado asistido y revision en entornos sin acceso a la nube.
- Resolucion de problemas matematicos con explicacion paso a paso: NuminaMath-CoT y Orca Math 200k favorecen respuestas con derivaciones intermedias para tutoria o generacion de ejercicios resueltos.
- Asistencia documental de contexto largo: los 128K tokens permiten cargar contratos, documentacion tecnica o logs extensos y hacer preguntas sobre ellos con una sola pasada y una cuantizacion de ~5 GB.
- Copiloto de automatizacion de tareas de agente: orca-agentinstruct aporta ejemplos de instrucciones de varios pasos, util para descomponer objetivos en subtareas verificables.
- Prototipado en LM Studio, Jan u Open WebUI: los GGUF son cargables directamente por estas interfaces sin conversion adicional, lo que acelera la evaluacion interna de un asistente de chat.

## Benchmarks y rendimiento

Resultados publicados en la model card del modelo base (dphn/Dolphin3.0-Llama3.1-8B), anteriores a la cuantizacion. No se aportan mediciones de la version cuantizada IQ4.

| Metrica | Valor (%) |
|---|---:|
| Media | 24,97 |
| IFEval (0-shot) | 76,21 |
| BBH (3-shot) | 27,63 |
| MATH Lvl 5 (4-shot) | 10,50 |
| GPQA (0-shot) | 4,36 |
| MuSR (0-shot) | 8,97 |
| MMLU-PRO (5-shot) | 22,13 |

No se han publicado resultados de benchmarks de la version cuantizada ni comparativas directas frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima indicada por el autor: ~6,0 GB para IQ4_XS (4,94 GB) y ~6,2 GB para IQ4_NL (5,15 GB), incluyendo margen para la cache KV.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 3070, RTX 4060 Ti 8 GB, RTX 4070). En tarjetas de 6 GB el margen para contexto largo es muy reducido.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 o superiores permiten cargar el modelo completo y dejar espacio para cache KV de contexto extendido; A100 u H100 quedan sobredimensionadas para esta cuantizacion.
- Opciones de despliegue: llama.cpp (con soporte `--jinja`), Ollama, LM Studio, Jan y Open WebUI, segun la lista del autor. Los pesos son GGUF, por lo que no se recomienda vLLM ni TGI sin reconvertir a safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Benchmarks publicados | Notas |
|---|---|---|---|---|---|---|
| ggufvault/Dolphin3.0-Llama3.1-8B-i1-GGUF | 8,03 B | 131.072 | GGUF IQ4_NL / IQ4_XS | llama3.1 | Media 24,97 en el base (IFEval 76,21) | Cuantizacion iMatrix con proteccion Q8_0 en salida y embeddings |
| ggufvault/Dolphin3.0-Llama3.1-8B-GGUF | 8,03 B | 131.072 | GGUF K-quants (Q4_K_M, Q5_K_M, Q6_K, Q8_0) | llama3.1 | No disponible | Mismo base con cuantizacion estatica estandar; mayor tamano a bit por peso comparable |
| dphn/Dolphin3.0-Llama3.1-8B | 8,03 B | 131.072 | Safetensors (bf16/fp16) | llama3.1 | Media 24,97 (IFEval 76,21, BBH 27,63, MATH Lvl 5 10,50) | Reference en precision completa, requiere ~16 GB en bf16 |
| meta-llama/Llama-3.1-8B | 8,03 B | 131.072 | Safetensors | llama3.1 | No disponible | Modelo base pre-instruccion; sin afinado para chat, agentes ni tool calling |

## Limitaciones y advertencias

- El modelo se declara solo en ingles; el rendimiento fuera de ese idioma no esta verificado.
- Riesgo de alucinacion inherente a modelos de 8 B, especialmente en tareas de conocimiento factual y razonamiento cientifico: GPQA 4,36 % y MuSR 8,97 % son puntuaciones muy bajas y deben tenerse en cuenta antes de usarlo en dominios expertos.
- BBH 27,63 % y MMLU-PRO 22,13 % indican un razonamiento multi-paso limitado frente a modelos de mayor tamano; no es fiable como generador autonomo de soluciones sin verificacion.
- MATH Lvl 5 con 10,50 % muestra que, pese al entrenamiento con NuminaMath-CoT, las matematicas de nivel avanzado son un punto debil; el uso docente debe supervisarse.
- La licencia llama3.1 (Llama 3.1 Community License) impone condiciones y restricciones para uso comercial, requiere aceptar la politica de uso aceptable de Meta y obliga a atribuir el modelo y su linaje; conviene revisarla antes de desplegarlo en produccion.
- La cuantizacion a 4 bits introduce degradacion de calidad respecto al modelo en bf16; no hay mediciones publicadas de la perdida concreta en esta version, por lo que dentro de este repositorio el autor recomienda IQ4_NL o IQ4_XS como compromiso.
- La model card del adaptador cuantizado no documenta el proceso de entrenamiento del modelo base (tokens, RLHF/DPO), lo que limita la trazabilidad de su comportamiento.
- El repositorio no tiene likes y cuenta con 2.649 descargas en pocos dias de vida; no existe historial amplio de validacion por la comunidad.
- La ventana de 131.072 tokens es nativa del base, pero con cuantizacion de 4 bits y cache KV en memoria de 6 GB el contexto efectivo utilizable sera menor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Dolphin3.0-Llama3.1-8B-i1-GGUF
- Fichero IQ4_XS (4,94 GB): https://huggingface.co/ggufvault/Dolphin3.0-Llama3.1-8B-i1-GGUF/resolve/main/Dolphin3.0-Llama3.1-8B.i1-IQ4_XS.gguf
- Fichero IQ4_NL (5,15 GB): https://huggingface.co/ggufvault/Dolphin3.0-Llama3.1-8B-i1-GGUF/resolve/main/Dolphin3.0-Llama3.1-8B.i1-IQ4_NL.gguf
- Repositorio de K-quants estaticos: https://huggingface.co/ggufvault/Dolphin3.0-Llama3.1-8B-GGUF
- Modelo base: https://huggingface.co/dphn/Dolphin3.0-Llama3.1-8B
- Linaje upstream: https://huggingface.co/meta-llama/Llama-3.1-8B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
