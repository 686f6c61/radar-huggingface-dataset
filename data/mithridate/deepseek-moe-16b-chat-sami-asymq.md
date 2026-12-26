# MIThridate/DeepSeek-MoE-16B-Chat-SAMI-AsymQ

## Resumen

DeepSeek-MoE-16B-Chat-SAMI-AsymQ es una cuantización GGUF experimental del modelo deepseek-ai/deepseek-moe-16b-chat, publicada por el usuario MIThridate en Hugging Face. Se trata de una variante con cuantización asimétrica en múltiples niveles (Q8_0, Q5_K, Q4_K y Q3_K según el bloque de pesos) combinada con ablación direccional de columnas en los expertos enrutados, diseñada para ejecutarse en llama.cpp con descarga de los expertos MoE a la CPU (`--cpu-moe` / `-cmoe`) y apenas unos 2,1 GB de VRAM en GPU.

El objetivo declarado por el autor es la inferencia desacoplada de memoria en hardware de gama baja: una GTX 1060 de 6 GB junto con 16-32 GB de RAM DDR4, obteniendo entre 22,5 y 26 tokens por segundo. El modelo base es un MoE de 16,4 mil millones de parámetros totales con aproximadamente 2,8 mil millones de parámetros activos por token y una ventana de contexto de 4K tokens.

Su relevancia es acotada pero técnica: sirve como banco de pruebas para la ejecución de MoE dispersos en GPUs con poca memoria y para medir el impacto de cirugía de pesos (ablación y cuantización agresiva) sobre modelos conversacionales multilingües con soporte de rumano, inglés y chino. El autor advierte explícitamente de que es una prueba de concepto de investigación y no un checkpoint certificado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (DeepSeek-MoE), con expertos compartidos y expertos enrutados de granularidad fina |
| Parametros totales | 16.375.728.128 (16,4 B) |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | 4.096 tokens (configuracion recomendada `-c 4096`) |
| Tipos de cuantizacion | GGUF asimetrica multi-nivel: Q8_0 / Q5_K / Q4_K / Q3_K (perfil denominado SAMI-AsymQ) |
| Idiomas soportados | Rumano (ro), ingles (en), chino (zh) |
| Licencia | deepseek-license (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (un unico archivo, 8,5 GB) |

## Arquitectura y entrenamiento

El modelo base deepseek-ai/deepseek-moe-16b-chat emplea una arquitectura Mixture-of-Experts de DeepSeek Labs descrita en el articulo arXiv:2401.06066. Su rasgo distintivo es la combinacion de expertos compartidos (siempre activos) con expertos enrutados de granularidad fina, lo que reduce el coste computacional por token frente a un modelo denso de 16,4 B y permite que solo una fraccion de los pesos intervenga en cada paso de generacion. La capa de atencion y los cabezales de enrutamiento son densos, mientras que los expertos enrutados son dispersos.

Esta variante concreta no se ha reentrenado: parte del checkpoint conversacional de DeepSeek y le aplica dos transformaciones. Por un lado, una cuantizacion asimetrica por capas y bloques que asigna precisiones distintas (Q8_0, Q5_K, Q4_K, Q3_K) segun la sensibilidad de cada matriz; por otro, una ablacion direccional de columnas sobre pesos seleccionados, descrita por el autor como cirugia de pesos dirigida. El autor etiqueta el resultado como "ablated" y "decontaminated" y lo declara no censurado, aunque no se documentan en la model card los detalles del proceso de decontaminacion ni el metodo exacto de seleccion de columnas.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplico RLHF o DPO en el modelo base mas alla de lo que figure en la documentacion original de DeepSeek.

## Capacidades

- Generacion de texto conversacional multi-turno con formato de chat (`/v1/chat/completions`).
- Razonamiento en modelos de tipo MoE con expertos compartidos y enrutamiento disperso, orientado a consultas tecnicas y explicativas.
- Capacidad de codigo y matematicas heredada del modelo base; el autor afirma que las evaluaciones internas muestran una retencion del nucleo de razonamiento con un delta inferior al 0,6% en MMLU, GSM8K, ARC y HumanEval, aunque no se publican los valores absolutos.
- Soporte multilingue limitado a rumano, ingles y chino.
- Servido mediante API compatible con OpenAI a traves de `llama-server`.
- Ejecucion con descarga de expertos MoE a RAM de host (`-cmoe`), lo que permite usar modelos de 16B en GPUs de 6 GB.
- No se documentan capacidades de vision, audio, tool calling ni modo de pensamiento dedicado (etiquetas think) en la informacion proporcionada.

## Casos de uso

- Experimentacion con MoE de bajo consumo de VRAM: permite cargar un modelo de 16,4 B en una GTX 1060 de 6 GB dejando los expertos en DDR4, util para laboratorios con equipos reciclados.
- Evaluacion de tecnicas de cuantizacion asimetrica: sirve para comparar el perfil SAMI-AsymQ frente a cuantizaciones homogeneas Q4_K_M o Q5_K_M en condiciones controladas.
- Investigacion sobre cirugia de pesos: el checkpoint permite medir como afecta la ablacion direccional de columnas al enrutamiento de expertos y a la calidad de respuesta en dominios concretos.
- Asistente tecnico en rumano: el modelo cubre rumano junto con ingles y chino, algo poco frecuente en MoE abiertos, por lo que puede emplearse en prototipos de soporte tecnico en esa lengua.
- Reproduccion de benchmarks de hardware: los datos de telemetria publicados (TTFT de 0,95 s, 48,5 tok/s de ingesta de prompt, 22,5-26 tok/s de generacion) permiten validar configuraciones de llama.cpp en CPUs de 6 nucleos.
- Pruebas de integracion de llama-server con clientes compatibles con OpenAI: el autor ofrece ejemplos con cURL y Python para desplegar un endpoint local en `127.0.0.1:8080`.
- Base para prototipos de generacion de codigo y explicaciones tecnicas en local, siempre que se asuma la ausencia de certificacion de produccion.

## Benchmarks y rendimiento

El autor reporta telemetria de hardware, no resultados de benchmarks publicos absolutos. La unica referencia a calidad es una afirmacion interna ("<0,6% de delta en MMLU, GSM8K, ARC y HumanEval") sin cifras por benchmark, por lo que no se puede construir una tabla comparativa fiable.

| Metrica | Valor medido | Condiciones |
|---|---|---|
| Velocidad de ingesta de prompt | 48,5 tokens/s | Evaluacion por lotes |
| Throughput de generacion | 22,5 - 26,0 tokens/s | Generacion sostenida, greedy/sampling |
| Time-to-first-token (TTFT) | 0,95 s | Inicio directo de respuesta |
| VRAM consumida | 2.150 MiB / 6.144 MiB | GPU GTX 1060 6 GB |
| RAM de host para expertos | ~6,4 GB | DDR4-2666, 32 GB |

Hardware de medida: Intel Core i5-8400 (6 nucleos a 2,80 GHz), 32 GB DDR4-2666 y NVIDIA GeForce GTX 1060 6 GB con driver 535+ en Linux x86_64.

## Requisitos de hardware

- VRAM: aproximadamente 2,1 GB para capas densas y cabezales de enrutamiento con `-ngl 99 -cmoe`. El widget de compatibilidad de Hugging Face marca incompatibilidad porque evalua la residencia completa del modelo en GPU, no el modo con descarga de expertos a CPU.
- RAM de host: unos 6,4 GB para los expertos enrutados; el autor recomienda entre 16 y 32 GB de DDR4.
- GPU recomendadas: el autor valida con NVIDIA GeForce GTX 1060 6 GB; tarjetas con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) podrian alojar mas capas en GPU, aunque no se publican mediciones en esas configuraciones. No hay datos disponibles para A100 ni H100.
- Despliegue: llama.cpp build b11300 o posterior con soporte de `--cpu-moe` (`-cmoe`), a traves de `llama-server` con API compatible con OpenAI. No se documenta soporte de vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: TTFT de 0,95 s, 48,5 tok/s de ingesta de prompt y 22,5-26 tok/s de generacion en el hardware descrito.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-MoE-16B-Chat-SAMI-AsymQ | 16,4 B | 4.096 | deepseek-license | GGUF, llama.cpp |
| deepseek-ai/deepseek-moe-16b-chat (base) | 16,4 B | 4.096 | deepseek-license | Safetensors en Hugging Face |
| Otras variantes GGUF de DeepSeek-MoE-16B-Chat | 16,4 B | 4.096 | deepseek-license | GGUF, llama.cpp |

