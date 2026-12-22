# ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF

## Resumen

Llama-3.1-8B-Lexi-Uncensored-V2-GGUF es la version cuantizada en formato GGUF del modelo Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2, un ajuste fino de Llama 3.1 8B orientado a conversacion sin las restricciones de rechazo tipicas de los modelos alineados. La cuantizacion la publica el usuario ggufvault mediante llama.cpp, con el objetivo de facilitar el despliegue local en herramientas como Ollama, LM Studio, Jan o llama.cpp.

El modelo conserva la arquitectura LlamaForCausalLM del original, con 8.030.261.312 parametros (8,03 mil millones) y una ventana de contexto de 131.072 tokens. Se distribuye en cuatro variantes estaticas de cuantizacion K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) dentro de un repositorio de 26,8 GB, lo que permite elegir el equilibrio entre calidad y huella de memoria segun el hardware disponible.

Su relevancia practica reside en que ofrece un modelo conversacional de 8B con contexto muy largo y sin filtros de contenido, ejecutable en GPU de consumo, lo que resulta util para prototipado local, investigacion sobre seguridad y alineacion, y aplicaciones donde los rechazos sistematicos del modelo base resultan problematicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only denso) |
| Parametros totales | 8.030.261.312 (8,03B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | GGUF (tambien compatible con transformers segun metadatos del Hub) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only denso con atencion por grupos de consultas (GQA) y ventana de contexto extendida a 128K tokens mediante el mecanismo de RoPE escalado de Llama 3.1. El ajuste fino original (Lexi-Uncensored-V2) parte del checkpoint Llama 3.1 8B y elimina el comportamiento de rechazo, manteniendo la plantilla de chat de Llama 3 y el soporte de tool calling del modelo base.

La cuantizacion se realizo con llama.cpp mediante conversion estatica K-Quant. El corpus de calibracion empleado fue `bartowski_v6` (GGUFVault v6 Hybrid), una mezcla estratificada de chat multi-turno, llamadas a funciones, matematicas con cadena de pensamiento y codigo, compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parametros de calibracion fueron `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens de calibracion. No se dispone de informacion sobre el dataset o el procedimiento de entrenamiento del ajuste fino original.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Llama 3.
- Razonamiento y matematicas, con soporte de cadena de pensamiento (el corpus de calibracion incluye GSM8K).
- Generacion de codigo, incluido codigo Python (el corpus de calibracion incluye instrucciones de codigo Python).
- Soporte de tool calling / function calling mediante el formato JSON de Llama 3.1 y el token especial `<|eom_id|>`.
- Soporte de agentes y razonamiento multi-paso heredado de Llama 3.1, con entorno ipython en la plantilla.
- Contexto largo de hasta 131.072 tokens para documentos extensos y conversaciones prolongadas.
- Comportamiento sin censura: ausencia de rechazos ante solicitudes que el modelo base filtraria.
- Capacidades multilingues: no disponibles en la informacion proporcionada (heredadas del modelo base, sin detalle).

## Casos de uso

- Prototipado local de asistentes conversacionales: con las variantes Q4_K_M o Q5_K_M el modelo cabe en GPU de consumo y permite iterar sobre prompts y plantillas de chat sin coste de API, manteniendo conversaciones multi-turno de hasta 128K tokens.
- Investigacion sobre seguridad y alineacion: sirve como contraste frente a modelos alineados para estudiar tasas de rechazo, sesgos y comportamiento ante prompts adversarios, gracias a su condicion de modelo sin censura.
- Generacion de codigo en pipelines locales: el soporte de tool calling y la calibracion con instrucciones Python lo hacen adecuado para asistentes de codigo integrados en editores o scripts de automatizacion ejecutados en local.
- Analisis de documentos extensos: la ventana de 131.072 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo completas en una sola pasada.
- Agentes con llamadas a funciones: la plantilla Llama 3 con soporte de `--jinja` y formato JSON de tool calling permite construir agentes que invocan herramientas externas en entornos controlados.
- Despliegue en entornos sin conectividad o con requisitos de privacidad: al distribuirse en GGUF y ejecutarse con llama.cpp, Ollama o LM Studio, el modelo funciona completamente offline, lo que encaja en escenarios con datos sensibles que no pueden salir de la infraestructura local.
- Educacion y experimentacion con cuantizacion: las cuatro variantes K-Quant permiten comparar el impacto de la cuantizacion en calidad y velocidad sobre un mismo modelo base.

## Benchmarks y rendimiento

Resultados reportados por el modelo base original (Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2), copiados en la model card:

| Benchmark | Puntuacion |
|---|---:|
| IFEval (0-Shot) (strict accuracy) | 77,92 |
| BBH (3-Shot) (normalized accuracy) | 29,69 |
| MATH Lvl 5 (4-Shot) (exact match) | 16,92 |
| GPQA (0-shot) (acc_norm) | 4,36 |
| MuSR (0-shot) (acc_norm) | 7,77 |
| MMLU-PRO (5-Shot) (accuracy) | 30,90 |

No se han publicado resultados de benchmarks especificos para las versiones cuantizadas GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos mas cache KV, con contexto moderado): Q8_0 aproximadamente 8,5-9 GB; Q6_K aproximadamente 6,5-7 GB; Q5_K_M aproximadamente 5,5-6 GB; Q4_K_M aproximadamente 4,5-5 GB. Con contexto completo de 128K la cache KV anade varios GB adicionales segun la configuracion.
- GPU recomendadas: A100 40GB, H100 o L40S para contexto largo y alto throughput; RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 3090/4080 (16-24 GB) para Q6_K y Q5_K_M.
- Cabe en GPU de consumo: si. Q4_K_M y Q5_K_M caben en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070) con contexto moderado; Q6_K y Q8_0 requieren 12-16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio incluye plantilla Jinja compatible con `--jinja`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama-3.1-8B-Lexi-Uncensored-V2-GGUF (este) | 8,03B | 128K | llama3.1 | GGUF | Ajuste sin censura cuantizado por ggufvault |
| Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2 | 8,03B | 128K | llama3.1 | safetensors | Modelo base sin cuantizar del que deriva este |
| Llama 3.1 8B Instruct (Meta) | 8,03B | 128K | llama3.1 | safetensors, GGUF | Modelo oficial alineado, con filtros de rechazo |
| Otros GGUF de 8B de la familia Llama 3.1 | 8B | 128K | llama3.1 | GGUF | Cuantizaciones de terceros con calidad variable |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Al tratarse de un modelo sin censura, puede generar contenido ofensivo, ilegal o peligroso; requiere moderacion adicional en aplicaciones expuestas a usuarios finales.
- Riesgo de alucinacion inherente a los modelos de 8B, agravado por la falta de alineacion estricta; los benchmarks de razonamiento (BBH 29,69, GPQA 4,36) indican un rendimiento bajo en tareas complejas.
- La cuantizacion introduce perdida de calidad respecto al modelo en precision completa, especialmente en Q4_K_M; no se han publicado evaluaciones cuantitativas del impacto.
- Idiomas soportados no documentados en el repositorio; el comportamiento multilingue puede variar respecto al modelo base.
- Licencia llama3.1: el uso comercial esta sujeto a la Llama 3.1 Community License, que incluye restricciones y obligaciones de atribucion; es necesario revisar sus terminos antes de desplegar en produccion.
- El ajuste fino original no documenta su dataset ni procedimiento, lo que dificulta evaluar sesgos introducidos durante el entrenamiento.
- No se dispone de informacion sobre latencia, throughput ni requisitos exactos de memoria para contexto completo de 128K.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF
- Modelo base: https://huggingface.co/Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2
- Variante iMatrix iQuant: https://huggingface.co/ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
