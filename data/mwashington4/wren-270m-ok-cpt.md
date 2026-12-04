# mwashington4/wren-270m-ok-cpt

## Resumen

Wren (wren-270m-ok-cpt) es un modelo de lenguaje pequeno derivado de Gemma 3 270M instruction-tuned, desarrollado por el usuario mwashington4. Se trata de un ajuste por continued pretraining (CPT) mediante LoRA que posteriormente se fusiono en los pesos base, entrenado sobre texto legal y regulatorio publico del estado de Oklahoma, concretamente el Titulo 63 (relativo a marihuana medicinal) y el Titulo 442 del Codigo Administrativo de Oklahoma (reglas de la OMMA). El modelo resuelve el problema de adaptar un modelo minúsculo a un dominio muy especializado sin necesidad de un corpus masivo, sirviendo como artefacto de investigacion y piloto.

Con 268 millones de parametros, Wren es un modelo de proposito general limitado que ha sido especializado en jerga y estructura normativa. Su relevancia radica en demostrar la viabilidad del CPT con LoRA sobre modelos de menos de 300M de parametros para dominios tecnicos, con una reduccion medible de la perdida de validacion (de 3,18 a 2,51 en el split global). No obstante, el propio autor advierte que no esta evaluado para exactitud de citas, comportamiento de rechazo ni tasa de alucinacion, y que no debe usarse para asesoramiento legal.

La licencia es la de Gemma (Gemma Terms of Use), heredada del modelo base, y el modelo esta disponible en formato safetensors y GGUF F16, con soporte para Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text) |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (GGUF incluido); otras no documentadas |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors, GGUF (F16) |

## Arquitectura y entrenamiento

Wren parte de `unsloth/gemma-3-270m-it` (revision `23cf460f6bb16954176b3ddcc8d4f250501458a9`), que a su vez deriva de `google/gemma-3-270m-it`. La arquitectura es la de Gemma 3 text, un transformer decoder-only de 270M de parametros. El ajuste se realizo mediante continued pretraining con objetivo de next-token prediction crudo (sin RLHF ni DPO adicional), usando LoRA con r=16, alpha=16, dropout=0 y bias=none, aplicado sobre las proyecciones `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`. Posteriormente la LoRA se fusiono en los pesos base para el despliegue.

Los datos de entrenamiento son exclusivamente publicos y sin datos personales: el Titulo 63 de Oklahoma (marihuana medicinal, compilacion vigente usada para el piloto) y el Titulo 442 del Codigo Administrativo de Oklahoma (reglas de emergencia de la OMMA con fecha de entrada en vigor 2026-08-28). Se excluyeron materiales internos o privados de la OMMA, expedientes de casos, exportaciones de Metrc/trazabilidad, datos de pacientes, apendices marcados como no verificados o en redline, y las secciones `442:10-5-2`, `442:10-5-3` y `442:10-5-3.3` por riesgo de redline/verificacion. No se documenta el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto en ingles con sesgo hacia registro legal y regulatorio de Oklahoma.
- Razonamiento basico y recuperacion factual limitada, condicionada por el tamano de 270M de parametros.
- Soporte de conversacion multi-turno mediante la plantilla de chat de Gemma 3 (se incluye un Modelfile de referencia con system prompt).
- Capacidad de completar y parafrasear fragmentos de estatutos y reglas administrativas del corpus de entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Capacidades multilingues limitadas al ingles.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre adaptacion de dominio en modelos pequenos: Wren sirve como caso de estudio reproducible de CPT con LoRA sobre un corpus normativo concreto, permitiendo comparar perdidas de validacion antes y despues del ajuste (3,18 frente a 2,51).
- Demostracion de metodologia CPT: util para articulos tecnicos o docencia que expliquen como especializar un modelo de 270M sin recursos masivos, dado que el entrenamiento cabe en una unica GPU consumer.
- Prototipado de asistentes de consulta normativa en el dominio de la marihuana medicinal de Oklahoma: el modelo puede generar borradores de resumenes o parafrasis de secciones del Titulo 63 y del OAC 442, siempre con verificacion humana contra la fuente primaria.
- Generacion de texto auxiliar en pipelines de documentacion regulatoria: por ejemplo, producir descripciones preliminares de secciones normativas para revision posterior por parte de un jurista.
- Despliegue en entornos con recursos muy limitados: al ser un modelo de 270M en F16 (aproximadamente 0,5 GB de pesos), puede ejecutarse en CPU o en GPUs de gama baja mediante Ollama o llama.cpp para tareas de generacion de texto corto.
- Experimentacion con tecnicas de fusion de LoRA: el repositorio documenta la configuracion exacta (r=16, alpha=16, targets especificos), lo que permite reproducir el merge y estudiar su impacto en la perdida.
- Evaluacion de riesgos de alucinacion en dominios legales: util como banco de pruebas para medir como un modelo minúsculo especializado falla al citar o recuperar normativa, antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Metrica | Base | Adaptado |
|---|---|---|
| Perdida de validacion (global) | 3,1806 | 2,5131 |
| Perdida de validacion (estatutos) | 3,2575 | 2,5955 |
| Perdida de validacion (OAC 442) | 3,1588 | 2,4897 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte explicitamente que una perdida de validacion menor no constituye evidencia de correccion legal, fidelidad de citas, seguridad ni preparacion para produccion.

