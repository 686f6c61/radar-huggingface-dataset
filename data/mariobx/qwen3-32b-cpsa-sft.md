# mariobx/Qwen3-32B-CPSA-SFT

## Resumen

Qwen3-32B-CPSA-SFT es un adaptador PEFT (LoRA) entrenado mediante QLoRA de 4 bits sobre el modelo base Qwen/Qwen3-32B, desarrollado por el autor independiente mariobx. Su proposito es especializar al modelo en la generacion de especificaciones formales de protocolos criptograficos en el esquema MITRE CPSA 4.4.8 y 4.4.9 (archivos `.scm`) a partir de especificaciones de protocolos e IETF RFC, ademas de producir trazas de razonamiento de strand space mediante etiquetas think. El modelo resuelve un problema muy concreto: los LLM generalistas no generan sintaxis CPSA valida, y este adaptador cierra esa brecha en un dominio de metodos formales.

El modelo se apoya en la arquitectura transformer densa de Qwen3-32B (32 000 millones de parametros) y hereda su ventana de contexto nativa, aunque el autor evalua con `slot_ctx=49152` y hasta 24 576 tokens en el split de entrenamiento. El adaptador ocupa 1,1 GB en el repositorio, se distribuye bajo licencia Apache-2.0 y esta pensado para un publico muy especifico: investigadores en seguridad de protocolos, analisis formal y verificacion criptografica.

