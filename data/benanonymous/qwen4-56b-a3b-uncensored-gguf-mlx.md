# benANONYMOUS/Qwen4-56B-A3B-Uncensored-GGUF.MLX

## Resumen

Qwen4-56B-A3B-Uncensored-GGUF.MLX es una distribucion cuantizada y "abliterated" (sin las capas de rechazo habituales) de un modelo de la familia Qwen4, publicada por el usuario benANONYMOUS en Hugging Face. El repositorio se presenta como una compilacion comunitaria de 56.376.690.560 parametros (designacion "56B A3B" del propio autor) con variantes en formato GGUF para llama.cpp y en formato MLX para Apple Silicon, orientadas a inferencia local en GPU de consumo y equipos Mac.

El modelo se declara como derivado de Qwen/Qwen4-35B-A3B, con arquitectura de mezcla de expertos (MoE) segun las etiquetas del repositorio, y con soporte multimodal de tipo image-text-to-text. La model card advierte explicitamente de que la designacion "a3b" se mantiene como parte del nombre y que los metadatos arquitectonicos autoritativos deben consultarse en los ficheros de configuracion y tokenizador del propio repositorio, no en la documentacion de terceros.

Su relevancia actual radica en que ofrece variantes de cuantizacion mixta de muy baja precision (IQ1_M, IQ3_M, Q3_K_XL, Q5_K_XL) que permiten ejecutar un modelo de decenas de miles de millones de parametros en tarjetas de 24-48 GB de VRAM o en Mac de 48-64 GB de RAM unificada, algo que las versiones BF16 completas no permiten.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de la familia Qwen4, segun etiquetas del repositorio; diagrama de la model card es conceptual y no verificado capa por capa |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | No disponible (la designacion "A3B" sugiere del orden de 3B activos, pero no se confirma en los datos proporcionados) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: IQ1_M, IQ3_M, IQ3_XXS, Q3_K_XL, Q5_K_XL, BF16. MLX: IQ3_XXS, Q3_K_XL, Q5_K_XL, BF16, MLX3, MLX5. Cuantizacion mixta de precision (clases 1/3/5) con excepciones forzadas por forma |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y MLX (Apple Silicon); el repositorio tambien declara safetensors y transformers en los tags del Hub |

## Arquitectura y entrenamiento

La model card describe el modelo como perteneciente a la familia Qwen4 con arquitectura MoE, pero subraya que el diagrama incluido es un esquema conceptual de inferencia MoE y no un diagrama verificado del checkpoint concreto. Los metadatos relevantes (enrutamiento de expertos, longitud de contexto, tokenizador) deben tomarse de los ficheros de configuracion del repositorio. El modelo base declarado es Qwen/Qwen4-35B-A3B, mientras que el nombre del repositorio indica 56B, una discrepancia que la propia model card reconoce al advertir que el repositorio Huihui-AI enlazado corresponde a un modelo de 35B y no debe asumirse que describa este build de 56B.

En cuanto a la cuantizacion, los builds IQ1_M e IQ3_M son cuantizaciones hibridas estrictas de clases 1/3/5 sobre el modelo BF16: puertas en IQ1_M, expertos down protegidos en IQ3 y tensores pequenos en Q3/Q5, con embedding de tokens y salida en Q5_K. La tabla PLE (n-gram) se cuantiza en IQ4_NL en ambos casos porque su forma de 128 columnas no admite tipos de bloque de 256. Las normas 1-D y los tensores de router se copian en F32, `ple_conv1d` en F16 por restriccion de forma, y se fijan en float los tensores requeridos por el motor (`hc_*_fn` en F32, `engram_kv` e `indexer.proj` en BF16). Los tags mencionan tecnicas de post-entrenamiento, razonamiento con "efficient-thinking" y "token-efficient", pero no se proporcionan detalles sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y multimodal image-text-to-text (el pipeline declarado es image-text-to-text).
- Razonamiento y modo de pensamiento eficiente en tokens, segun los tags "reasoning", "efficient-thinking" y "token-efficient"; la model card no detalla el formato de las etiquetas think.
- Capacidades agenticas y de uso en terminal, segun los tags "agentic" y "terminal-bench".
- Soporte de cuantizacion mixta de precision para despliegue con huella de memoria reducida.
- Vision: requiere cargar el proyector `mmproj-qwen4-56b-a3b-uncensored-bf16.gguf` (0,9 GB).
- Perfil "uncensored"/"abliterated": se ha eliminado o reducido el comportamiento de rechazo del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: con la variante IQ1_M (22,4 GB) el modelo cabe en una GPU de 24 GB de VRAM con descarga completa de pesos, lo que permite ejecutar un MoE de 56B en equipos de escritorio con RTX 3090 o 4090.
- Despliegue en Apple Silicon: las variantes MLX3 (25,2 GB) y MLX5 (39,1 GB) estan pensadas para Mac de 48 GB y 64 GB de RAM unificada respectivamente, integrandose en flujos de trabajo MLX nativos de macOS.
- Analisis de imagenes y documentos: al ser un modelo image-text-to-text con proyector multimodal, puede emplearse para describir imagenes, extraer informacion de capturas o diagramas y responder preguntas sobre contenido visual.
- Flujos agenticos y de terminal: los tags "agentic" y "terminal-bench" indican orientacion a tareas de varios pasos con herramientas; es adecuado para asistentes de linea de comandos o automatizacion de tareas tecnicas donde se requiere razonamiento encadenado.
- Razonamiento con presupuesto de tokens ajustado: las etiquetas "efficient-thinking" y "token-efficient" apuntan a escenarios donde el coste por consulta importa, como clasificacion, extraccion estructurada o resumen con ventanas de salida cortas.
- Investigacion sobre modelos sin censura: el perfil abliterated lo hace util para estudiar comportamiento de modelos sin capas de rechazo, evaluar sesgos y comparar respuestas frente al modelo base Qwen4-35B-A3B.
- Prototipado con llama.cpp: la distribucion GGUF en ficheros unicos con PLE embebido simplifica la carga en llama.cpp y en envoltorios compatibles, util para pruebas rapidas de concepto en entornos sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los tags mencionan "terminal-bench", pero no se aportan puntuaciones numericas ni comparaciones.

