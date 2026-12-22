# ggufvault/MiniCPM5-1B-GGUF

## Resumen

MiniCPM5-1B-GGUF es la version cuantizada en formato GGUF del modelo MiniCPM5-1B de OpenBMB, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje causal de 1.080 millones de parametros con arquitectura LlamaForCausalLM y una ventana de contexto maxima de 131.072 tokens, pensado para ejecucion local en dispositivos con recursos limitados (edge AI, on-device).

El modelo original esta entrenado sobre datasets de OpenBMB (Ultra-FineWeb, Ultra-FineWeb-L3, UltraData-Math y UltraData-SFT-2605) y esta orientado a generacion de texto conversacional, tool calling y razonamiento con cadenas de pensamiento. Su relevancia actual radica en que ofrece 128K de contexto en un modelo de ~1B de parametros con licencia Apache 2.0, lo que lo hace adecuado para despliegue en portatiles, equipos de escritorio de gama media y entornos de produccion con restricciones de memoria.

Esta ficha describe el repositorio GGUF (cuantizaciones estaticas K-Quant: Q8_0, Q6_K, Q5_K_M y Q4_K_M), listo para su uso con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal) |
| Parametros totales | 1.080.632.832 (~1,08B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido con llama.cpp desde safetensors del modelo base) |

Datos adicionales del repositorio: tamano total del repo de 3,9 GB; plantilla de chat ChatML (compatible con Qwen y con modo thinking); tokens de parada `<|im_end|>` y `<|im_start|>`; configuracion de muestreo por defecto `temperature=0.9`, `top_p=0.95`.

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es LlamaForCausalLM, es decir, un transformer causal estandar con atencion por self-attention y sin mezcla de expertos. El modelo base fue entrenado por OpenBMB sobre una mezcla de datasets propios: Ultra-FineWeb y Ultra-FineWeb-L3 para preentrenamiento en ingles y chino, UltraData-Math para matematicas y UltraData-SFT-2605 para ajuste supervisado. La model card del modelo base muestra diagramas de un pipeline de RL en dos etapas, lo que indica que hubo fases de refuerzo posteriores al SFT, aunque el detalle exacto de tokens de entrenamiento y composicion no esta disponible en la informacion proporcionada.

Las cuantizaciones de este repositorio se generaron con llama.cpp mediante conversion K-Quant estatica. La calibracion usa el corpus `bartowski_v6` (GGUFVault v6 Hybrid), que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de chat multi-turno, tool calling, razonamiento matematico y codigo. La plantilla de chat embebida en el GGUF incluye soporte para definiciones de herramientas en XML (`<tools>`, `<function>`, `<param>`) y es compatible con `--jinja` de llama.cpp.

## Capacidades

- Generacion de texto conversacional en ingles y chino con ventana de 128K tokens.
- Razonamiento con cadenas de pensamiento (la plantilla ChatML se describe como "Thinking-Ready").
- Soporte de tool calling y function calling mediante plantilla XML embebida en el GGUF.
- Capacidad de agentes y razonamiento multi-paso (la plantilla Jinja gestiona `multi_step_tool` y multiples llamadas a funciones).
- Generacion de codigo y resolucion de problemas matematicos basicos, segun los datasets de entrenamiento y calibracion.
- Uso en dispositivo (on-device) y edge AI por su tamano de ~1B de parametros.
- Compatibilidad con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No se menciona soporte de vision, audio ni multimodalidad en la informacion disponible.

## Casos de uso

