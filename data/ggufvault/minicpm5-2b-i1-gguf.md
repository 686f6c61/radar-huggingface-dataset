# ggufvault/MiniCPM5-2B-i1-GGUF

## Resumen
MiniCPM5-2B-i1-GGUF es la version cuantizada en formato GGUF de MiniCPM5-2B, un modelo de lenguaje de 2,52 mil millones de parametros desarrollado por OpenBMB. Esta publicacion corre a cargo de ggufvault y emplea cuantizaciones no lineales de la familia IQ (IQ4_NL, IQ4_XS, IQ3_M) generadas con llama.cpp e iMatrix, pensadas para ejecucion local en hardware modesto.

El modelo base sigue la arquitectura LlamaForCausalLM y ofrece una ventana de contexto de 131.072 tokens, lo que lo sitúa en la categoria de modelos pequenos de contexto largo. Esta orientado a despliegue on-device y edge, con soporte explicito de tool calling, conversacion multi-turno y un chat template ChatML compatible con Qwen.

Su relevancia actual radica en la combinacion de tamano reducido (2,52B), contexto muy amplio (128K), licencia Apache 2.0 y disponibilidad en GGUF para Ollama, llama.cpp y LM Studio, lo que permite desplegar agentes conversacionales con llamadas a herramientas en equipos sin GPU dedicada o con GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 2.516.756.480 (~2,52B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (esta publicacion); Q8_0, Q6_K, Q5_K_M, Q4_K_M en el repo hermano ggufvault/MiniCPM5-2B-GGUF |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con transformador compatible) |

Datos adicionales: chat template ChatML (Qwen / Thinking-Ready) de 5.434 caracteres, con soporte de etiquetas think y `--jinja`. Valores por defecto de generacion: `temperature=1.0`, `top_p=0.95`. EOS/stop tokens: `<|im_start|>` y `<|im_end|>`. Tamano del repositorio: 4,8 GB.

## Arquitectura y entrenamiento
MiniCPM5-2B es un transformer decoder-only de 2,52B parametros, sin mezcla de expertos, basado en la implementacion LlamaForCausalLM. El contexto de 131.072 tokens y el chat template con etiquetas think sugieren un entrenamiento orientado a razonamiento explicito y a interaccion multi-turno con herramientas. Los metadatos de la model card mencionan ganancias de "RL + OPD" en las figuras del modelo base, lo que apunta a un post-entrenamiento con refuerzo, aunque los detalles concretos del proceso no estan disponibles en la informacion proporcionada.

Los datasets declarados para el modelo base son openbmb/Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code y UltraData-SFT-2605, lo que cubre corpus web de idiomas en/zh, matematicas, codigo y ajuste supervisado. El numero exacto de tokens de entrenamiento no esta disponible.

Las cuantizaciones de esta publicacion usan iMatrix con proteccion de tensores de salida y embeddings en Q8_0, calibradas sobre un corpus hibrido `bartowski_v6` que combina chat multi-turno, tool calling, matematicas tipo CoT y codigo, para preservar calidad en dominios de agentes y razonamiento.

## Capacidades
- Generacion de texto en ingles y chino.
- Razonamiento con cadena de pensamiento (chat template con etiquetas think).
- Razonamiento matematico y resolucion de problemas (datasets UltraData-Math).
- Generacion y comprension de codigo (UltraData-Code).
- Tool calling / function calling con formato XML `<function>` y bloques CDATA.
- Multi-step tool use, con soporte en el chat template para respuestas de herramientas (`<tool_response>`).
- Conversacion multi-turno con ventana de 128K tokens.
- Formato de prompt ChatML compatible con el ecosistema Qwen.
- Ejecucion on-device y edge (tags on-device, edge-ai).
- Compatible con Ollama, llama.cpp, LM Studio, Jan y Open WebUI.
- Capacidades de vision y audio: no disponibles.

