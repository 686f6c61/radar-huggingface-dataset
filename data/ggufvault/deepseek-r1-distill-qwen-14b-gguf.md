# ggufvault/DeepSeek-R1-Distill-Qwen-14B-GGUF

## Resumen

DeepSeek-R1-Distill-Qwen-14B-GGUF es la distribucion cuantizada en formato GGUF del modelo destilado DeepSeek-R1-Distill-Qwen-14B, desarrollado originalmente por DeepSeek y convertida a GGUF por el usuario ggufvault. Se trata de un modelo de lenguaje de 14.770.033.664 parametros (14,77B) con arquitectura Qwen2ForCausalLM, pensado para generacion de texto y razonamiento en local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de ejecutar un modelo de razonamiento de 14B en hardware de consumo o en servidores sin acceso a la version original sin cuantizar. Al ofrecer cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) construidas con llama.cpp, reduce el espacio en disco y la VRAM necesaria manteniendo una plantilla de chat compatible con el modo de pensamiento (etiquetas think) del modelo base.

Su relevancia actual radica en que combina una ventana de contexto de 131.072 tokens, licencia MIT y una calibracion multi-dominio (chat, tool calling, codigo y cadena de pensamiento) que lo hace adecuado para despliegues locales de agentes y asistentes tecnicos sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer causal) |
| Parametros totales | 14.770.033.664 (14,77B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas); iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 39,3 GB) |

## Arquitectura y entrenamiento

La arquitectura es Qwen2ForCausalLM, un transformer causal decoder-only con 14,77B de parametros totales y sin mezcla de expertos (no MoE). El modelo es una destilacion de DeepSeek-R1 sobre la base Qwen2 de 14B, orientada a razonamiento con cadena de pensamiento; la plantilla de chat es ChatML compatible con Qwen y lista para modo thinking (etiquetas think), copiada del modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-14B y compatible con `--jinja`. Los valores de muestreo por defecto en generation_config.json son temperature=0.6 y top_p=0.95.

La cuantizacion se realizo mediante conversion estatica K-Quant con llama.cpp. El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + codigo + CoT) y combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de preservar calidad en conversaciones multiturno, llamadas a funciones, matematicas con razonamiento y fragmentos de codigo. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion completa del dataset ni uso de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento con cadena de pensamiento (modo thinking mediante etiquetas think).
- Resolucion de problemas matematicos y de logica, heredada de la destilacion de DeepSeek-R1.
- Generacion y comprension de codigo, con soporte de instrucciones de programacion en el corpus de calibracion.
- Soporte de tool calling / function calling (segun la calibracion multi-dominio declarada).
- Conversaciones multiturno con plantilla ChatML compatible con Qwen.
- Ventana de contexto larga de 131.072 tokens para documentos extensos y conversaciones largas.
- Ejecucion local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multilingues: no disponibles en los metadatos; la model card no especifica idiomas.

## Casos de uso

- Asistente tecnico local de razonamiento: un desarrollador puede ejecutar el modelo en Ollama o LM Studio para resolver problemas de diagnostico y diseno con cadena de pensamiento visible, sin enviar datos a servicios externos y con licencia MIT.
- Generacion de codigo asistida en el IDE: gracias a la calibracion con python_code_instructions y a la plantilla ChatML, puede integrarse en extensiones o pipelines de revision de codigo para explicar funciones y proponer correcciones.
- Automatizacion de atencion al cliente con contexto largo: la ventana de 131.072 tokens permite gestionar conversaciones multiturno o historiales extensos, aunque la calidad multilingue no esta documentada.
- Agentes con tool calling en local: el modelo puede ejecutar flujos multi-paso con llamadas a funciones calibradas para tool calling, desplegado en Open WebUI o mediante llama.cpp.
- Analisis de documentos extensos: resumen y preguntas sobre contratos, informes tecnicos o manuales que caben en 128K tokens, con cuantizacion Q5_K_M o Q4_K_M para reducir VRAM.
- Prototipado de investigacion en razonamiento: uso del modelo destilado para experimentos de perplexidad, comparativas de cuantizacion y estudio de trazas de razonamiento con etiquetas think.
- Educacion y tutoria de matematicas: resolucion de problemas tipo GSM8K y MATH con explicacion paso a paso, ejecutable en una GPU de consumo con cuantizacion Q4_K_M.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks del modelo cuantizado GGUF. Las tablas que aparecen en el README corresponden a figuras de referencia del modelo base sin cuantizar (DeepSeek V3, DeepSeek R1, GPT-4o, Claude-3.5-Sonnet, o1-mini y o1-1217) y no contienen filas de DeepSeek-R1-Distill-Qwen-14B; ademas, la tabla de la model card se corta en la columna CodeForces rating. Por tanto:

No se han publicado resultados de benchmarks del modelo cuantizado en la informacion disponible.

| Benchmark (metrica) | GPT-4o-0513 | Resultado del modelo | Observacion |
|---|---|---|---|
| AIME 2024 pass@1 | 9.3 | no disponible | tabla base truncada |
| MATH-500 pass@1 | 74.6 | no disponible | tabla base truncada |
| GPQA Diamond pass@1 | 49.9 | no disponible | tabla base truncada |
| LiveCodeBench pass@1 | 32.9 | no disponible | tabla base truncada |

## Requisitos de hardware

- VRAM estimada para inferencia (14,77B): aproximadamente 16 GB en Q8_0, 12-13 GB en Q6_K, 10-11 GB en Q5_K_M y 8-9 GB en Q4_K_M (estimacion orientativa; la model card reparte 39,3 GB de repo entre todas las cuantizaciones).
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 131K y lotes grandes; RTX 4090 (24 GB) para Q8_0 con contexto moderado; RTX 3090/4080 (16-24 GB) para Q6_K y Q5_K_M.
- Cabe en GPU de consumo: si, en RTX 4090 con Q8_0 o Q6_K, y en GPUs de 8-12 GB con Q4_K_M o variantes iQuant IQ4_NL/IQ4_XS del repo i1-GGUF, siempre con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y runtime transformers/endpoints compatibles. El repo esta etiquetado como endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: el README menciona un repositorio separado de cuantizaciones ponderadas iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M) para reducir aun mas los requisitos de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/DeepSeek-R1-Distill-Qwen-14B-GGUF | 14,77B | 131.072 | MIT | GGUF | Este modelo; cuantizaciones K-Quant |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-14B | 14,77B | 131.072 | MIT | safetensors | Modelo base sin cuantizar; requiere mas VRAM (aprox. 28-30 GB en fp16/bf16) |
| ggufvault/DeepSeek-R1-Distill-Qwen-14B-i1-GGUF | 14,77B | 131.072 | MIT | GGUF | Variante con iQuants ponderados (IQ4_NL, IQ4_XS, IQ3_M) para menor memoria |
| Qwen2.5-14B-Instruct (referencia de familia) | 14,77B aprox. | no disponible | no disponible en esta ficha | no disponible | Alternativa de base Qwen2; no se dispone de datos comparativos en la informacion |

No se dispone de datos de benchmarks del modelo cuantizado frente a estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; no se especifican sesgos de genero, etnicos ni geograficos.
- Riesgo de alucinacion: inherente a los modelos de 14B destilados; el modo de razonamiento no elimina errores factuales, especialmente en conocimiento muy especifico.
- Limitaciones de contexto e idioma: los metadatos no indican idiomas soportados; la calidad en castellano y otros idiomas no esta verificada por el autor de la cuantizacion. El contexto maximo de 131K tokens puede degradar la calidad en cuantizaciones bajas (Q4_K_M) y requiere VRAM adicional.
- Restricciones de licencia: MIT, lo que permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar los terminos del modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-14B por si aplican condiciones adicionales.
- Caveats de produccion: las cuantizaciones estaticas K-Quant degradan la calidad respecto al modelo original; el README no publica evaluaciones de perplexidad ni benchmarks del modelo cuantizado, por lo que se recomienda evaluar en el caso de uso concreto antes de desplegar. El repo pesa 39,3 GB por incluir varias cuantizaciones; descargar solo el archivo necesario.
- El modelo no es MoE, por lo que cada token activa los 14,77B de parametros y el coste por token es mayor que en modelos MoE de parametros activos reducidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-14B-GGUF
- Repositorio i1-GGUF (iQuants): https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-14B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion bartowski_v6 (referencia): https://huggingface.co/datasets/bartowski/calibration_datav5
- teknium/OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- iamtarun/python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