- Asistente conversacional local en portatil: con cuantizacion Q4_K_M el modelo cabe en menos de 1 GB de memoria, lo que permite ejecutar un asistente en ingles o chino sin conexion a internet y con contexto de hasta 128K tokens para conversaciones largas.
- Atencion al cliente automatizada en entornos con restricciones de privacidad: el modelo puede gestionar conversaciones multi-turno con contexto largo y llamar a funciones (consultar pedidos, crear tickets) mediante el formato de tool calling XML embebido.
- Agente de automatizacion de tareas en local: la plantilla soporta multiples llamadas a funciones en secuencia, lo que permite encadenar herramientas (busqueda, calculo, escritura de ficheros) en flujos multi-paso.
- Generacion de codigo en pipelines de desarrollo: el modelo fue calibrado con instrucciones de codigo Python y puede integrarse en editores o scripts de CI/CD para autocompletado, generacion de tests o explicacion de fragmentos.
- Resolucion de problemas matematicos y razonamiento paso a paso: el entrenamiento incluye UltraData-Math y GSM8K en la calibracion, lo que lo hace util para tutoria o verificacion de calculos con cadenas de pensamiento.
- Procesamiento de documentos largos en ingles o chino: la ventana de 128K tokens permite resumir, extraer informacion o responder preguntas sobre contratos, articulos o informes sin trocear el texto.
- Despliegue en entornos embebidos o edge: al ser un modelo de 1B con licencia Apache 2.0, puede empaquetarse en aplicaciones de escritorio, Raspberry Pi de gama alta o contenedores ligeros con Ollama.

## Benchmarks y rendimiento

La model card del repositorio GGUF incluye imagenes de leaderboards y de un pipeline de RL copiadas del modelo base, pero no presenta cifras numericas en texto. No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): Q8_0 ~1,2 GB; Q6_K ~0,9 GB; Q5_K_M ~0,8 GB; Q4_K_M ~0,7 GB. A estos valores hay que sumar el espacio de KV cache, que crece con el contexto (hasta 128K tokens puede requerir varios GB adicionales).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente para contexto moderado; para contexto completo de 128K se recomienda una GPU con 8-16 GB (RTX 4070/4080, A10, L4). En entornos de servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU con 8 GB de RAM para cuantizaciones Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF. No se menciona soporte de vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-1B-GGUF (este) | 1,08B | 128K | Apache 2.0 | GGUF | Cuantizaciones K-Quant estaticas, tool calling, en/zh |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32K | Apache 2.0 | safetensors, GGUF | Mas parametros, contexto menor, amplio ecosistema |
| Llama 3.2 1B Instruct | ~1,2B | 128K | Llama 3.2 Community | safetensors, GGUF | Contexto similar, licencia mas restrictiva |
| SmolLM2-1.7B-Instruct | ~1,7B | 8K | Apache 2.0 | safetensors, GGUF | Mas parametros, contexto mucho menor |

Los datos de los modelos comparados provienen de conocimiento general y no de la informacion proporcionada en esta busqueda; deben verificarse antes de usarse en decisiones de produccion.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse principalmente en ingles y chino, el rendimiento en otros idiomas sera limitado.
- Riesgo de alucinacion: propio de modelos de ~1B de parametros; la ventana de 128K no garantiza fidelidad en tareas de recuperacion sobre contextos muy largos.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; el contexto maximo de 128K puede degradar la calidad en tareas de razonamiento complejo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; el repositorio GGUF es una derivacion del modelo base de OpenBMB y debe mantenerse la atribucion.
- Caveats para produccion: las cuantizaciones Q4_K_M y Q5_K_M introducen perdida de precision frente al modelo original en safetensors; para tareas sensibles se recomienda Q8_0 o el modelo base. La calibracion con un corpus mixto puede sesgar ligeramente el comportamiento hacia chat, tool calling y codigo.
- El repositorio tiene pocas descargas (535) y 0 likes en el momento de la consulta, lo que reduce la validacion comunitaria de estas cuantizaciones concretas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/MiniCPM5-1B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Variantes iQuant: https://huggingface.co/ggufvault/MiniCPM5-1B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio OpenBMB MiniCPM: https://github.com/OpenBMB/MiniCPM
- Dataset Ultra-FineWeb: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset UltraData-SFT-2605: https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