## Casos de uso
- **Asistente conversacional local**: el contexto de 128K permite mantener conversaciones largas y con documentos extensos sin truncar, sobre llama.cpp u Ollama en un portatil con CPU y 8-16 GB de RAM.
- **Agente de herramientas en edge**: el soporte de tool calling con bloque XML `<function>` y multi-step tool use hace viable ejecutar agentes sobre dispositivos con recursos limitados, por ejemplo automatizacion de tareas en un mini PC industrial.
- **Generacion de codigo asistida**: los datasets de codigo del base model y la ventana extendida permiten incluir repositorios medianos en el prompt para autocompletado y explicacion de funciones.
- **Resolucion de problemas matematicos paso a paso**: gracias al modo thinking y al entrenamiento con UltraData-Math, es adecuado para tutoria educativa en linea y ejercicios con demostracion intermedia.
- **Atencion al cliente multi-turno en idiomas en/zh**: el chat template ChatML y la cuantizacion IQ4 permiten desplegar chatbots bilingues ligeros en entornos de bajo presupuesto.
- **Resumen y extraccion de informacion de documentos largos**: con 131.072 tokens de contexto se puede procesar contratos, informes tecnicos o transcripciones extensas en un solo paso.
- **Sistemas de soporte bilingue en navegador o app de escritorio**: la integracion con LM Studio y Jan permite prototipar rapidamente interfaces locales con el modelo como backend.
- **Testing y evaluacion de cuantizaciones**: los ficheros IQ4_NL, IQ4_XS y IQ3_M sirven para comparar perdida de calidad frente a Q4_K_M o pesos originales en pipelines propios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye una figura del modelo base (ganancias de "RL + OPD") sin valores tabulados, y no ofrece cifras de MMLU, HumanEval, GSM8K ni de comparativa con otras cuantizaciones en este repositorio.

## Requisitos de hardware
- **VRAM estimada (inferencia)**:
  - IQ4_NL / IQ4_XS: alrededor de 1,5-1,8 GB de pesos; con overhead de contexto 128K se recomienda al menos 6-8 GB totales de memoria.
  - IQ3_M (categoria 3 bits, aunque la publicacion no detalla el tamano exacto de cada fichero): aproximadamente 1,1-1,3 GB de pesos.
  - Atencion: el repo pesa 4,8 GB en total porque agrupa varias cuantizaciones.
- **GPU recomendadas**: cualquier GPU consumer moderna con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) y GPUs de datacenter (A100, H100) para despliegues con muchos usuarios concurrentes.
- **¿Cabe en consumer GPU?**: si, en modelos de 6-8 GB en cuantizacion IQ4; en IQ3_M cabe incluso en GPUs de 4-6 GB con contexto reducido.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (via llama.cpp), endpoints compatibles con las APIs de Hugging Face Inference Endpoints; tambien a traves de transformers para la libreria que figura en metadatos.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-2B (este, GGUF i1) | 2,52B | 131.072 | apache-2.0 | GGUF en HF (ggufvault) |
| ggufvault/MiniCPM5-2B-GGUF (K-Quants estandar) | 2,52B | 131.072 | apache-2.0 | GGUF en HF |
| openbmb/MiniCPM5-2B (base sin cuantizar) | 2,52B | 131.072 | apache-2.0 | Safetensors en HF |
| Alternativas de ~2-3B (Qwen, Llama, Gemma en ese rango) | no disponible en esta informacion | no disponible | no disponible | no disponible |

Nota: no se dispone en la informacion proporcionada de datos numericos de benchmarks que permitan comparar rendimiento frente a alternativas de igual tamano.

## Limitaciones y advertencias
- **Idiomas**: solo ingles y chino; no hay soporte oficial declarado para castellano.
- **Sesgos**: no se documentan analisis de sesgo en la informacion disponible; el uso en produccion debe acompanarse de filtros y evaluacion propia.
- **Alucinacion**: al ser un modelo de 2,52B, el riesgo de alucinacion en tareas factuales puede ser mayor que en modelos mas grandes; conviene verificar salidas en dominios criticos.
- **Cuantizacion**: IQ3_M puede degradar calidad en razonamiento y codigo respecto a IQ4 o Q4_K_M; probar antes de desplegar.
- **Contexto extendido**: aunque la ventana es de 131.072 tokens, no se han publicado resultados de long-context benchmarks para esta cuantizacion.
- **Tool calling**: el formato XML `<function>`/`<param>` y el chat template requieren `--jinja` en llama.cpp; sin eso, las llamadas a herramientas pueden fallar.
- **Licencia**: Apache 2.0 permite uso comercial, pero hay que conservar avisos de atribucion y la licencia del modelo base.
- **Version de llama.cpp**: las cuantizaciones IQ requieren una version reciente de llama.cpp; versiones antiguas pueden no cargarlas.
- **Repositorio**: agrupa varias cuantizaciones, por lo que el usuario debe descargar solo los ficheros de la variante deseada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/MiniCPM5-2B-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Repositorio con K-Quants estandar: https://huggingface.co/ggufvault/MiniCPM5-2B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio OpenBMB MiniCPM: https://github.com/OpenBMB/MiniCPM
- Imagen de ganancias RL + OPD del base: https://raw.githubusercontent.com/OpenBMB/MiniCPM/main/assets/minicpm5/minicpm5_2b_rl_opd_score_gains.png
