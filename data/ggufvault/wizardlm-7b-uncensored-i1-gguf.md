# ggufvault/WizardLM-7B-Uncensored-i1-GGUF

## Resumen
WizardLM-7B-Uncensored-i1-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo QuixiAI/WizardLM-7B-Uncensored, publicada por el usuario ggufvault. Se trata de una variante "uncensored" del modelo WizardLM de 7B, afinada sobre el dataset ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered, un conjunto de instrucciones evolutivas sin filtros de contenido. La arquitectura subyacente es LlamaForCausalLM, con aproximadamente 6.738 millones de parametros y una ventana de contexto maxima de 2.048 tokens.

El valor principal de esta ficha es practico: ofrece cuantizaciones no lineales del tipo IQ (IQ4_NL, IQ4_XS, IQ3_M) generadas con llama.cpp e imatrix, pensadas para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Los archivos van de 3,23 GB a 3,95 GB, lo que permite desplegar un modelo de 7B en GPUs de consumo con 4-6 GB de VRAM efectiva.

Es relevante ahora porque el ecosistema de inferencia local ha estandarizado GGUF como formato de facto, y estas cuantizaciones con calibracion por importancia buscan conservar mas precision que los K-quants clasicos al mismo tamano. No obstante, conviene tener presente que el modelo base es antiguo (familia Llama 1, contexto de 2K) y que la licencia "other" no especifica condiciones comerciales claras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, familia Llama) |
| Parametros totales | 6.738.423.808 (~6,74B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw) |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | other |
| Formato de pesos | GGUF (safetensors/PyTorch en el modelo base) |

## Arquitectura y entrenamiento
El modelo base es un transformer decoder-only de tipo Llama con atencion causal completa, 7B de parametros y contexto de 2.048 tokens. No contiene innovaciones de arquitectura modernas como atencion lineal, SSM o mezcla de expertos. El afinado del modelo base QuixiAI/WizardLM-7B-Uncensored se realizo sobre ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered, un dataset de instrucciones evolutivas sin filtrado de contenido, derivado del enfoque WizardLM (instrucciones evolucionadas de Alpaca). No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron fases de RLHF o DPO.

La contribucion de esta publicacion concreta es la cuantizacion. Se generaron pesos IQ con llama.cpp usando calibracion por importancia (imatrix) sobre un corpus hibrido denominado bartowski_v6, que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (~20.480 tokens de calibracion). La cuantizacion protege las tensores de embedding y salida con Q8_0 y aplica un perfil de proteccion de tensores ("sota_protect") para preservar capas sensibles.

## Capacidades
- Generacion de texto autoregresiva en modo chat y completado.
- Seguimiento de instrucciones derivado del afinado WizardLM sobre instrucciones evolutivas.
- Razonamiento basico y resolucion de problemas sencillos de matematicas y logica (heredado del ajuste de instrucciones).
- Generacion de codigo a nivel basico-intermedio, favorecido parcialmente por la presencia de codigo Python en el corpus de calibracion (aunque esto afecta a la cuantizacion, no al entrenamiento del modelo base).
- Comportamiento "uncensored": menor rechazo a peticiones sensibles en comparacion con modelos alineados con RLHF estandar.
- Compatibilidad con runtimes de inferencia local: llama.cpp, Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- No se documenta soporte de tool calling, function calling, modo agente, vision, audio ni modo "thinking" (no disponible).

