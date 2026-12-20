# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF es una distribucion de cuantizaciones GGUF de un modelo derivado de la familia Qwen4, con arquitectura Mixture of Experts (MoE) y 35 000 millones de parametros totales con 3 000 millones activos, segun la nomenclatura del identificador. Lo publica el usuario CreeJee a partir de una cadena de fusiones sobre ukisai/Swift-Qwen4-35B-A3B, que a su vez combina variantes "Heretic" (refusals ortogonalizados), correcciones de fuga multilingue (langleak-fix y Multilingual-Fix v3.2) y cuantizaciones GSQ-RCO y Unsloth Dynamic.

El modelo resuelve dos problemas practicos: por un lado, ofrece una version con las negativas de seguridad incorporadas sustancialmente reducidas o eliminadas (mediante proyecciones ortogonalizadas en las capas 18 a 39, sin tocar los expertos enrutados); por otro, corrige fugas de idioma detectadas en variantes anteriores mediante LoRAs especificas y un ajuste de lm_head. Ademas, incluye capacidad multimodal de vision mediante un proyector mmproj-BF16 y drafters de decodificacion especulativa (DFlash2) para acelerar la inferencia.

Es relevante ahora porque agrupa en un unico repositorio nueve niveles de cuantizacion pre-fusionados (desde 23,91 GiB hasta 56,90 GiB), con verificacion SHA-256 de tensores y opciones que cubren desde GPUs de 16 GB hasta configuraciones de 64 GB o superiores, todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 35B (segun nomenclatura del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO (IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S), Unsloth Dynamic (UD-IQ4_XS, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL, UD-Q8_K_XL) y UD-Q5_K_M |
| Idiomas soportados | no disponible (incluye correcciones multilingues y menciona coreano en tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards de 2 partes + mmproj-BF16 + LoRA standalone) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con expertos enrutados y expertos compartidos (shared experts), segun se deduce de la verificacion que menciona 22 tensores BF16 y 22 Q8_0 de shared experts en el tier UD-Q8_K_XL. El modelo base es una fusion de varias lineas: Swift-Qwen4-35B-A3B de ukisai, la variante Uncensored-Heretic de OS-Software (44 tensores de proyeccion BF16 ortogonalizados en las capas 18 a 39, sin tocar los 40 expertos enrutados), la correccion langleak-fix de Baguvics (scale=1.0) y la correccion Multilingual-Fix v3.2 de LPFchan (rank=37, scale=0.80 sobre lm_head). La fusion se realiza en una sola pasada FP32 desde BF16 puro.

La innovacion tecnica destacable es la ortogonalizacion de rechazos ("abliteration" o enfoque Heretic v3) aplicada solo a proyecciones de atencion, no a los expertos, lo que preserva capacidad mientras reduce las negativas de seguridad. Ademas, el repositorio incluye drafters de decodificacion especulativa DFlash2 (dflash-Qwen4-35B-A3B-Q8_0.gguf de 431 MB y Q4_K_M de 240 MB) bajo la carpeta MTP, y un LoRA standalone de 190,4 MiB aplicable con --lora sobre tiers limpios adicionales. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional.
- Capacidad multimodal de vision: pipeline image-text-to-text con proyector mmproj-BF16.gguf (0,84 GiB).
- Soporte multilingue mejorado mediante LoRA Multilingual-Fix v3.2 y correccion de fuga de idioma (langleak-fix); los tags mencionan coreano de forma explicita.
- Decodificacion especulativa mediante drafters DFlash2 incluidos en el repositorio.
- Modo sin censura ("uncensored" / "abliterated"): las negativas de seguridad incorporadas estan sustancialmente reducidas o eliminadas.
- Compatibilidad con llama.cpp, LM Studio y Ollama segun los tags del repositorio.
- Soporte de LoRA externo via --lora para aplicar el componente Heretic sobre otros tiers.
- No se documenta de forma explicita soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Evaluacion de alineacion y seguridad: el modelo permite estudiar el efecto de la ortogonalizacion de rechazos en las capas 18 a 39 comparando el comportamiento con el modelo base limpio, gracias a que los expertos enrutados no se modifican.
- Escritura creativa sin restricciones: para generacion literaria o guiones donde las negativas de seguridad estandar interrumpen el flujo, con la advertencia de que el usuario asume la responsabilidad de las salidas.
- Investigacion multilingue: la correccion Multilingual-Fix v3.2 sobre lm_head y el langleak-fix permiten estudiar fugas de idioma en modelos MoE y validar mejoras en coreano y otros idiomas.
- Despliegue local en GPU de consumo: los tiers GSQ-RCO IQ3_XXS (25,81 GiB) e IQ3_S (26,75 GiB) estan pensados para GPUs de 16 GB con descarga parcial o configuraciones de 24 GB, usando llama.cpp u Ollama.
- Procesamiento de imagenes con texto: el proyector mmproj-BF16 habilita tareas de descripcion de imagenes, VQA y extraccion de informacion visual en pipelines locales.
- Aceleracion de inferencia en produccion: los drafters DFlash2 permiten decodificacion especulativa en llama.cpp para reducir latencia en generacion autoregresiva.
- Experimentacion con cuantizaciones extremas: los tiers IQ2_S (2,75 bpw) y Q2_K_XL (3,00 bpw) sirven para medir la degradacion de calidad en MoE con expertos calibrados a muy baja precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye una imagen de graficas (assets/plots/Qwen4-35B-A3B-benchmarks_bars.png) pero no se proporcionan los valores numericos en el texto.

## Requisitos de hardware

- VRAM estimada segun tier (bundle total indicado por el autor):
  - GSQ-RCO-IQ2_S: 23,91 GiB
  - GSQ-RCO-Q2_K_XL: 24,85 GiB
  - GSQ-RCO-IQ3_XXS: 25,81 GiB (punto dulce para GPU de 16 GB segun el autor)
  - GSQ-RCO-IQ3_S: 26,75 GiB
  - UD-IQ4_XS: 30,21 GiB
  - UD-Q4_K_XL: 33,87 GiB (recomendado para 24 GB+ de VRAM)
  - UD-Q5_K_XL: 40,23 GiB (para 32 GB de VRAM)
  - UD-Q6_K_XL: 48,63 GiB
  - UD-Q8_K_XL: 56,90 GiB
- Proyector de vision mmproj-BF16: 0,84 GiB adicionales.
- Drafters DFlash2: 431 MB (Q8_0) o 240 MB (Q4_K_M) adicionales.
- GPU recomendadas: no se especifican modelos concretos; por tamano, los tiers bajos encajan en RTX 4090 (24 GB) con offload parcial, y los tiers altos requieren A100 80 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: si, los tiers GSQ-RCO IQ2_S a IQ3_S en GPUs de 24 GB con descarga parcial; el autor menciona 16 GB como objetivo para IQ3_XXS.
- Opciones de despliegue: llama.cpp, LM Studio y Ollama (segun tags); el formato GGUF es compatible con vLLM y TGI mediante conversores, aunque no se documenta en la ficha.
- Latencia y throughput: no disponibles; los drafters DFlash2 estan orientados a reducir latencia mediante decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | 9 tiers GGUF, uncensored, vision, drafters DFlash2 |
| ukisai/Swift-Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | no disponible | Base limpia sin componente Heretic; origen de los tiers Unsloth Dynamic |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B totales / 3B activos | no disponible | no disponible | Variante Heretic v3 sin las correcciones multilingues ni langleak-fix |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | no disponible | Cuantizaciones GSQ-RCO de baja precision; origen de los tiers GSQ de este repo |

## Limitaciones y advertencias

- Modelo sin censura: las negativas de seguridad incorporadas estan sustancialmente reducidas o eliminadas; el autor lo distribuye "AS IS" solo para investigacion, evaluacion de alineacion, escritura creativa y experimentacion local controlada.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la degradacion respecto al modelo base.
- Los tiers de muy baja precision (IQ2_S a 2,75 bpw, Q2_K_XL a 3,00 bpw) pueden degradar notablemente la calidad en tareas de razonamiento y codigo.
- Longitud de contexto e idiomas soportados no documentados; la correccion multilingue se centra en fugas de idioma, no garantiza cobertura completa.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado por una variante uncensored puede incumplir politicas de proveedores o normativas locales; la responsabilidad recae en el usuario.
- El recuento de parametros no esta verificado por Hugging Face; el tamano de pesos y la VRAM deben inferirse de los tamanos de shard indicados, no del identificador.
- El repositorio pesa 283,7 GB en total por incluir los nueve tiers; descargar solo el tier necesario.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Modelo base principal: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Base GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Base GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
