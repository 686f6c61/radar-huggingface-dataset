# ggufvault/WizardLM-7B-Uncensored-GGUF

## Resumen

WizardLM-7B-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo QuixiAI/WizardLM-7B-Uncensored, un modelo de lenguaje de 7.000 millones de parametros basado en la arquitectura LlamaForCausalLM. Lo publica el usuario ggufvault, que se dedica a generar conversiones GGUF estaticas con cuantizaciones K-Quant mediante llama.cpp para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo parte de WizardLM-7B, afinado originalmente con el dataset evolutivo de instrucciones de WizardLM, y ha sido reentrenado sobre el dataset ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered, una version sin filtrado de seguridad. Esta orientacion "uncensored" busca eliminar rechazos sistematicos en las respuestas, lo que lo hace relevante para investigacion sobre alineacion, estudios de jailbreak y aplicaciones donde las politicas de contenido genericas resultan demasiado restrictivas.

Con 6.738.423.808 parametros y una ventana de contexto de 2.048 tokens, es un modelo pequeno por los estandares actuales, pensado para ejecucion en GPU de consumo. El repositorio ofrece cuatro cuantizaciones (Q8_0, Q6_K, Q5_K_M y Q4_K_M) con tamanos que van de 4,18 GB a 7,16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 6.738.423.808 (~7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (tambien pesos PyTorch en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo LlamaForCausalLM con 7.000 millones de parametros, la arquitectura clasica de la familia Llama 1/2. El modelo base QuixiAI/WizardLM-7B-Uncensored deriva de WizardLM-7B, que a su vez se construyo afinando Llama-7B con el dataset evolutivo de instrucciones de WizardLM (metodo Evol-Instruct, que genera instrucciones progresivamente mas complejas). El reentrenamiento "uncensored" se realizo sobre ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered, una variante del dataset de 70.000 ejemplos sin el filtrado de contenido que aplican los pipelines habituales de alineacion.

La cuantizacion GGUF se genero con llama.cpp usando K-Quants estaticos. El proceso de calibracion emplea el corpus "bartowski_v6 - GGUFVault v6 Hybrid", una mezcla estratificada multidominio que combina el fichero calibration_datav5.txt de Bartowski con teknium/OpenHermes-2.5 (chat multiturno), openai/gsm8k (razonamiento matematico) e iamtarun/python_code_instructions_18k_alpaca (codigo). Los parametros de calibracion son `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens de calibracion. No se documenta el numero de tokens de preentrenamiento del modelo base original ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles principalmente (idiomas no documentados).
- Razonamiento de cadena de pensamiento basico, heredado del dataset Evol-Instruct.
- Generacion de codigo y respuesta a instrucciones de programacion.
- Resolucion de problemas matematicos sencillos (el dataset de calibracion incluye GSM8K).
- Conversacion multiturno con formato de instruccion.
- Comportamiento "uncensored": menor tasa de rechazos ante peticiones sensibles o controvertidas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como se comporta un LLM sin filtrado de contenido, comparando sus respuestas con las de versiones alineadas para analizar sesgos y tasas de rechazo.
- Analisis de jailbreaks y red-teaming: util como referencia para evaluar tecnicas de evasion de guardarrailes, ya que parte de una base sin censura y sirve de linea base en estudios comparativos.
- Generacion creativa sin restricciones: escritura de ficcion con tematicas adultas o controvertidas donde los modelos alineados rechazan sistematicamente la peticion.
- Despliegue local en equipos modestos: con la cuantizacion Q4_K_M (4,18 GB) puede ejecutarse en una GPU de consumo de 8 GB de VRAM o incluso en CPU con llama.cpp, lo que facilita prototipado offline sin dependencia de la nube.
- Educacion y experimentacion con cuantizacion: el repositorio documenta el proceso de calibracion y ofrece cuatro niveles de cuantizacion, lo que lo convierte en un caso practico para estudiar el impacto de K-Quants en la calidad.
- Procesamiento de texto por lotes en entornos aislados: tareas de generacion de texto sin requisitos de conectividad ni de politicas de contenido corporativas, ejecutadas en infraestructura propia.
- Evaluacion comparativa de cuantizaciones: permite medir diferencias de perplejidad y calidad entre Q8_0 y Q4_K_M sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de perplejidad para las distintas cuantizaciones.

## Requisitos de hardware

- VRAM/RAM minima por cuantizacion (segun la model card):
  - Q8_0: 7,16 GB de fichero, ~8,8 GB de RAM/VRAM.
  - Q6_K: 5,59 GB de fichero, ~6,8 GB de RAM/VRAM.
  - Q5_K_M: 4,86 GB de fichero, ~6,0 GB de RAM/VRAM.
  - Q4_K_M: 4,18 GB de fichero, ~5,1 GB de RAM/VRAM.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 8 GB (con Q4_K_M o Q5_K_M), RTX 4070, RTX 4090. En GPUs de 6 GB solo cabe Q4_K_M con offload parcial o en CPU.
- GPU de datacenter: A100, H100 y similares lo ejecutan con holgura, aunque el modelo es demasiado pequeno para aprovechar su ancho de banda.
- Despliegue: llama.cpp (CLI y servidor OpenAI-compatible), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI. La model card incluye comandos de ejemplo con `-ngl 99` y `-fa auto` para offload completo y Flash Attention.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| WizardLM-7B-Uncensored-GGUF (este) | ~7B | 2.048 | other | GGUF | Cuantizaciones K-Quant, orientacion uncensored |
| QuixiAI/WizardLM-7B-Uncensored | ~7B | 2.048 | other | PyTorch | Modelo base sin cuantizar |
| WizardLM-7B original | ~7B | 2.048 | other | PyTorch | Version alineada con filtrado de contenido |
| Llama-2-7B-chat | ~7B | 4.096 | Llama 2 Community | PyTorch/GGUF | Mayor contexto, alineacion estandar |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta explicitamente "uncensored": puede generar contenido ofensivo, ilegal o danino sin rechazo, lo que exige controles adicionales si se expone a usuarios finales.
- Riesgo elevado de alucinacion, comun en modelos de 7B de la generacion Llama 1/2.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Idiomas soportados no documentados; probablemente el ingles domina y el rendimiento en castellano sera inferior.
- Licencia "other" sin terminos detallados en la informacion disponible: es necesario revisar la licencia del modelo base QuixiAI/WizardLM-7B-Uncensored antes de cualquier uso comercial.
- Modelo de 2023 aproximadamente (WizardLM-7B), superado en calidad por modelos de 7B-8B actuales como Llama 3.1 8B o Mistral 7B v0.3.
- No soporta tool calling ni function calling de forma nativa.
- El repositorio tiene 1.107 descargas y 0 likes, lo que sugiere una adopcion limitada y poca validacion comunitaria.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo base; para tareas sensibles se recomienda Q6_K o Q8_0.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-GGUF
- Modelo base: https://huggingface.co/QuixiAI/WizardLM-7B-Uncensored
- Variante iQuant: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
