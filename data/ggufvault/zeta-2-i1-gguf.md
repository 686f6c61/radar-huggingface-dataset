# ggufvault/zeta-2-i1-GGUF

## Resumen

zeta-2 i1-GGUF es la version cuantizada en formato GGUF del modelo zeta-2 de Zed Industries, preparada por ggufvault mediante llama.cpp. Se trata de un modelo de generacion de texto de 8.250.462.208 parametros (aproximadamente 8,25 mil millones) orientado a tareas de edicion de codigo, con soporte de prediccion de ediciones y sugerencia de siguiente edicion, segun las etiquetas de la model card.

El modelo base desciende de ByteDance-Seed/Seed-Coder-8B-Base, lo que lo situa en la familia de modelos de codigo de 8B. La cuantizacion publicada en este repositorio es IQ4_XS con iMatrix (perfil de proteccion de tensores denominado sota_protect sobre el corpus de calibracion bartowski_v6), que produce un archivo de 5,17 GB y requiere aproximadamente 6,3 GB de RAM o VRAM. El contexto maximo declarado es de 32.768 tokens.

Su relevancia practica radica en que permite ejecutar un modelo de codigo de 8,25B en hardware de consumo con un equilibrio razonable de calidad y tamano, con pesos listos para Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La licencia es apache-2.0, por lo que el uso comercial esta permitido. El repositorio no presenta descargas ni likes en el momento de la consulta y solo publica una cuantizacion (IQ4_XS); las variantes K-quant estaticas se distribuyen en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal, familia Llama) |
| Parametros totales | 8.250.462.208 (~8,25B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_XS con iMatrix (~4,25 bpw); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repositorio ggufvault/zeta-2-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado para llama.cpp) |
| Modelo base | zed-industries/zeta-2 |
| Linaje ascendente | ByteDance-Seed/Seed-Coder-8B-Base |
| Tamano del repo | 5,2 GB |
| Archivo publicado | zeta-2.i1-IQ4_XS.gguf (5,17 GB) |
| RAM/VRAM minimos declarados | ~6,3 GB |
| Corpus de calibracion | bartowski_v6 (GGUFVault v6 Hybrid: chat + tool + code + CoT) |

## Arquitectura y entrenamiento

La arquitectura es LlamaForCausalLM, es decir, un transformer causal denso de la familia Llama, con 8,25B de parametros totales y sin mezcla de expertos. Hereda el linaje de ByteDance-Seed/Seed-Coder-8B-Base, un modelo base preentrenado predominantemente sobre codigo, sobre el que Zed Industries ha construido zeta-2 y ha anadido capacidades de prediccion de ediciones y sugerencia de siguiente edicion.

