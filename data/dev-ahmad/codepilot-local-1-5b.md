# dev-ahmad/codepilot-local-1.5b

## Resumen

CodePilot Local 1.5B es un ajuste fino (fine-tune) especializado del modelo Qwen2.5-Coder-1.5B-Instruct, desarrollado por Muhammad Ahmad (dev-ahmad) para el hackathon Qwen Local Hackathon 2026. Su proposito es transformar un modelo de codigo compacto de 1.500 millones de parametros en un motor de revision de codigo Python y auditoria de seguridad estatico, completamente offline, que emite diagnosticos en JSON estricto y parseable por maquina con los campos `line`, `category`, `severity`, `issue` y `fix`.

El problema que resuelve es doble: por un lado, la imposibilidad de enviar codigo propietario o credenciales a APIs en la nube en entornos empresariales y air-gapped; por otro, la falta de determinismo del modelo base, que envuelve sus respuestas en prosa Markdown (31,7% de fallos de parseo en pipelines automatizados) y genera falsos positivos sobre codigo limpio (18,5%). Tras el ajuste con QLoRA, el modelo alcanza un 100% de adherencia al esquema JSON y reduce los falsos positivos al 1,67%.

La relevancia actual radica en su huella: el artefacto GGUF Q4_K_M ocupa 940,4 MB y el modelo corre en aproximadamente 1,15 GB de RAM en portatiles convencionales, lo que lo hace desplegable en hardware de consumo sin GPU dedicada. Se distribuye bajo licencia Apache 2.0 y esta disenado exclusivamente para Python en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino con QLoRA (PEFT) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; los ejemplos de uso emplean `-c 2048` |
| Tipos de cuantizacion | Q4_K_M (GGUF); entrenamiento en 4-bit NF4; pesos fusionados en 16-bit |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador QLoRA, 73,9 MB), GGUF (940,4 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de la familia Qwen2, y se ajusta mediante QLoRA con rango `r=16` y `lora_alpha=32`, aplicado a los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se realizo con Unsloth, Hugging Face TRL (`SFTTrainer`) y PEFT, cuantizando el modelo base a 4-bit NF4 durante el entrenamiento, fusionando despues a 16-bit y convirtiendo finalmente a GGUF Q4_K_M con llama.cpp. La perdida de entrenamiento descendio de 2,5471 (paso 10) a 0,0156 (paso 567, epoca 3.0), con una mejor perdida de validacion de 0,5994.

El dataset consta de 4.546 muestras Python verificadas con AST: 3.540 de entrenamiento, 439 de validacion y 567 de test. Las fuentes son `CyberNative/Code_Vulnerability_Security_DPO` (pares de vulnerabilidad y parche), `Dahoas/base_code_review` (criticas reales de StackExchange, saneadas y validadas con AST) y funciones extraidas de repositorios de produccion (`psf/requests`, `pallets/flask`, `encode/httpx`, `tiangolo/fastapi`, `urllib3/urllib3`, `pallets/werkzeug`) con localizacion exacta de lineas. No se menciona el uso de RLHF ni DPO en el ajuste final.

## Capacidades

- Revision de codigo Python: deteccion de vulnerabilidades de seguridad, bugs, problemas de rendimiento, fallos de manejo de errores y fugas de recursos.
- Salida en JSON estricto y determinista con esquema fijo (`findings` con `line`, `category`, `severity`, `issue`, `fix`), sin bloques Markdown.
- Localizacion de defectos por numero de linea con precision de +-2 lineas.
- Auditoria de seguridad estatica con deteccion de patrones como inyeccion de comandos (`shell=True`).
- Emision determinista de `{"findings": []}` sobre codigo limpio, lo que reduce falsos positivos.
- Ejecucion 100% offline sin egreso de red.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Revision de codigo en CI/CD: el modelo se integra como paso de pipeline que recibe el diff o el fichero y devuelve JSON parseable directamente, sin necesidad de post-procesar prosa. Su 100% de adherencia al esquema elimina los fallos de parseo que el modelo base producia en el 31,7% de los casos.
- Auditoria de seguridad en entornos air-gapped: equipos con codigo propietario o credenciales que no pueden salir de la red ejecutan el modelo en local (1,15 GB de RAM) para detectar inyecciones, fugas de recursos y malas practicas sin conexion.
- Plugin de IDE o editor: extension que envia el fragmento seleccionado al modelo servido con llama.cpp (`llama-server`) y muestra los hallazgos resaltados por linea, aprovechando la precision de localizacion del 86,8%.
- Formacion y docencia: estudiantes que revisan sus ejercicios Python en un portatil sin GPU ni cuenta en la nube, obteniendo explicaciones de cada defecto y una correccion propuesta.
- Puerta de calidad previa a merge: pre-commit hook que bloquea commits cuando el modelo reporta hallazgos de severidad alta, con el modelo corriendo en Ollama.
- Analisis de dependencias de terceros: revision de funciones copiadas o adaptadas de librerias open source antes de incorporarlas a un proyecto interno, con foco en patrones de vulnerabilidad conocidos.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto retenido de N = 240, comparando el modelo base con el ajuste fino en Q4_K_M:

| Metrica | Base Qwen2.5-Coder-1.5B-Instruct | codepilot-local-1.5b (Q4_K_M) | Delta |
|---|---|---|---|
| Tasa de JSON valido | 68,3% (164/240) | 100,0% (240/240) | +31,7% |
| Falsos positivos en codigo limpio | 18,5% | 1,67% | -16,6% |
| Recall de vulnerabilidades de seguridad | 54,0% | 89,4% | +35,4% |
| Precision de localizacion de linea (+-2) | 49,2% | 86,8% | +37,6% |
| F1 global de deteccion de defectos | 0,584 | 0,887 | +0,303 |
| Tamano en disco | 3,20 GB (FP16) | 940,4 MB (Q4_K_M) | -70,6% |
| Memoria pico en RAM | ~3,80 GB | ~1,15 GB | -69,7% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,15 GB de RAM en pico con la cuantizacion Q4_K_M; el modelo esta pensado para ejecutarse en CPU.
- GPU recomendadas: no se especifican; el ejemplo de llama.cpp usa `-ngl 99` para descargar todas las capas en GPU si hay una disponible, pero el diseno objetivo es CPU.
- GPU de consumo: cabe en cualquier GPU de consumo con al menos 2 GB de VRAM libre; en la practica funciona sin GPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/dev-ahmad/codepilot-local-1.5b` o mediante `Modelfile` incluido con prompt de sistema y temperatura 0,1), llama.cpp (`llama-cli` y `llama-server`), y PEFT sobre el modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| codepilot-local-1.5b | 1,54 B | no disponible | Revision de codigo Python y auditoria de seguridad en JSON | Apache 2.0 | Hugging Face (GGUF + adaptador) |
| Qwen2.5-Coder-1.5B-Instruct | 1,54 B | no disponible | Generacion y asistencia de codigo general | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7 B | no disponible | Generacion y asistencia de codigo general | Apache 2.0 | Hugging Face |

La comparacion con el modelo base es directa: CodePilot Local sacrifica generalidad (solo revision en Python e ingles) a cambio de determinismo de formato, menor tasa de falsos positivos y una huella de memoria tres veces menor. Frente a modelos de mayor tamano como Qwen2.5-Coder-7B, la ventaja es el despliegue en CPU y portatiles, con la contrapartida de menor capacidad de razonamiento general. No se dispone de datos comparativos de rendimiento frente a otras alternativas especializadas en revision de codigo.

## Limitaciones y advertencias

- Solo soporta Python y solo responde en ingles; no se ha entrenado para otros lenguajes de programacion ni para conversacion general.
- El ajuste esta orientado a una tarea unica: desviarse del esquema JSON o del prompt de sistema puede degradar la calidad de las respuestas.
- El recall de vulnerabilidades es del 89,4%, lo que implica que aproximadamente una de cada diez vulnerabilidades del conjunto de evaluacion no se detecta; no debe usarse como unico control de seguridad.
- Riesgo de alucinacion: puede reportar hallazgos inexistentes o proponer correcciones sintacticamente validas pero semanticamente incorrectas; requiere revision humana en produccion.
- Sesgos: no se documentan evaluaciones de sesgo; el dataset proviene de StackExchange y repositorios open source, con la distribucion de estilos y practicas que ello implica.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-Coder tiene sus propios terminos que conviene verificar.
- El modelo se publico en el contexto de un hackathon; no hay evidencia de mantenimiento a largo plazo ni de soporte.
- La longitud de contexto no esta documentada; los ejemplos usan 2048 tokens, por lo que fragmentos de codigo grandes deben dividirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dev-ahmad/codepilot-local-1.5b
- Repositorio GitHub y demo CLI/IDE: https://github.com/Ahmad1845/codepilot-local
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset de vulnerabilidades: https://huggingface.co/datasets/CyberNative/Code_Vulnerability_Security_DPO
- Dataset de revision de codigo: https://huggingface.co/datasets/Dahoas/base_code_review
