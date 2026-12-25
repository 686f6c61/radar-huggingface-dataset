# ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-i1-GGUF

## Resumen

DeepSeek-R1-Distill-Qwen-1.5B-i1-GGUF es la version cuantizada en formato GGUF del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto de 1,78 mil millones de parametros, obtenido mediante destilacion del modelo razonador DeepSeek-R1 sobre la arquitectura Qwen2, y reempaquetado para su ejecucion local en runtimes compatibles con llama.cpp como Ollama, LM Studio, Jan u Open WebUI.

La relevancia de esta ficha reside en que ofrece una de las variantes mas ligeras de la familia R1: un modelo capaz de generar cadenas de razonamiento (a traves de etiquetas think) y de seguir plantillas de conversacion ChatML, con una ventana de contexto declarada de 131.072 tokens, en un tamano que puede ejecutarse en hardware de consumo. Las cuantizaciones publicadas en este repositorio emplean el esquema iMatrix con tipos IQ4_NL, IQ4_XS e IQ3_M, con un perfil de proteccion de tensores Q8_0 en embeddings y capas de salida.

El repositorio tiene un tamano aproximado de 3,5 GB, licencia MIT y esta orientado a despliegues locales y sin conexion. No se han publicado datos propios de benchmarks tras la cuantizacion; las cifras disponibles pertenecen al modelo base sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.777.088.000 (~1,78B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (esquema iMatrix / i1-GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien se distribuyen K-quants estandar en otro repositorio del autor) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2 con 1,78B de parametros. Sobre el se aplico un proceso de destilacion a partir del modelo razonador DeepSeek-R1, lo que permite al modelo generar trazas de razonamiento ante problemas complejos. La plantilla de chat es ChatML (Qwen / Thinking-Ready), copiada del modelo base, y admite el modo `--jinja` de llama.cpp. En el repositorio no se detallan datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esa informacion queda como no disponible.

La innovacion tecnica de esta publicacion concreta es la cuantizacion con iMatrix: se genera una matriz de calibracion especifica para el modelo y se aplica un perfil de proteccion de tensores (`sota_protect`, con proteccion Q8_0 en embeddings y salida). El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid), que combina texto de calibracion de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de conversacion multirronda, tool calling, cadena de pensamiento matematica y codigo. Los valores por defecto de muestreo del modelo base son temperatura 0,6 y top_p 0,95.

## Capacidades

- Generacion de texto conversacional multivuelta mediante plantilla ChatML.
- Razonamiento explicito paso a paso (etiquetas think) heredado de DeepSeek-R1.
- Razonamiento matematico, con entrenamiento de destilacion que incluye problemas de competicion.
- Generacion y analisis de codigo, con corpus de calibracion especifico para codigo.
- Seguimiento de instrucciones y formato estructurado (segun la configuracion del modelo base).
- Compatibilidad con tool calling si el runtime y la plantilla lo permiten; el corpus de calibracion incluye trazas de llamadas a funciones.
- Soporte de agentes y razonamiento multi-paso mediante cadenas de pensamiento.
- Ejecucion local sin conexion en llama.cpp, Ollama, LM Studio, Jan, Open WebUI.
- Capacidades multilingues: no documentadas en esta ficha (no disponible).

## Casos de uso

- Asistente conversacional local: el modelo mantiene conversaciones multivuelta con la plantilla ChatML y puede ejecutarse en portatiles o estaciones sin GPU dedicada.
- Resolucion de problemas matematicos paso a paso: su entrenamiento de destilacion sobre el modelo R1, junto con el corpus de calibracion que incluye GSM8K, lo hace adecuado para explicar razonamiento aritmetico y algebraico.
- Generacion asistida de codigo en entornos sin red: el corpus de calibracion contiene instrucciones de codigo Python, y el modelo puede integrarse en editores o asistentes locales (Ollama, LM Studio) para autocompletado y explicacion de fragmentos.
- Prototipado de agentes y flujos multi-paso: la plantilla de chat admite reasoning y la cuantizacion IQ4_NL mantiene un equilibrio razonable entre calidad y memoria, ideal para pruebas de agentes en maquinas de desarrollo.
- Despliegue en dispositivos de borde o Raspberry Pi con memoria limitada: las variantes IQ3_M e IQ4_XS reducen el peso a unos pocos GB, permitiendo inferencia en CPU.
- Filtrado y clasificacion de contenido con matiz: su capacidad de razonamiento permite generar justificaciones estructuradas para clasificaciones, util en pipelines de moderacion o etiquetado asistido.
- Educacion y tutoria interactiva: la tendencia a razonar explicitamente ayuda a mostrar al usuario el proceso de resolucion de un problema, util en entornos escolares o de formacion tecnica.

## Benchmarks y rendimiento

