# ggufvault/OmniCoder-9B-i1-GGUF

## Resumen

OmniCoder-9B es un modelo multimodal (texto e imagen) orientado a programacion y agentes, desarrollado por Tesslate y derivado de Qwen/Qwen3.5-9B. La ficha que nos ocupa, ggufvault/OmniCoder-9B-i1-GGUF, es la version cuantizada en formato GGUF publicada por ggufvault mediante llama.cpp, con cuantizaciones iMatrix de tipo IQ4_NL, IQ4_XS e IQ3_M, ademas de un proyector de vision (mmproj) para conservar la entrada de imagen.

El repo esta pensado para despliegue local inmediato en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, sin necesidad de GPU de centro de datos. Su perfil de calibracion (corpus bartowski_v6 hibrido de chat, tool calling, codigo y cadena de pensamiento) busca preservar de forma estratificada el comportamiento del modelo base en tareas de programacion, razonamiento aritmetico y function calling.

Es relevante ahora porque consolida en un unico archivo de ~9,41B parametros capacidades de agente, vision y codigo bajo licencia Apache 2.0, con plantilla ChatML compatible con modo pensamiento y soporte de tool calling via etiquetas tool_call. La release i1-GGUF se publico el 15 de diciembre de 2026 y acumula unas 3.984 descargas, lo que indica adopcion temprana en flujos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision + texto) |
| Parametros totales | 9,41B (metadatos Hub: 8.953.803.264) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); K-Quants Q8_0, Q6_K, Q5_K_M y Q4_K_M publicados en repo separado ggufvault/OmniCoder-9B-GGUF |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj para vision |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal que integra un codificador visual y un modelo de lenguaje de ~9,4B parametros; la plantilla Jinja2 embebida en el GGUF contempla entradas de tipo imagen (`<|vision_start|><|image_pad|><|vision_end|>`) y video (`<|vision_start|><|video_pad|><|vision_end|>`), lo que confirma la capacidad de procesar contenido visual mixto junto a texto. El modelo base Tesslate/OmniCoder-9B parte de Qwen/Qwen3.5-9B y se ha afinado con SFT (etiqueta `sft` en la model card) para tareas de codigo y agentes; no se detalla la composicion exacta del dataset de entrenamiento ni si hubo RLHF o DPO.

La cuantizacion i1-GGUF utiliza calibracion iMatrix con el perfil tensor-protected `sota_protect` (referencia `bartowski_v6`). El corpus de calibracion combina `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (~20.480 tokens de calibracion). Esta mezcla busca preservar simultaneamente calidad en chat multi-turno, tool calling, razonamiento matematico y codigo Python. Se incluye un proyector de vision (mmproj) cuantizado por separado, requisito para inferencia multimodal en llama.cpp.

## Capacidades

- Generacion de texto y razonamiento con plantilla ChatML compatible con modo pensamiento (etiquetas think); la model card indica "Thinking-Ready".
- Generacion y comprension de codigo, con calibracion especifica en instrucciones Python (python_code_instructions_18k_alpaca).
- Razonamiento matematico reforzado en calibracion (gsm8k) y en benchmarks reportados por el modelo base (AIME 2025).
- Tool calling / function calling: la plantilla soporta bloque `# Tools` con `<tools>` y emite llamadas en formato `<tool_call>{"name": "...", "arguments": {...}}</tool_call>`.
- Soporte de agentes y razonamiento multi-paso mediante cadenas de pensamiento y llamadas a herramientas encadenadas.
- Capacidad multimodal de entrada imagen-texto y video-texto (marcadores vision y video en la plantilla Jinja).
- Multilingue limitado: solo ingles (`en`).

## Casos de uso

- Asistencia de programacion local en IDE: instalado via Ollama o LM Studio, el modelo completa funciones y explica codigo Python sin salir del equipo, con la ventaja de que la cuantizacion IQ4 (alrededor de 5-6 GB) cabe en una GPU consumer.
- Agente de terminal con function calling: aprovechando la plantilla ChatML con `<tools>` y `<tool_call>`, se puede conectar a shells o APIs internas para ejecutar tareas multi-paso controladas por el modelo.
- Revision de capturas de pantalla de errores: la capacidad imagen-texto permite subir una captura de un stack trace o de una interfaz y pedir diagnostico y parche, util en soporte tecnico.
- Tutor interactivo de matematicas y algoritmos: la calibracion con gsm8k y los resultados en AIME 2025 indican buena capacidad de razonamiento chain-of-thought para explicar soluciones paso a paso.
- Automatizacion de pipelines de documentacion tecnica: generar README, docstrings y comentarios a partir de fragmentos de codigo; el modelo se integra en scripts de CI con llama.cpp.
- Prototipado rapido de aplicaciones multimodal: usando el mmproj cuantizado y llama.cpp se puede construir demos de "imagen + pregunta" sin depender de APIs en la nube.
- Generacion de tests unitarios: el modelo puede producir tests para funciones Python dadas, util en refactorizaciones donde se necesita cobertura rapida.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los reportados por el modelo base (copiados en la model card):

