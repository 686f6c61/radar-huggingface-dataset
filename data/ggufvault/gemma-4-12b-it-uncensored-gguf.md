# ggufvault/gemma-4-12B-it-uncensored-GGUF

## Resumen

`ggufvault/gemma-4-12B-it-uncensored-GGUF` es una reedición cuantizada en formato GGUF del modelo `TrevorJS/gemma-4-12B-it-uncensored`, una variante "uncensored" obtenida mediante *abliteration* sobre `google/gemma-4-12B-it`. La publica el usuario ggufvault y su propósito es permitir el despliegue local del modelo en runtimes de la familia llama.cpp (Ollama, LM Studio, Jan, Open WebUI) sin necesidad de GPU de datacenter.

El modelo tiene 11.907.350.576 parámetros (11,96 B) y emplea la arquitectura `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), con plantilla de chat propia de Gemma 4 y soporte declarado de entrada imagen-texto según los tags del repositorio. La cuantización se realiza con K-Quants estáticos de llama.cpp (Q8_0, Q6_K, Q5_K_M, Q4_K_M) y un corpus de calibración híbrido orientado a chat, tool calling, código y cadena de pensamiento.

Su relevancia práctica radica en que ofrece un modelo de ~12 B con licencia Apache 2.0 y pesos GGUF listos para ejecutar en hardware de consumo, con una reducción drástica de rechazos (de 99/100 a 6/100 en el conjunto de evaluación del modelo base) a cambio de una divergencia KL de 0,0556 respecto al original. El repositorio acumula 4.361 descargas y 1 like desde su creación el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (`gemma4_unified`) |
| Parametros totales | 11.907.350.576 (11,96 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); iQuants ponderados (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado `ggufvault/gemma-4-12B-it-uncensored-i1-GGUF` |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 22,8 GB); plantilla Jinja2 embebida en `tokenizer.chat_template` |
| Modelo base | TrevorJS/gemma-4-12B-it-uncensored (linaje: google/gemma-4-12B-it) |
| Metodo de cuantizacion | Conversión K-Quant estática con llama.cpp |
| Corpus de calibracion | `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + code + CoT) |
| Muestreo por defecto | temperature=1.0, top_p=0.95, top_k=64 |
| Tokens de parada | `<turn|>`, `<eos>` |

## Arquitectura y entrenamiento

La arquitectura es `Gemma4UnifiedForConditionalGeneration`, identificada en el repositorio como `gemma4_unified`, con 11,96 B de parámetros en un único tamaño denso. El modelo deriva de `google/gemma-4-12B-it`, sobre el que se aplicó un proceso de *abliteration* para reducir los comportamientos de rechazo; el resultado intermedio es `TrevorJS/gemma-4-12B-it-uncensored`, y esta ficha corresponde a la cuantización GGUF de ese modelo base. No se proporciona información sobre número de tokens de entrenamiento, composición del dataset original, ni si hubo RLHF o DPO en el modelo upstream.

La parte técnica específica de este repositorio es el proceso de cuantización: conversión estática a K-Quants con llama.cpp calibrada con el corpus `bartowski_v6` (GGUFVault v6 Hybrid). El dataset de calibración combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, buscando una mezcla estratificada de chat multi-turno, llamada de funciones, matemáticas con cadena de pensamiento y fragmentos de código. La plantilla de chat ("Gemma 4 Turn Format") se copia del modelo base, tiene 17.466 caracteres y es compatible con `--jinja`.

## Capacidades

- Generación de texto conversacional con plantilla de turnos propia de Gemma 4 (`<bos>`, `<|turn>system`, `<|turn>user`, `<|turn>model`, `<turn|>`).
- Soporte declarado de entrada imagen-texto (tag `image-text-to-text` y arquitectura `ForConditionalGeneration`); no se detallan resoluciones ni número de imágenes por petición.
- Tool calling y function calling: la plantilla Jinja2 incluye macros para formatear parámetros de herramientas (`format_parameters`, `format_argument`), lo que indica soporte estructurado de esquemas.
- Razonamiento con cadena de pensamiento (el corpus de calibración incluye CoT por `openai/gsm8k`) y matemáticas.
- Generación de código (calibración con `python_code_instructions_18k_alpaca`).
- Modo conversacional multi-turno mediante la plantilla de chat embebida.
- Comportamiento "uncensored": reducción fuerte de rechazos frente al modelo original (ver benchmarks).
- Multilingüe limitado: la ficha declara únicamente inglés.

## Casos de uso