La cuantizacion se ha realizado con llama.cpp usando cuantizacion no lineal compacta IQ* con proteccion de los tensores de salida y de embedding en Q8_0, y un perfil de proteccion de tensores denominado sota_protect. El corpus de calibracion es bartowski_v6, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca: una mezcla estratificada de chat multiturno, function/tool calling, razonamiento matematico de tipo cadena de pensamiento y fragmentos de codigo. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion detallada del dataset ni uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y codigo en ingles, con el modelo base preentrenado sobre codigo (linaje Seed-Coder-8B-Base).
- Prediccion de ediciones (edit-prediction) y sugerencia de siguiente edicion (next-edit-suggestion), segun las etiquetas del repositorio.
- Razonamiento matematico en tareas de tipo cadena de pensamiento, dado que el corpus de calibracion incluye gsm8k.
- Function/tool calling: el corpus de calibracion incluye datos de herramientas y la model card recomienda configuraciones de servidor OpenAI compatibles.
- Soporte de conversaciones multiturno de chat, con datos de OpenHermes-2.5 en la calibracion.
- Contexto de hasta 32.768 tokens, adecuado para repositorios o conversaciones largas.
- Despliegue como servidor OpenAI compatible mediante llama-server y Ollama.
- Capacidad de ejecucion local en GPU de consumo mediante offload completo (-ngl 99) y Flash Attention.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Autocompletado y sugerencia de siguiente edicion en editores de codigo: el modelo esta etiquetado especificamente con edit-prediction y next-edit-suggestion, y su tamano de 8,25B con cuantizacion IQ4_XS (5,17 GB) lo hace viable en una GPU de consumo o en un portatil con 8 GB de VRAM, permitiendo inferencia local de baja latencia en el flujo de edicion.
- Asistente de codigo integrado en el IDE por el propio autor del modelo base: dado su linaje Seed-Coder-8B-Base, resulta adecuado para generacion de funciones, refactorizaciones y explicacion de codigo en ingles dentro de una herramienta tipo Zed.
- Revision de codigo en pipelines de CI/CD: mediante llama-server en modo OpenAI compatible, el modelo puede exponerse como endpoint interno para generar sugerencias de parche, resumenes de cambios o comprobaciones de estilo con tool calling.
- Asistente conversacional tecnico local con privacidad: al ejecutarse en Ollama, llama.cpp o LM Studio, el modelo no envia datos a terceros, lo que encaja en entornos con codigo propietario y requisitos de confidencialidad.
- Generacion de pruebas unitarias a partir de codigo existente: la ventana de 32.768 tokens permite pasar archivos completos o varios modulos como contexto, y la calibracion sobre instrucciones de Python (iamtarun/python_code_instructions_18k_alpaca) refuerza ese uso.
- Tutoria en razonamiento matematico basico: el modelo ha sido calibrado sobre gsm8k y puede resolver y explicar problemas aritmeticos de varios pasos en un despliegue local de bajo coste.
- Prototipado de agentes con function calling en local: el soporte de servidor OpenAI y la calibracion con datos de herramientas permiten construir flujos agenticos de un paso o varios sin depender de APIs externas.
- Investigacion y evaluacion de cuantizacion IQ4_XS frente a K-quants: el repositorio permite comparar una cuantizacion compacta iMatrix (5,17 GB) con las Q8_0, Q6_K, Q5_K_M y Q4_K_M del repositorio ggufvault/zeta-2-GGUF sobre el mismo modelo base.

## Benchmarks y rendimiento

La model card no publica benchmarks propios de zeta-2. Reproduce, como referencia previa a la cuantizacion, los resultados del modelo ByteDance-Seed/Seed-Coder-8B-Base:

| Modelo | HumanEval | MBPP | MultiPL-E | cruxeval-O |
|---|---:|---:|---:|---:|
| DeepSeek-Coder-6.7B-Base | 47,6 | 70,2 | 44,7 | 41,0 |
| OpenCoder-8B-Base | 66,5 | 79,9 | 61,0 | 43,9 |
| Qwen2.5-Coder-7B | 72,0 | 79,4 | 58,8 | 56,0 |
| Seed-Coder-8B-Base | 77,4 | 82,0 | 67,6 | 54,8 |

Estos datos corresponden al modelo ascendente Seed-Coder-8B-Base, no directamente a zeta-2 ni a la cuantizacion IQ4_XS. No se han publicado resultados de benchmarks de zeta-2 ni de la version cuantizada en la informacion disponible, por lo que se desconoce la degradacion exacta introducida por la cuantizacion.

## Requisitos de hardware