Las cifras disponibles son las del modelo base sin cuantizar. No se han publicado resultados de benchmarks medidos sobre las cuantizaciones IQ3_M, IQ4_XS e IQ4_NL.

Tabla de referencia del modelo base (comparativa ymetricas principales segun la model card):

| Modelo | AIME 2024 pass@1 | MATH-500 pass@1 | GPQA Diamond pass@1 | LiveCodeBench pass@1 | Codeforces rating |
|---|---|---|---|---|---|
| Claude-3.5-Sonnet-1022 | 16.0 | 78.3 | 65.0 | 33.8 | 717 |
| GPT-4o 0513 | 9.3 | 74.6 | 49.9 | 34.2 | 759 |
| DeepSeek V3 | 39.2 | 90.2 | 59.1 | - | 1134 |
| OpenAI o1-mini | 63.6 | 90.0 | 60.0 | 53.8 | 1820 |
| OpenAI o1-1217 | 79.2 | 96.4 | 75.7 | 63.4 | 2061 |
| DeepSeek R1 | 79.8 | 97.3 | 71.5 | 65.9 | 2029 |

Advertencia: esta tabla corresponde a modelos mucho mayores (R1 tiene 671B de parametros totales). No es directamente comparable con el modelo destilado de 1,5B. La model card no proporciona resultados especificos del modelo destilado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: IQ3_M ~1,2-1,5 GB; IQ4_XS ~1,4-1,8 GB; IQ4_NL ~1,6-2,0 GB. El repositorio completo ocupa 3,5 GB, pero cada archivo individual es menor.
- GPU recomendadas: cualquier GPU con 4 GB de VRAM o mas (RTX 3050 6GB, RTX 3060, RTX 4060, RTX 4090 sobran para este tamano). En GPU de datacenter (A100, H100) el modelo queda infrautilizado y se recomienda ejecutar en lote para amortizar coste.
- Cabe en GPU de consumo: si, con holgura en RTX 3060 o superiores; tambien en portatiles con GPU integrada de gama alta.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y cualquier runtime compatible con GGUF. La model card no menciona despliegue con vLLM ni TGI (vLLM puede soportar GGUF experimentalmente).
- Latencia y throughput estimados: no disponibles (no se publican cifras en la model card). En CPU con cuantizacion IQ4 el modelo suele ser interactivo en hardware moderno, pero no hay datos oficiales verificables.
- Es posible ejecutar en CPU: si, con llama.cpp, siendo el caso de uso tipico de las cuantizaciones IQ.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1,78B | 131.072 | MIT | safetensors (transformers) | Referencia de calidad sin cuantizar |
| ggufvault IQ4_NL (esta ficha) | 1,78B | 131.072 | MIT | GGUF | Cuantizacion iMatrix con proteccion Q8 |
| K-quants estandar del mismo autor (Q4_K_M, Q5_K_M) | 1,78B | 131.072 | MIT | GGUF | Repositorio hermano con K-quants clasicos |
| Qwen2.5-1.5B-Instruct (alternativa razonable) | 1,5B | 32.768 | Apache 2.0 | safetensors, GGUF | Menor contexto, sin razonamiento explicito |

No se dispone de datos publicados de benchmarks comparativos directos entre esta cuantizacion y las alternativas; se recomienda evaluar en el caso de uso concreto.

## Limitaciones y advertencias

- Alucinacion: como cualquier modelo de 1,5B, tiene mayor tendencia a inventar datos facticos que modelos mayores. Conviene verificar salidas en aplicaciones criticas.
- Sesgos conocidos: no hay evaluacion de sesgos documentada para esta cuantizacion; los sesgos del modelo base no se detallan en la informacion disponible.
- Contexto: la ventana declarada es de 131.072 tokens, pero las cuantizaciones agresivas (IQ3_M) pueden degradar la calidad en contextos muy largos respecto al modelo en precision completa.
- Cuantizacion: los archivos IQ3_M e IQ4_XS reducen calidad notablemente en tareas de razonamiento; para uso profesional se recomienda IQ4_NL o superiores, y Q5_K_M/Q6_K si la memoria lo permite.
- Idiomas: la model card no documenta los idiomas soportados; se desconoce si el modelo tiene un buen rendimiento en castellano.
- Licencia MIT: permite uso comercial, modificacion y redistribucion, siempre conservando el aviso de copyright. No se indican restricciones adicionales.
- Produccion: el modelo esta destinado a prototipado y despliegue en recursos limitados; para tareas de alto rendimiento se recomienda un modelo mayor o una cuantizacion de mayor precision.
- Etiquetas think: el formato de razonamiento suele ser sensible al muestreo (temperatura 0,6, top_p 0,95) y al prompt de sistema; conviene respetarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-i1-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio de K-quants del mismo autor: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion mencionado: `teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca`
