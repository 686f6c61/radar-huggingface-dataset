# DenizDius/Bilge-9B-Talimat-GGUF

## Resumen
Bilge-9B-Talimat-GGUF es la distribucion cuantizada en formato GGUF del modelo de instrucciones y conversacion en turco Bilge-9B-Talimat, desarrollado por el usuario DenizDius sobre la base BILGEM-AI/Bilge-9B-base. Con 9.031.693.312 parametros anunciados (un transformer denso de aproximadamente 9B), esta pensado para despliegue local con llama.cpp, Ollama y LM Studio, con soporte prioritario del turco y secundario del ingles.

Su relevancia actual es doble. Por un lado, cubre un nicho infraatendido: la mayoria de los modelos locales de 7B-9B suelen tener un turco mediocre, mientras que este toma el turco como lengua principal e incorpora una cuantizacion hecha con una matriz de importancia (imatrix) especifica en turco y evaluada frente al original en BF16. Por otro, resuelve un problema tecnico concreto de los runtimes: los motores antiguos rechazan su pre-tokenizer nativo (`unknown pre-tokenizer type: 'bilge'`), de modo que el repositorio publica variantes `compat` con reglas `llama-bpe` que preservan los sufijos turcos.

Los datos de la ficha proceden unicamente de la model card y los metadatos del Hub; no hay informacion sobre longitud de contexto oficial, arquitectura interna detallada ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de BILGEM-AI/Bilge-9B-base; detalle interno no disponible) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens (configuracion recomendada por el autor) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Turco (tr) y ingles (en) |
| Licencia | bilge-community-1.0 (identificador Hub: `other`, con archivo LICENSE) |
| Formato de pesos | GGUF (variantes estandar y `compat`; cuantizacion con imatrix turca) |

## Arquitectura y entrenamiento
El modelo es un ajuste de instrucciones del checkpoint base BILGEM-AI/Bilge-9B-base, cuantizado a GGUF con una matriz de importancia (imatrix) medida sobre turco; cada tipo de cuantizacion se evaluo frente al modelo en BF16 antes de publicarlo. Los detalles arquitectonicos internos (tipo de atencion, normalizacion, dimensiones de capas) no estan disponibles en la informacion proporcionada.

El entrenamiento de instrucciones parte de un conjunto de datos mayoritariamente turco mas mezclas generales en ingles: AlicanKiraz0/Turkce-Atlas-Instruct, MarulAI/Marul-SFT-TR, serhatkagans/turkish-chat-sft-v4, cisimcik/turkish-chat-max-25k, barandinho/turkish-reasoning-distilled-sft, ituperceptron/turkish-math-186k, y las mezclas generales allenai/tulu-3-sft-mixture y HuggingFaceTB/smoltalk2. El numero de tokens de entrenamiento, la composicion exacta del dataset y si hubo RLHF o DPO no estan disponibles.

Dos detalles tecnicos destacables: el formato de chat es ChatML con plantilla embebida en cada archivo GGUF (incluyendo soporte de herramientas), y existe un modo de razonamiento opcional activado anadiendo `/think` al final del mensaje, que hace que el modelo razone antes de responder usando etiquetas think. El autor tambien publica variantes `compat` solo para motores antiguos; llama.cpp 13209, Ollama 0.40.23 y el motor de LM Studio 2.87.0 o superiores leen ya el pre-tokenizer nativo `bilge`.

## Capacidades
- Generacion de texto y conversacion multi-turno en turco e ingles, en formato ChatML.
- Modo de razonamiento optativo iniciado con `/think`; en las pruebas del autor, con repeat_penalty 1.0, el modelo aplico correctamente las etiquetas think en aproximadamente 30 de 32 respuestas en llama.cpp, LM Studio y Ollama.
- Tool calling y function calling, con plantilla de chat embebida que incluye soporte de herramientas.
- Matematicas basicas y tramite en turco (el dataset ituperceptron/turkish-math-186k es uno de los componentes), con caveats importantes sobre el ajuste de muestreo.
- Codigo y razonamiento general en menor medida, heredados de la mezcla en ingles (tulu-3, smoltalk2).
- Capacidad multilingue limitada al par turco-ingles; no hay declaraciones sobre otras lenguas.
- Integracion directa con Ollama, LM Studio, Jan, KoboldCpp y llama.cpp (llama-server).

