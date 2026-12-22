# ggufvault/Spark-X2.6-4B-GGUF

## Resumen

Spark-X2.6-4B-GGUF es la version cuantizada en formato GGUF del modelo XHToken/Spark-X2.6-4B, un modelo de lenguaje causal de 4.112 millones de parametros (4,11B) desarrollado por XHToken y cuantizado por ggufvault. Emplea la arquitectura Spark2_5ForCausalLM y declara una ventana de contexto maxima de 1.048.576 tokens (1024K), lo que lo situa entre los modelos pequenos con contexto mas largo disponibles para despliegue local.

El modelo esta disenado para generacion de texto conversacional con soporte de modo de razonamiento configurable (thinking_effort con valores low y high), tool calling mediante plantilla Jinja2 y capacidad multilingue limitada a ingles y chino. Su relevancia practica radica en que, al estar cuantizado en Q8_0, Q6_K, Q5_K_M y Q4_K_M, puede ejecutarse en GPU de consumo y en entornos locales mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, con licencia Apache 2.0 que permite uso comercial sin restricciones significativas.

El repositorio acumula 1.528 descargas y un total de 0 likes en el momento de la consulta, con un tamano de 13,6 GB que agrupa las distintas variantes de cuantizacion estaticas K-Quant.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spark2_5ForCausalLM (transformer causal, custom_code) |
| Parametros totales | 4.112.079.360 (4,11B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (1024K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos); variantes IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es Spark2_5ForCausalLM, un modelo transformer causal de tipo decoder-only con codigo personalizado (custom_code), lo que implica que requiere confiar en implementacion remota al cargarse con transformers. El modelo base es XHToken/Spark-X2.6-4B, cuya linea ascendente es XHToken/Spark-X2.6-4B-Base. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion.

La cuantizacion se realizo mediante conversion estatica K-Quant con llama.cpp. El corpus de calibracion empleado es bartowski_v6 (GGUFVault v6 Hybrid), con una mezcla estratificada multidominio compuesta por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La calibracion se ejecuto con los parametros --chunks 40 y --chunk 512, lo que equivale a unos 20.480 tokens de calibracion. La plantilla de chat Jinja2 esta embebida en cada archivo GGUF y es compatible con --jinja; expone un parametro thinking_effort con valores high (por defecto) y low, y define la etiqueta de fin de secuencia como end-of-sentence.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Jinja2 embebida.
- Modo de razonamiento configurable mediante thinking_effort (high o low), con canal de pensamiento separado del canal de respuesta.
- Soporte de tool calling y function calling a traves del bloque de herramientas de la plantilla de chat.
- Capacidad de razonamiento multi-paso orientada a agentes, con cadenas de pensamiento.
- Capacidad matematica y de resolucion de problemas, respaldada por la inclusion de gsm8k en el corpus de calibracion.
- Generacion de codigo, con python_code_instructions en el corpus de calibracion.
- Ventana de contexto de hasta 1.048.576 tokens, adecuada para documentos extensos y conversaciones muy largas.
- Multilingue limitado a ingles y chino.
- Compatibilidad con endpoints y despliegue en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 1.048.576 tokens, manteniendo contexto sobre pedidos, incidencias y datos del cliente sin truncar la conversacion.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar funciones, generar pruebas unitarias o ejecutar llamadas a herramientas de compilacion y lint mediante el bloque de herramientas de la plantilla Jinja2.
- Asistentes de agentes con razonamiento: el parametro thinking_effort permite ajustar la profundidad de razonamiento (high para tareas complejas, low para respuestas rapidas), lo que resulta util en agentes que deben decidir entre llamar a herramientas o responder directamente.
- Analisis de documentos largos en local: con 1024K tokens de contexto y cuantizacion Q4_K_M, puede resumir o extraer informacion de contratos, informes o bases de codigo completas en una GPU de consumo.
- Chat multilingue ingles-chino: adecuado para aplicaciones de soporte o traduccion asistida entre ambos idiomas, que son los unicos declarados.
- Despliegue en estaciones de trabajo sin conexion: al distribuirse en GGUF y ser compatible con Ollama y LM Studio, puede ejecutarse en entornos air-gapped para tareas de generacion de texto y razonamiento sin depender de APIs externas.
- Generacion de respuestas con cadena de pensamiento para matematicas: el modelo puede resolver problemas aritmeticos y algebraicos mostrando el razonamiento en el canal de pensamiento antes de dar la respuesta final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni otras metricas de evaluacion del modelo base ni de las cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB en Q8_0, 3,5 GB en Q6_K, 3,0 GB en Q5_K_M y 2,5 GB en Q4_K_M, considerando pesos de 4,11B parametros mas overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para Q4_K_M y Q5_K_M; 8 GB para Q8_0. Modelos como RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100 y H100 son adecuados.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM en cuantizaciones Q4_K_M a Q8_0. La ventana de 1024K tokens incrementara significativamente el consumo de KV cache si se usa contexto muy largo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF. El repositorio tambien declara compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Spark-X2.6-4B-GGUF | 4,11B | 1.048.576 | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 | Apache 2.0 | safetensors, GGUF |
| Llama-3.2-3B-Instruct | 3,21B | 131.072 | Llama 3.2 Community | safetensors, GGUF |
| Phi-3.5-mini-instruct | 3,8B | 131.072 | MIT | safetensors, GGUF |

La comparativa se limita a datos de arquitectura y licencia; no se dispone de resultados de benchmarks para Spark-X2.6-4B-GGUF que permitan comparar rendimiento real frente a estas alternativas. La principal diferencia de Spark-X2.6-4B es su ventana de contexto declarada de 1024K, muy superior a la de los modelos de su rango de parametros, aunque no se ha verificado su rendimiento efectivo en contextos largos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse presumiblemente con datos en ingles y chino, puede heredar sesgos de esos corpus.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como modelo de 4,11B, es esperable cierta tasa de alucinacion en tareas factuales.
- Limitaciones de contexto o idioma: solo declara soporte para ingles y chino; no hay garantia de calidad en castellano ni en otros idiomas. La ventana de 1024K tokens puede degradar la calidad en posiciones muy lejanas si no se ha validado el rendimiento en contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo requiere custom_code, lo que implica ejecutar codigo remoto al cargarse con transformers y revisar la confianza en el repositorio base.
- Caveats para produccion: la plantilla de chat usa etiquetas think para el canal de razonamiento y requiere --jinja en llama.cpp; el parametro thinking_effort debe configurarse correctamente o la plantilla lanza una excepcion. La cuantizacion se realizo con solo ~20.480 tokens de calibracion, lo que puede afectar la calidad en dominios no representados en el corpus de calibracion. No se han publicado benchmarks que respalden el rendimiento declarado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Spark-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Linea ascendente base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Variantes i1-GGUF (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/Spark-X2.6-4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
