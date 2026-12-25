# ggufvault/Ornith-1.0-9B-i1-GGUF

## Resumen

Ornith-1.0-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo multimodal ornith-ai/Ornith-1.0-9B, publicada por el usuario ggufvault dentro de su edicion i1-GGUF, orientada a cuantizaciones con matriz de importancia (imatrix). El modelo base tiene 8.953.803.264 parametros y esta construido sobre la arquitectura Qwen3_5ForConditionalGeneration, por lo que combina generacion de texto con comprension de imagenes y video mediante proyecciones multimodales (ficheros mmproj).

El paquete resuelve la necesidad de ejecutar localmente un modelo de casi 9.000 millones de parametros con capacidad visual, sin depender de APIs, mediante ficheros IQ4_NL e IQ4_XS generados con llama.cpp. Incorpora una plantilla de chat ChatML compatible con razonamiento y con llamada a herramientas, lista para usar con `--jinja`.

Su relevancia reside en que permite desplegar un modelo multimodal de ~9B en hardware de consumo o en servidores modestos, manteniendo la licencia MIT del modelo original y ofreciendo un perfil de cuantizacion protegido por tensor (`sota_protect`) calibrado con un corpus hibrido de chat, herramientas, codigo y cadena de pensamiento. La fecha de actualizacion del repositorio es diciembre de 2026 y acumula mas de 2.100 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal vision-lenguaje) |
| Parametros totales | 8.953.803.264 (segun metadatos del Hub); la tarjeta indica "1M", dato contradictorio y no fiable |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (edicion i1-GGUF con imatrix); los K-Quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en el repo hermano ggufvault/Ornith-1.0-9B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (con ficheros mmproj para vision) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, una variante multimodal de la familia Qwen 3.5 que combina un transformer de lenguaje con proyecciones visuales integradas mediante tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`). La plantilla Jinja2 embebida en el GGUF confirma soporte para entradas de imagen y video dentro de los mensajes, con conteo de imagenes y videos y renderizado de identificadores de vision opcional.

La cuantizacion se ha realizado con llama.cpp aplicando una matriz de importancia sobre un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid), que mezcla `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El proceso uso `--chunks 40` y `--chunk 512`, es decir, aproximadamente 20.480 tokens de calibracion, con proteccion selectiva de tensores (`sota_protect`). No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo original, la composicion de su dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Comprension de imagenes y video (pipeline image-text-to-text, con ficheros mmproj).
- Llamada a herramientas y funciones mediante el formato `<tool_call>` con argumentos JSON.
- Modo de razonamiento preparado: la plantilla indica que es compatible con bloques de pensamiento mediante etiquetas think.
- Generacion de codigo, segun el corpus de calibracion (instrucciones de Python).
- Resolucion de problemas matematicos y cadena de pensamiento, segun el corpus de calibracion (GSM8K).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la documentacion disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas de pantalla o fotos de productos, combinando la plantilla ChatML y el soporte de vision para responder con contexto de la imagen y del historial.
- Automatizacion de agentes con herramientas: gracias al soporte de `<tool_call>` y a la plantilla `--jinja`, puede integrarse en un orquestador que le exponga funciones (consultas a bases de datos, envio de correos) y ejecutar flujos multi-paso.
- Analisis de documentos escaneados: al aceptar imagenes, puede extraer informacion de facturas, tickets o formularios fotografiados y devolver datos estructurados, util en back offices con bajo presupuesto de infraestructura.
- Asistente de codigo en local: con el perfil de cuantizacion calibrado sobre instrucciones de Python y OpenHermes, es adecuado para autocompletar y explicar codigo en entornos de desarrollo sin conexion a la nube.
- Tutoria de matematicas: el corpus de calibracion incluye GSM8K y el modo de razonamiento con etiquetas think, lo que permite explicar resoluciones paso a paso a estudiantes.
- Clasificacion y etiquetado visual en produccion: modelos de ~9B cuantizados a 4 bits caben en GPU de consumo, por lo que pueden desplegarse en granjas de tarjetas para etiquetar imagenes a gran escala sin coste por token.
- Prototipado rapido con Ollama o LM Studio: la disponibilidad de GGUF con mmproj permite a desarrolladores probar capacidades multimodales en portatiles antes de invertir en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La etiqueta `eval-results` aparece en el repositorio, pero la tarjeta no incluye tablas ni cifras concretas de MMLU, HumanEval, GSM8K u otras evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporcionan cifras exactas en la tarjeta. Como referencia orientativa para un modelo de ~9B en cuantizacion de 4 bits (IQ4_NL/IQ4_XS), el peso ronda los 5-6 GB, a lo que hay que sumar el fichero mmproj y la cache KV; el tamano total del repositorio es de 12,8 GB, lo que incluye todas las variantes.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explicitamente; por tamano de cuantizacion, es plausible en tarjetas con 8-12 GB de VRAM, pero el fabricante no lo especifica.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la tarjeta. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.0-9B-i1-GGUF (este) | ~8,95B | no disponible | GGUF (IQ4_NL, IQ4_XS) + mmproj | MIT | Hugging Face, Ollama, llama.cpp, LM Studio |
| ggufvault/Ornith-1.0-9B-GGUF | ~8,95B | no disponible | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | MIT | Hugging Face |
| ornith-ai/Ornith-1.0-9B | ~8,95B | no disponible | pesos originales (transformers) | MIT | Hugging Face |

No se dispone de datos de rendimiento de ninguno de los tres, por lo que la comparativa se limita a parametros, formato, licencia y disponibilidad. No se identifican otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La tarjeta indica "Parameters: 1M", en contradiccion con los 8.953.803.264 parametros de los metadatos del Hub; hay que tratar esa cifra como un error de documentacion.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de alucinacion del modelo base.
- La longitud de contexto no esta documentada, lo que impide planificar despliegues con ventanas largas.
- Al ser una cuantizacion de 4 bits, es esperable cierta perdida de calidad frente a los pesos originales, especialmente en tareas de razonamiento o vision; no se aportan metricas que cuantifiquen esa degradacion.
- La licencia MIT permite uso comercial, pero conviene verificar que el modelo base y sus componentes (tokenizer, pesos) mantienen la misma licencia.
- La plantilla de chat requiere `--jinja` en llama.cpp para funcionar correctamente; sin ella, el formato de herramientas y vision puede fallar.
- El contenido de la tarjeta se corta en la seccion de plantilla de herramientas, por lo que puede faltar informacion sobre parametros de generacion recomendados.
- No se indican requisitos minimos de version de llama.cpp para soportar IQ4_NL/IQ4_XS ni el fichero mmproj.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Ornith-1.0-9B-i1-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.0-9B
- Repositorio de K-Quants estaticos: https://huggingface.co/ggufvault/Ornith-1.0-9B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
