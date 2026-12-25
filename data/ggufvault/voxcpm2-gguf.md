# ggufvault/VoxCPM2-GGUF

## Resumen

VoxCPM2-GGUF es la version cuantizada en formato GGUF de VoxCPM2, un modelo multimodal de sintesis de voz (text-to-speech) con capacidades de clonacion de voz y diseno de voz, desarrollado originalmente por OpenBMB bajo licencia Apache 2.0. La cuantizacion la ha realizado ggufvault mediante llama.cpp con metodos K-Quant estaticos (Q8_0, Q6_K, Q5_K_M y Q4_K_M), lo que permite ejecutar el modelo en local con Ollama, llama.cpp, LM Studio, Jan o Open WebUI.

El modelo base cuenta con aproximadamente 2,29 mil millones de parametros activos segun la model card (los metadatos del Hub reportan 1.471.744.128 parametros en los pesos completos, lo que puede reflejar una arquitectura con componentes separados o discrepancias entre la documentacion del cuantizador y los tensores reales). VoxCPM2 combina un componente de tipo transformer con difusion para generar audio y soporta ocho idiomas: chino, ingles, arabe, birmano, danes, neerlandes, finlandes y frances.

Su relevancia radica en que ofrece TTS de calidad con clonacion y diseno de voz en un paquete lo bastante pequeno (0,95 GB en Q4_K_M) como para caber en GPUs de consumo, eliminando la necesidad de depender de APIs de voz en la nube para aplicaciones sensibles a la privacidad o con requisitos de baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base VoxCPM2 con componente de difusion para audio; no se detalla la topologia exacta en la informacion disponible |
| Parametros totales | 2,29B (segun model card); 1.471.744.128 segun metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor sugerido en los ejemplos de ejecucion del cuantizador; no confirmado por el autor del modelo base) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos); IQ4_NL, IQ4_XS, IQ3_M disponibles en el repo ggufvault/VoxCPM2-i1-GGUF |
| Idiomas soportados | zh, en, ar, my, da, nl, fi, fr |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

VoxCPM2 es un modelo orientado a la sintesis de voz, tal como indican sus etiquetas (text-to-speech, voice-cloning, voice-design, diffusion, audio). La combinacion de transformers con difusion sugiere que el modelo utiliza un componente autorregresivo o de representacion linguistica junto a un decodificador de difusion para la generacion de audio. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion realizada por ggufvault emplea K-Quant estaticos via llama.cpp con un corpus de calibracion hibrido llamado bartowski_v6, que mezcla datos de conversacion multiturno, tool calling, matemáticas con chain-of-thought y codigo (Bartowski calibration_datav5, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca). El proceso uso 40 chunks de 512 tokens (unos 20.480 tokens de calibracion). Cabe senalar que este corpus de calibracion esta orientado a texto y codigo, no especificamente a audio, lo que podria afectar ligeramente la fidelidad del decodificador de voz en las cuantizaciones mas agresivas.

## Capacidades

- Sintesis de voz (text-to-speech) multilingue en ocho idiomas (zh, en, ar, my, da, nl, fi, fr).
- Clonacion de voz a partir de muestras de referencia.
- Diseno de voz, es decir, generacion de perfiles de voz a partir de descripciones.
- Generacion de audio mediante difusion.
- Plantilla de chat ChatML con tokens de parada `<|im_end|>` y `<|im_start|>`.
- Compatible con endpoints tipo OpenAI y modo conversacional.
- Compatibilidad declarada con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Audiolibros y locuciones en local: el modelo puede generar narraciones en cualquiera de sus ocho idiomas sin enviar texto a servicios en la nube, lo que resulta adecuado para editoriales o creadores con requisitos de privacidad.
- Atencion al cliente con voz sintetica: integrado mediante llama-server u Ollama, puede servir como backend de TTS para agentes conversacionales, aprovechando su soporte de plantilla ChatML y el endpoint compatible con la API de OpenAI.
- Clonacion de voz para accesibilidad: permite generar locuciones con la voz de un usuario que la haya cedido previamente, util para personas que pierden capacidad vocal.
- Prototipado rapido de experiencias de voz: con el archivo Q4_K_M de 0,95 GB, un desarrollador puede probar flujos de diseno de voz en un portatil con GPU de consumo en minutos.
- Generacion de contenido multilingue para marketing: permite producir variantes en frances, neerlandes, danes, finlandes, arabe o birmano a partir de un unico guion, sin contratar locutores por idioma.
- Integracion en pipelines de CI/CD para pruebas de audio: al ser un GGUF servido con llama.cpp, puede levantarse en contenedores para validar la calidad de voces sintetizadas de forma automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador no incluye metricas de MOS, WER, MMLU ni comparativas de calidad de audio para las distintas cuantizaciones.

## Requisitos de hardware

- Q4_K_M (0,95 GB): minimo ~1,5 GB de RAM/VRAM; recomendado como opcion diaria (~4,85 bpw). Cabe holgadamente en cualquier GPU de consumo reciente (RTX 3060 12 GB, RTX 4070, RTX 4090) e incluso en portatiles con 8 GB de RAM.
- Q5_K_M (1,09 GB): minimo ~1,7 GB de RAM/VRAM.
- Q6_K (1,25 GB): minimo ~1,9 GB de RAM/VRAM.
- Q8_0 (1,57 GB): minimo ~2,2 GB de RAM/VRAM; calidad practicamente equivalente a BF16 segun el cuantizador.
- GPUs recomendadas: al tratarse de un modelo de ~1,5-2,3B parametros, cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; para produccion de audio con cierta concurrencia se recomienda A100, H100 o L40S.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama serve`), Ollama (`ollama run hf.co/ggufvault/VoxCPM2-GGUF:Q4_K_M`), LM Studio, Jan, KoboldCpp y Open WebUI. Soporta descarga offline con Flash Attention (`-fa auto`) y offload completo a GPU (`-ngl 99`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables de TTS con clonacion de voz en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo compite en la categoria de TTS open source con clonacion de voz a partir de 2B parametros, pero no se aportan cifras de calidad (MOS) ni de velocidad que permitan contrastarlo con alternativas.

## Limitaciones y advertencias

- La cuantizacion en GGUF puede introducir degradacion audible en el decodificador de difusion de audio, especialmente en Q4_K_M, dado que el corpus de calibracion no esta orientado a audio.
- Riesgo de alucinacion y artefactos en la prosodia, entonacion o pronunciacion en idiomas menos representados (birmano, danes, finlandes).
- Las etiquetas de pipeline del repositorio indican `text-generation`, aunque el modelo es de TTS; es posible que la integracion con llama.cpp no exponga toda la funcionalidad de generacion de audio del modelo base.
- Sea cuidadoso con la clonacion de voz: la licencia Apache 2.0 permite uso comercial, pero el uso de voces de terceros exige consentimiento explicito y puede estar restringido por legislacion local (por ejemplo, el AI Act europeo).
- El modelo tiene una ventana de contexto sugerida de 8192 tokens, lo que limita guiones muy largos sin troceado.
- La discrepancia entre los 2,29B declarados en la model card y los ~1,47B reportados por el Hub debe tenerse en cuenta al planificar el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/VoxCPM2-GGUF
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Repositorio de cuantizaciones iQuants: https://huggingface.co/ggufvault/VoxCPM2-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
