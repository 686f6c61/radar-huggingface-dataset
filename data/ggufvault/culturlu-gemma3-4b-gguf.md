# ggufvault/CulTURLU-Gemma3-4B-GGUF

## Resumen

CulTURLU-Gemma3-4B-GGUF es la version cuantizada en formato GGUF de CulTURLU-Gemma3-4B, un modelo de lenguaje desarrollado por el grupo de investigacion ytu-ce-cosmos (Universidad Tecnica de Yildiz) como ajuste fino de google/gemma-3-4b-it orientado a la cultura turca. La cuantizacion ha sido realizada por ggufvault mediante llama.cpp en cuatro variantes estaticas K-Quant: Q8_0, Q6_K, Q5_K_M y Q4_K_M.

El modelo resuelve la brecha de conocimiento cultural especifica de Turquia en modelos de proposito general: segun los datos del autor del modelo base, mejora la puntuacion en CulTURLU-Bench (test de cultura turca de 1.000 preguntas) de 0,528 a 0,653 frente a gemma-3-4b-it, manteniendo un rendimiento casi identico en tareas generales como GSM8K o ARC-Challenge.

Su relevancia actual radica en que permite desplegar localmente en Ollama, llama.cpp o LM Studio un modelo conversacional de ~3,88-4,30 mil millones de parametros, con soporte de turco e ingles, peso reducido (2,69 GB en Q4_K_M) y plantilla de chat Gemma lista para usar con `--jinja`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, multimodal image-text-to-text en el modelo base) |
| Parametros totales | 3.880.263.168 segun metadatos del Hub; la model card indica 4,30B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); versiones iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M, etc.) en ggufvault/CulTURLU-Gemma3-4B-i1-GGUF |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer decoder-only de Gemma 3 en su variante de 4B, heredada de google/gemma-3-4b-it. El pipeline declarado en el Hub es text-generation, aunque los tags del modelo base incluyen image-text-to-text y la plantilla Jinja soporta marcadores `<start_of_image>`, lo que indica que la arquitectura subyacente contempla entrada de imagenes. El ajuste fino sobre gemma-3-4b-it fue realizado por ytu-ce-cosmos para especializar el modelo en cultura turca; no se dispone de detalles sobre el dataset de ajuste, el numero de tokens ni si se emplearon tecnicas de RLHF o DPO.

La cuantizacion se realizo con llama.cpp mediante conversion estatica K-Quant sobre el corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid, combinando chat, tool calling, codigo y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La plantilla de chat Gemma (1.531 caracteres) se copio del modelo base y esta embebida en `tokenizer.chat_template`, con token de parada `<end_of_turn>`.

## Capacidades

