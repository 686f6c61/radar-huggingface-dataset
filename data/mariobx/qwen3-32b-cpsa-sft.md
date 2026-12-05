# mariobx/Qwen3-32B-CPSA-SFT

## Resumen

Qwen3-32B-CPSA-SFT es un adaptador PEFT (LoRA/QLoRA) entrenado por el usuario mariobx sobre el modelo base Qwen/Qwen3-32B. Su proposito es sintetizar especificaciones formales en el esquema MITRE CPSA 4.4.8/4.4.9 (ficheros `.scm`) y trazas de razonamiento de strand-space a partir de especificaciones de protocolos criptograficos y RFCs de la IETF. No es un modelo completo, sino un adaptador de bajo rango que debe cargarse junto al modelo base Qwen3-32B.

El adaptador se ha entrenado con Unsloth mediante SFT con QLoRA de 4 bits, con rango 32, alpha 64 y dropout 0.0, aplicado a todas las proyecciones de atencion y MLP. El conjunto de datos es mariobx/rfc-cpsa-formal-verification, generado por el pipeline RFC-LLM, que combina entradas de estandares publicos reales con trazas sinteticas producidas por modelos profesor y verificadas contra las herramientas MITRE `cpsa4` y `cpsa4roletran`.

Su relevancia es acotada y muy especializada: cubre la verificacion formal de protocolos criptograficos, un nicho donde los modelos generalistas rara vez producen sintaxis CPSA valida. El modelo tiene 0 descargas y 0 likes en el momento de redactar esta ficha, y su model card indica que los resultados de los benchmarks zero-shot aun no se han publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador PEFT LoRA/QLoRA |
| Parametros totales | 32 000 millones (modelo base Qwen3-32B); el adaptador ocupa 1.1 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el dataset de entrenamiento trunca a 24 576 tokens) |
| Tipos de cuantizacion | Entrenado en QLoRA de 4 bits; el adaptador se distribuye en safetensors. No se publican GGUF de este adaptador de 32B |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT; requiere el modelo base Qwen/Qwen3-32B en bfloat16) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-32B, un transformer decoder-only denso de 32 000 millones de parametros. El entrenamiento es un SFT con QLoRA de 4 bits: rango 32, alpha 64, dropout 0.0, aplicado a las proyecciones q, k, v, o, gate, up y down. Se uso Unsloth con `device_map=balanced` y el optimizador `adamw_8bit` sobre 2 GPU NVIDIA RTX A5000 de 24 GB. El split de datos fue de 850 ejemplos de entrenamiento y 45 de validacion, con truncamiento a 24 576 tokens, una epoca, 107 pasos, batch efectivo de 8, learning rate 1e-4 con decaimiento coseno y perdida calculada solo sobre la completion del asistente.

El dataset mariobx/rfc-cpsa-formal-verification se construyo con el pipeline RFC-LLM. Las entradas de protocolo provienen de estandares publicos reales (RFCs y drafts de la IETF, 3GPP, ITU-T y Noise), mientras que las trazas de razonamiento y las completaciones `.scm` candidatas se sintetizaron con modelos profesor (kimi-k3.1-pro, mistral-large-4-0, deepseek-v4-pro) y se validaron contra las herramientas MITRE `cpsa4` y `cpsa4roletran`. La perdida final de entrenamiento fue 0.7896 y la de validacion retenida 0.6481, el valor mas bajo entre los modelos CPSA entrenados por el autor segun la model card. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de especificaciones formales en el esquema MITRE CPSA 4.4.8/4.4.9 (ficheros `.scm`) a partir de descripciones de protocolos criptograficos y RFCs.
- Razonamiento de strand-space en trazas con etiquetas think, orientado a justificar la construccion de los strands y las suposiciones del protocolo.
- Traduccion de prosa tecnica de estandares (IETF, 3GPP, ITU-T, Noise) a artefactos formales verificables.
- Generacion de texto conversacional y de completado, heredada del modelo base Qwen3-32B.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Verificacion formal de protocolos criptograficos: dado un RFC o un draft de la IETF, el adaptador propone una especificacion `.scm` que puede validarse con `cpsa4` y `cpsa4roletran`, reduciendo el trabajo manual de traduccion a CPSA.
- Auditoria de seguridad de handshakes: a partir de la descripcion de un protocolo de intercambio de claves, el modelo genera los strands y las suposiciones necesarias para que un analista compruebe propiedades de autenticacion y secreto.
- Generacion de trazas de razonamiento para revision humana: las trazas con etiquetas think permiten a un revisor seguir como se ha construido cada strand y detectar suposiciones incorrectas antes de confiar en el `.scm`.
- Docencia e investigacion en metodos formales: el modelo sirve como asistente para convertir ejemplos de protocolos en especificaciones CPSA ejecutables en cursos y laboratorios.
- Preprocesado en pipelines de analisis: integrado como primer paso que produce candidatos `.scm` que despues se validan automaticamente con las herramientas MITRE, filtrando los que no compilan.
- Prototipado de variantes de protocolo: permite generar rapidamente especificaciones de versiones modificadas de un protocolo para comparar su comportamiento formal antes de implementar cambios.
- Extraccion de modelos de amenaza: alineado con el vocabulario de MITRE CPSA, puede apoyar la documentacion de ataques sobre protocolos concretos a partir de su especificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las cifras del benchmark zero-shot Showcase-5 + Unseen-24 sobre MITRE CPSA 4.4.9 se anadiran cuando finalice la evaluacion. Solo se conocen las perdidas de entrenamiento (0.7896) y de validacion (0.6481).

