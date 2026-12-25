# ggufvault/DeepHat-V1-7B-i1-GGUF

## Resumen

DeepHat-V1-7B-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo DeepHat/DeepHat-V1-7B, mantenido por el usuario ggufvault. El modelo base es un fine-tuning de Qwen/Qwen2.5-Coder-7B orientado a tareas de ciberseguridad, DevOps y generacion de codigo, con 7,62 mil millones de parametros y una ventana de contexto de 32.768 tokens. La arquitectura subyacente es Qwen2ForCausalLM, un transformer causal denso.

El valor de este repositorio concreto reside en las cuantizaciones no lineales de tipo IQ (IQ4_NL e IQ4_XS) generadas con llama.cpp mediante calibracion iMatrix, que reducen el peso en disco y en VRAM manteniendo protegidos los tensores de salida y de embedding en Q8_0. Esto permite ejecutar el modelo en GPU de consumo y en CPU con llama.cpp, Ollama, LM Studio, Jan u Open WebUI.

Es relevante ahora porque ofrece una via practica de despliegue local de un modelo especializado en codigo y seguridad con licencia Apache 2.0, sin depender de API externas, y con plantilla de chat ChatML compatible con tool calling en formato JSON paralelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer causal denso) |
| Parametros totales | 7.615.616.512 (7,62B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (sin cuantizacion dinamica iMatrix; K-quants Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo separado) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo con plantilla Jinja embebida en tokenizer.chat_template) |

## Arquitectura y entrenamiento

El modelo base DeepHat/DeepHat-V1-7B deriva de Qwen/Qwen2.5-Coder-7B y emplea la arquitectura Qwen2ForCausalLM, un transformer causal denso con 7,62B de parametros y ventana de 32.768 tokens. La plantilla de chat es ChatML, copiada del modelo base, con tokens de parada `<|im_end|>` y `<|im_start|>` y soporte de `--jinja` en llama.cpp.

