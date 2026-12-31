# ggufvault/Qwen3-4B-GGUF

## Resumen

Qwen3-4B-GGUF es la version cuantizada en formato GGUF del modelo Qwen3-4B, desarrollado originalmente por el equipo Qwen de Alibaba y empaquetado por el usuario ggufvault. El modelo cuenta con 4.022.468.096 parametros (aproximadamente 4,02 mil millones) y una arquitectura Qwen3ForCausalLM con una ventana de contexto maxima de 40.960 tokens. Su proposito es ofrecer una alternativa ligera y ejecutable en hardware local mediante llama.cpp, Ollama, LM Studio, Jan o Open WebUI.

El paquete distribuye cuantizaciones estaticas K-Quant (Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp a partir del modelo base Qwen/Qwen3-4B. Incluye la plantilla de chat ChatML compatible con el modo de razonamiento (etiquetas think) y el formato de llamada a herramientas (tool calling) en etiquetas XML, lo que permite usar el modelo en aplicaciones conversacionales, agentes y flujos con function calling sin necesidad de GPU de gran capacidad.

Su relevancia actual radica en que permite desplegar un modelo de 4B con contexto de 40K sobre equipos de consumo, manteniendo la licencia Apache 2.0 del modelo original y la compatibilidad con endpoints y runtimes locales ampliamente extendidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas via llama.cpp); versiones IQ4_NL, IQ4_XS, IQ3_M en repositorio separado ggufvault/Qwen3-4B-i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con transformers, llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen/Qwen3-4B original, que deriva de Qwen/Qwen3-4B-Base. La arquitectura declarada es Qwen3ForCausalLM, un transformer causal con atencion estandar de Qwen3, y la ventana de contexto maxima es de 40.960 tokens. El paquete no incluye detalles del entrenamiento original (numero de tokens, composicion del dataset ni uso de RLHF/DPO), ya que se limita a la conversion a GGUF. La plantilla de chat ChatML esta copiada del modelo Qwen/Qwen3-4B y esta lista para `--jinja`.

La cuantizacion se realizo con llama.cpp mediante K-Quant estaticas (Q8_0/Q6_K/Q5_K_M/Q4_K_M). El corpus de calibracion es "bartowski_v6" en la variante GGUFVault v6 Hybrid (Chat + Tool + Code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla busca cubrir conversaciones multiturno, llamadas a funciones, razonamiento matematico y codigo. Los valores de muestreo por defecto en `generation_config.json` son temperature=0.6, top_p=0.95 y top_k=20. La plantilla de chat incluye etiquetas think para el modo de razonamiento.

## Capacidades

- Generacion de texto y conversacion multiturno con plantilla ChatML y ventana de 40.960 tokens.
- Razonamiento con modo think (etiquetas `think` en la plantilla, con separacion de `reasoning_content`).
- Soporte de tool calling y function calling mediante etiquetas XML `<tool_call>` y `<tool_response>`.
- Soporte de agentes y razonamiento multi-paso, segun la logica de la plantilla Jinja que detecta `multi_step_tool` y `last_query_index`.
- Generacion de codigo, con calibracion orientada a instrucciones Python.
- Calculo y matematicas, con el corpus GSM8K en la mezcla de calibracion.
- Capacidades multilingues: no disponible (los idiomas no estan documentados en la informacion proporcionada).
- Ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun el autor.

## Casos de uso

- Asistente local en el portatil: ejecutar el modelo con Q4_K_M sobre una GPU de consumo o en CPU permite un asistente conversacional privado con contexto de 40.960 tokens sin depender de la nube, usando Ollama o LM Studio como frontend.
- Atencion al cliente automatizada: la ventana de 40K tokens permite gestionar conversaciones multiturno largas con historial extenso y plantilla ChatML lista para integrar en backends conversacionales.
- Agentes con llamadas a herramientas: la plantilla incluye soporte de `<tool_call>` y `<tool_response>` con JSON, lo que permite construir agentes que consulten APIs o bases de datos en varios pasos.
- Generacion de codigo en pipelines de desarrollo: integrar el GGUF en un asistente de editor o en scripts de CI/CD para completar y revisar codigo Python, aprovechando la calibracion con `python_code_instructions_18k_alpaca`.
- Tutor matematico y generacion de pasos intermedios: el modo think permite mostrar razonamiento antes de la respuesta final, util en entornos educativos o de analisis de problemas que requieren cadena de razonamiento.
- Procesamiento de documentos largos: con 40.960 tokens de contexto se pueden resumir o consultar contratos, informes o transcripciones de forma local, sin enviar datos sensibles a servicios externos.
- Prototipado rapido de aplicaciones LLM: al estar compatible con endpoints y con runtimes ligeros, sirve para validar prompts y flujos con `--jinja` antes de migrar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- En formato GGUF, el modelo de 4,02B ocupa aproximadamente entre 2,5 y 3,5 GB segun la cuantizacion (Q4_K_M es la mas ligera y Q6_K la mas pesada); el tamano total del repositorio es de 9,0 GB porque incluye varias variantes.
- Cabe en GPU de consumo: una RTX 3060, RTX 4060 o superior ejecuta Q4_K_M sin problemas; con Q6_K o Q5_K_M se recomienda 6-8 GB de VRAM como minimo.
- GPU profesionales como A100 o H100 permiten rasterizar varias instancias y contexto de 40K completo con mayor margen.
- Tambien puede ejecutarse en CPU con llama.cpp, aunque el contexto de 40K penaliza la memoria y la velocidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el autor indica compatibilidad con transformers y endpoints.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-GGUF (esta ficha) | 4,02B | 40.960 tokens | GGUF | Apache 2.0 | HF (ggufvault) |
| Qwen/Qwen3-4B (modelo base) | no disponible en esta ficha | no disponible | safetensors | Apache 2.0 | HF (Qwen) |
| ggufvault/Qwen3-4B-i1-GGUF | 4,02B (derivado) | 40.960 tokens | GGUF (iq4_nl, iq4_xs, iq3_m) | Apache 2.0 | HF (ggufvault) |

No se dispone de datos comparativos de rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a modelos de 4B parametros; conviene validar salidas en tareas criticas.
- Idiomas soportados no documentados en la informacion disponible, aunque el modelo base Qwen3 admite varios idiomas.
- Al ser una cuantizacion K-Quant, puede existir perdida de calidad respecto al modelo base Qwen/Qwen3-4B en tareas de razonamiento complejo, especialmente en Q4_K_M.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion; no hay restricciones adicionales documentadas en este repositorio.
- El contexto maximo de 40.960 tokens requiere memoria suficiente; usar menos contexto o cuantizaciones mas bajas reduce el riesgo de fallos por falta de VRAM.
- El repositorio tiene metadatos incompletos (idiomas no disponibles) y no aporta benchmarks verificables propios.
- Es un modelo derivado (cuantizado), de modo que cualquier incidencia en el modelo original Qwen/Qwen3-4B aplica tambien aqui.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-GGUF
- modelo base: https://huggingface.co/Qwen/Qwen3-4B
- linaje base: https://huggingface.co/Qwen/Qwen3-4B-Base
- repositorio de cuantizaciones iQuants: https://huggingface.co/ggufvault/Qwen3-4B-i1-GGUF
- perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
