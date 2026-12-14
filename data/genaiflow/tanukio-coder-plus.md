# Genaiflow/Tanukio-coder-plus

## Resumen

Tanukio-coder-plus es un ajuste fino (finetune) publicado por Genaiflow bajo el paraguas de "Tanukio Studio", construido sobre el modelo Qwen3-Coder-30B-A3B-Instruct de Alibaba Qwen. Se trata, por tanto, de un modelo derivado de una arquitectura Mixture of Experts (MoE) con 30.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, especializado en tareas de generacion de codigo. La model card es extremadamente escasa: solo declara la licencia Apache 2.0, el modelo base y la etiqueta tanukio-studio, sin detallar el proceso de entrenamiento ni los datos utilizados.

El interes del modelo reside en su herencia: al partir de Qwen3-Coder-30B-A3B-Instruct, hereda presumiblemente las capacidades de generacion de codigo, tool calling y contexto largo del modelo original, con un coste de inferencia reducido gracias a su naturaleza MoE. Sin embargo, no hay informacion publicada sobre que aporta el ajuste fino respecto al base, ni benchmarks propios, ni detalles sobre el dataset de entrenamiento.

En el momento de redactar esta ficha (publicacion el 13 de diciembre de 2026), el modelo no registra descargas ni likes, lo que sugiere que es un lanzamiento muy reciente o de difusion limitada. Cualquier evaluacion en produccion deberia contrastarse empiricamente contra el modelo base antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), heredada de Qwen3-Coder-30B-A3B-Instruct |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | 3.000 millones (3B) aproximadamente, segun nomenclatura A3B del modelo base |
| Longitud de contexto | no disponible en la model card (el base Qwen3-Coder soporta contexto nativo de 262.144 tokens, ampliable; verificar en el modelo base) |
| Tipos de cuantizacion | no disponible en la model card; al ser compatible con la arquitectura del base, cabria esperar GGUF/AWQ/GPTQ, pero no esta confirmado por el autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (presumiblemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen3-Coder-30B-A3B-Instruct: un transformer con capas MoE donde cada token activa aproximadamente 3.000 millones de parametros de un total de 30.000 millones. Esta configuracion permite un throughput alto con un coste computacional por token relativamente bajo, lo que la hace atractiva para servir codigo a escala. El modelo base de Qwen incorpora soporte nativo para tool calling y un modo de razonamiento extendido (thinking mode) mediante etiquetas think.

No se dispone de informacion sobre el proceso de ajuste fino aplicado por Genaiflow: se desconoce el numero de tokens de entrenamiento, la composicion del dataset, si se emplearon tecnicas de RLHF, DPO o SFT supervisado, y si se modifico la ventana de contexto o el tokenizador. La model card no incluye ninguna innovacion tecnica declarada mas alla de la herencia del base. Cualquier afirmacion sobre el entrenamiento del finetune seria especulativa.

## Capacidades

- Generacion de codigo: al derivar de Qwen3-Coder, se espera competencia en lenguajes de programacion populares, generacion de funciones, refactorizacion y explicacion de codigo, aunque no hay validacion publicada del finetune.
- Tool calling / function calling: presumiblemente heredado del modelo base, que lo soporta de forma nativa.
- Razonamiento multi-paso y uso como agente: el base esta disenado para flujos agenticos de codigo; el finetune no documenta cambios al respecto.
- Modo de razonamiento extendido: el base emplea etiquetas think; no se confirma si el finetune las conserva.
- Capacidades multilingues: no disponibles; el base Qwen3-Coder tiene cobertura multilingue amplia, pero el finetune no lo declara.
- Capacidades especiales (vision, audio): no disponibles; el modelo base es solo texto.

## Casos de uso

- Asistente de codigo en IDE: integrar el modelo en un plugin de autocompletado o chat tecnico, aprovechando la eficiencia MoE (3B activos) para mantener latencia baja en estaciones de trabajo con GPU consumer.
- Generacion de tests unitarios: dado un fragmento de codigo, producir pruebas automatizadas; el contexto largo del base facilita incluir el modulo completo como referencia.
- Refactorizacion asistida por lotes: procesar repositorios y proponer cambios de estilo o modernizacion de APIs en pipelines por lotes, donde el throughput del MoE reduce coste por token.
- Agente de CI/CD: usar el tool calling heredado para que el modelo invoque linters, ejecute tests y proponga parches en un bucle agentico.
- Documentacion tecnica automatica: generar docstrings y documentacion de API a partir del codigo fuente, con contexto suficiente para cubrir modulos enteros.
- Soporte a desarrolladores en atencion interna: chatbot que responde dudas sobre una base de codigo propietaria, apoyandose en la ventana de contexto del base para inyectar fragmentos relevantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas propias ni comparaciones con el modelo base. Se recomienda evaluar el modelo con HumanEval, MBPP y SWE-bench antes de adoptarlo, comparando directamente contra Qwen3-Coder-30B-A3B-Instruct.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 60 GB para los 30B parametros totales, mas overhead de KV cache; requiere multiples GPU o una GPU de 80 GB con cuantizacion parcial.
- VRAM en cuantizacion de 8 bits: en torno a 30-35 GB, viable en una A100 40 GB o H100.
- VRAM en cuantizacion de 4 bits (si se generan pesos GGUF/AWQ, no confirmado por el autor): aproximadamente 18-22 GB, lo que permitiria ejecucion en una RTX 4090 (24 GB).
- GPU recomendadas: H100 80 GB o A100 80 GB para BF16; A100 40 GB o RTX 4090 para 8/4 bits.
- Opciones de despliegue: vLLM y TGI para serving con soporte MoE; llama.cpp/Ollama si se publican pesos GGUF; SGLang como alternativa para cargas agenticas.
- Latencia y throughput: no disponibles; al activar solo ~3B parametros por token, se espera un throughput notablemente superior al de un modelo denso de 30B, pero no hay mediciones publicadas para este finetune.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Tanukio-coder-plus | 30B (MoE) | ~3B | no disponible | Apache 2.0 | Finetune sin benchmarks publicados |
| Qwen3-Coder-30B-A3B-Instruct | 30B (MoE) | ~3B | 262.144 tokens (nativo en el base) | Apache 2.0 | Modelo base; benchmarks publicos por Qwen |
| Qwen2.5-Coder-32B-Instruct | 32B (denso) | 32B | 131.072 tokens | Apache 2.0 | Alternativa densa; mayor coste de inferencia |
| DeepSeek-Coder-V2-Lite | 16B (MoE) | ~2,4B | 128.000 tokens | Licencia propia de DeepSeek | Menor tamano total, requiere revision de licencia |

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay informacion sobre el dataset de entrenamiento, el proceso de ajuste ni evaluaciones, lo que impide verificar que el finetune mejore al base.
- Riesgo de regresion: sin benchmarks, es posible que el ajuste fino degrade capacidades del modelo original (olvido catastrofico) en tool calling o contexto largo.
- Alucinacion de codigo: como todo modelo de codigo, puede generar APIs inexistentes o dependencias inventadas; requiere validacion en CI.
- Sesgos: no documentados; se heredan los del modelo base, no auditados en esta ficha.
- Idiomas: no declarados; no se garantiza soporte de castellano ni de otros idiomas distintos del ingles tecnico.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que los terminos del modelo base (tambien Apache 2.0) y las dependencias del finetune sean compatibles.
- Madurez: 0 descargas y 0 likes en el momento de la publicacion; no hay evidencia de uso en produccion ni comunidad que lo respalde.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Genaiflow/Tanukio-coder-plus
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Organizacion Genaiflow: https://huggingface.co/Genaiflow