## Casos de uso
- Prototipado de chatbots locales sin conexion: el modelo puede ejecutarse en un portatil con GPU de consumo mediante IQ4_XS (3,75 GB), lo que permite iterar en el diseno de prompts sin costes de API ni dependencia de la nube.
- Generacion de texto creativo sin filtros editoriales: el ajuste "uncensored" lo hace adecuado para escritura de ficcion con tematicas sensibles, guiones o narrativa adulta, donde otros modelos aplicarian rechazos.
- Experimentos academicos sobre alineacion y censura: util como linea base para comparar el comportamiento de un modelo sin RLHF de seguridad frente a modelos alineados, midiendo tasas de rechazo y sesgo.
- Inferencia en entornos con VRAM limitada: el archivo IQ3_M (3,23 GB, ~3,9 GB de RAM/VRAM minimos) permite cargar el modelo en GPUs de 4 GB o en CPU, para tareas de generacion de texto de baja latencia.
- Formacion y demostraciones de cuantizacion: sirve como caso practico para explicar diferencias entre IQ4_NL, IQ4_XS, IQ3_M y Q4_K_M en terminos de bpw, tamano y calidad percibida.
- Integracion en pipelines locales de generacion de datos sinteticos: con contexto de 2.048 tokens, puede producir pares instruccion-respuesta de dominio general que luego se filtran y revisan antes de usarse en ajustes posteriores.
- Despliegue en servidores OpenAI-compatibles: llama-server y Ollama exponen el modelo mediante API compatible con OpenAI, lo que facilita conectarlo a interfaces como Open WebUI o herramientas que esperan dicho formato.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que IQ4_NL "supera a Q4_K_S a tamano similar" e IQ3_M "supera a Q3_K_M mediante calibracion por importancia", pero sin cifras verificables de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware
- VRAM/RAM minima estimada (segun la propia model card): ~3,9 GB para IQ3_M, ~4,5 GB para IQ4_XS y ~4,9 GB para IQ4_NL.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores para offload completo; A100/H100 no son necesarias y estan sobredimensionadas para un modelo de 7B y contexto 2K.
- Cabe en GPU de consumo: si, en cualquier GPU con 6 GB o mas de VRAM (GTX 1660 6 GB, RTX 2060 6 GB, RTX 3050 8 GB, RTX 3060 12 GB), e incluso en GPUs de 4 GB con IQ3_M y offload parcial.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server, llama serve), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI; el repo incluye ejemplos de Modelfile para Ollama y de configuracion para llama-swap.
- Parametros recomendados en los ejemplos: -ngl 99 (offload completo), -fa auto (Flash Attention) y -c 2048.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado del dato |
|---|---|---|---|---|---|
| WizardLM-7B-Uncensored-i1-GGUF (este) | ~6,74B | 2.048 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | other | Publicado en diciembre de 2026 |
| ggufvault/WizardLM-7B-Uncensored-GGUF (mismo autor) | ~6,74B | 2.048 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | other | K-quants estaticos, referenciado en la model card |
| QuixiAI/WizardLM-7B-Uncensored (base) | ~6,74B | 2.048 | safetensors/PyTorch | other | Modelo sin cuantizar del que derivan las GGUF |
| Modelos 7B densos con contexto mayor (p. ej. Llama 2 7B Chat, Mistral 7B Instruct) | 7B | 4.096-8.192 | multiples | licencias distintas | No comparable en datos porque esta ficha no aporta benchmarks |

La comparacion de rendimiento numerico entre estos modelos no esta disponible en la informacion proporcionada: no hay cifras de benchmarks que permitan situar esta cuantizacion frente a alternativas.

## Limitaciones y advertencias
- Contexto limitado a 2.048 tokens: insuficiente para tareas de documentos largos, RAG con muchos fragmentos o conversaciones multi-turno extensas.
- Modelo base de familia antigua (Llama 1): su calidad de razonamiento, codigo y matematicas queda por debajo de modelos actuales de 7B como Llama 3 o Qwen2.5, aunque no hay datos comparativos en esta ficha.
- La orientacion "uncensored" implica menor filtrado de contenido sensible: riesgo real de generar contenido inapropiado, legalmente problematico o danino si no se anade una capa de moderacion en produccion.
- La licencia "other" no detalla restricciones ni permisos: antes de uso comercial conviene revisar la licencia del modelo base QuixiAI/WizardLM-7B-Uncensored, ya que las licencias de los antecesores de la familia Llama suelen tener condiciones especificas.
- Sesgos conocidos: no disponibles de forma explicita, pero al derivar de instrucciones evolutivas de Alpaca sin filtro y sin RLHF de seguridad, es esperable presencia de sesgos y de afirmaciones no contrastadas.
- Riesgo de alucinacion: alto para un modelo de 7B con 2K de contexto y sin mecanismos de verificacion; no apto para tareas donde la precision factual sea critica.
- Idiomas: no declarados; aunque el ajuste WizardLM se enfoco en ingles, el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Las cuantizaciones IQ de 3-4 bits introducen perdida de calidad frente al modelo en BF16/FP16, especialmente IQ3_M en tareas de codigo y matematicas.
- La etiqueta "endpoints_compatible" indica compatibilidad con endpoints de inferencia, pero no garantiza conformidad con la API de OpenAI si el servidor no la expone explicitamente.
- No hay evidencia publicada de soporte de tool calling ni agentes: no debe asumirse esa capacidad en produccion.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-i1-GGUF
- Cuantizaciones K-quant del mismo autor: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-GGUF
- Modelo base: https://huggingface.co/QuixiAI/WizardLM-7B-Uncensored
- Perfil del autor: https://huggingface.co/ggufvault
- Dataset de ajuste: https://huggingface.co/datasets/ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo IQ4_XS: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-i1-GGUF/resolve/main/WizardLM-7B-Uncensored.i1-IQ4_XS.gguf
- Archivo IQ4_NL: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-i1-GGUF/resolve/main/WizardLM-7B-Uncensored.i1-IQ4_NL.gguf
- Archivo IQ3_M: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-i1-GGUF/resolve/main/WizardLM-7B-Uncensored.i1-IQ3_M.gguf
