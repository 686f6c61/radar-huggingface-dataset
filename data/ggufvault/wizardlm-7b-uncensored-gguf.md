# ggufvault/WizardLM-7B-Uncensored-GGUF

## Resumen

WizardLM-7B-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo QuixiAI/WizardLM-7B-Uncensored, un ajuste fino sin censura del conocido WizardLM-7B de Microsoft. La cuantizacion la realiza el usuario ggufvault con llama.cpp, generando ficheros estaticos K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listos para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base tiene 6.738.423.808 parametros (aproximadamente 7B) con arquitectura LlamaForCausalLM y una ventana de contexto maxima de 2.048 tokens. El ajuste fino se realizo sobre el dataset ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered, lo que elimina las restricciones de contenido del modelo original. El repositorio ocupa 21,8 GB e incluye cuatro cuantizaciones con tamanos entre 4,18 GB (Q4_K_M) y 7,16 GB (Q8_0).

Su relevancia actual reside en que permite ejecutar un modelo de 7B en hardware de consumo (GPU con 8 GB de VRAM o incluso CPU) sin dependencias de red ni servicios en la nube, con la particularidad de que el modelo no aplica filtros de contenido en las respuestas. La licencia es "other", lo que obliga a revisar los terminos del modelo base antes de cualquier uso comercial.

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
| Formato de pesos | GGUF (tambien disponible el modelo base en PyTorch/safetensors) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 1 de 7B, un transformer decoder-only con atencion causal estandar, entrenado originalmente por Meta y ajustado posteriormente por WizardLM (Microsoft) y luego por QuixiAI para eliminar la censura. El modelo base QuixiAI/WizardLM-7B-Uncensored se entreno sobre el dataset ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered, una version sin filtrar del conjunto de instrucciones evolutivo de WizardLM con 70.000 ejemplos.

La cuantizacion se realizo con llama.cpp mediante conversion estatica K-Quant. El corpus de calibracion empleado por ggufvault es "bartowski_v6 Hybrid", que combina Bartowski calibration_datav5.txt con teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (~20.480 tokens de calibracion). Esta mezcla busca preservar el rendimiento en chat multi-turno, tool calling, razonamiento matematico y codigo tras la cuantizacion. No se dispone de informacion sobre si el ajuste fino original empleo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles (idiomas soportados no disponibles, pero el dataset de entrenamiento es predominantemente en ingles).
- Razonamiento y respuesta a instrucciones de tipo chat multi-turno.
- Generacion de codigo, con calibracion especifica sobre instrucciones de Python.
- Razonamiento matematico basico (calibrado con GSM8K).
- Soporte de tool calling y function calling segun la calibracion del corpus, aunque no se documenta un formato de llamada a herramientas especifico.
- Respuestas sin filtros de contenido ("uncensored"), lo que permite tratar temas que otros modelos rechazan.
- No dispone de modo thinking, vision, audio ni capacidades multimodales.

## Casos de uso