| Benchmark | Version / metrica | Puntuacion |
|---|---|---|
| AIME 2025 | pass@5 | 90 |
| AIME 2025 | pass@3 | 86,4 |
| AIME 2025 | pass@1 | 83,8 |
| AIME 2025 | Pass Rate | 28,1 |

No se han publicado resultados de benchmarks del formato cuantizado i1-GGUF (por ejemplo MMLU, HumanEval o GSM8K evaluados directamente sobre los archivos IQ4/IQ3) en la informacion disponible. Tampoco hay evaluaciones especificas de vision en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de 9,41B en GGUF): IQ3_M ~4,5-5,5 GB, IQ4_XS ~5-6 GB, IQ4_NL ~5,5-6,5 GB; hay que sumar el proyector de vision mmproj (unos 0,5-1,5 GB adicionales, no disponible el tamano exacto).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080 (16 GB) para IQ4 con vision activa; GPU de 8-12 GB (RTX 4060 Ti 16 GB, RTX 3060 12 GB) para IQ3_M o IQ4_XS en modo texto.
- Cabe en GPU consumer: si, en cualquiera con 6-8 GB o mas de VRAM para cuantizaciones IQ4; IQ3_M puede bajar a 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (indicado en la model card); compatible con el ecosistema transformers para el modelo base sin cuantizar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Tamano del repo completo: 18,4 GB, lo que incluye todos los archivos de cuantizacion publicados (IQ4_NL, IQ4_XS, IQ3_M y mmproj).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tesslate/OmniCoder-9B (base) | 9,41B | no disponible | apache-2.0 | HF (safetensors) | Modelo de referencia; requiere GPU para inferencia en precision nativa |
| ggufvault/OmniCoder-9B-GGUF | 9,41B | no disponible | apache-2.0 | HF (K-Quants) | Mismo modelo en Q4_K_M/Q5_K_M/Q6_K/Q8_0 para maxima calidad |
| Qwen/Qwen3.5-9B (upstream) | ~9B | no disponible | no disponible | HF | Modelo generalista sin fine-tuning de codigo/agentes |
| Modelos de codigo 7-9B comparables (p. ej. Qwen2.5-Coder-7B) | no disponible | no disponible | no disponible | HF | Sin capacidad multimodal; la comparativa detallada no disponible |

La comparativa frente a modelos equivalentes de otros fabricantes no puede completarse con los datos disponibles; unicamente se puede contrastar con los repositorios de la misma familia (base, K-Quants e i1-GGUF).

## Limitaciones y advertencias

- Solo ingles: el modelo no soporta castellano oficialmente; el uso en produccion en espanol puede degradar la calidad.
- Riesgo de alucinacion en codigo: como cualquier LLM, puede inventar APIs o paquetes; conviene validar en CI antes de aceptar parches.
- Las cuantizaciones IQ4/IQ3 introducen perdida de precision frente al base en FP16/BF16; especialmente en razonamiento matematico largo y tool calling complejo.
- El modulo de vision (mmproj) cuantizado en i1-GGUF no tiene evaluaciones publicadas; cabe esperar degradacion respecto al proyector original.
- No se especifica la longitud de contexto maxima; en despliegues largos conviene verificar el limite del modelo base Qwen3.5-9B.
- El template admite video (`video_pad`), pero no se documenta si la cuantizacion o el mmproj soportan realmente video en llama.cpp.
- Licencia Apache 2.0 permisiva: permite uso comercial, pero conviene revisar las condiciones de los datasets de calibracion (OpenHermes-2.5, gsm8k, python_code_instructions_18k_alpaca) por si tuvieran restricciones adicionales.
- El repo pesa 18,4 GB; en entornos con disco limitado conviene descargar solo el archivo de cuantizacion y el mmproj necesarios.
- Algunos parametros del modelo base (como la longitud de contexto o los datos exactos de SFT) no se documentan en la ficha, por lo que el autor del modelo no garantiza detalles mas alla de los indicados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/OmniCoder-9B-i1-GGUF
- Modelo base: https://huggingface.co/Tesslate/OmniCoder-9B
- Upstream Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- K-Quants alternativos: https://huggingface.co/ggufvault/OmniCoder-9B-GGUF
- Organizacion ggufvault: https://huggingface.co/ggufvault
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion referenciado: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset de instrucciones Python: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
