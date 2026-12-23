# ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-i1-GGUF

## Resumen

`gemma-3-1b-it-heretic-extreme-uncensored-abliterated-i1-GGUF` es un repositorio de cuantizaciones GGUF publicadas por ggufvault sobre el modelo `DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated`, un fine-tune derivado de `google/gemma-3-1b-it` al que se ha aplicado un proceso de "abliteration" (eliminacion de direcciones de rechazo en los pesos) para reducir los filtros de contenido. El modelo base tiene 1.000 millones de parametros y arquitectura `Gemma3ForCausalLM` (`gemma3_text`), con una ventana de contexto maxima de 32.768 tokens.

El interes practico de este repositorio es que ofrece variantes cuantizadas no lineales compactas (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) generadas con llama.cpp e iMatrix, pensadas para ejecucion local en CPU y GPU de gama baja mediante Ollama, llama.cpp, LM Studio, Jan o Open WebUI. La variante recomendada por el autor, `IQ4_XS`, ocupa 0,72 GB, lo que permite ejecutar un modelo conversacional en practicamente cualquier equipo moderno.

Conviene ser explicito: se trata de un modelo de 1B derivado de un fine-tune comunitario sin evaluacion publicada de benchmarks, con licencia `other` y con un proposito declarado de eliminar salvaguardas. Su uso en produccion exige revision legal y de seguridad propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, `Gemma3ForCausalLM` (`gemma3_text`) |
| Parametros totales | 999.885.952 (~1.000M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | `IQ4_NL`, `IQ4_XS`, `IQ3_M` (edicion i1-GGUF con iMatrix); los K-quants estaticos (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) se publican en un repositorio separado |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | `other` |
| Formato de pesos | GGUF (llama.cpp); el modelo base upstream usa safetensors |
| Modelo base | `DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated` |
| Linea upstream | `google/gemma-3-1b-it` |
| Plantilla de chat | Gemma (Jinja2 embebida en `tokenizer.chat_template`, 1.577 caracteres, compatible con `--jinja`) |
| Token EOS | `<end_of_turn>` |
| Muestreo por defecto | `top_p=0.95`, `top_k=64` |
| Tamano del repositorio | 2,1 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 3 1B en su variante solo texto: un transformer decoder-only con atencion causal y 32.768 tokens de contexto. Este repositorio no entrena nada: solo cuantiza. El proceso de cuantizacion emplea el metodo iMatrix de llama.cpp con corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El perfil de cuantizacion aplica proteccion de tensores (`sota_protect`) con tensores de salida y embeddings en `Q8_0`, lo que reduce la degradacion tipica de las cuantizaciones agresivas.

Sobre el entrenamiento del modelo base upstream no hay informacion detallada en la model card: se sabe que parte de `google/gemma-3-1b-it` (ya ajustado con instrucciones) y que DavidAU aplico un proceso de abliteration para suprimir la direccion de rechazo en el espacio de activaciones. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de abliteration ni si hubo etapas de RLHF o DPO adicionales. Tampoco se documenta ninguna innovacion tecnica propia mas alla de la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Gemma.
- Razonamiento basico y resolucion de problemas sencillos, limitado por el tamano de 1B parametros.
- Generacion de codigo y fragmentos de Python; el corpus de calibracion incluye instrucciones de codigo, aunque el modelo no esta especializado.
- Aritmetica y problemas matematicos de dificultad baja a media (el corpus de calibracion incluye GSM8K).
- Soporte de system prompt mediante el campo `system` de la plantilla Jinja2.
- Compatibilidad con tool calling a nivel de plantilla: la plantilla procesa contenido en formato de lista con tipos, pero no se documenta un formato de function calling especifico ni garantias de fiabilidad.
- Capacidad de seguir instrucciones heredada de `gemma-3-1b-it`.
- Modo "uncensored": el autor declara que se han reducido los rechazos, lo que en la practica implica menos negativas a peticiones sensibles.
- No se documenta soporte multimodal real en esta variante (`gemma3_text`), pese a que la plantilla incluye un token `<start_of_image>` heredado de la familia Gemma 3.

## Casos de uso

- Prototipado local de asistentes conversacionales: con 0,72 GB en `IQ4_XS` y 32K de contexto, el modelo se puede cargar en un portatil sin GPU dedicada para validar plantillas de chat, prompts de sistema y flujos multi-turno antes de migrar a un modelo mayor.
- Generacion de texto en entornos con recursos muy limitados: despliegue en Raspberry Pi, mini-PC o contenedores pequenos mediante llama.cpp u Ollama, donde un modelo de 7B no cabe en memoria.
- Experimentacion academica sobre abliteration y seguridad de modelos: util como sujeto de estudio para medir cuanto cambia la tasa de rechazo y la calidad tras eliminar direcciones de rechazo, comparando contra `google/gemma-3-1b-it`.
- Generacion de codigo auxiliar en editores locales: integrable en LM Studio o Jan para autocompletado y explicacion de fragmentos de Python, con la ventaja de no requerir conexion a red.
- Clasificacion y etiquetado de texto en lotes: tareas de extraccion de entidades, resumen corto o categorizacion donde la latencia en CPU es aceptable y el coste por token es cero.
- Evaluacion de cuantizaciones iMatrix: el repositorio sirve para comparar `IQ3_M`, `IQ4_NL` e `IQ4_XS` frente a los K-quants estaticos del repositorio hermano y medir el impacto en perplejidad y calidad percibida.
- Filtrado de contenido y red teaming interno: al tener menos rechazos, puede usarse como generador de casos adversarios en pruebas de seguridad de otros sistemas, siempre con supervision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el corpus de calibracion y los parametros de cuantizacion, sin cifras de MMLU, HumanEval, GSM8K ni perplejidad para ninguna de las variantes GGUF.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,72 GB para `IQ4_XS`, en torno a 0,6-0,7 GB para `IQ3_M` y algo mas de 0,72 GB para `IQ4_NL`, segun los tamanos de fichero publicados. Hay que sumar el overhead de contexto KV, que crece con los 32.768 tokens de ventana.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso iGPU con memoria unificada; tambien funciona en CPU pura.
- GPU de datacenter (A100, H100) no aportan ventaja practica a este tamano; el modelo esta limitado por latencia de lanzamiento, no por computo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio incluye la plantilla Jinja2 para `--jinja`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por tamano, es esperable que sea muy rapido en GPU y usable en CPU, pero no hay cifras publicadas.
- Recomendacion del autor: descargar `IQ4_XS` (0,72 GB) como mejor equilibrio entre precision, velocidad y memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `ggufvault/...-i1-GGUF` (este) | ~1.000M | 32.768 | `other` | Cuantizacion iMatrix de un fine-tune abliterated de Gemma 3 1B |
| `google/gemma-3-1b-it` | ~1.000M | 32.768 | Gemma Terms of Use | Modelo oficial con filtros de seguridad intactos |
| `DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated` | ~1.000M | 32.768 | `other` | Pesos originales en safetensors; misma base que este repo |
| `ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-GGUF` | ~1.000M | 32.768 | `other` | Mismo modelo con K-quants estaticos (`Q8_0` a `Q4_K_M`) |

No hay datos de rendimiento comparativo publicados para ninguno de estos modelos en la informacion disponible, por lo que la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de `google/gemma-3-1b-it` y no hay evaluacion de sesgo tras la abliteration.
- Riesgo de alucinacion: alto, como corresponde a un modelo de 1.000M parametros; no es fiable para datos facticos sin verificacion.
- La abliteration puede degradar la coherencia y la calidad en tareas que requieren matices, y elimina salvaguardas de contenido: el modelo puede generar material sensible, ilegal o danino si se le solicita.
- Licencia `other`: no se especifican terminos en la informacion disponible; hay que revisar los terminos de Gemma y la licencia del fine-tune antes de cualquier uso comercial.
- Idiomas soportados no documentados; el rendimiento fuera de ingles y de los idiomas principales de Gemma 3 no esta verificado.
- La plantilla incluye `<start_of_image>` pero el modelo es `gemma3_text`: no asumir capacidades de vision.
- No hay garantias de tool calling fiable ni de razonamiento multi-paso; el contexto de 32K es nominal y la calidad decae en ventanas largas con modelos de este tamano.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-i1-GGUF
- Modelo base (fine-tune): https://huggingface.co/DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated
- Modelo upstream: https://huggingface.co/google/gemma-3-1b-it
- Repositorio hermano con K-quants estaticos: https://huggingface.co/ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