## Requisitos de hardware

- VRAM estimada para inferencia en F16: aproximadamente 0,5-0,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso iGPU o CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos diez anos.
- Opciones de despliegue: Ollama (via `ollama run hf.co/mxwomma/wren-270m-ok-cpt:F16` o mediante `ollama create` con el Modelfile incluido), llama.cpp con el GGUF F16, transformers con safetensors, y text-generation-inference (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja en GPU y moderada en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Wren (wren-270m-ok-cpt) | 268M | no disponible | Gemma Terms of Use | Hugging Face, GGUF, Ollama | Especializado en normativa de Oklahoma |
| google/gemma-3-270m-it | 270M | no disponible | Gemma Terms of Use | Hugging Face | Modelo base instruction-tuned, proposito general |
| unsloth/gemma-3-270m-it | 270M | no disponible | Gemma Terms of Use | Hugging Face | Reempaquetado del base para fine-tuning |
| Qwen2.5-0.5B-Instruct | 500M | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | Hugging Face | Alternativa de proposito general con licencia permisiva |

La comparacion con Qwen2.5-0.5B-Instruct se ofrece como referencia de categoria (modelos sub-1B), no como sustituto directo: Wren esta especializado en un dominio concreto y no ha sido evaluado en tareas generales. No se dispone de datos de benchmarks comparativos publicados para Wren.

## Limitaciones y advertencias

- Con 270M de parametros, el razonamiento y la recuperacion factual son muy limitados; no es adecuado para tareas que requieran conocimiento amplio o inferencia compleja.
- Entrenado sobre instantaneas publicas puntuales de la normativa; la ley cambia y el modelo no incorpora recuperacion (RAG) ni actualizacion automatica. Cualquier salida debe verificarse contra la fuente primaria vigente.
- El texto regulatorio de origen puede contener redlines de borrador; las secciones afectadas se excluyeron cuando se conocian, pero no se garantiza que la exclusion sea completa.
- No evaluado para exactitud de citas, comportamiento de rechazo, tasa de alucinacion ni uso en cumplimiento normativo. El autor lo declara explicitamente fuera de alcance para asesoramiento legal, triaje clinico, orientacion a pacientes, aprobacion de cumplimiento y decisiones de enforcement.
- Riesgo de alucinacion elevado en un modelo de este tamano, especialmente al citar articulos, secciones o numeros de regla.
- Sesgos conocidos: no documentados por el autor; al entrenarse solo con texto normativo de Oklahoma, el modelo puede reproducir sesgos presentes en ese corpus y carece de cobertura de otras jurisdicciones.
- Limitacion idiomatica: solo ingles; no soporta castellano ni otros idiomas de forma fiable.
- Restricciones de licencia: se hereda la Gemma Terms of Use, que incluye una politica de usos prohibidos; el uso comercial esta sujeto a dichos terminos y no es una licencia independiente.
- No apto para produccion sin una capa de verificacion, recuperacion documental y supervision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mwashington4/wren-270m-ok-cpt
- Modelo base (unsloth): https://huggingface.co/unsloth/gemma-3-270m-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Repositorio de Ollama para el modelo: https://ollama.com/mxwomma/wren-270m-ok-cpt (referenciado en la model card como `hf.co/mxwomma/wren-270m-ok-cpt:F16`)
