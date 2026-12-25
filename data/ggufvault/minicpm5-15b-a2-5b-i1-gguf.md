# ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF

## Resumen

MiniCPM5-15B-A2.5B-i1-GGUF es la version cuantizada en formato GGUF del modelo openbmb/MiniCPM5-15B-A2.5B, publicada por ggufvault con cuantizaciones ponderadas mediante matriz de importancia (imatrix, edicion i1). Se trata de un modelo de tipo Mixture of Experts (MoE) con 15.002.556.640 parametros totales y la arquitectura MiniCPM5MoEForCausalLM, disenada para generacion de texto conversacional con soporte de ventana de contexto de hasta 524.288 tokens.

El modelo resuelve el problema de desplegar localmente un modelo MoE de 15B de parametros con contexto largo y capacidad de tool calling en entornos de escritorio y edge, usando cuantizaciones IQ4_NL e IQ4_XS generadas con llama.cpp. Es relevante ahora porque reduce el peso del repositorio a 17,2 GB y permite ejecutar el modelo en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin infraestructura dedicada.

La ficha corresponde exclusivamente al repositorio cuantizado de ggufvault: las caracteristicas de arquitectura, entrenamiento y capacidades se derivan de los metadatos y de la model card del cuantizador, que referencia al modelo base de OpenBMB. La licencia es Apache-2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM5MoEForCausalLM (MoE, `minicpm5_moe`) |
| Parametros totales | 15.002.556.640 (15,00 B) |
| Parametros activos | no disponible (el nombre del modelo sugiere A2.5B, pero no se detalla en la informacion proporcionada) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (imatrix, edicion i1) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura MiniCPM5MoEForCausalLM (identificador `minicpm5_moe`), un transformer de tipo Mixture of Experts con 15,00 B de parametros totales y una ventana maxima de 524.288 tokens. La model card del cuantizador no detalla el numero de tokens de entrenamiento, la composicion numerica del dataset ni si hubo fases de RLHF o DPO; unicamente lista los datasets usados en el entrenamiento del modelo base: openbmb/Ultra-FineWeb, openbmb/UltraX-Preview, openbmb/Ultra-FineWeb-L3, openbmb/UltraData-Math, openbmb/UltraData-Code y openbmb/UltraData-SFT-2605.

La innovacion tecnica de este repositorio concreto es la cuantizacion: se aplica cuantizacion ponderada por matriz de importancia (imatrix) con bloqueo de tensores (`sota_protect`) sobre un corpus de calibracion hibrido denominado `bartowski_v6` (chat + tool + codigo + chain-of-thought), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La calibracion usa `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens). El archivo `imatrix.dat` se incluye en el repositorio. La plantilla de chat es ChatML (Qwen / preparada para razonamiento) heredada del modelo base, con capacidad `--jinja` y tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Ventana de contexto de hasta 524.288 tokens, adecuada para documentos largos y conversaciones extensas.
- Soporte de tool calling / function calling con formato XML `<function ... </function>` y bloque `<tools>` en el prompt.
- Capacidad multi-paso con herramientas, segun la logica `multi_step_tool` de la plantilla Jinja embebida.
- Soporte de plantilla preparada para modo razonamiento ("thinking-ready").
- Capacidades multilingues limitadas a ingles y chino segun los metadatos.
- Ejecucion local en dispositivos de escritorio y entornos edge mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente automatizada: con 524.288 tokens de contexto puede mantener conversaciones multi-turno con historial extenso y documentos de producto referenciados, usando la plantilla ChatML y los tokens de parada definidos.
- Agentes con llamadas a herramientas: el formato de tool calling en XML permite que un orquestador envie definiciones de funciones y reciba invocaciones estructuradas, integrable en flujos multi-paso.
- Asistentes de escritorio privados: gracias a las cuantizaciones IQ4_NL e IQ4_XS en formato GGUF, puede desplegarse en Ollama o LM Studio sin enviar datos a servicios externos.
- Analisis de documentos largos en chino e ingles: la ventana de 512K tokens permite resumir o consultar contratos, informes tecnicos o libros completos por debajo del limite de contexto.
- Generacion de codigo asistida en entornos locales: la calibracion imatrix incluye codigo Python y el modelo base fue entrenado sobre UltraData-Code, lo que lo hace adecuado para autocompletado y explicacion de fragmentos en un IDE con backend local.
- Prototipado de aplicaciones edge/on-device: los tags `on-device` y `edge-ai` y el tamano reducido del repositorio (17,2 GB) permiten validar cargas de trabajo de IA generativa en equipos sin GPU de datacenter.
- Educacion y tutoria con razonamiento paso a paso: la calibracion incorpora gsm8k (matematicas) y CoT, y la plantilla admite modo razonamiento, lo que encaja en ejercicios guiados y explicaciones estructuradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia, el repositorio completo de cuantizaciones ocupa 17,2 GB y el modelo tiene 15,00 B de parametros totales, por lo que cada variante IQ4 (IQ4_NL o IQ4_XS) deberia situarse en el entorno de 8-10 GB de pesos, mas margen para la cache KV.
- GPU recomendadas: no se indican en la informacion proporcionada. Para las cuantizaciones IQ4, un modelo de esta tamano encajaria en GPUs de 12-16 GB, aunque no se especifica oficialmente.
- Cabe en GPU de consumo: no confirmado en la documentacion; segun el tamano de las cuantizaciones IQ4, es plausible en tarjetas de 12 GB o mas, pero es un dato no disponible.
- Opciones de despliegue: llama.cpp (motor de cuantizacion y runtime), Ollama, LM Studio, Jan, Open WebUI; la plantilla chat admite `--jinja`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF | 15,00 B | 524.288 tokens | no disponible | apache-2.0 | Hugging Face, GGUF |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15,00 B | 524.288 tokens | no disponible | apache-2.0 | Hugging Face |
| ggufvault/MiniCPM5-15B-A2.5B-GGUF (K-Quants) | 15,00 B | 524.288 tokens | no disponible | apache-2.0 | Hugging Face, GGUF |

La informacion disponible no permite ampliar la comparativa con otros modelos de la misma categoria (mismo tamano o misma tarea); no disponible.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no hay soporte declarado para castellano.
- Sesgos conocidos: no se detallan en la informacion proporcionada, pero conviene auditar rendimiento en dominios sensibles.
- Riesgo de alucinacion: no documentado; inherente a los modelos generativos y acentuado por la cuantizacion agresiva a 4 bits.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse los terminos del modelo base openbmb/MiniCPM5-15B-A2.5B y los requisitos de atribucion.
- Advertencias de produccion: las cuantizaciones IQ4_NL e IQ4_XS introducen perdida de precision; conviene validar calidad frente al modelo base. Los tamanos de IQ4 requieren runtime actualizado de llama.cpp compatible con `minicpm5_moe`.
- La plantilla de chat usa etiquetas think preparadas para razonamiento; los consumidores deben gestionar correctamente los tokens de parada `<|im_end|>` y `<|im_start|>`.
- El modelo proviene de un cuantizador tercero (ggufvault); la calidad depende del corpus de calibracion `bartowski_v6` y de la configuracion de imatrix, no del autor original.
- La ventana de 512K tokens puede no ser efectivamente aprovechable en despliegues con memoria limitada, ya que la cache KV escala con la longitud.

## Enlaces

- Hugging Face (cuantizacion i1-GGUF): https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Cuantizaciones K-Quants alternativas: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Archivo de calibracion imatrix: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
