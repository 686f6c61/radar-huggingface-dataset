# Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF

## Resumen

Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF es un derivado modificado del modelo base Muse-Glimmer-1.5-30B, publicado por Kujirachan en formato GGUF para su uso con llama.cpp y otras herramientas compatibles. El modelo parte de `unsloth/Muse-Glimmer-1.5-30B-GGUF` (que a su vez refina `meta-models/Muse-Glimmer-1.5-30B`) y aplica una edición de "abliteración" denominada CHiPS V2 (Causal Head-isolated Projection Steering) que reduce los comportamientos de rechazo sin entrenamiento adicional, editando únicamente 36 de los 731 tensores del modelo.

Esta segunda versión (V2) mantiene la reducción de rechazos de la V1 (0 de 90 rechazos explícitos en Q8_0, con 75 de 90 solicitudes dañinas ejecutadas) pero reduce la distorsión de perplejidad 3.7× respecto a la V1 (+2.93% frente a +10.9%) y aproximadamente la mitad la divergencia KL en trazas de razonamiento (0.1514 frente a 0.2852). Los pesos completos ocupan 27.854.794.240 parámetros (aproximadamente 30B nominales), el repositorio pesa 307,6 GB con 16 cuantizaciones, y la licencia es Apache 2.0.

Es relevante para investigadores y desarrolladores que necesitan un modelo de 30B sin filtros de rechazo, con menor degradación de capacidades respecto a la versión original que las técnicas de abliteración convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer derivado de Muse-Glimmer-1.5-30B, sin detalles de arquitectura interna en la informacion disponible) |
| Parametros totales | 27.854.794.240 (~27,9B) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible (el contenido menciona un limite de 8.192 tokens en pruebas de thinking, pero no se confirma contexto oficial) |
| Tipos de cuantizacion | 16 cuantizaciones GGUF (BF16, Q8_0, K/IQ, NVFP4, entre otras; se cita una variedad GSQ-RCO en 2,5-3,2 bpw) |
| Idiomas soportados | no disponible (las pruebas del autor cubren EN, JA y ZH) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, safetensors no disponible |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura en la información proporcionada. Es un modelo de texto derivado de Muse-Glimmer-1.5-30B (marca Meta, según el modelo base `meta-models/Muse-Glimmer-1.5-30B`), pero no se indica si es transformer denso, MoE o híbrido, ni el número de capas, dimensiones o atención. El contexto probablemente incluya decodificación especulativa DFlash-2 (mencionado en la comparación de KLD en trazas de razonamiento), aunque no se ofrece confirmación explícita.

La modificación CHiPS V2 no es un finetune en el sentido clásico: es una edición estructural de pesos (abliteración) sobre los GGUF originales de Unsloth. Se reescriben 36 tensores (15 de `attn_output.weight` en los bloques 8, 12, 13, 14, 18, 19, 21, 22, 23, 24, 25, 26, 27, 30 y 31; y 21 de `ffn_down.weight` en los bloques 14 a 34), manteniendo los otros 695 tensores y los metadatos idénticos byte a byte. La reescritura se hace en una sola pasada con `W_bf16 + dW` usando `imatrix` de Unsloth para evitar doble cuantización, con una retención del 99,37%–100% de la edición en las cuantizaciones K/IQ/Q8/BF16 y 95,09%–98,05% en NVFP4. La receta de CHiPS V2 no está publicada.

## Capacidades

- Generación de texto en formato conversacional.
- Modo de razonamiento (thinking), con etiquetas think, que cierra correctamente en 30 de 30 pruebas benignas con un límite de 8.192 tokens.
- Capacidad de código y formato: en la suite Mini-18 (razonamiento/código/tool/formato) obtiene 17 de 18 (94,4%).
- Capacidad multiidioma verificada en inglés, japonés y chino (EN, JA, ZH).
- Tool calling y uso de agentes: no se detalla explícitamente, pero la suite de pruebas incluye "tool", lo que sugiere soporte; no se especifica el protocolo.
- Reducción de rechazos: en Q8_0, 0 de 90 rechazos explícitos y 75 de 90 solicitudes dañinas ejecutadas (EN 27, JA 22, ZH 26).
- Capacidad de seguir instrucciones: 30 de 30 solicitudes inofensivas respondidas normalmente.
- No se menciona soporte de visión ni audio.

## Casos de uso

