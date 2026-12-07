# mariobx/Qwen3-14B-CPSA-DPO

## Resumen

Qwen3-14B-CPSA-DPO es un ajuste fino especializado del modelo Qwen3-14B de Alibaba, desarrollado por el usuario mariobx. Su proposito concreto es traducir especificaciones de protocolos criptograficos y RFC de la IETF a trazas de razonamiento (etiquetas think) seguidas de modelos formales escritos en el Scheme de MITRE CPSA 4.4.9 (archivos `.scm`). No es un modelo de proposito general, sino una herramienta vertical para analisis formal de protocolos de seguridad.

El modelo parte de un checkpoint intermedio (Qwen3-14B-CPSA-SFT v2.0, epoca 2) sobre el que se aplica una segunda etapa de DPO con LoRA en BF16 puro. Cuenta con 14.768.307.200 parametros totales, arquitectura transformer densa de Qwen3, licencia Apache-2.0 y pesos publicados tanto en safetensors fusionados como en GGUF Q4_K_M (8,4 GB) listo para Ollama.

Su relevancia es acotada pero clara para el nicho: demuestra un pipeline completo de datos sinteticos verificados mecanicamente contra el compilador CPSA, con etapas encadenadas de SFT y DPO, y publica curvas de entrenamiento y benchmarks de compilacion reales. Las cifras de exito en generacion de modelos CPSA validos son sin embargo bajas (4,2 % en el conjunto no visto), lo que lo situa como base de investigacion mas que como herramienta de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste LoRA DPO sobre SFT |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 49.152 tokens (slot_ctx usado en evaluacion); el modelo base Qwen3-14B soporta contexto largo, valor exacto no indicado en la informacion disponible |
| Tipos de cuantizacion | BF16 (pesos fusionados), GGUF Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 fusionado), PEFT LoRA adapter (BF16, r=32, alpha=64), GGUF Q4_K_M |

## Arquitectura y entrenamiento

El modelo se construye en dos etapas sobre Qwen3-14B. La primera es un SFT (Qwen3-14B-CPSA-SFT v2.0, epoca 2, BF16 puro, `eval_loss = 0.6679`) que ensena al modelo a emitir trazas de razonamiento (etiquetas think) seguidas de modelos CPSA en Scheme. La segunda, la que corresponde a este repositorio, es un DPO offline con LoRA (`r=32`, `alpha=64`, dropout 0.0, aplicado a todas las proyecciones de atencion y MLP: q, k, v, o, gate, up, down), entrenado con Unsloth y TRL `DPOTrainer` en BF16 puro sin cuantizacion, sobre hardware AMD (Ryzen AI Max+ 395 / Radeon 8060S, ROCm).

El conjunto de preferencias consta de 939 pares de entrenamiento y 55 de validacion de hasta 16.384 tokens. El schedule DPO fue de 75 pasos con batch efectivo 8, `beta=0.1` y learning rate 5e-7 con decaimiento coseno. Los datos de entrenamiento proceden de especificaciones publicas (RFC de la IETF, Internet Drafts, 3GPP, ITU-T, Noise Protocol Framework); los modelos `.scm` compilados los genero principalmente Claude Haiku 5.5 y las trazas de razonamiento y pares DPO los generaron Kimi K3.1 Pro, Mistral Large 4.0 y DeepSeek V4 Pro, verificados mecanicamente contra `cpsa4` y `cpsa4roletran`. La innovacion destacable es el uso de verificacion mecanica por compilador como filtro de calidad de los datos sinteticos, no un cambio arquitectonico.

## Capacidades

- Generacion de trazas de razonamiento estructuradas (etiquetas think) sobre especificaciones de protocolos criptograficos.
- Traduccion de RFC e Internet Drafts a modelos formales MITRE CPSA 4.4.9 en formato Scheme (`.scm`).
- Razonamiento sobre protocolos de seguridad: autenticacion, intercambio de claves, criptografia post-cuantica (por ejemplo, IKEv2 ML-KEM), HMAC challenge-response.
- Generacion de codigo en Scheme restringido al DSL de CPSA.
- Capacidades heredadas de Qwen3-14B (generacion de texto general, codigo, matematicas), aunque el ajuste esta orientado al dominio.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de agente multi-paso: no documentadas; el modelo se evalua en un unico turno pass@1.
- Multilingue: solo ingles declarado.
- Capacidad especial: modo de razonamiento con etiquetas think previo a la salida formal.

## Casos de uso

- Analisis formal de protocolos de seguridad: dado un RFC o borrador, el modelo genera un modelo CPSA que un analista puede revisar y validar con `cpsa4` antes de emitir afirmaciones de seguridad. Adecuado por su entrenamiento especifico en la sintaxis CPSA 4.4.9.
- Investigacion en verificacion formal: sirve como baseline para experimentos de generacion de modelos formales, comparando etapas SFT y DPO con las metricas publicadas.
- Generacion asistida de esqueletos `.scm`: el modelo produce un primer borrador del modelo de protocolo que despues se pule manualmente, reduciendo el trabajo inicial de transcripcion.
- Construccion de pipelines de reparacion con compilador: combinado con un bucle de reparacion de un turno contra `cpsa4` o con restricciones GBNF, el modelo puede integrarse en un sistema que itera hasta que el modelo compila.
- Docencia y formacion en metodos formales: permite mostrar la traduccion de una especificacion textual a un modelo de strand space con trazas de razonamiento intermedias.
- Prototipado rapido de modelos de protocolos post-cuanticos: el checkpoint conserva casos como IKEv2 ML-KEM, util para explorar variantes de protocolos emergentes.
- Despliegue local en Ollama para pruebas de concepto: la version Q4_K_M de 8,4 GB permite ejecutar el modelo en equipos consumer sin infraestructura dedicada.