- Generacion de texto conversacional multilingue en turco e ingles.
- Razonamiento y conocimiento cultural especifico de Turquia (CulTURLU-Bench: 0,653 frente a 0,528 del base).
- Matematicas y razonamiento aritmetico: GSM8K 0,750 (5-shot) y GSM8K-TR 0,498.
- Conocimiento general: MMLU-TR 0,482, ARC-Challenge 0,590, HellaSwag 0,764.
- Seguimiento de instrucciones: 58 de 60 items superados en la evaluacion del autor.
- Soporte de plantilla de chat Gemma con roles system/user/model y modo `--jinja`.
- Capacidad multimodal (image-text-to-text) heredada del modelo base, con marcador `<start_of_image>` en la plantilla.
- Compatible con endpoints y con los principales runtimes GGUF (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- El corpus de calibracion incluye tool calling y codigo, pero no se documenta de forma explicita soporte nativo de function calling en la model card.

## Casos de uso

- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno con la plantilla Gemma y el token de parada `<end_of_turn>`, desplegado en Ollama o llama.cpp sobre hardware modesto, con la ventaja de un conocimiento cultural local superior al de gemma-3-4b-it.
- Sistemas educativos de cultura turca: uso como tutor o generador de preguntas sobre historia, literatura y tradiciones de Turquia, aprovechando la mejora de 0,125 puntos en CulTURLU-Bench.
- Traduccion y adaptacion cultural turco-ingles: redaccion de contenidos donde no basta una traduccion literal sino la adaptacion de referencias culturales, con un modelo de 2,69 GB en Q4_K_M que cabe en portatiles.
- Prototipado rapido en local: pruebas de concepto en LM Studio o Jan sin GPU dedicada gracias a las variantes Q4_K_M y Q5_K_M y a la plantilla `--jinja` incluida.
- Razonamiento matematico en turco: resolucion de problemas aritmeticos y de enunciado (GSM8K-TR 0,498) en aplicaciones de apoyo escolar o generacion de ejercicios.
- Integracion en pipelines de generacion de codigo y texto tecnico, dado que el corpus de calibracion incluye muestras de codigo Python y cadena de pensamiento, util para asistentes de documentacion o ejemplos de codigo.
- Asistentes de bajo consumo en entornos sin conexion: despliegue en dispositivos edge o entornos air-gapped mediante llama.cpp, al no requerir acceso a APIs externas.

## Benchmarks y rendimiento

Datos del modelo base (pre-cuantizacion), copiados de la model card de ytu-ce-cosmos/CulTURLU-Gemma3-4B:

| Benchmark | gemma-3-4b-it | CulTURLU-Gemma3-4B |
|---|---:|---:|
| CulTURLU-Bench (cultura turca, 1.000 preguntas, 5-shot) | 0,528 | 0,653 |
| TurkishMMLU (5-shot) | 0,432 | 0,446 |
| MMLU-TR (4-shot) | 0,475 | 0,482 |
| Seguimiento de instrucciones (items superados / 60) | 55 | 58 |
| GSM8K (5-shot) | 0,759 | 0,750 |
| GSM8K-TR (5-shot) | 0,510 | 0,498 |
| ARC-Challenge (25-shot) | 0,608 | 0,590 |
| ARC-TR (25-shot) | 0,494 | 0,468 |
| HellaSwag (10-shot) | 0,756 | 0,764 |
| HellaSwag-TR (10-shot) | 0,492 | 0,520 |

No se han publicado resultados de benchmarks de las versiones cuantizadas GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima por cuantizacion, segun la model card: Q8_0 ~5,0 GB (fichero 4,13 GB), Q6_K ~3,8 GB (fichero 3,23 GB), Q5_K_M ~3,3 GB (fichero 2,89 GB), Q4_K_M ~2,9 GB (fichero 2,69 GB).
- Cabe en GPU consumer: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores pueden ejecutar Q8_0 con holgura; tarjetas de 4-6 GB (GTX 1650, RTX 3050) pueden ejecutar Q4_K_M con contexto reducido. Tambien es viable en CPU con RAM suficiente (equipos con 8-16 GB de RAM).
- GPU profesionales (A100, H100, L40S) no son necesarias para un modelo de ~4B; se usarian solo en escenarios de alto throughput con batching.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; la plantilla Jinja embebida es compatible con `--jinja`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CulTURLU-Gemma3-4B (GGUF) | ~4,30B | No disponible | CulTURLU-Bench 0,653; GSM8K 0,750; MMLU-TR 0,482 | gemma | GGUF en Hugging Face (ggufvault) |
| gemma-3-4b-it | ~4B | No disponible | CulTURLU-Bench 0,528; GSM8K 0,759; MMLU-TR 0,475 | gemma | Pesos originales y cuantizaciones comunitarias |
| ytu-ce-cosmos/CulTURLU-Gemma3-4B (base) | ~4,30B | No disponible | Idem CulTURLU-Gemma3-4B en BF16 | gemma | Safetensors en Hugging Face |
| Modelos multilingues ~4B (p. ej. Qwen2.5-3B, Llama-3.2-3B) | 3-4B | No disponible | No disponible en la informacion | Segun modelo | Segun modelo |

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo de ~4B, puede generar afirmaciones culturales o historicas plausibles pero incorrectas; conviene validar en dominios sensibles.
- Sesgos: el ajuste fino cultural turco puede sesgar las respuestas hacia perspectivas culturales turcas; no hay documentacion disponible sobre auditorias de sesgo.
- Idiomas: el soporte se limita oficialmente a turco e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Caida de rendimiento por cuantizacion: Q4_K_M y Q5_K_M introducen perdida de precision no cuantificada en la informacion disponible; para tareas criticas se recomienda Q8_0.
- Licencia: se rige por los Gemma Terms of Use, que imponen obligaciones de uso aceptable y requisitos de atribucion; revisar antes de uso comercial en produccion.
- Integridad del modelo base: los benchmarks publicados corresponden al modelo sin cuantizar; las cifras de las variantes GGUF no estan verificadas en la informacion disponible.
- Capacidad multimodal: aunque la plantilla incluye `<start_of_image>`, no hay documentacion que confirme que las variantes GGUF procesan imagenes en los runtimes indicados.
- Longitud de contexto: no disponible; planificar despliegues sin asumir una ventana concreta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/CulTURLU-Gemma3-4B-GGUF
- Modelo base: https://huggingface.co/ytu-ce-cosmos/CulTURLU-Gemma3-4B
- Variantes iMatrix iQuant: https://huggingface.co/ggufvault/CulTURLU-Gemma3-4B-i1-GGUF
- Descarga directa Q4_K_M: https://huggingface.co/ggufvault/CulTURLU-Gemma3-4B-GGUF/resolve/main/CulTURLU-Gemma3-4B-Q4_K_M.gguf
- Modelo original Gemma 3 4B IT: https://huggingface.co/google/gemma-3-4b-it
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