- VRAM/RAM estimada: ~6,3 GB minimos para la cuantizacion IQ4_XS (archivo de 5,17 GB). El repositorio solo publica esta cuantizacion.
- GPU de consumo: cabe en tarjetas con 8 GB de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070) con margen justo; en tarjetas de 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4080) con contexto amplio activado.
- GPU profesional: A100, H100 o L40S soportan el modelo con holgura, si bien el tamano esta claramente orientado a GPU de consumo.
- Despliegue: llama.cpp (llama-cli, llama-server, llama serve), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI. El repositorio incluye configuraciones para Ollama (Modelfile con num_ctx 32768 y temperatura 0.7) y llama-swap.
- Parametros recomendados: -ngl 99 para offload completo en GPU y -fa auto para Flash Attention; -c 32768 para usar el contexto maximo o -c 16384 para reducir memoria.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| zeta-2 (ggufvault/zeta-2-i1-GGUF) | 8,25B | 32.768 tokens | apache-2.0 | GGUF (IQ4_XS) | Cuantizacion iMatrix, orientada a edicion de codigo |
| Seed-Coder-8B-Base | 8B | No disponible en esta ficha | No disponible en esta ficha | Pesos transformers | Modelo ascendente; referencia de los benchmarks mostrados |
| Qwen2.5-Coder-7B | 7B | No disponible en esta ficha | No disponible en esta ficha | Disponible en formatos multiples | Referencia en la tabla de benchmarks (HumanEval 72,0) |
| OpenCoder-8B-Base | 8B | No disponible en esta ficha | No disponible en esta ficha | Pesos transformers | Referencia en la tabla de benchmarks (HumanEval 66,5) |
| DeepSeek-Coder-6.7B-Base | 6,7B | No disponible en esta ficha | No disponible en esta ficha | Pesos transformers | Referencia en la tabla de benchmarks (HumanEval 47,6) |

La comparativa de benchmarks detallada aparece en la seccion anterior; los datos de contexto, licencia y disponibilidad de los modelos alternativos no se han facilitado en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la informacion disponible. Al ser un modelo entrenado principalmente sobre codigo y datos en ingles, es probable que arrastre sesgos de esos corpus, aunque no hay evidencia publicada en la ficha.
- Riesgo de alucinacion: como todo modelo generativo, puede producir APIs, funciones o dependencias inexistentes; en tareas de edicion de codigo conviene validar el resultado.
- Idioma: el modelo declara exclusivamente ingles (en); el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto: el maximo declarado es de 32.768 tokens, pero la calidad en ventanas muy largas no esta verificada en los datos disponibles.
- Cuantizacion: la version IQ4_XS introduce una perdida de precision respecto a los pesos originales. No se han publicado mediciones del impacto de la cuantizacion sobre HumanEval, MBPP, MultiPL-E o cruxeval-O para zeta-2.
- Licencia: apache-2.0 permite uso comercial con atribucion; no obstante, conviene revisar las condiciones del modelo base zed-industries/zeta-2 y del ascendente ByteDance-Seed/Seed-Coder-8B-Base antes de un despliegue en produccion.
- Madurez del repositorio: el repositorio lleva publicado muy poco tiempo (creado y actualizado el 2026-12-27) y registra 0 descargas y 0 likes, por lo que no existe validacion de la comunidad sobre la calidad de la cuantizacion.
- Solo se publica una cuantizacion (IQ4_XS); si se necesita mayor precision hay que acudir al repositorio ggufvault/zeta-2-GGUF.
- La model card no documenta el proceso de alineamiento (RLHF/DPO) del modelo base, por lo que se desconoce su grado de seguimiento de instrucciones.

## Enlaces

- Repositorio Hugging Face (cuantizacion IQ4_XS): https://huggingface.co/ggufvault/zeta-2-i1-GGUF
- Modelo base zeta-2: https://huggingface.co/zed-industries/zeta-2
- Linaje ascendente Seed-Coder-8B-Base: https://huggingface.co/ByteDance-Seed/Seed-Coder-8B-Base
- Repositorio de K-quants estaticos: https://huggingface.co/ggufvault/zeta-2-GGUF
- Perfil de ggufvault en Hugging Face: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo GGUF IQ4_XS: https://huggingface.co/ggufvault/zeta-2-i1-GGUF/resolve/main/zeta-2.i1-IQ4_XS.gguf
- Dataset de calibracion OpenHermes-2.5: https://huggingface.co/teknium/OpenHermes-2.5
- Dataset de calibracion GSM8K: https://huggingface.co/openai/gsm8k
- Dataset de calibracion Python Code Instructions 18k Alpaca: https://huggingface.co/iamtarun/python_code_instructions_18k_alpaca
