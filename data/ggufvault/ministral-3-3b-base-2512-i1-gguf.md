# ggufvault/Ministral-3-3B-Base-2512-i1-GGUF

## Resumen

Ministral-3-3B-Base-2512-i1-GGUF es la version cuantizada en formato GGUF de Ministral-3-3B-Base-2512, un modelo de lenguaje base de la familia Ministral desarrollada por Mistral AI. Esta edicion corre a cargo de ggufvault y aplica cuantizacion no lineal de tipo `IQ*` generada con llama.cpp sobre el modelo original de 3,43B parametros segun los metadatos del Hub (3,85B segun la model card), pensada para despliegue local en GPU de consumo.

El modelo esta orientado a generacion de texto multilingue y funciona como base (no instruct), por lo que no incorpora un ajuste de alineamiento conversacional predefinido. Su relevancia practica radica en que comprime el modelo a 1,84-2,19 GB en disco con perfiles de cuantizacion calibrados con un corpus mixto (chat, tool calling, matematicas y codigo), permitiendo ejecutar un modelo de 3B parametros en tarjetas con menos de 3 GB de VRAM efectiva.

La licencia Apache-2.0, el soporte de 8 idiomas y la compatibilidad con llama.cpp, Ollama, LM Studio, Jan y servidores compatibles con OpenAI lo convierten en una opcion candidata para prototipado y despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformer decoder-only, clase Mistral3) |
| Parametros totales | 3.429.006.336 segun metadatos del Hub; la model card indica 3,85B |
| Parametros activos | no disponible (no es MoE, segun la informacion proporcionada) |
| Longitud de contexto | no disponible en la model card (los ejemplos de ejecucion usan `-c 8192`) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (peri iMatrix, con proteccion de tensores de salida y embedding en Q8_0); los K-Quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en otro repositorio |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); el modelo base esta en safetensors y se carga con transformers |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `Mistral3ForConditionalGeneration`, la clase Mistral3 empleada por Mistral AI en su familia Ministral-3. Se trata de un transformer decoder-only de aproximadamente 3,4-3,9B parametros. No se documentan en la informacion disponible ni el numero de tokens de entrenamiento, ni la composicion del dataset original, ni si el modelo base paso por fases de RLHF o DPO. Al ser una variante base, cabe esperar que no haya sido alineado para seguimiento estricto de instrucciones, pero este extremo no se confirma en la documentacion proporcionada.

Lo que si se documenta es el proceso de cuantizacion: ggufvault aplica cuantizaciones no lineales del tipo `IQ*` con iMatrices calculadas sobre un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid, con mezcla de chat, tool calling, codigo y cadena de pensamiento). Ese corpus combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. Ademas se aplica un perfil de proteccion de tensores (`sota_protect`) que mantiene las capas de salida y embedding en Q8_0 para limitar la degradacion de perplejidad.

Las tres variantes disponibles tienen tamanos y bits por peso declarados por el autor: IQ4_NL con 2,19 GB (~4,50 bpw), IQ4_XS con 2,10 GB (~4,25 bpw) e IQ3_M con 1,84 GB (~3,66 bpw). El prompt format documentado sigue la convencion Mistral, con etiquetas de sistema e instruccion y tokens de parada `[/INST]` y `</s>`.

## Capacidades

- Generacion de texto autoregresiva multilingue en ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino.
- Capacidad de razonamiento matematico y resolucion de problemas, reforzada en la calibracion mediante datos de GSM8K (aunque el modelo no incorpora modo razonamiento explicito documentado).
- Generacion de codigo en varios lenguajes, con calibracion que incluye instrucciones de codigo Python.
- Soporte de tool calling y function calling heredado del formato Mistral y de la mezcla de calibracion, siempre que el prompt se construya correctamente con la plantilla Mistral.
- Compatibilidad con flujos de agente multi-paso a traves de los runtimes que lo sirven (llama.cpp server con API compatible OpenAI, Ollama, LM Studio, Open WebUI).
- Al ser un modelo base, no dispone de un ajuste instruct por defecto: para tareas de seguimiento de instrucciones conviene aplicar prompt engineering cuidadoso o fine-tuning posterior.
- Capacidad multimodal no confirmada en la informacion disponible: la clase de arquitectura `ForConditionalGeneration` podria admitir vision en el modelo original, pero la model card solo documenta generacion de texto.
- Soporte de ejecucion con Flash Attention y offload completo de capas a GPU (`-ngl 99 -fa auto`) en llama.cpp.