## Casos de uso
- Atencion al cliente en turco: con 8192 tokens de contexto puede mantener conversaciones multi-turno con historial extenso y responder con los sufijos aglutinantes correctos, gracias al pre-tokenizer disenado para el turco y a la variante `compat` de llama-bpe que preserva particulas como `'da` y `'den`.
- Asistentes locales privados en escritorio: con 5,5 GB en Q4_K_M cabe en GPUs de 8 GB, de modo que una empresa puede desplegar un chat en turco sin enviar datos a la nube y con ajustes de muestreo ya calibrados (temperature 0.6, repeat_penalty 1.0).
- Agentes con herramientas en turco: el soporte de function calling con plantilla ChatML permite construir flujos de consulta a APIs internas en aplicaciones turcas; conviene verificar el comportamiento bajo LM Studio Bionic, que anade instrucciones de agente en ingles y no se pueden desactivar.
- Alfabetizacion matematica en turco: para ejercicios de instituto y calculo elemental, activando `/think` y con presence_penalty 0.5 en llama.cpp, Ollama o vLLM; en las pruebas del autor acerto 15 de 16 preguntas matematicas simples con repeat_penalty 1.0.
- Traduccion y adaptacion turco-ingles en pipelines editoriales: perfil de modelo bilingue con turco como lengua pivot, adecuado para resumir y reescribir boletines en turco manteniendo terminologia.
- Prototipado rapido con Ollama: `ollama run hf.co/DenizDius/Bilge-9B-Talimat-GGUF:Bilge-9B-Talimat-compat-Q4_K_M.gguf` aplica automaticamente temperature 0.6, repeat_penalty 1.0, contexto de 8k y maximo de 4096 tokens, lo que reduce la configuracion inicial para demos.
- Formacion y evaluacion de modelos turcos: util como baseline local cuantizado para comparar con otros modelos de 9B en tareas turcas, aprovechando que el repositorio incluye checksums y medidas de calidad de cuantizacion frente a BF16.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta medias de degradacion de calidad de cada cuantizacion frente al modelo en BF16, medida con un conjunto interno de v1.7:

| GPU | Cuantizacion recomendada | Tamano (GB) | Diferencia media frente a BF16 |
|---|---|---:|---:|
| 6 GB | IQ4_XS | 5.00 | 0.0 ± 0.4 |
| 8 GB | Q4_K_M | 5.53 | −0.4 ± 0.3 |
| 8 GB | Q4_K_S | 5.27 | −0.9 ± 0.4 |
| 12 GB | Q5_K_M | 6.44 | −0.4 ± 0.3 |
| 12 GB | Q5_K_S | 6.29 | +0.1 ± 0.3 |
| 16 GB | Q6_K | 7.42 | −0.3 ± 0.3 |
| 16 GB o mas | Q8_0 | 9.60 | +0.1 ± 0.2 |

Ademas, el autor mide la fidelidad de tokenizacion sobre 357 mil caracteres de Wikipedia turca: con las variantes `compat` (regla `llama-bpe` con sufijos preservados), solo el 0,022 % de los tokens difiere de la segmentacion oficial, frente al 0,88 % de `llama-bpe` plana y el 4,5 % de `qwen2`/`qwen35`.

## Requisitos de hardware
- VRAM estimada: de 5,0 GB (IQ4_XS) a 9,6 GB (Q8_0) solo para los pesos, segun la tabla del autor; anadir aproximadamente 1,2 GB adicionales para el contexto de 8192 tokens.
- GPU recomendadas: con 6 GB cabe IQ4_XS; con 8 GB, Q4_K_M; con 12 GB, Q5_K_M (recomendada por el autor); con 16 GB o mas, Q6_K o Q8_0. Aplicable a RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090; no se aportan datos especificos para A100, H100 ni otros aceleradores de centro de datos.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con cuantizaciones Q4, y con holgura en 12-16 GB con Q5 y Q6.
- Opciones de despliegue: llama.cpp (13209 o superior), llama-server con `-ngl 99 --jinja`, Ollama (0.40.23 o superior, con Modelfile incluido), LM Studio (motor 2.87.0 o superior, o bien el paquete `seafortune/bilge-9b-talimat` del LM Studio Hub), Jan y KoboldCpp. No se menciona soporte directo en vLLM salvo como runtime compatible con ChatML y penalties.
- Latencia y throughput: no disponibles. El repositorio ocupa 501,2 GB, lo que indica que aloja muchas variantes de cuantizacion; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-Talimat-GGUF | 9,03B | 8192 tokens (recomendado) | Chat e instrucciones turco-ingles, tool calling, modo thinking opcional | bilge-community-1.0 | GGUF en Hugging Face, Ollama, LM Studio |
| BILGEM-AI/Bilge-9B-base | 9,03B (mismo base) | No disponible | Modelo base sin ajuste de instrucciones | No disponible | Hugging Face |
| DenizDius/Bilge-9B-Talimat | 9,03B | No disponible | Ajuste de instrucciones sin cuantizar | bilge-community-1.0 | Hugging Face |
| Alternativas de 9B orientadas a turco | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay mas modelos comparables documentados en la informacion proporcionada; las dos primeras filas son la base y el modelo sin cuantizar del propio proyecto.