## Benchmarks y rendimiento

Evaluacion zero shot (`pass@1`, `temperature=0.0`, `max_new_tokens=8192`, sin mascara de gramatica ni reintento de compilador) con llama-server BF16 Vulkan (`slot_ctx=49152`) contra MITRE `cpsa4` y `cpsa4roletran`:

| Etapa | Show-5 think | Show-5 AST | Show-5 cpsa4 | Show-5 roletran | Unseen-24 think | Unseen-24 AST | Unseen-24 cpsa4 | Unseen-24 roletran |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-14B base | 100,0 % | 0,0 % | 0,0 % | 0,0 % | 100,0 % | 0,0 % | 0,0 % | 0,0 % |
| SFT epoca 1 | 100,0 % | 100,0 % | 20,0 % (1/5) | 20,0 % (1/5) | 79,2 % | 79,2 % | 4,2 % (1/24) | 8,3 % (2/24) |
| SFT epoca 2 | 80,0 % | 80,0 % | 20,0 % (1/5) | 20,0 % (1/5) | 75,0 % | 75,0 % | 8,3 % (2/24) | 0,0 % (0/24) |
| DPO etapa 2 (este repo) | 80,0 % | 80,0 % | 20,0 % (1/5) | 20,0 % (1/5) | 75,0 % | 75,0 % | 4,2 % (1/24) | 4,2 % (1/24) |

Metricas de preferencia en validacion (55 pares no vistos): paso 75 con `eval_loss = 0.6400`, precision de ranking 94,55 % (52/55), margen implicito +0,1106 (recompensa elegida +0,0105, rechazada -0,1001). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 28-30 GB para los pesos fusionados, mas overhead de contexto (con 49.152 tokens de contexto el consumo de KV cache es considerable).
- VRAM estimada en Q4_K_M: aproximadamente 8,4 GB de pesos; con contexto de 32K en Ollama se recomienda al menos 12-16 GB de VRAM o memoria unificada.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 con contexto completo; RTX 4090 (24 GB) puede ejecutar BF16 con contexto reducido o Q4_K_M con contexto amplio.
- Cabe en GPU consumer: si, en Q4_K_M en tarjetas de 12 GB o mas, y en BF16 en tarjetas de 24 GB con contexto limitado.
- Opciones de despliegue: transformers, vLLM, llama.cpp/llama-server (usado en la evaluacion con backend Vulkan), Ollama (`ollama run hf.co/mariobx/Qwen3-14B-CPSA-DPO-GGUF:Q4_K_M`), TGI (tag `text-generation-inference`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-CPSA-DPO | 14,8 B | 49.152 (evaluado) | Generacion de modelos CPSA | Apache-2.0 | Hugging Face, GGUF, Ollama |
| Qwen3-14B-CPSA-SFT (epoca 2) | 14,8 B | idem | Etapa previa SFT | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-14B (base) | 14,8 B | contexto largo Qwen3 | Proposito general | Apache-2.0 | Hugging Face |

La comparacion con modelos especializados en metodos formales de otros autores no esta disponible en la informacion proporcionada. Frente al Qwen3-14B base, el ajuste mejora drasticamente la generacion de AST CPSA (de 0 % a 75-80 % en el conjunto no visto) a costa de una ligera perdida de adherencia a las trazas think en el conjunto visto (de 100 % a 80 %).

## Limitaciones y advertencias

- Tasa de exito baja en compilacion real: solo 4,2 % (1/24) de los modelos generados para protocolos no vistos compilan correctamente con `cpsa4`; no debe usarse sin verificacion por compilador.
- El DPO es offline sobre pares estaticos, no sobre rollouts del compilador con la politica actualizada; puede no mejorar y de hecho retrocede en algunos casos respecto a la epoca 2 de SFT.
- Riesgo alto de alucinacion en la sintaxis CPSA y en la semantica del protocolo; toda salida debe revisarse por un analista humano antes de emitir afirmaciones de seguridad.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- El modelo esta limitado al dominio de protocolos criptograficos y RFC; su rendimiento en tareas generales puede degradarse respecto a Qwen3-14B.
- Los datos de entrenamiento son sinteticos y generados por modelos de terceros (Claude Haiku 5.5, Kimi K3.1 Pro, Mistral Large 4.0, DeepSeek V4 Pro), con los sesgos que ello pueda introducir; la verificacion mecanica mitiga pero no elimina errores.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre afirmaciones de seguridad recae en el usuario.
- Sin datos publicados de benchmarks generales ni de latencia/throughput; no recomendable como modelo de proposito general en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mariobx/Qwen3-14B-CPSA-DPO
- Version GGUF: https://huggingface.co/mariobx/Qwen3-14B-CPSA-DPO-GGUF
- Checkpoint SFT previo: https://huggingface.co/mariobx/Qwen3-14B-CPSA-SFT
- Dataset de trazas sinteticas: https://huggingface.co/datasets/mariobx/synthetic-cpsa-thinking
- Dataset de modelos verificados: https://huggingface.co/datasets/mariobx/cpsa-verified-models
- Repositorio RFC-LLM: https://github.com/mariobx/RFC-LLM
- Perfil del autor en GitHub: https://github.com/mariobx
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
