# HyperionGrayAI/cybermodels-dfir-triage-8b

## Resumen

HyperionGrayAI/cybermodels-dfir-triage-8b es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-8B, desarrollado por HyperionGrayAI, especializado en seguridad defensiva, respuesta a incidentes, forense digital y triaje (DFIR). No es un modelo completo, sino un adaptador de rango 8 con adaptacion dispersa de la capa `lm_head`, entrenado con una tecnica propietaria denominada "GPUless native averaged MeZO + pTPU VNNI". Su objetivo es ofrecer conocimiento tecnico de fuentes verificables en un dominio muy delimitado: contencion segun NIST SP 800-61, preservacion de evidencia volatil, correlacion de registros, triaje de persistencia y recuperacion.

El modelo se distribuye como adaptador PEFT en safetensors, acompanado de un indice de referencia fuera de linea SQLite FTS5 (`references.sqlite`) y una conversion nativa a GGUF v3 LoRA para llama.cpp. La version es v0.4 y la licencia es Apache 2.0. El modelo base Qwen3-8B aporta 8.000 millones de parametros y capacidades de generacion de texto y razonamiento, aunque el autor limita explicitamente el alcance del adaptador a seguridad defensiva e ingenieria de sistemas.

La relevancia actual radica en que propone un enfoque de especializacion de bajo coste computacional ("GPUless") con evaluacion que garantiza cero fuga entre conjuntos de entrenamiento y evaluacion, algo poco habitual, aunque la mejora sobre el modelo base es muy marginal: 35,42 % a 36,25 % de Top-1 en modo cerrado y 71,77 % a 72,21 % con recuperacion FTS5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-8B; adaptacion dispersa de `lm_head` de rango 8 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-8B tiene 8.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-8B, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (artefacto GGUF v3 LoRA incluido) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF v3 (adaptador LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 8 entrenado con PEFT sobre Qwen/Qwen3-8B, con una modificacion dispersa en la capa de salida `lm_head`. El entrenamiento emplea una combinacion de "native averaged MeZO" (Zero-Order Optimization basada en perturbaciones de parametros, sin calcular gradientes completos) y "pTPU VNNI" (aceleracion sobre unidades de procesamiento tensorial con instrucciones VNNI), lo que permite entrenar sin GPU dedicada segun el autor. La model card indica que se evita la fuga de pasajes entre las particiones de entrenamiento y evaluacion (zero train/test passage leakage).

El dataset de entrenamiento no se describe en detalle en la model card mas alla de referenciar los conjuntos `HyperionGrayAI/cybermodels-team` y `HyperionGrayAI/cybermodels-v0.4`. No se indican numero de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Se proporciona un indice de referencia SQLite FTS5 (`references.sqlite`) que actua como mecanismo de recuperacion para el modo RAG evaluado.

## Capacidades

- Generacion de texto tecnico centrada en seguridad defensiva: respuesta a incidentes, contencion segun NIST SP 800-61, preservacion de evidencia volatil, correlacion de registros, triaje de persistencia y recuperacion.
- Razonamiento sobre documentacion de fuentes verificables mediante integracion con un indice FTS5 fuera de linea.
- Capacidad de respuesta con y sin recuperacion: evaluada en modo cerrado (`test-closed`) y con RAG FTS5 (`test-rag`).
- Soporte de tool calling / function calling: no disponible en la model card (aunque el modelo base Qwen3-8B lo incluye habitualmente).
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para este adaptador.
- Capacidades multilingues: limitadas a ingles.
- Capacidad especial: entrenamiento sin GPU (GPUless/MeZO) y adaptador GGUF v3 distribuido para llama.cpp.

## Casos de uso

- Triaje inicial de alertas SIEM: integrar el adaptador junto con el indice `references.sqlite` para que, a partir de eventos correlacionados, proponga hipotesis de incidente y pasos de contencion alineados con NIST SP 800-61.
- Asistencia a analistas de forense digital en la preservacion de evidencia volatil: consultas sobre orden de adquisicion, cadena de custodia y verificacion de integridad antes de apagar un host comprometido.
- Correlacion de registros en investigaciones multi-fuente: ante eventos de sistemas operativos y aplicaciones, generar consultas FTS5 y resumir cronologias de persistencia.
- Generacion de guiones de respuesta en entornos sin GPU: gracias al entrenamiento GPUless y al adaptador GGUF v3, se puede desplegar en portatiles o VM con llama.cpp para playbooks basicos.
- Consulta offline en entornos aislados: el indice `references.sqlite` permite operar sin acceso a internet, apto para redes OT o corporativas con restricciones de salida.
- Formacion tecnica de analistas L1/L2: servir como base para preguntas defensoras sobre tecnicas de contencion y recuperacion, aunque con las cautelas de una mejora marginal respecto al modelo base.
- Validacion de pipelines RAG defensivos: usar el par `eval/scores.json` como referencia reproducible para evaluar configuraciones propias (por ejemplo, cambiar FTS5 por otro recuperador).

## Benchmarks y rendimiento

La model card reporta una evaluacion held-out con garantia de cero fuga de pasajes, comparando base y LoRA:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 240 | 35,42 % | 36,25 % | 7,093 | 7,057 |
| Con recuperacion FTS5 (`test-rag`) | 673 | 71,77 % | 72,21 % | 3,214 | 3,179 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA tiene un peso minimo; la inferencia requiere cargar el modelo base Qwen3-8B. En cuantizacion 4 bits, Qwen3-8B ocupa aproximadamente 5-6 GB de VRAM; en FP16, en torno a 16 GB. El adaptador en safetensors ocupa unos pocos MB.
- GPU recomendadas: para FP16, A100, H100 o RTX 4090; en cuantizacion 4-8 bits, RTX 3090, RTX 4080 o RTX 4070 Ti.
- Consumer GPU: cabe en GPUs de 8-12 GB si se cuantiza el modelo base a 4 bits con llama.cpp o vLLM. El autor menciona entrenamiento "GPUless" (solo para entrenamiento, no para inferencia).
- Opciones de despliegue: PEFT + transformers, llama.cpp con el adaptador GGUF v3 LoRA (`adapter.gguf`), vLLM (base + LoRA), TGI. El modelo base Qwen3-8B es compatible con Ollama una vez combinado.
- Latencia y throughput: no disponibles.
- Nota: la model card advierte que el conteo de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.

## Comparativa con modelos similares

No hay modelos del mismo dominio DFIR con la misma combinacion de adapter LoRA, evaluacion de cero fuga y artefacto GGUF LoRA publicados en los datos disponibles. Comparacion a nivel de modelo base y enfoque:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3-8B (base) | 8.000 M | No disponible aqui | Modelo generalista | Apache 2.0 | Hugging Face |
| HyperionGrayAI/cybermodels-dfir-triage-8b | Adaptador sobre Qwen3-8B | Heredado | LoRA DFIR defensivo | Apache 2.0 | Hugging Face |
| Otros LoRA de seguridad defensiva | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Mejora marginal sobre el modelo base: entre 0,44 y 0,83 puntos porcentuales de Top-1. No sustituye un sistema especializado de deteccion; es un complemento de asistencia.
- Sesgos: el adaptador esta entrenado exclusivamente en ingles y sobre documentacion defensiva; puede tener sesgos propios de las fuentes incluidas en `references.sqlite`.
- Riesgo de alucinacion: incluso con RAG FTS5, la NLL media sigue siendo 3,179, lo que indica incertidumbre relevante. En modo cerrado la NLL es de 7,057, con alta probabilidad de respuestas erroneas.
- Limitaciones de idioma: solo ingles; no hay evaluacion multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el cumplimiento con las fuentes de referencia recae en el usuario; no se especifica la licencia del contenido de `references.sqlite`.
- Caveat de produccion: el recuento de parametros publicado no esta verificado por el autor, por lo que no debe asumirse nada sobre el tamano exacto de pesos sin comprobacion.
- Alcance declarado: "estrictamente defensivo"; no debe usarse para generacion de contenido ofensivo.
- Artefacto joven: creado el 2026-12-21, con 83 descargas y 0 likes en el momento de consulta; ecosistema de terceros no verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-dfir-triage-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Perfil del autor: https://huggingface.co/HyperionGrayAI