## Limitaciones y advertencias
- Sensibilidad extrema al `repeat_penalty`: por encima de 1.0 degrada seriamente las respuestas. En las pruebas del autor, con 1.1, el 41 % de 13 integrales turcas dificiles entro en bucles de LaTeX corrupto (frente al 3 % con 1.0), y en 16 preguntas matematicas basicas con `/think` solo acerto 0 con 1.1 frente a 15 con 1.0. LM Studio aplica 1.1 y temperature 0.8 por defecto si el GGUF se descarga a mano, por lo que hay que ajustarlo manualmente.
- Motores antiguos: los runtimes con llama.cpp previo al 13209, Ollama anterior a 0.40.23 o LM Studio anterior a 2.87.0 fallan con `unknown pre-tokenizer type: 'bilge'`; es obligatorio usar los archivos `compat`, cuyos pesos son identicos.
- Encapsulamiento de conversacion: si una respuesta queda en bucle o corrupta y permanece en el historial, el modelo tiende a imitar ese patron; hay que abrir una nueva conversacion.
- Carácter de comunidad: el modelo es un ajuste comunitario de un base poco documentado en esta ficha; no hay evaluaciones independientes publicadas ni benchmarks de MMLU, HumanEval o GSM8K.
- Licencia `bilge-community-1.0`: es una licencia "other" con archivo propio; no hay informacion en la ficha sobre permisos de uso comercial, redistribucion o atribucion, por lo que hay que leer el LICENSE antes de cualquier despliegue productivo.
- Cobertura linguistica limitada a turco e ingles; el rendimiento en espanol u otros idiomas no esta evaluado.
- Riesgo de alucinacion y sesgos: no hay documentacion especifica; como modelo de chat generativo de 9B con datos SFT mayoritariamente turcos, es esperable alucinacion factual, y los sesgos no han sido auditados en la informacion disponible.
- Conviene evitar DRY sampling (no recomendado por el autor) y usar presence_penalty 0.5 solo en respuestas largas con `/think` en llama.cpp, Ollama o vLLM.
- LM Studio Bionic introduce instrucciones de agente en ingles no desactivables, lo que puede desviar el estilo de conversacion; para chat plano es preferible LM Studio clasico u Ollama.

## Enlaces
- Repositorio GGUF: https://huggingface.co/DenizDius/Bilge-9B-Talimat-GGUF
- Modelo base de instrucciones: https://huggingface.co/DenizDius/Bilge-9B-Talimat
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/DenizDius/Bilge-9B-Talimat-Demo
- Pagina en LM Studio Hub: https://lmstudio.ai/seafortune/bilge-9b-talimat
- Descarga de LM Studio clasico: https://lmstudio.ai/download
- Repositorio GitHub del proyecto: https://github.com/Denizdius/bilge-9b-talimat
- Checksums: archivo SHA256SUMS dentro del repositorio GGUF
- Datasets citados: AlicanKiraz0/Turkce-Atlas-Instruct, MarulAI/Marul-SFT-TR, serhatkagans/turkish-chat-sft-v4, cisimcik/turkish-chat-max-25k, allenai/tulu-3-sft-mixture, HuggingFaceTB/smoltalk2, barandinho/turkish-reasoning-distilled-sft, ituperceptron/turkish-math-186k (todos en Hugging Face)
