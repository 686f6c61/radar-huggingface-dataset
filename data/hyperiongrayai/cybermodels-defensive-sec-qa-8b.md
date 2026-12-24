# HyperionGrayAI/cybermodels-defensive-sec-qa-8b

## Resumen

HyperionGrayAI/cybermodels-defensive-sec-qa-8b (tambien referido como Hyperion Gray Cybermodels v0.4) es un adaptador LoRA de rango 8 sobre el modelo base Qwen/Qwen3-8B, especializado en preguntas y respuestas de seguridad defensiva e ingenieria de sistemas. Lo desarrolla HyperionGrayAI y se distribuye bajo licencia Apache 2.0 con artefactos en formato PEFT (safetensors) y GGUF v3 para llama.cpp.

El adaptador se entrena sobre un corpus curado de preguntas y respuestas defensivas de Information Security StackExchange, cubriendo endurecimiento de arquitecturas, defensa en profundidad y criptografia segura. El entrenamiento emplea una tecnica denominada por el autor como "GPUless native averaged MeZO + pTPU VNNI", con adaptacion dispersa de rango 8 en la capa `lm_head` y sin filtracion de pasajes entre los conjuntos de entrenamiento y de evaluacion.

Es relevante porque demuestra un flujo de ajuste fino de bajo coste (sin GPU dedicada) sobre un modelo de 8B, acompanado de un indice de referencia offline en SQLite FTS5 y de una evaluacion reproducible con y sin recuperacion. La evaluacion publicada muestra que el adaptador por si solo no mejora la precision respecto al base en modo cerrado (43,07 % frente a 43,42 %), pero con recuperacion FTS5 alcanza el 94,36 % de top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3-8B; adaptacion dispersa de rango 8 en `lm_head` |
| Parametros totales | No disponible (el autor indica que el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen/Qwen3-8B, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible (se distribuye adaptador en safetensors y GGUF v3; no se listan cuantizaciones del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT `adapter_model.safetensors`, `adapter_config.json` y GGUF v3 (`adapter.gguf`) para llama.cpp |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 aplicado sobre Qwen/Qwen3-8B, con una adaptacion dispersa limitada a la capa `lm_head`. El autor describe el metodo de entrenamiento como "GPUless native averaged MeZO + pTPU VNNI", es decir, optimizacion sin memoria de gradientes (MeZO) en hardware sin GPU dedicada, con medias nativas y extensiones pTPU VNNI. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

El corpus de entrenamiento procede de preguntas y respuestas defensivas de Information Security StackExchange, centradas en endurecimiento de arquitecturas, defensa en profundidad y criptografia segura. El autor afirma que no existe filtracion de pasajes entre los splits de entrenamiento y de evaluacion ("zero passage leakage"). El repositorio incluye ademas un indice de referencia offline en SQLite FTS5 (`references.sqlite`), que se usa en la condicion de evaluacion con recuperacion.

## Capacidades

- Generacion de texto en ingles orientada a conocimiento tecnico de seguridad defensiva.
- Respuesta a preguntas sobre endurecimiento de arquitecturas, defensa en profundidad y criptografia segura.
- Modo RAG: el adaptador se ha evaluado junto a un indice FTS5 de referencia, con un salto de precision del 43,07 % al 94,36 % en top-1.
- Empaquetado como adaptador PEFT (safetensors) y como LoRA GGUF v3 para llama.cpp, lo que permite aplicar el ajuste sobre el modelo base en distintos entornos.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma declarada.

## Casos de uso

- Asistente interno de seguridad defensiva para equipos de operaciones: el modelo responde consultas sobre configuracion segura de servicios, endurecimiento de sistemas y politicas de defensa en profundidad, usando el indice FTS5 para fundamentar las respuestas en el corpus de referencia.
- Soporte a analistas SOC en triaje documental: se integra como capa de consulta sobre guias y procedimientos internos, reduciendo el tiempo de busqueda en documentacion tecnica de seguridad.
- Generacion de listas de comprobacion de endurecimiento: el adaptador puede redactar recomendaciones de configuracion segura (TLS, permisos, segmentacion) a partir de preguntas planteadas por el usuario.
- Formacion y onboarding de personal tecnico: se usa como sistema de preguntas y respuestas sobre conceptos de seguridad defensiva, con respuestas trazables al indice de referencia.
- Base para pipelines RAG de documentacion de seguridad: el flujo pTPU + FTS5 permite desplegar el adaptador en entornos sin GPU dedicada junto a un buscador local, algo util en entornos air-gapped.
- Evaluacion comparativa de ajustes finos: el repositorio incluye `eval/scores.json` y `release.json`, por lo que sirve como referencia reproducible para estudiar el efecto de LoRA de rango 8 sobre la capa `lm_head` frente al modelo base.
- Experimento de investigacion en optimizacion sin GPU: el metodo MeZO + pTPU VNNI documentado por el autor es un caso concreto para reproducir ajustes de bajo coste en hardware convencional.

## Benchmarks y rendimiento

Evaluacion en held-out publicada por el autor (sin filtracion de pasajes entre entrenamiento y prueba):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 1999 | 43,42 % | 43,07 % | 3,241 | 3,243 |
| Con recuperacion FTS5 (`test-rag`) | 2518 | 94,24 % | 94,36 % | 0,371 | 0,365 |

Interpretacion: el adaptador no mejora el rendimiento en modo cerrado (ligeramente inferior en top-1) y aporta una mejora marginal en modo RAG (+0,12 puntos de top-1 y -0,006 de NLL). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El autor no publica cifras de pesos ni de VRAM y advierte de que el recuento de parametros del repositorio no esta verificado.
- GPU recomendadas: no disponible en la ficha. El adaptador se ha entrenado con un metodo descrito como "GPUless", lo que sugiere un flujo de bajo requisito de hardware, pero no se detallan modelos concretos.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base Qwen/Qwen3-8B y de la cuantizacion elegida, datos no publicados en el repositorio.
- Opciones de despliegue: PEFT sobre Qwen/Qwen3-8B (bibliotecas de transformers) y llama.cpp mediante `adapter.gguf` (GGUF v3). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: el repositorio incluye `references.sqlite` (indice FTS5 offline), lo que anade un componente de busqueda local sin requisitos de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-defensive-sec-qa-8b | LoRA rango 8 sobre Qwen3-8B (recuento total no verificado) | No disponible | Top-1 43,07 % cerrado / 94,36 % con FTS5 (held-out propio) | Apache 2.0 | Hugging Face, PEFT + GGUF |
| Qwen/Qwen3-8B (modelo base) | 8B (segun nombre del modelo) | No disponible en esta ficha | Top-1 43,42 % cerrado / 94,24 % con FTS5 (mismo split) | Apache 2.0 | Hugging Face |
| Alternativas especializadas en seguridad defensiva de ~8B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no mejora al modelo base en modo cerrado: top-1 de 43,07 % frente a 43,42 % y NLL de 3,243 frente a 3,241. Su valor practico depende del uso conjunto con recuperacion (FTS5).
- La mejora en modo RAG es marginal (+0,12 puntos de top-1), por lo que el grueso del rendimiento proviene del indice de recuperacion y no del ajuste LoRA.
- Alcance estrictamente defensivo: el autor declara que el modelo cubre solo seguridad defensiva e ingenieria de sistemas; no se ha evaluado para otros dominios.
- Solo ingles: la etiqueta de idioma es `en`; no se documenta soporte multilingue.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en flujos automatizados complejos.
- El recuento de parametros del repositorio no esta verificado segun la propia ficha; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3-8B y del corpus de origen (Information Security StackExchange) antes de redistribuir derivados.
- Riesgo de alucinacion no cuantificado en modo cerrado; con NLL de 3,241 en `test-closed`, la fiabilidad sin recuperacion es baja.
- El tamano del repositorio figura como 0.0 GB, lo que impide estimar el peso real de los artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-defensive-sec-qa-8b
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