- Asistente conversacional local sin conexion: el modelo puede gestionar conversaciones multi-turno dentro de su ventana de 2.048 tokens, ejecutandose en Ollama o llama.cpp sobre un portatil con GPU de 8 GB, lo que lo hace adecuado para entornos con requisitos de privacidad.
- Generacion de codigo en pipelines locales: su calibracion con python_code_instructions_18k_alpaca permite usarlo como autocompletado o generador de scripts en herramientas de desarrollo offline (LM Studio, Jan) sin enviar codigo a servicios externos.
- Prototipado de agentes y tool calling: aunque sin formato de herramientas documentado, la calibracion con OpenHermes-2.5 facilita experimentar con function calling en llama-server expuesto como API compatible con OpenAI.
- Investigacion sobre alineacion y censura: al ser una variante "uncensored", sirve para estudiar diferencias de comportamiento frente a modelos alineados, analizando que tipos de solicitudes acepta y como responde.
- Educacion y pruebas de seguridad: util para evaluar riesgos de modelos sin filtros en entornos controlados, comparando respuestas con modelos censurados sobre el mismo prompt.
- Despliegue en dispositivos de borde: con la cuantizacion Q4_K_M (4,18 GB) cabe en GPUs consumer de 6-8 GB o en CPU con 5,1 GB de RAM, lo que permite integrarlo en aplicaciones de escritorio o Raspberry Pi de gama alta.
- Generacion de texto creativo sin restricciones: para usuarios que necesitan ficcion o guiones con temas que los modelos comerciales rechazan, siempre que el uso cumpla la legislacion aplicable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el corpus de calibracion y los tamanos de fichero, sin metricas de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (segun la model card):
  - Q8_0: ~8,8 GB
  - Q6_K: ~6,8 GB
  - Q5_K_M: ~6,0 GB
  - Q4_K_M: ~5,1 GB
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M/Q5_K_M (RTX 3060 8 GB, RTX 4060, RTX 4070, RTX 4090); para Q8_0 se recomienda 10 GB o mas (RTX 3080 10 GB, RTX 4080, A100, H100).
- Cabe en GPU consumer: si, en RTX 3060/4060/4070 con cuantizaciones Q4_K_M o Q5_K_M; en GPUs de 4 GB solo cabria con cuantizaciones inferiores no incluidas en este repo (disponibles en la variante i1-GGUF).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server, llama serve), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI y llama-swap. Compatible con endpoints OpenAI.
- Latencia y throughput estimados: no disponible (no se publican datos de tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WizardLM-7B-Uncensored-GGUF (este) | ~7B | 2.048 | other | GGUF en HF, Ollama, LM Studio | Variante sin censura, cuantizaciones Q4-Q8 |
| WizardLM-7B (original, Microsoft) | ~7B | 2.048 | other (uso no comercial en versiones iniciales) | HF, GGUF de terceros | Modelo alineado, con filtros de contenido |
| Llama-2-7B-Chat | ~7B | 4.096 | Llama 2 Community License | HF, GGUF, Ollama | Contexto doble, alineado con RLHF, requiere aceptar licencia |
| Mistral-7B-Instruct-v0.2 | ~7B | 32.768 | Apache 2.0 | HF, GGUF, Ollama | Contexto mucho mayor, licencia permisiva, mejor rendimiento general |

La principal diferencia frente a alternativas es la ausencia de filtros de contenido y la licencia "other" heredada del modelo base, que puede restringir el uso comercial. En contexto y licencia, Mistral-7B-Instruct es claramente superior; en comportamiento sin censura, este modelo es la opcion especifica.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre datos sin filtrar (WizardLM_alpaca_evol_instruct_70k_unfiltered), es probable que reproduzca sesgos, lenguaje ofensivo o contenido inapropiado; no se han documentado evaluaciones de sesgo.
- Riesgo de alucinacion: como todo modelo de 7B de la generacion Llama 1, tiene tendencia a inventar hechos, especialmente en contextos largos o preguntas tecnicas especializadas.
- Limitacion de contexto: 2.048 tokens es una ventana corta para tareas modernas; no admite documentos extensos ni conversaciones muy largas sin truncado.
- Idioma: no se documentan idiomas soportados; el dataset de entrenamiento es mayoritariamente en ingles, por lo que el rendimiento en castellano sera previsiblemente inferior.
- Restricciones de licencia: la licencia es "other" y hereda las condiciones del modelo base QuixiAI/WizardLM-7B-Uncensored; es imprescindible revisar los terminos antes de uso comercial. La ausencia de filtros puede ademas incumplir politicas de plataformas o legislacion segun el pais.
- Caveat de produccion: la cuantizacion Q4_K_M introduce perdida de precision frente a BF16; para tareas sensibles se recomienda Q6_K o Q8_0. Ademas, el modelo no incluye plantilla de chat documentada en esta ficha, por lo que el formato de prompt debe verificarse en el modelo base.
- El repositorio tiene 0 likes y 1.559 descargas, lo que indica una validacion comunitaria limitada; conviene probar el modelo antes de adoptarlo en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-GGUF
- Modelo base: https://huggingface.co/QuixiAI/WizardLM-7B-Uncensored
- Variante i1-GGUF (iQuants): https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
