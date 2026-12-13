# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt es un paquete de pesos cuantizados en formato `.basalt` v2 para el motor de inferencia Basalt, orientado a GPUs NVIDIA Blackwell (arquitectura `sm_120`). No es un modelo entrenado desde cero, sino una fusión de tres artefactos: el modelo base Swift-Qwen4-35B-A3B de UkisAI (que reduce un 54,2% los tokens de razonamiento en mediana manteniendo precisión en código, matemáticas y tareas agénticas), el LoRA langleak-fix de Baguvics y el LoRA Multilingual-Fix v3.2 de LPFchan. El resultado se empaqueta en dos variantes de precisión distinta.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, según indica el nombre. Incluye torre de visión (pipeline `image-text-to-text`), atención con proyecciones GDN y SSM, y soporte de decodificación especulativa mediante un drafter `DFlash2` y un MTP (multi-token prediction) identificado como `1207`. El repositorio ocupa 65,1 GB e incluye dos packs: NVFP4 (32,03 GiB) y GSQ-RCO IQ3_XXS (28,56 GiB).

La relevancia de esta ficha es doble: por un lado, documenta un caso de cuantización agresiva con verificación criptográfica de integridad (SHA-256 por sección y chequeos de identidad bit a bit); por otro, muestra el ecosistema emergente de motores alternativos a llama.cpp y vLLM que aprovechan formatos de bloque como NVFP4 en hardware Blackwell. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (GDN + SSM), torre de visión y cabezas MTP; empaquetado en formato Basalt v2 |
| Parametros totales | 35B (según denominación del modelo base) |
| Parametros activos | ~3B (según denominación A3B) |
| Longitud de contexto | Hasta 65.536 tokens en el pack IQ3_XXS (parámetro `--max-context 65536`); no disponible para el pack NVFP4 |
| Tipos de cuantizacion | NVFP4 (expertos GPTQ calibrados), IQ3_XXS con expertos GSQ-RCO Q2_0, IQ4_NL (PLE), Q8_0 / int8 por filas (tronco y lm_head), BF16 (visión y capas densas) |
| Idiomas soportados | No disponible (el nombre indica corrección multilingüe, con mención explícita al coreano en las etiquetas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` v2 (dos packs); también existen variantes GGUF y Strata en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo base Swift-Qwen4-35B-A3B es un MoE con proyecciones de atención GDN (`attn_qkv`, `attn_gate`, `ssm_out`), capas SSM (`ssm_alpha`) y una torre de visión separada (`mmproj`). La familia incorpora un mecanismo de reducción de tokens de razonamiento que, según la model card, recorta un 54,2% la mediana de tokens de pensamiento sin degradar código, matemáticas ni capacidades agénticas. Sobre esa base se aplican dos LoRA: langleak-fix (escala 1.0, 190 módulos del tronco) y Multilingual-Fix v3.2 (rango 37, escala 0.80, aplicado también a `lm_head`).

El proceso de fusión es el punto técnico más relevante: los pesos modificados se mezclan en FP32 directamente desde BF16 puro y se redondean una sola vez a Q8_0 / int8 / BF16, evitando la deriva por re-cuantización múltiple. La verificación incluye comprobaciones de identidad byte a byte antes de escribir y SHA-256 completo por sección después. En el pack NVFP4, las 20 secciones se validaron (`bad_sections: []`) y la fila media de `lm_head` alcanzó un coseno de delta de 0,998548 frente al objetivo FP32. En el pack IQ3_XXS, las 17 secciones se validaron y el `weight_cos` medio de 131 tensores Q8_0 fue 0,999977, con `output.weight` en 0,999984.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento completo (la model card recomienda cambiar a `temperature 1.0`, `top-p 0.95`, `presence-penalty 0.0` para activarlo).
- Generación de código y matemáticas con precisión preservada tras la reducción de tokens de razonamiento.
- Capacidades agénticas y de razonamiento multi-paso (el modelo base está descrito como agéntico).
- Procesamiento de imagen y texto (`image-text-to-text`) mediante torre de visión BF16 incluida en ambos packs.
- Soporte multilingüe mejorado por el LoRA Multilingual-Fix v3.2, con mención explícita al coreano en las etiquetas.
- Decodificación especulativa: drafter `DFlash2` (pack NVFP4) y drafter MTP `1207` con `--spec 4` (ambos packs).
- Gestión de contexto largo con KV cache en int8 (`--kv int8`) y PLE en RAM o `IQ4_NL`.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPUs Blackwell de 12-16 GB: el pack IQ3_XXS cabe con `--checkpoint-pool-mib 512` y permite servir un MoE de 35B con visión y contexto de 65.536 tokens en tarjetas consumer de gama alta (RTX 5070 Ti / 5080 con 16 GB).
- Servicio de razonamiento con latencia reducida: el recorte del 54,2% en tokens de pensamiento del modelo base disminuye el coste por consulta en tareas de cadena de pensamiento, adecuado para APIs de razonamiento con presupuesto ajustado.
- Asistentes multimodales: la torre de visión BF16 integrada permite construir interfaces de chat que acepten capturas de pantalla o documentos escaneados junto con texto, sin necesidad de un pipeline separado de OCR.
- Atención al cliente multilingüe: el LoRA Multilingual-Fix v3.2 y el soporte de contexto largo permiten conversaciones multi-turno con historial extenso en varios idiomas, incluido coreano.
- Agentes autónomos con decodificación especulativa: el drafter MTP `1207` con `--spec 4` acelera la generación en bucles agénticos donde se encadenan muchas llamadas cortas.
- Investigación en cuantización: los informes de fidelidad en `verification/` y los scripts reproducibles en `scripts/` sirven como referencia para estudiar la deriva de cuantización en formatos de bloque (NVFP4, GSQ-RCO) sobre hardware Blackwell.
- Generación de código en pipelines internos: la preservación de precisión en código tras la fusión permite usar el pack NVFP4 en entornos de 24-32 GB para autocompletado y revisión, siempre que se valide el comportamiento del motor Basalt en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas internas de fidelidad de cuantización (cosenos de similitud y verificaciones SHA-256), no resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM para el pack NVFP4: 24-32 GB en GPUs NVIDIA Blackwell; también viable en 24 GB con offload a RAM del host.
- VRAM para el pack IQ3_XXS: 12-16 GB en GPUs NVIDIA Blackwell; 16 GB encaja limpiamente con `--checkpoint-pool-mib 512`.
- GPU recomendadas: cualquier NVIDIA Blackwell `sm_120` (RTX 50xx, B100/B200). No hay soporte indicado para arquitecturas anteriores.
- Cabe en GPU consumer: sí, en RTX 5070 Ti / 5080 (16 GB) con el pack IQ3_XXS y en RTX 5090 (32 GB) con el pack NVFP4.
- Opciones de despliegue: motor Basalt 0.7.0 o superior (nativo); los repositorios hermanos ofrecen GGUF para llama.cpp, Unsloth, LM Studio, Ollama y Strata, y formato `.strata` v3.
- Latencia y throughput: no disponibles. La model card menciona decodificación especulativa con `--spec 4` y drafter MTP, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt (este) | 35B totales / ~3B activos | 65.536 (pack IQ3_XXS) | Apache 2.0 | Solo Blackwell `sm_120` vía Basalt | Dos packs con verificación SHA-256; visión y MTP incluidos |
| Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF | 35B totales / ~3B activos | No disponible | Apache 2.0 | llama.cpp, Ollama, LM Studio, Strata | Mismo modelo, formato GGUF; mayor compatibilidad de hardware |
| Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF | 35B totales / ~3B activos | No disponible | Apache 2.0 | llama.cpp, Unsloth, LM Studio, Ollama | Variante Unsloth Dynamic (UD-IQ4_XS, UD-Q4_K_XL) |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata | 35B totales / ~3B activos | No disponible | Apache 2.0 | Motor Strata (Compact-v3, Balanced-v3) | Formato `.strata` v3 nativo |

No se dispone de datos de benchmarks para establecer una comparación de rendimiento con modelos de otras familias.

## Limitaciones y advertencias

- Dependencia de hardware: los packs `.basalt` solo funcionan en GPUs NVIDIA Blackwell (`sm_120`) con el motor Basalt 0.7.0 o superior; no son portables a llama.cpp ni a vLLM.
- Ecosistema inmaduro: Basalt es un motor poco extendido, con documentación limitada, y su adopción en producción conlleva riesgo de mantenimiento.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni de tasas de alucinación; el modo de pensamiento completo puede aumentar la verbosidad si no se ajustan los parámetros de muestreo.
- Idiomas: la lista oficial de idiomas no está disponible; la corrección multilingüe proviene de un LoRA de terceros y su cobertura real no está documentada.
- Sesgos: no se han publicado análisis de sesgos del modelo base ni de los LoRA aplicados.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria independiente.
- Fidelidad de cuantización: aunque las verificaciones internas son sólidas (cosenos superiores a 0,998), no sustituyen una evaluación funcional en tareas reales; conviene validar el comportamiento en el dominio de producción.
- Licencia Apache 2.0: permite uso comercial, pero los modelos base y los LoRA de origen deberían verificarse individualmente por si imponen condiciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- LoRA langleak-fix (Baguvics): https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Variante GGUF GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF
- Variante GGUF Unsloth Dynamic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF
- Variante Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Modelo base Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base Swift-Qwen4-35B-A3B-Basalt: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
- LoRA Multilingual-Fix (LPFchan): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