Es relevante ahora porque demuestra que un ajuste fino de bajo coste (1 epoca, 107 pasos, 8,37 horas en 2x RTX A5000) puede convertir un modelo generalista de 0 % de AST CPSA validos a un 80 % en el conjunto de demostracion y un 50 % en protocolos no vistos, con verificacion mecanica contra las herramientas oficiales `cpsa4` y `cpsa4roletran`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-32B) con adaptador LoRA PEFT |
| Parametros totales | 32 000 millones (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no especificada en la model card; evaluado con `slot_ctx=49152` y entrenamiento hasta 24 576 tokens |
| Tipos de cuantizacion | QLoRA 4 bits para entrenamiento; evaluacion en Vulkan `Q8_0` + LoRA BF16; el adaptador es compatible con cuantizaciones del base (GGUF, AWQ, etc. no documentadas) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base Qwen/Qwen3-32B en BF16 o cuantizado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-32B, un transformer denso de 32 000 millones de parametros. El ajuste es un QLoRA SFT de 4 bits con rango `r=32`, `alpha=64`, `dropout=0.0`, aplicado a todas las proyecciones de atencion y MLP (`q, k, v, o, gate, up, down`). El entrenamiento se realizo con Unsloth sobre 2x NVIDIA RTX A5000 de 24 GB con `device_map=balanced` y `optim=adamw_8bit`.

Los datos provienen de dos conjuntos del propio autor: `mariobx/synthetic-cpsa-thinking` (trazas de razonamiento, splits SFT y pares DPO) y `mariobx/cpsa-verified-models` (modelos `.scm` compilados de MITRE CPSA 4.4.9). Las entradas son especificaciones de protocolos publicos (IETF RFC, Internet Drafts, 3GPP, ITU-T y Noise Protocol Framework). Los modelos `.scm` de referencia fueron generados principalmente por Claude Haiku 5.5, mientras que las trazas think y los pares DPO se generaron con Kimi K3.1 Pro, Mistral Large 4.0 y DeepSeek V4 Pro, y se verificaron mecanicamente contra `cpsa4` y `cpsa4roletran`. El split de entrenamiento contiene 850 ejemplos de train y 45 de validacion, con hasta 24 576 tokens. Se entreno 1 epoca (107 pasos, batch efectivo 8, `lr=1e-4` coseno, perdida solo en la completion del asistente), con 8,37 horas de reloj y perdidas de 0,7896 en train y 0,6481 en validacion.

La innovacion tecnica principal es el uso de trazas de razonamiento (etiquetas think) verificadas mecanicamente para guiar la sintaxis CPSA, combinando generacion de codigo formal con razonamiento paso a paso y validacion automatica contra herramientas oficiales de MITRE.

## Capacidades

- Generacion de especificaciones formales MITRE CPSA 4.4.8 y 4.4.9 en sintaxis `.scm`.
- Produccion de trazas de razonamiento de strand space mediante etiquetas think antes de emitir el bloque `.scm` final.
- Transformacion de especificaciones de protocolos criptograficos e IETF RFC a modelos formales verificables.
- Razonamiento multi-paso orientado a analisis de protocolos de seguridad.
- Generacion de texto conversacional (pipeline `text-generation`).
- Capacidad multilingue limitada al ingles segun la model card.
- No se documenta soporte de tool calling, function calling, vision ni audio.

## Casos de uso

- Verificacion formal de protocolos criptograficos: dado un RFC o Internet Draft, el modelo genera el `.scm` CPSA correspondiente que luego se valida con `cpsa4` y `cpsa4roletran`, acelerando la revision manual de analistas de seguridad.
- Auditoria de implementaciones TLS y Noise: el modelo puede producir modelos formales de protocolos como TLS 1.1 (RFC 4346) o Automatic Multicast Tunneling (RFC 7450), que el autor usa como casos no vistos en la evaluacion.
- Investigacion en metodos formales: sirve como generador de borradores de especificaciones que un analista revisa y corrige, reduciendo el tiempo de modelado manual de strand spaces.
- Generacion de datos sinteticos para entrenamiento: al producir trazas think y modelos `.scm`, puede alimentar pipelines de destilacion o aumentacion de datos en dominios de seguridad formal.
- Docencia y formacion: permite a estudiantes comparar especificaciones generadas con las verificadas mecanicamente, usando el bucle de reparacion de compilador de un turno que menciona el autor.
- Integracion en pipelines de CI de seguridad: combinado con `cpsa4` como validador, puede usarse para comprobar automaticamente que las especificaciones de protocolos internos son analizables formalmente antes de su publicacion.
- Analisis de estandares 3GPP e ITU-T: el modelo se entreno con especificaciones de estos organismos, por lo que puede asistir en la formalizacion de protocolos de telecomunicaciones.

## Benchmarks y rendimiento

Evaluacion zero shot (`pass@1`, `temperature=0.0`, `max_new_tokens=8192`, `slot_ctx=49152`, sin mascara de gramatica ni reintento de compilador) contra MITRE `cpsa4` y `cpsa4roletran`:

| Etapa | Show-5 think | Show-5 AST | Show-5 cpsa4 | Show-5 roletran | Unseen-24 think | Unseen-24 AST | Unseen-24 cpsa4 | Unseen-24 roletran |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-32B sin ajustar | 80,0 % | 0,0 % | 0,0 % | 0,0 % | 100,0 % | 0,0 % | 0,0 % | 0,0 % |
| Qwen3-32B-CPSA-SFT | 80,0 % | 80,0 % (4/5) | 0,0 % (0/5) | 0,0 % (0/5) | 54,2 % (13/24) | 50,0 % (12/24) | 4,2 % (1/24) | 8,3 % (2/24) |

El modelo base no produjo ningun AST CPSA valido en 29 protocolos. Tras 1 epoca de QLoRA, el adaptador alcanza un 80 % de AST validos en Show-5 y un 50 % en Unseen-24, pasando `cpsa4` (2 formas realizadas) y `cpsa4roletran` zero shot en RFC 4346 (TLS 1.1) no visto, y `cpsa4roletran` en RFC 7450 (Automatic Multicast Tunneling) no visto. En 11 de 24 ejecuciones greedy de Unseen-24 se alcanzo el limite de 8192 tokens de razonamiento antes de emitir el bloque `.scm`, lo que reduce las tasas de finalizacion frente a los modelos Qwen3-14B BF16 de 2 epocas del mismo autor.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3-32B en BF16 requiere aproximadamente 64 GB; en cuantizacion Q8_0 unos 34 GB; en Q4_K_M unos 20 GB. El adaptador LoRA anade 1,1 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16; 2x RTX A5000 24 GB o 2x RTX 4090 para cuantizaciones de 8 bits o inferencia distribuida.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizacion Q4 o Q8 parcial; en RTX 3090/4090 con `Q4_K_M` es viable, aunque el contexto largo (49152) incrementa el uso de VRAM.
- Opciones de despliegue: transformers + peft (documentado), llama.cpp / Ollama (el autor publica GGUF para sus modelos Qwen3-14B, no para este adaptador), vLLM con soporte LoRA, TGI con adaptadores PEFT.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento se completo en 8,37 horas con 107 pasos y batch efectivo 8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-32B-CPSA-SFT (este) | 32 000 M + LoRA | hasta 49 152 en evaluacion | CPSA formal, strand space | apache-2.0 | adaptador PEFT |
| Qwen3-14B-CPSA-SFT (mariobx) | 14 000 M | no disponible | CPSA formal, SFT | apache-2.0 | BF16 fusionado + GGUF Ollama |
| Qwen3-14B-CPSA-DPO (mariobx) | 14 000 M | no disponible | CPSA formal, DPO etapa 2 | apache-2.0 | BF16 fusionado + GGUF Ollama |
| Gemma-4-31B-CPSA-SFT (mariobx) | 31 000 M | no disponible | CPSA formal, SFT | no disponible | adaptador PEFT |

No se dispone de datos de benchmarks comparativos con modelos generalistas en la tarea CPSA mas alla del control del propio Qwen3-32B sin ajustar, que obtiene 0 % de AST validos.

## Limitaciones y advertencias

- El adaptador solo funciona junto al modelo base Qwen/Qwen3-32B; no es un modelo autonomo.
- Solo soporta ingles segun la model card.
- En especificaciones muy largas, 11 de 24 ejecuciones greedy alcanzaron el limite de 8192 tokens de razonamiento antes de emitir el `.scm`, reduciendo la tasa de finalizacion; se recomienda muestreo suave (`temperature=0.2` a `0.6`) o un bucle de reparacion de compilador de un turno.
- Las especificaciones generadas deben verificarse siempre con MITRE `cpsa4` y `cpsa4roletran` y revisarse por un analista humano antes de emitir afirmaciones de seguridad.
- Riesgo de alucinacion en la sintaxis CPSA y en la semantica de los protocolos; el propio autor advierte de la necesidad de verificacion mecanica.
- Los datos de entrenamiento son sinteticos y generados por modelos (Claude Haiku 5.5, Kimi K3.1 Pro, Mistral Large 4.0, DeepSeek V4 Pro), lo que puede introducir sesgos o errores sistematicos heredados de esos generadores.
- Licencia Apache-2.0 permite uso comercial, pero el dominio de aplicacion (verificacion formal de seguridad) exige validacion humana independientemente de la licencia.
- Sin soporte documentado de tool calling, vision ni audio; no apto para tareas generalistas fuera del dominio CPSA.
- El repositorio tiene solo 42 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mariobx/Qwen3-32B-CPSA-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Dataset de trazas y pares DPO: https://huggingface.co/datasets/mariobx/synthetic-cpsa-thinking
- Dataset de modelos CPSA verificados: https://huggingface.co/datasets/mariobx/cpsa-verified-models
- Codigo fuente RFC-LLM: https://github.com/mariobx/RFC-LLM
- Perfil GitHub del autor: https://github.com/mariobx
- Qwen3-14B CPSA DPO: https://huggingface.co/mariobx/Qwen3-14B-CPSA-DPO
- Qwen3-14B CPSA DPO GGUF: https://huggingface.co/mariobx/Qwen3-14B-CPSA-DPO-GGUF
- Qwen3-14B CPSA SFT: https://huggingface.co/mariobx/Qwen3-14B-CPSA-SFT
- Qwen3-14B CPSA SFT GGUF: https://huggingface.co/mariobx/Qwen3-14B-CPSA-SFT-GGUF
- Gemma-4-31B CPSA SFT: https://huggingface.co/mariobx/Gemma-4-31B-CPSA-SFT
- Gemma-4-12B CPSA DPO: https://huggingface.co/mariobx/Gemma-4-12B-CPSA-DPO
