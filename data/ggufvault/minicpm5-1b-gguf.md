# ggufvault/MiniCPM5-1B-GGUF

## Resumen

MiniCPM5-1B-GGUF es la version cuantizada en formato GGUF del modelo MiniCPM5-1B de OpenBMB, distribuida por el usuario ggufvault. Se trata de un modelo de lenguaje causal de 1.080.632.832 parametros (1,08B) orientado a generacion de texto, con una ventana de contexto maxima de 131.072 tokens y soporte de tool calling. Su proposito es facilitar el despliegue local en dispositivos con recursos limitados (edge, portatiles, moviles) mediante cuantizaciones estaticas K-Quant generadas con llama.cpp.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 1B con contexto largo (128K) y capacidades conversacionales y de llamada a herramientas en entornos como Ollama, llama.cpp, LM Studio, Jan u Open WebUI, sin necesidad de GPU dedicada. El repositorio se actualizo el 29 de diciembre de 2026 y acumula 1061 descargas.

La arquitectura subyacente es LlamaForCausalLM, la licencia es Apache 2.0 y los idiomas declarados son ingles y chino. Las cuantizaciones disponibles son Q8_0, Q6_K, Q5_K_M y Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, segun la model card) |
| Parametros totales | 1.080.632.832 (1,08B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado ggufvault/MiniCPM5-1B-i1-GGUF |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); metadatos de transformers |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 9.061 caracteres, compatible con --jinja |
| Tokens de parada / EOS | `<|im_end|>`, `<|im_start|>` |
| Defaults de muestreo | temperature=0.9, top_p=0.95 |
| Tamano del repositorio | 3,9 GB |
| Modelo base | openbmb/MiniCPM5-1B |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM, un transformer decoder-only estandar, con 1,08B parametros. No se dispone de informacion sobre el numero de capas, dimensiones de atencion o si emplea atencion lineal u otra innovacion especifica de eficiencia, por lo que esos detalles quedan como no disponibles.

Los datasets declarados en la model card para el entrenamiento del modelo base son openbmb/Ultra-FineWeb, openbmb/Ultra-FineWeb-L3, openbmb/UltraData-Math y openbmb/UltraData-SFT-2605, lo que sugiere un pipeline con datos web filtrados, datos matematicos y datos de supervision fina (SFT). La model card menciona un pipeline de RL en dos etapas ("RL Two-stage Pipeline") mediante una imagen de referencia, aunque no se detalla el algoritmo concreto (RLHF, DPO u otro). El numero exacto de tokens de entrenamiento no esta disponible.

La cuantizacion de esta version se realizo con llama.cpp mediante conversion estatica K-Quant. El corpus de calibracion empleado es bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo de estratificar chat multiturno, tool calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto conversacional en ingles y chino con plantilla ChatML.
- Razonamiento de multiples pasos y modo "thinking" (la plantilla se declara Thinking-Ready).
- Tool calling / function calling mediante bloques XML `<tool_call>` y `<function>` definidos en la plantilla Jinja2.
- Contexto largo de hasta 131.072 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Datos de entrenamiento matematicos (UltraData-Math) y de codigo (python_code_instructions en la calibracion), lo que indica capacidades de resolucion de problemas y generacion de codigo.
- Capacidades multilingues limitadas a ingles y chino.
- Ejecucion en dispositivo (on-device / edge-ai) gracias a las cuantizaciones GGUF.
- No se declaran capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multiturno con contexto de hasta 128K tokens, lo que permite mantener historiales largos y documentos de referencia sin truncar.
- Asistente local en portatiles o equipos sin GPU: con cuantizacion Q4_K_M el modelo cabe en unos pocos GB de RAM y se ejecuta con llama.cpp u Ollama, adecuado para asistentes de escritorio.
- Automatizacion de llamadas a herramientas (tool calling): integrable en agentes que invocan APIs mediante el formato XML de la plantilla, por ejemplo para consultar bases de datos o ejecutar acciones en un flujo multi-paso.
- Generacion de codigo asistida en IDE: el modelo ha sido calibrado con datos de codigo Python y puede completar o explicar fragmentos en entornos locales como LM Studio o Jan.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos extensos.
- Prototipado rapido de aplicaciones de IA generativa: al ser Apache 2.0 y ejecutable con Open WebUI, sirve para validar flujos conversacionales antes de migrar a modelos mayores.
- Razonamiento matematico basico en entornos educativos o de calculo asistido, apoyado en los datos UltraData-Math del entrenamiento.

## Benchmarks y rendimiento

La model card incluye imagenes de referencia del leaderboard publico de MiniCPM-5 1B y de su pipeline de RL en dos etapas, pero no se proporcionan valores numericos de benchmarks en la informacion disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion (1,08B parametros): Q8_0 aproximadamente 1,2-1,4 GB; Q6_K aproximadamente 1,0-1,2 GB; Q5_K_M aproximadamente 0,9-1,1 GB; Q4_K_M aproximadamente 0,7-0,9 GB. Estas cifras son estimaciones basadas en el numero de parametros y no aparecen explicitadas en la model card.
- Cabe en GPU de consumo: cualquier GPU con 2 GB o mas de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060, RTX 4090) y tambien en CPU con 2-4 GB de RAM.
- GPU recomendadas para mayor rendimiento: RTX 3060/4060 en adelante; A100 o H100 no son necesarias para un modelo de este tamano.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card. Tambien es compatible con transformers (library_name: transformers) para el modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos numericos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa queda como no disponible.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| MiniCPM5-1B-GGUF (este) | 1,08B | 131.072 | Apache 2.0 | GGUF |
| openbmb/MiniCPM5-1B (base) | 1,08B | 131.072 | Apache 2.0 | safetensors (no confirmado) |
| Otros modelos de ~1B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al entrenarse con datos web (Ultra-FineWeb) es previsible la presencia de sesgos heredados de dichas fuentes.
- Riesgo de alucinacion: como todo modelo de 1B parametros, la probabilidad de generar contenido incorrecto o inventado es mayor que en modelos de mayor tamano; conviene validar salidas en aplicaciones criticas.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto: aunque la ventana es de 131.072 tokens, no hay datos sobre el rendimiento efectivo en contextos muy largos ni sobre degradacion de calidad.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, con la obligacion de incluir el aviso de licencia y de atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Cuantizacion: las versiones Q4_K_M y Q5_K_M introducen perdida de precision frente al modelo base; para tareas sensibles se recomienda Q8_0.
- La model card esta truncada en la informacion proporcionada, por lo que pueden existir detalles adicionales no recogidos aqui.
- El repositorio es de un tercero (ggufvault), no del autor original (OpenBMB); conviene verificar la integridad de los pesos frente al modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/MiniCPM5-1B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Repositorio de cuantizaciones iQuant: https://huggingface.co/ggufvault/MiniCPM5-1B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio OpenBMB MiniCPM: https://github.com/OpenBMB/MiniCPM
- Imagenes de referencia del leaderboard: https://raw.githubusercontent.com/OpenBMB/MiniCPM/main/assets/minicpm5/public_leaderboard_en.png
- Dataset Ultra-FineWeb: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset UltraData-SFT-2605: https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