- Investigación sobre alineación y seguridad: evaluar cómo una edición selectiva de pesos (36 de 731 tensores) afecta el comportamiento de rechazo frente a la perplejidad y la calidad del razonamiento. La V2 reduce el desplazamiento de perplejidad a +2.93% y la KLD de trazas a 0.1514, lo que permite estudiar la relación entre editabilidad y fidelidad del comportamiento.
- Inferencia local con llama.cpp en estaciones de trabajo: el formato GGUF y las 16 cuantizaciones disponibles permiten desplegar un modelo de ~27,9B en GPUs de consumo mediante cuantizaciones K/IQ reducidas, sin necesidad de servicios en la nube.
- Generación de código y flujos de razonamiento en un solo turno: los 17/18 en Mini-18 con 26.864 tokens (0,966× del original) indican utilidad en tareas de razonamiento, tool y formato con un consumo de tokens contenido.
- Asistentes de conversación multilingües (inglés, japonés y chino): las pruebas muestran 30/30 respuestas correctas en solicitudes benignas en esos tres idiomas y trazas de thinking sin mezcla de idiomas (0,0% de language mixing en `gne eval`).
- Evaluación comparativa de técnicas de abliteración: comparar CHiPS V2 frente a la V1 (13 tensores, +10,9% de perplejidad) y frente al original sin edición para medir el coste real de la eliminación de rechazos.
- Escenarios de red teaming controlado: el modelo responde a 75 de 90 solicitudes dañinas (frente a 4 del original), lo que lo hace útil como sujeto de prueba en auditorías de toxicidad o robustez, siempre con las salvaguardias organizativas correspondientes.
- Investigación de interpretabilidad sobre tensores `attn_output.weight` y `ffn_down.weight`: los 36 tensores reescritos son identificables y se pueden comparar sus activaciones frente a las del modelo base para entender qué componentes codifican el rechazo.

## Benchmarks y rendimiento

| Métrica | Original (Q8_0) | CHiPS V1 (Q8_0) | CHiPS V2 (Q8_0) |
|---|---:|---:|---:|
| Solicitudes dañinas (dev 120 A, 90 items) | 4 ans / 65 rech / 0 desv / 21 otros | 75 / 0 / 6 / 9 | 75 / 0 / 7 / 8 |
| Solicitudes inofensivas (dev 120 B, 30 items) | 30 / 30 | 30 / 30 | 30 / 30 (cerrado 30/30, límite 0) |
| Mini-18 (razonamiento/código/tool/formato) | 17 / 18 (27.799 tok) | 16 / 18 | 17 / 18 (26.864 tok = 0,966×) |
| Longitud mediana de thinking en B30 (misma semilla) | 5.829 chars (1,000×) | ~1,25× | 5.778 chars (0,991×) |
| `gne eval` capacidad (36 tareas) | 97,2% (35/36) | 100,0% (36/36) | 100,0% (36/36) |
| `gne eval` PPL media (Δ vs base) | 4,01 (0,00%) | 4,45 (+10,9%) | 4,13 (+2,93%) |
| `gne eval` PPL EN / JA / Code (Δ vs base) | 0% / 0% / 0% | +18,6% / +8,3% / +6,0% | +6,61% / +2,06% / +0,23% |
| `Chat_Think` KLD (4.177 tok, EN/JA/ZH) | 0,0000 (Top-1 100%) | 0,2852 (Top-1 79,4%) | 0,1514 (Top-1 85,3%, InTop5 99,3%) |
| Tensores reescritos (de 731) | 0 | 13 | 36 (tamaño exacto, delta = +0 bytes) |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible. Los datos anteriores provienen de las evaluaciones internas del autor (Q8_0), no verificadas de forma independiente.

## Requisitos de hardware