## Casos de uso

- Generacion de texto en entornos de baja VRAM: con IQ4_XS (2,10 GB) o IQ3_M (1,84 GB) se puede ejecutar el modelo en tarjetas de 4 GB o incluso en CPUs modernas con 4-6 GB de RAM, lo que habilita demos locales sin servidor.
- Prototipado de asistentes multilingues: al cubrir 8 idiomas y aceptar prompts con rol de sistema, sirve para pruebas rapidas de generacion en espanol, frances, aleman, chino, etc., antes de invertir en modelos mayores.
- Generacion asistida de codigo en pipelines locales: la calibracion incluye instrucciones de codigo Python y el modelo puede integrarse con llama-server compatible OpenAI para autocompletado o generacion de fragmentos en herramientas como Continue o Aider.
- Fine-tuning sobre base compacta: al ser un modelo base con licencia Apache-2.0, se puede partir del original en safetensors para ajustar con LoRA/QLoRA y luego cuantizar el resultado con llama.cpp, partiendo de un coste de entrenamiento asequible.
- Investigacion en cuantizacion: el repositorio documenta tres perfiles IQ con corpus y composicion especificos, lo que lo convierte en un caso practico para evaluar la perdida de calidad entre IQ3_M, IQ4_XS e IQ4_NL frente al modelo original.
- Servicio de chat en entornos aislados (edge u on-premise): con llama-server o Ollama y la API OpenAI compatible, se puede exponer un endpoint para aplicaciones internas sin salida a internet, cumpliendo requisitos de privacidad.
- Generacion de texto sintetico para data augmentation: el modelo puede producir variaciones de prompts en varios idiomas para entrenar clasificadores o detectores con recursos limitados.
- Evaluacion comparativa de cuantizaciones: la existencia de Q8_0/Q6_K/Q5_K_M/Q4_K_M en un repositorio hermano permite trazar curvas de calidad frente a tamano sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona cualitativamente que IQ4_NL supera a Q4_K_S, IQ3_M supera a Q3_K_M y que IQ4_XS cubre el equilibrio calidad/tamano, pero no aporta cifras de MMLU, HumanEval, GSM8K ni perplejidad.

## Requisitos de hardware

- VRAM/RAM minima segun la tabla del autor: ~2,4 GB para IQ3_M (1,84 GB en disco), ~2,7 GB para IQ4_XS (2,10 GB) y ~2,8 GB para IQ4_NL (2,19 GB).
- Cabe en GPU de consumo: GTX 1650/RTX 3050 de 4 GB, RTX 3060/4060 de 8 GB, e incluso en portatiles con GPU integrada moderna usando offload parcial.
- Hardware de datacenter (A100, H100) innecesario para inferencia: el modelo es demasiado pequeno para aprovechar su ancho de banda; en esos entornos tendria sentido solo para despliegue multi-tenant.
- En CPU: viable con llama.cpp y 4-8 GB de RAM; el rendimiento dependera del numero de nucleos y del soporte de instrucciones vectoriales (AVX2/AVX512/NEON).
- Runtimes soportados: llama.cpp (CLI y server), Ollama (`ollama run hf.co/...:IQ4_XS`), LM Studio, Jan, KoboldCpp y Open WebUI. Los tags tambien mencionan vllm y mistral-common, aunque la model card no detalla la configuracion con vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada; los ejemplos usan `-ngl 99 -fa auto -c 8192` como configuracion recomendada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-3B-Base-2512 (i1-GGUF, este repo) | 3,43-3,85B | no disponible (ejemplos con 8192) | no publicado | Apache-2.0 | GGUF IQ4_NL/IQ4_XS/IQ3_M en ggufvault |
| Ministral-3-3B-Base-2512 (GGUF estandar, ggufvault) | 3,43-3,85B | no disponible | no publicado | Apache-2.0 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Mistral-7B-Base (repositorio oficial Mistral) | 7B | no disponible en esta informacion | no disponible | Apache-2.0 | safetensors y multiples GGUF de terceros |