## Requisitos de hardware

- VRAM estimada para inferencia (descarga completa de pesos, contexto moderado, segun la tabla de la model card):
  - IQ1_M GGUF: 22,4 GB, 24 GB de VRAM.
  - IQ3_M GGUF: 26,8 GB, 32 GB de VRAM.
  - Q3_K_XL GGUF: 30,9 GB, 32 GB de VRAM.
  - Q5_K_XL GGUF: 43,2 GB, 48 GB de VRAM.
- Mac: MLX3 requiere 25,2 GB y 48 GB de RAM unificada; MLX5 requiere 39,1 GB y 64 GB de RAM unificada (incluye 6 GiB de sobrecarga de sistema/motor y cache KV int8 a contexto maximo).
- Vision: anadir 0,9 GB para el proyector `mmproj-qwen4-56b-a3b-uncensored-bf16.gguf`.
- GPU recomendadas: tarjetas de 24 GB (RTX 3090, RTX 4090) para IQ1_M; 32 GB (A6000, RTX 5090 si aplica) para IQ3_M y Q3_K_XL; 48 GB (A6000 Ada, L40S, A100 40/80 GB) para Q5_K_XL. No se especifican modelos concretos en la model card.
- Cabe en GPU de consumo: si, la variante IQ1_M en GPUs de 24 GB; las demas requieren VRAM de gama profesional o Mac de 48-64 GB.
- Opciones de despliegue: llama.cpp para GGUF; MLX para Apple Silicon. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponible.
- Nota sobre el layout: el repositorio incluye dos copias, una "stock" en la raiz con GGUFs unicos de 22,4 GB y 26,8 GB, y una carpeta `strata/` con GGUFs divididos (10,3 y 14,7 GB) mas directorios `pack/` en formato iq_pack, disenados para colocacion por niveles VRAM + RAM + NVMe y que no necesitan residir completamente en memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-56B-A3B-Uncensored (este) | 56.376.690.560 | No disponible | No disponible | Apache 2.0 | GGUF y MLX en Hugging Face |
| Qwen/Qwen4-35B-A3B (base declarado) | No disponible en los datos | No disponible | No disponible | No disponible en los datos | Hugging Face |
| Huihui-AI Qwen4 35B A3B abliterated GGUF | 35B (segun nombre) | No disponible | No disponible | No disponible en los datos | GGUF, referenciado en la model card |

La model card advierte que el repositorio Huihui-AI corresponde a un modelo de 35B y no debe asumirse que sus detalles arquitectonicos, tamanos de cuantizacion o instrucciones de ejecucion describan este build de 56B. No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- La identidad del modelo es confusa: el nombre indica 56B, el modelo base declarado es de 35B y la propia model card reconoce la discrepancia. La arquitectura, el enrutamiento de expertos y la longitud de contexto deben verificarse en los ficheros de configuracion del repositorio.
- El diagrama de arquitectura es conceptual y no esta verificado capa por capa.
- No se proporciona comando de lanzamiento ni versiones de runtime validadas para este build de 56B; la model card indica que deben usarse los ficheros e instrucciones de la release concreta.
- El perfil "uncensored"/"abliterated" elimina o reduce las capas de rechazo, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado y complica el cumplimiento normativo en produccion.
- Riesgo de alucinacion: no se aportan evaluaciones de fidelidad; en modelos abliterated el comportamiento fuera de distribucion puede degradarse.
- Las cuantizaciones de muy baja precision (IQ1_M, IQ3_M) introducen perdida de calidad frente a BF16, especialmente en tareas de razonamiento y codigo.
- No se especifican idiomas soportados ni evaluaciones multilingues; el uso en espanol no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B y de los datos de entrenamiento originales, no detalladas aqui.
- El repositorio ocupa 333,7 GB, por lo que la descarga completa no es practica; debe seleccionarse la variante concreta.
- La cuantizacion mixta con excepciones forzadas por forma (PLE en IQ4_NL, `ple_conv1d` en F16, tensores fijados en F32/BF16) exige runtimes que soporten esos tipos y no todos los motores GGUF lo garantizan.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/benANONYMOUS/Qwen4-56B-A3B-Uncensored-GGUF.MLX
- Modelo base declarado: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Discord de la comunidad: https://discord.gg/nW6XkHmd3W
- Canal de YouTube del autor: https://www.youtube.com/@frozennorthproductions
- Hugging Face (portal general): https://huggingface.co/
