# Animateus/gemma-3-1b-pt-en-US-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-en-US-GGUF` es una cuantización GGUF Q6_K del checkpoint base `google/gemma-3-1b-pt`, publicada por el usuario Animateus y orientada a la inferencia en dispositivo con llama.cpp. No es un modelo nuevo: es una derivación del checkpoint preentrenado de Google Gemma 3 de 1B de parámetros (790.289.920 parámetros reales según safetensors), con el vocabulario recortado drásticamente para optimizar el tamaño en disco y el coste de inferencia en inglés estadounidense.

La modificación principal es la poda del vocabulario: el modelo original tiene 262.144 tokens y aproximadamente un tercio de los parámetros corresponden a la matriz de embeddings `token_embd`. Esta versión conserva solo 80.203 tokens, seleccionados por frecuencia en corpus web (FineWeb y FineWeb-2), lo que reduce el fichero de 1,01 GB a 0,78 GB y rebaja el uso de CPU y memoria en tareas de continuación de texto. El modelo fue creado para el motor de sugerencias de texto en dispositivo de TypeSeer.

Es relevante para desarrolladores que necesiten un modelo base pequeño, de licencia Gemma, que quepa en dispositivos modestos y funcione con llama.cpp sin dependencias de GPU. Al ser un checkpoint base (sin ajuste de instrucciones), está pensado para continuación de texto, no para diálogo con formato de chat. El recorte del vocabulario implica una degradación fuerte en idiomas distintos del inglés estadounidense, como documenta el propio autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), derivado de `google/gemma-3-1b-pt` |
| Parámetros totales | 790.289.920 (checkpoint base); el GGUF Q6_K pesa 0,78 GB |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | Q6_K con importance matrix (imatrix); único fichero publicado |
| Idiomas soportados | en-US (optimizado); otros idiomas funcionan con degradación notable según el autor |
| Licencia | Gemma Terms of Use (gemma) |
| Formato de pesos | GGUF (llama.cpp) |
| Vocabulario | 80.203 tokens (frente a 262.144 del original) |
| Tamaño del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del checkpoint `google/gemma-3-1b-pt`, un transformer decoder-only preentrenado por Google. Esta publicación no entrena el modelo: parte del checkpoint original, lo convierte a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), recorta el vocabulario y cuantiza a Q6_K usando la misma importance matrix que `Animateus/gemma-3-1b-pt-GGUF`. Las capas y los pesos restantes no se modifican.

La innovación técnica es la poda del vocabulario. Se conservan los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para que el tokenizador construya esos tokens, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas correspondientes de `token_embd` y las entradas del tokenizador (y merges cuando aplica); los ids de token se renumeran y los ids de tokens especiales se remapean. El recorte se realizó con scripts propios de TypeSeer. No hay información sobre el número de tokens de entrenamiento del modelo base ni sobre fases de RLHF o DPO.

## Capacidades

- Generación de texto y continuación de texto en inglés estadounidense; es un checkpoint base, no ajustado a instrucciones.
- Sugerencia de texto en dispositivo: el caso de uso declarado es la continuación de texto de TypeSeer, con prompts de texto crudo.
- Tokenización eficiente en inglés: el 97,6 % de las líneas de prueba se tokenizan exactamente igual que con el vocabulario completo.
- Multilingüe limitado: el texto en otros idiomas sigue funcionando mediante tokens más cortos o bytes, pero con peor predicción (en polaco, solo el 10,8 % de las sugerencias coinciden con el modelo completo).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento con etiquetas think en la información disponible.

## Casos de uso

