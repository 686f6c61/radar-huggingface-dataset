# ggufvault/Bilge-9B-Sohbet-v1-GGUF

## Resumen

Bilge-9B-Sohbet-v1-GGUF es la version cuantizada en formato GGUF del modelo conversacional en turco Bilge-9B-Sohbet-v1, desarrollado por samet1192 a partir del modelo base BILGEM-AI/Bilge-9B-base. La cuantizacion la realiza ggufvault mediante llama.cpp con cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo tiene 9.031.693.312 parametros (9,03B), emplea la arquitectura Qwen3ForCausalLM y soporta una ventana de contexto maxima de 40.960 tokens. Esta especializado en conversacion en turco tras un proceso de SFT sobre datasets como serhatkagans/turkish-chat-sft-v4 y MarulAI/Marul-SFT-TR, y se publica bajo licencia Apache 2.0.

Su relevancia radica en ofrecer un modelo de chat en turco de tamano medio (9B) con cuantizaciones listas para consumo en hardware de consumo, lo que facilita el despliegue local de asistentes conversacionales en turco sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 9.031.693.312 (9,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas via llama.cpp) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en bfloat16) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ForCausalLM, un transformer causal de 9,03B parametros con una ventana de contexto de 40.960 tokens. El modelo base original (BILGEM-AI/Bilge-9B-base) fue ajustado mediante SFT para tareas conversacionales en turco por samet1192, dando lugar a Bilge-9B-Sohbet-v1, del que esta ficha es la version cuantizada.

Los datasets de SFT indicados en la model card son serhatkagans/turkish-chat-sft-v4 y MarulAI/Marul-SFT-TR, ambos orientados a conversacion en turco. La cuantizacion se realizo con llama.cpp usando un corpus de calibracion hibrido denominado bartowski_v6 (GGUFVault v6 Hybrid), que combina chat multiturno, tool calling, razonamiento matematico (gsm8k) y codigo (python_code_instructions_18k_alpaca), con 40 chunks de 512 tokens (~20.480 tokens de calibracion). No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multiturno en turco, con plantilla ChatML.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` documentado en la model card.
- Razonamiento y resolucion de problemas matematicos basicos, segun el corpus de calibracion empleado.
- Generacion de codigo, aunque no es la especialidad principal del modelo.
- Capacidades multilingues limitadas: la model card solo declara turco (tr) como idioma soportado.
- Ventana de contexto larga de 40.960 tokens, adecuada para conversaciones extensas.
- Compatibilidad con endpoints y con el template Jinja2 embebido en el GGUF (`--jinja`).
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en turco: el modelo puede gestionar conversaciones multiturno con hasta 40.960 tokens de contexto, lo que permite mantener historiales largos de cliente y politicas de negocio sin truncar la conversacion.
- Asistentes locales en escritorio con Ollama o LM Studio: al ofrecerse en cuantizaciones Q4_K_M (5,97 GB) y Q5_K_M (6,81 GB), puede ejecutarse en equipos con GPU de consumo, ofreciendo un asistente conversacional en turco sin conexion a la nube.
- Integracion en pipelines de tool calling: el formato `<tool_call>` documentado permite conectar el modelo con funciones externas (consultas a bases de datos, APIs) en flujos de automatizacion.
- Prototipado de chatbots para mercados de habla turca: el modelo sirve como base para afinar o evaluar experiencias conversacionales en turco antes de pasar a modelos mayores.
- Generacion de respuestas en foros o sistemas de soporte tecnico: su entrenamiento en SFT conversacional lo hace adecuado para redactar respuestas en turco con tono consistente.
- Educacion y tutoria basica: puede resolver problemas matematicos sencillos y explicar conceptos, gracias a la inclusion de gsm8k en el corpus de calibracion y a su contexto largo.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse en local con llama.cpp, los datos conversacionales no salen del equipo, lo que resulta util en sectores regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima estimada segun la cuantizacion (datos de la model card):
  - Q8_0: 9,60 GB de archivo, ~11,7 GB de RAM/VRAM.
  - Q6_K: 7,70 GB de archivo, ~9,4 GB de RAM/VRAM.
  - Q5_K_M: 6,81 GB de archivo, ~8,3 GB de RAM/VRAM.
  - Q4_K_M: 5,97 GB de archivo, ~7,3 GB de RAM/VRAM.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por tamano, las cuantizaciones Q4_K_M y Q5_K_M caben en GPU de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y las versiones Q6_K y Q8_0 requieren aproximadamente 10-12 GB o mas. Para despliegue en servidor se usarian A100 o H100, aunque no hay datos especificos.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M y Q5_K_M con GPU de 8 GB o mas; Q8_0 requiere aproximadamente 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card. No se mencionan vLLM ni TGI para esta version GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo comparte arquitectura con la familia Qwen3 (Qwen3ForCausalLM) y tiene 9,03B parametros, pero no se han publicado metricas que permitan una comparacion cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Bilge-9B-Sohbet-v1-GGUF | 9,03B | 40.960 | Apache 2.0 | GGUF | Especializado en turco, cuantizado por ggufvault |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar entrenado principalmente con datos en turco, puede reflejar sesgos presentes en esos datasets.
- Riesgo de alucinacion: como todo modelo generativo de 9B, puede producir informacion incorrecta, especialmente fuera del dominio conversacional o en tareas tecnicas complejas.
- Limitaciones de idioma: la model card solo declara turco (tr); el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de SFT y del modelo base original.
- Caveats para produccion: las cuantizaciones Q4_K_M y Q5_K_M introducen perdida de precision respecto a bfloat16; para tareas sensibles se recomienda Q6_K o Q8_0. No hay benchmarks publicados que validen el rendimiento tras la cuantizacion.
- El modelo esta orientado a chat; no se documentan capacidades de vision, audio ni modo de razonamiento explicito.
- La fecha de creacion del repositorio (2026-12-13) y actualizacion (2026-12-21) corresponde a los metadatos del Hub; verificar la vigencia de los archivos antes de su uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Bilge-9B-Sohbet-v1-GGUF
- Modelo base: https://huggingface.co/samet1192/Bilge-9B-Sohbet-v1
- Modelo base upstream: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset de SFT: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
- Dataset de SFT: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
- llama.cpp: https://github.com/ggml-org/llama.cpp