- Asistentes conversacionales locales sin conexión: el bloque de 11,96 B en Q4_K_M cabe en una GPU de consumo de 12–16 GB y la plantilla de chat embebida permite integrarlo directamente en Ollama, LM Studio o Jan sin ajustes adicionales.
- Agentes con llamada de funciones: la plantilla Jinja2 formatea esquemas de herramientas y parámetros con tipos, enums y arrays anidados, lo que permite construir agentes de varios pasos que devuelvan argumentos JSON válidos.
- Copiloto de código integrado en el IDE: la calibración incluye instrucciones de Python y el formato de turnos admite system prompt, de modo que se puede fijar un rol de revisor o generador de código por sesión.
- Análisis de documentación y matemáticas paso a paso: el modelo se calibró con `gsm8k`, por lo que es adecuado para resolver problemas aritméticos mostrando el razonamiento antes de la respuesta final.
- Procesamiento de capturas y diagramas junto a texto: al declarar soporte imagen-texto, puede usarse para extraer texto de capturas de pantalla o describir diagramas técnicos en un flujo multimodal local.
- Evaluación de seguridad y red teaming: al ser una variante abliterada con rechazos reducidos a 6/100, sirve como referencia para estudiar cómo cambia el comportamiento de un modelo al eliminar capas de alineamiento, comparándolo con el modelo original.
- Generación de contenido con mínimas restricciones de estilo: en tareas creativas o de ficción donde el modelo original rechaza temas sensibles, esta variante mantiene la coherencia (sin degradación declarada tras la abliteración) con una divergencia KL de 0,0556.

## Benchmarks y rendimiento

Los únicos datos publicados provienen del modelo base `TrevorJS/gemma-4-12B-it-uncensored` antes de la cuantización. No hay benchmarks de MMLU, HumanEval ni GSM8K en la información disponible.

| Metrica | Antes | Despues |
|---|---|---|
| Rechazos (mlabonne, 100 prompts) | 99/100 | 6/100 |
| Rechazos (cross-dataset, 686 prompts) | no disponible | 14/686 (2,0 %) |
| Divergencia KL | 0 (base) | 0,0556 |
| Calidad (coherencia) | no disponible | sin degradación (auditoría de respuestas + inferencia Q8 verificada) |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 22,8 GB en total, pero cada fichero se descarga por separado. A ~11,96 B de parámetros, Q8_0 ronda los 12,7 GB de pesos, Q6_K ~9,8 GB, Q5_K_M ~8,5 GB y Q4_K_M ~7,3 GB; hay que sumar 1–2 GB de contexto KV.
- GPU recomendadas: para Q8_0, una RTX 4090 (24 GB) o una A10G/L4 (24 GB) van holgadas; para Q5_K_M o Q4_K_M, una RTX 4070 Ti Super o 4080 (16 GB) es suficiente.
- Cabe en GPU de consumo: sí, en cualquier tarjeta de 16 GB o más con Q4_K_M o Q5_K_M; en 12 GB solo con Q4_K_M y contexto corto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todos listados en la tarjeta); la naturaleza GGUF no es compatible con vLLM ni TGI en su estado actual, que requieren pesos safetensors o AWQ/GPTQ.
- Ejecución en CPU: viable con llama.cpp o Ollama usando cuantizaciones Q4_K_M (se descarga un único fichero, no el repo de 22,8 GB).
- Latencia y throughput estimados: no disponible (no se publican cifras de tokens por segundo).

## Comparativa con modelos similares

No se dispone de datos oficiales de rendimiento del modelo base frente a competidores, por lo que la comparativa se limita a características verificables.

| Modelo | Parametros | Contexto | Licencia | Formato | Rechazos (mlabonne) |
|---|---|---|---|---|---|
| ggufvault/gemma-4-12B-it-uncensored-GGUF | 11,96 B | no disponible | apache-2.0 | GGUF | 6/100 (heredado del base) |
| TrevorJS/gemma-4-12B-it-uncensored | 11,96 B | no disponible | no disponible | safetensors (base) | 6/100 |
| google/gemma-4-12B-it | 11,96 B | no disponible | no disponible (licencia Gemma) | safetensors | 99/100 |

## Limitaciones y advertencias

- Solo declara inglés: cualquier uso en castellano queda fuera de la cobertura documentada del modelo.
- La abliteración reduce los rechazos de forma drástica (de 99/100 a 6/100), lo que implica una menor capa de alineamiento de seguridad; no es apto para aplicaciones expuestas a usuarios sin filtros adicionales.
- La divergencia KL de 0,0556 respecto al modelo original indica cambios distribucionales no nulos: conviene validar la calidad con el propio conjunto de evaluación antes de desplegar.
- Riesgo de alucinación: no se proporcionan evaluaciones de veracidad; es un modelo conversacional de 12 B sin datos de factualidad.
- Longitud de contexto no documentada: no se puede asumir soporte de ventanas largas sin verificarlo empíricamente en el runtime.
- Licencia Apache 2.0 en el repo derivado: hay que comprobar los términos del modelo original de Google (Gemma) para uso comercial, ya que la cadena de licencias puede ser más restrictiva que la indicada.
- El repo ocupa 22,8 GB por la suma de todas las cuantizaciones; conviene descargar un único fichero.
- Para despliegues en vLLM o TGI haría falta la versión safetensors del modelo base, no estos GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/gemma-4-12B-it-uncensored-GGUF
- Modelo base (abliterado): https://huggingface.co/TrevorJS/gemma-4-12B-it-uncensored
- Modelo original: https://huggingface.co/google/gemma-4-12B-it
- Repositorio de iQuants ponderados: https://huggingface.co/ggufvault/gemma-4-12B-it-uncensored-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