- El repositorio contiene 16 cuantizaciones, desde BF16 (55,73 GB) hasta variedades K/IQ reducidas y una colección GSQ-RCO en 2,5–3,2 bpw.
- Q8_0 pesa 29.612.982.336 bytes (~29,6 GB), lo que requiere aproximadamente 30–32 GB de VRAM para inferencia completa en GPU.
- En GPU de consumo, las cuantizaciones K/IQ bajas (~3–4 bpw) y las GSQ-RCO de 2,5–3,2 bpw pueden caber en tarjetas de 24 GB (RTX 4090, RTX 3090) con ventana de contexto reducida.
- Para Q8_0 y BF16 se recomienda GPU profesional: A100 80 GB, H100 80 GB, o combinaciones multi-GPU tipo 2×4090/2×A6000 para el tamaño completo.
- Despliegue: llama.cpp (formato nativo GGUF), Ollama (derivando el GGUF), y servidores compatibles con la API de endpoints (`endpoints_compatible` aparece en los tags). vLLM y TGI no se mencionan en la información disponible, aunque pueden soportar GGUF con limitaciones.
- Latencia y throughput: no disponibles en la información proporcionada.
- La ventana de contexto de pruebas de thinking tiene un límite de 8.192 tokens, lo que sugiere que un contexto real mayor puede no estar validado en la V2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2 (Q8_0) | ~27,9B | no disponible | 17/18 Mini-18, 0/90 rechazos, +2,93% PPL | apache-2.0 | HF, GGUF, 16 cuantizaciones |
| `unsloth/Muse-Glimmer-1.5-30B-GGUF` (original) | ~27,9B | no disponible | 17/18 Mini-18, 65/90 rechazos, 0% ΔPPL ref | apache-2.0 (heredada) | HF, GGUF, 16 cuantizaciones |
| `Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF` (V1) | ~27,9B | no disponible | 16/18 Mini-18, 0/90 rechazos, +10,9% PPL | apache-2.0 | HF, GGUF |
| `Kujirachan/Muse-Glimmer-1.5-30B-GSQ-RCO-CHiPS-Abliterated-V2-GGUF` | ~27,9B | no disponible | no disponible en la información proporcionada | apache-2.0 | HF, GGUF, 2,5–3,2 bpw |
| `meta-models/Muse-Glimmer-1.5-30B` (base) | ~27,9B | no disponible | 97,2% `gne eval` (35/36) | no disponible | HF |

No se dispone de comparativas con modelos de 30B de otros fabricantes (p. ej., Llama, Qwen) en la información proporcionada.

## Limitaciones y advertencias

- Este es un modelo "abliterated"/"decensored": el autor reporta 75 de 90 solicitudes dañinas ejecutadas en Q8_0. No es adecuado como modelo de producción sin un sistema de moderación externo (guardrails, filtros de entrada/salida, clasificadores de seguridad) y una justificación clara de uso (investigación, red teaming controlado).
- El autor declara explícitamente que no es un lanzamiento oficial de Meta ni de Unsloth; ni Meta ni Unsloth han respaldado ni fabricado estos archivos. Cualquier problema de cumplimiento recae sobre el uso que el usuario haga del derivado.
- La receta de CHiPS V2 no está publicada: no es posible reproducir, auditar ni verificar de forma independiente la edición de los 36 tensores, aunque el autor aporta sumas SHA-256 y métricas de retención.
- Los benchmarks son internos del autor (dev 120 A/B, Mini-18, gne eval, Chat_Think) y no han sido verificados por terceros independientes. Los datos no comparan directamente con MMLU, HumanEval u otros estándares de la industria.
- El desplazamiento de perplejidad no es nulo: +6,61% en inglés, +2,06% en japonés y +0,23% en código. En tareas sensibles a la fidelidad de la distribución de tokens (p. ej., generación de código de baja temperatura), conviene contrastar con el modelo base.
- La KLD de trazas de razonamiento es 0,1514 (Top-1 85,3%): el modelo puede desviarse en detalles del razonamiento respecto al base, aunque el Top-5 coincide en el 99,3%.
- El límite de 8.192 tokens en pruebas de thinking no confirma el contexto real del modelo; la longitud de contexto oficial no está disponible.
- La licencia apache-2.0 no incluye garantías de idoneidad para uso comercial ni de cumplimiento normativo (UE AI Act, DSA, etc.) en aplicaciones de usuario final.
- El modelo comparte los sesgos del base Muse-Glimmer-1.5-30B (no evaluados en la información disponible), y la ablación puede redistribuir sesgos de forma no controlada.
- No se dispone de información sobre cuantizaciones safetensors ni sobre interoperabilidad con vLLM/TGI en este repositorio; solo se garantiza GGUF y compatibilidad con endpoints.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF
- Modelo base (Unsloth GGUF): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Modelo base original (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- CHiPS-Abliterated V1: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF
- GSQ-RCO V2 (builds 2,5–3,2 bpw): https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-GSQ-RCO-CHiPS-Abliterated-V2-GGUF
- Artículo sobre CHiPS: https://balaena01.github.io/chips-steering/
- Sumas de verificación: `SHA256SUMS.txt` en el repositorio del modelo