- Autocompletado y sugerencias de texto en dispositivo: el modelo está diseñado para el motor de TypeSeer; con 120 pulsaciones tarda 1,7 s y 0,3 s de CPU con un pico de 253 MB, lo que lo hace apto para portátiles y equipos sin GPU.
- Integración en editores de texto o IDE para continuación de líneas en inglés: el prompt se envía como texto crudo y el modelo devuelve la continuación; el recorte de vocabulario reduce el coste de tokenización por pulsación.
- Prototipado rápido de pipelines de generación con llama.cpp: el fichero Q6_K de 0,78 GB se descarga y ejecuta con `llama-cli` sin configuración adicional.
- Aplicaciones de escritorio con presupuesto de memoria ajustado: el pico de 253 MB en la prueba de 120 pulsaciones permite ejecutarlo junto a otras aplicaciones en máquinas modestas.
- Evaluación comparativa de técnicas de poda de vocabulario: sirve como referencia para medir el impacto del recorte en calidad por idioma frente al checkpoint completo.
- Generación de texto base para fine-tuning posterior en inglés: al ser un checkpoint base con licencia Gemma, puede servir de punto de partida para ajustes específicos de dominio en inglés estadounidense.
- Filtrado o completado de formularios y campos de texto cortos en inglés: la baja latencia y el reducido uso de CPU encajan con tareas de continuación de pocas palabras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor proporciona métricas propias de su prueba de continuación de texto:

| Métrica | Completo | Recortado | Contexto |
|---|---|---|---|
| Tokens idénticos (en-US) | — | 97,6 % | líneas de prueba tokenizadas igual |
| Sugerencia idéntica (en-US) | — | 76,1 % | comparación con el modelo completo |
| Caracteres ahorrados por posición (en-US) | 2,26 | 2,29 | continuación de texto, temperatura 0 |
| Primera palabra correcta (en-US) | 55,3 % | 55,2 % | continuación de texto |
| Tokens idénticos (pl) | — | 0,0 % | idioma no contemplado en el recorte |
| Sugerencia idéntica (pl) | — | 10,8 % | idioma no contemplado en el recorte |
| Caracteres ahorrados por posición (pl) | 1,27 | 0,20 | continuación de texto |
| Primera palabra correcta (pl) | 35,9 % | 8,1 % | continuación de texto |
| Tiempo, 120 pulsaciones | 1,9 s (0,7 s CPU) | 1,7 s (0,3 s CPU) | pico de memoria 335 MB → 253 MB |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el fichero Q6_K ocupa 0,78 GB y el pico medido en CPU es de 253 MB en la prueba de 120 pulsaciones.
- GPU recomendadas: no se especifican; al ser GGUF para llama.cpp, puede ejecutarse en CPU o con offload parcial a GPU.
- Cabe en GPU de consumo: sí, con amplio margen en cualquier GPU con más de 1 GB de VRAM; también en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por extensión cualquier runtime compatible con GGUF; el autor solo documenta llama.cpp.
- Latencia y throughput: 1,7 s para 120 pulsaciones con 0,3 s de CPU en el equipo de prueba del autor; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| `Animateus/gemma-3-1b-pt-en-US-GGUF` (esta ficha) | 790.289.920 | no disponible | 80.203 | Gemma | GGUF Q6_K |
| `Animateus/gemma-3-1b-pt-GGUF` | mismo checkpoint base | no disponible | 262.144 | Gemma | GGUF |
| `google/gemma-3-1b-pt` | mismo checkpoint base | no disponible | 262.144 | Gemma | safetensors |

La comparación con alternativas de otros fabricantes no está disponible en la información proporcionada. Frente a las otras dos variantes, la diferencia medible es el tamaño (0,78 GB frente a 1,01 GB), el vocabulario reducido y la degradación en idiomas distintos del inglés estadounidense.

## Limitaciones y advertencias

- Es un checkpoint base: no está ajustado a instrucciones y no debe usarse con formato de chat; hay que enviarle texto crudo para continuar.
- El recorte del vocabulario degrada gravemente el rendimiento en idiomas distintos del inglés estadounidense: en polaco, la primera palabra correcta cae del 35,9 % al 8,1 % y los caracteres ahorrados por posición pasan de 1,27 a 0,20.
- Riesgo de alucinación inherente a un modelo de 1B de parámetros; no se documentan evaluaciones de fidelidad factual.
- No se dispone de información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento del modelo base.
- La licencia Gemma Terms of Use impone restricciones de uso, incluida la Gemma Prohibited Use Policy (sección 3.2); es obligatorio revisarla antes de un uso comercial.
- No es una publicación oficial de Google; "Gemma" es una marca de Google LLC y este repositorio no está afiliado ni patrocinado por Google.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.
- No se documenta la longitud de contexto soportada en esta versión GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-en-US-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Versión GGUF sin recorte: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