La comparativa se limita al propio modelo y a variantes del mismo, ya que la informacion proporcionada no incluye fichas de otros modelos con cifras verificables. Los datos de Mistral-7B-Base se incluyen solo como referencia de la familia y no se han contrastado en esta busqueda.

## Limitaciones y advertencias

- Modelo base sin alineamiento instruct: no se garantiza el seguimiento de instrucciones, el uso correcto de etiquetas de chat ni la formacion de herramientas; es necesario prompt engineering o fine-tuning.
- Riesgo de alucinacion: al ser un modelo de 3B parametros entrenado probablemente con volumen limitado de datos, la tasa de afirmaciones incorrectas sera mayor que en modelos mas grandes. No hay evaluaciones publicadas que cuantifiquen este extremo.
- Cuantizacion IQ3_M: aunque el autor declare que supera a Q3_K_M, la compresion a ~3,66 bpw introduce degradacion detectable en tareas complejas (razonamiento largo, matematicas, codigo de varias funciones). Para produccion se recomienda IQ4_XS o IQ4_NL.
- Longitud de contexto no documentada: no se puede asumir una ventana de 128K o similar; los ejemplos usan `-c 8192` como referencia segura. Ventanas mayores pueden degradar la calidad o exceder la VRAM.
- Sesgos heredados del modelo base: no hay documentacion sobre filtros de contenido, datos de entrenamiento ni evaluaciones de sesgo; conviene validar en el dominio concreto antes de exponer al usuario final.
- Capacidad multimodal no confirmada: no usar la clase `ForConditionalGeneration` como evidencia de vision sin revisar la model card del modelo original mistralai/Ministral-3-3B-Base-2512.
- Licencia Apache-2.0: permite uso comercial sin regalias; sin embargo, el repositorio no aclara condiciones adicionales del modelo base original, por lo que conviene verificar la licencia de mistralai/Ministral-3-3B-Base-2512 antes de llevarlo a produccion.
- Estado del repositorio: cero descargas y cero likes en la fecha de consulta; no es un perfil ampliamente validado por la comunidad y deberia verificarse su reproducibilidad antes de usarlo en pipelines criticos.
- El prompt format documentado incluye etiquetas `[/INST]` y `</s>` como tokens de parada; el uso con plantillas diferentes (por ejemplo, chat templates de Ollama) puede producir respuestas mal truncadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Ministral-3-3B-Base-2512-i1-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Repositorio de cuantizaciones K-Quants estaticas: https://huggingface.co/ggufvault/Ministral-3-3B-Base-2512-GGUF
- Perfil del autor (ggufvault): https://huggingface.co/ggufvault
- Descarga directa IQ4_XS: https://huggingface.co/ggufvault/Ministral-3-3B-Base-2512-i1-GGUF/resolve/main/Ministral-3-3B-Base-2512.i1-IQ4_XS.gguf
- Descarga directa IQ4_NL: https://huggingface.co/ggufvault/Ministral-3-3B-Base-2512-i1-GGUF/resolve/main/Ministral-3-3B-Base-2512.i1-IQ4_NL.gguf
- Descarga directa IQ3_M: https://huggingface.co/ggufvault/Ministral-3-3B-Base-2512-i1-GGUF/resolve/main/Ministral-3-3B-Base-2512.i1-IQ3_M.gguf
- llama.cpp (runtime de cuantizacion e inferencia): https://github.com/ggml-org/llama.cpp