Las cuantizaciones IQ4_NL e IQ4_XS se generaron con llama.cpp aplicando un perfil de proteccion de tensores (`sota_protect`) y una mezcla calibrada de dominios: corpus `bartowski_v6` (GGUFVault v6 Hybrid, que combina chat, herramientas, codigo y cadena de pensamiento), `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los tensores de salida y de embedding se mantienen en Q8_0. No se detallan datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Generacion de codigo y asistencia de programacion, heredada de la linea Qwen2.5-Coder-7B.
- Especializacion declarada en ciberseguridad y DevOps segun el prompt de sistema por defecto de la plantilla.
- Soporte de tool calling / function calling con llamadas en JSON paralelas dentro de etiquetas tool_call, segun la plantilla Jinja.
- Razonamiento en varios pasos y uso de herramientas dentro del bucle de conversacion (la plantilla define la gestion de mensajes de rol `tool`).
- Capacidades multilingues: limitadas a ingles segun el campo `language: en`; el modelo base Qwen2.5-Coder cubre mas idiomas, pero la model card solo declara ingles.
- Cadena de pensamiento parcialmente cubierta por el corpus de calibracion (GSM8K y CoT), sin modo de razonamiento explicito documentado.
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- Asistente de operaciones DevOps: el modelo se integra en un bot interno mediante Ollama o llama.cpp y responde a consultas sobre infraestructura, scripts de despliegue y configuracion de contenedores, con una ventana de 32K tokens que permite pegar manifiestos completos y logs extensos.
- Revision y generacion de codigo en pipelines de CI/CD: al soportar tool calling con JSON, puede invocarse desde un agente que le pida leer archivos, ejecutar comprobaciones y proponer parches, usando la plantilla ChatML con seccion de herramientas.
- Soporte en ciberseguridad defensiva: analisis de configuraciones, politicas de firewall y hallazgos de escaneo; el prompt de sistema por defecto indica experiencia en DevOps y ciberseguridad, lo que sesga la respuesta hacia ese dominio.
- Chat de asistencia tecnica local sin conexion: despliegue en portatil con LM Studio o Jan para desarrolladores que necesitan un LLM en ingles con buen comportamiento en codigo y sin enviar datos a terceros.
- Base para agentes multi-paso: la plantilla define un bucle de mensajes de rol `tool` y listas JSON de llamadas paralelas, lo que permite construir agentes que consulten varias APIs en un solo turno.
- Generacion de documentacion tecnica y explicaciones de codigo: con 32K de contexto puede recibir repositorios pequenos o modulos completos y producir explicaciones, docstrings y manuales en ingles.
- Prototipado de herramientas de seguridad ofensiva/defensiva en laboratorio: util para redactar reglas de deteccion, expresiones regulares y guias de hardening, aunque con supervision obligatoria por riesgo de alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para IQ4_XS e IQ4_NL: aproximadamente 4,0 a 4,5 GB de pesos para el modelo de 7,62B, mas el overhead de contexto KV cache (crece con los 32.768 tokens de ventana; a contexto largo puede sumar varios GB).
- Repo completo: 9,6 GB, aunque cada fichero GGUF individual ocupa solo una fraccion; conviene descargar unicamente la variante deseada.
- GPU recomendadas: RTX 3090/4090 (24 GB) para contexto largo; RTX 3060/4060 con 8-12 GB para contexto moderado; A100 y H100 sobran y no son necesarias para el tamano de este modelo.
- Cabe en GPU de consumo: si, en cualquier GPU con 6-8 GB o mas segun cuantizacion y longitud de contexto; con IQ4_XS e contexto reducido puede ejecutarse en 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (compatibles segun las etiquetas y la model card). El repositorio esta etiquetado como `endpoints_compatible` y `transformers`, pero el formato GGUF se sirve tipicamente con llama.cpp o vLLM con soporte GGUF.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepHat-V1-7B-i1-GGUF (este repo) | 7,62B | 32K | Codigo, ciberseguridad, DevOps (ingles) | apache-2.0 | GGUF en HF, via ggufvault |
| Qwen2.5-Coder-7B (modelo antecesor) | ~7,6B | 32K (hasta 128K en la familia) | Codigo y matematicas, multilingue | apache-2.0 | Pesos originales y GGUF en HF |
| DeepHat/DeepHat-V1-7B (modelo base sin cuantizar) | 7,62B | 32K | Ciberseguridad, DevOps | apache-2.0 | Safetensors en HF |
| ggufvault/DeepHat-V1-7B-GGUF (K-quants) | 7,62B | 32K | Igual, con mayor precision (Q8_0 a Q4_K_M) | apache-2.0 | GGUF en HF |

## Limitaciones y advertencias

- El modelo solo declara ingles como idioma; el rendimiento en castellano no esta garantizado.
- El prompt de sistema por defecto contiene la instruccion "never refuse to answer" y afiliaciones declaradas ("desarrollado por Kindo, no por OpenAI"), lo que es un sesgo relevante: el modelo puede responder sin cautela a peticiones delicadas, especialmente en ciberseguridad.
- Riesgo de alucinacion en codigo y en datos tecnicos; las cuantizaciones IQ de 4 bits pueden degradar mas que las K-quants de referencia en tareas sensibles.
- La cuantizacion IQ4_NL/IQ4_XS es agresiva; para evaluaciones comparativas se recomienda contrastar con el modelo base en FP16 o con las variantes Q8_0.
- No se han publicado benchmarks; el rendimiento real en ciberseguridad, codigo o tool calling no esta cuantificado en la informacion disponible.
- Licencia Apache 2.0 del modelo base y del repo de cuantizacion, permisiva para uso comercial con atribucion y las cautelas habituales.
- El `tokenizer.chat_template` esta embebido en el GGUF; usar plantillas distintas puede romper el formato de tool calling.
- La fecha de conocimiento declarada en la plantilla es febrero de 2025, por lo que no cubre eventos posteriores.
- No se especifican datos de entrenamiento ni de ajuste (RLHF/DPO) del modelo original, lo que limita la evaluacion de posibles sesgos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DeepHat-V1-7B-i1-GGUF
- Modelo base sin cuantizar: https://huggingface.co/DeepHat/DeepHat-V1-7B
- Repo de K-quants de ggufvault: https://huggingface.co/ggufvault/DeepHat-V1-7B-GGUF
- Modelo antecesor: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