No se dispone en la informacion proporcionada de datos comparativos de modelos alternativos de la misma categoria (por ejemplo, MoE de tamano similar de otros proveedores) ni de resultados de rendimiento de las otras variantes GGUF, por lo que la comparativa se limita al modelo base y a su familia de cuantizaciones.

## Limitaciones y advertencias

- Checkpoint experimental de prueba de concepto: el propio autor lo declara no certificado para produccion y destinado a investigacion, benchmarking de hardware y experimentacion local.
- Riesgo de regresiones: laablacion de pesos puede provocar anomalias de enrutamiento, degradacion de sintaxis o comportamientos inesperados en casos limite, aunque el autor reporte un delta inferior al 0,6% en sus evaluaciones internas.
- La ventana de contexto efectiva recomendada es de 4.096 tokens; no se documenta soporte de contextos mayores.
- El multilingue se limita a rumano, ingles y chino; el rendimiento en castellano no esta evaluado.
- La cuantizacion Q4_K/Q3_K y la ablacion pueden incrementar la tasa de alucinacion frente al modelo base, aunque no se aportan mediciones de factibilidad o veracidad.
- La etiqueta "uncensored" implica filtros de seguridad reducidos o inexistentes: no es apto para despliegues orientados al publico sin capas de moderacion adicionales.
- Licencia deepseek-license: es necesario revisar el archivo LICENSE-MODEL del repositorio de DeepSeek antes de cualquier uso comercial, ya que impone condiciones especificas que no se detallan en la model card.
- Sesgos: no se proporciona informacion sobre sesgos conocidos del modelo base ni sobre el efecto de la ablacion en este aspecto.
- El widget de compatibilidad de Hugging Face puede marcar el modelo como incompatible por evaluar la residencia total en VRAM; esto es una limitacion del widget, no del despliegue con `-cmoe`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIThridate/DeepSeek-MoE-16B-Chat-SAMI-AsymQ
- Modelo base: https://huggingface.co/deepseek-ai/deepseek-moe-16b-chat
- Licencia DeepSeek: https://github.com/deepseek-ai/DeepSeek-MoE/blob/main/LICENSE-MODEL
- Articulo arXiv de referencia: https://arxiv.org/abs/2401.06066
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