## Requisitos de hardware

- El adaptador no es autonomo: requiere cargar Qwen/Qwen3-32B en bfloat16, lo que supone aproximadamente 64 GB de VRAM solo para los pesos del modelo base.
- Con cuantizacion de 4 bits del modelo base, la inferencia puede caber en torno a 20-24 GB de VRAM, aunque el adaptador se entreno en QLoRA y su uso en produccion con cuantizacion no esta documentado por el autor.
- GPU recomendadas: A100 80 GB o H100 para bfloat16 sin cuantizar; RTX A5000/A6000 de 24-48 GB o RTX 4090 de 24 GB con cuantizacion de 4 bits.
- El propio entrenamiento se realizo en 2x RTX A5000 de 24 GB con `device_map=balanced`, lo que da una referencia practica del minimo viable.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card). No se publican instrucciones ni artefactos para vLLM, llama.cpp, Ollama o TGI para este adaptador de 32B.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-32B-CPSA-SFT (este) | 32B (adaptador LoRA) | no disponible | CPSA 4.4.8/4.4.9, protocolos criptograficos | Apache 2.0 | Adaptador PEFT, 0 descargas |
| Qwen3-14B-CPSA-SFT (mismo autor) | 14B | no disponible | CPSA, mismo pipeline | Apache 2.0 | Pesos BF16 fusionados y GGUF para Ollama |
| Qwen/Qwen3-32B (base) | 32B | no disponible en la informacion | Proposito general | Apache 2.0 | Modelo completo ampliamente distribuido |
| Modelos generalistas de 30B-70B | 30B-70B | variable | Proposito general, sin CPSA | variable | Amplia |

El hermano de 14B del mismo autor es la alternativa mas directa cuando el presupuesto de VRAM es limitado, ya que ofrece pesos fusionados y GGUF listos para Ollama. Frente al Qwen3-32B base, este adaptador gana especializacion en CPSA pero hereda todas sus limitaciones generales y no mejora el rendimiento fuera del dominio.

## Limitaciones y advertencias

- Modelo de nicho: fuera de la generacion de especificaciones CPSA y protocolos criptograficos, su comportamiento equivale al del Qwen3-32B base, sin garantias adicionales.
- Datos de entrenamiento sinteticos: las trazas y completaciones `.scm` se generaron con modelos profesor y se validaron con herramientas MITRE, pero la calidad final depende de esa validacion y del filtrado del pipeline RFC-LLM.
- Riesgo de alucinacion en la sintaxis CPSA: puede producir `.scm` sintacticamente plausibles pero semanticamente incorrectos; toda salida debe validarse con `cpsa4` y `cpsa4roletran` antes de usarse.
- Solo ingles: la model card declara unicamente el idioma `en`, por lo que el rendimiento en castellano no esta garantizado.
- Contexto de entrenamiento limitado a 24 576 tokens, aunque la ventana del modelo base puede ser mayor; no se documenta el contexto efectivo recomendado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-32B tiene sus propios terminos que deben respetarse.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas, y el repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad.
- Requiere cargar el modelo base de 32B, lo que excluye su uso en GPUs de consumo sin cuantizacion.
- El autor advierte que las cifras del benchmark zero-shot aun no estan disponibles; cualquier evaluacion de rendimiento es provisional.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/mariobx/Qwen3-32B-CPSA-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/mariobx/rfc-cpsa-formal-verification
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Hermano de 14B: https://huggingface.co/mariobx/Qwen3-14B-CPSA-SFT
- GGUF del hermano de 14B: https://huggingface.co/mariobx/Qwen3-14B-CPSA-SFT-GGUF
