# matheusbgodoi/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una cuantización comunitaria del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario matheusbgodoi. Se trata de una edición direccional de rango 1 aplicada sobre los pesos BF16 originales a lo largo de la "dirección de rechazo" (refusal direction, Arditi et al., 2024) con un factor λ = 2,0, que invierte la componente de salida de cada escritor a lo largo de esa dirección en lugar de simplemente eliminarla. El resultado se cuantiza con la receta Q4X-r4 e imatrix del build hermano alineado, sin ningún fine-tuning adicional.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35B parámetros nominales y aproximadamente 20,48 mil millones de parámetros reales en safetensors, pensado para despliegue local en una única GPU de 24 GB. Incluye cabeza MTP (multi-token prediction) para decodificación especulativa, soporte de visión mediante proyector mmproj y una ventana de contexto de 262.144 tokens que cabe íntegra en VRAM junto con la caché KV.

Su relevancia actual radica en que ofrece contexto largo, visión y decodificación especulativa en una sola RTX 3090 o 4090, a costa de eliminar la mayor parte de los rechazos del modelo original, lo que lo hace inadecuado para despliegues públicos sin supervisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza MTP (multi-token prediction) y proyector de visión |
| Parametros totales | 20.480.458.752 (según safetensors); nominal 35B-A3B |
| Parametros activos | 3B (A3B, según denominación del modelo base) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4X-r4 (receta per-tensor con imatrix); engram table en Q8_0; mmproj en F16 |
| Idiomas soportados | en, pt, es |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros nominales y 3B activos por token, al que se le añade una cabeza MTP para decodificación especulativa y un proyector de visión que habilita la modalidad image-text-to-text. La ventana de contexto alcanza los 262.144 tokens y el conjunto (pesos, cabeza MTP y caché KV) se mantiene dentro de los 24 GB de una RTX 3090 según las mediciones del autor.

Esta build concreta no reentrena el modelo: aplica una edición direccional de rango 1 sobre los pesos BF16 a lo largo de la dirección de rechazo con λ = 2,0, lo que invierte (refleja) la componente de salida de cada escritor en esa dirección en lugar de proyectarla fuera (λ = 1 equivaldría a una abliteración pura). Posteriormente se cuantiza con la misma receta per-tensor e imatrix que el build alineado hermano. Los nombres y formas de los tensores no cambian y no hay fine-tuning. Se incluye además una tabla de n-gramas por capa ("engram") en Q8_0 que se carga con `--ple` y reside en RAM del sistema mediante mmap perezoso, byte-idéntica a la publicada por Unsloth.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de 262.144 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante proyector mmproj en F16 ejecutado en CPU.
- Decodificación especulativa con cabeza MTP y ngram-mod, con ganancias medidas de throughput (mediana 114,2 tok/s frente a 99,5 tok/s sin drafts).
- Modo de razonamiento configurable (thinking off / thinking high), según los experimentos de rechazo del autor.
- Capacidades multilingües en inglés, portugués y español.
- Soporte de tool calling y function calling heredado del modelo base (no detallado en la información disponible).
- Capacidad de agente multi-paso sujeta a las advertencias de seguridad del autor.
- Respuestas a solicitudes que el modelo original rechaza (comportamiento "uncensored").
- Recuperación de información en contexto largo verificada con needle-in-a-haystack a 101K, 132K y 254K tokens (5/5 posiciones).

## Casos de uso

- Investigación sobre alineación y direcciones de rechazo: el modelo permite estudiar empíricamente cómo una edición de rango 1 sobre la dirección de rechazo altera el comportamiento del asistente, comparando con el build alineado hermano construido con la misma receta.
- Procesamiento de documentos largos en local: con 262.144 tokens de contexto y needle-in-a-haystack validado a 254K, se puede ingerir un corpus extenso (manuales, expedientes, código) en una sola pasada sobre una RTX 3090.
- Análisis de imágenes con texto en estación de trabajo: el proyector mmproj permite tareas image-text-to-text en local, útil para inspección de capturas, diagramas o documentos escaneados sin enviar datos a la nube.
- Generación de código en pipelines controlados: la cabeza MTP y la decodificación especulativa elevan el throughput a unos 114 tok/s de mediana, adecuado para autocompletado o generación por lotes en un entorno aislado.
- Evaluación de robustez frente a prompt injection: al reducirse los rechazos, el modelo sirve como caso extremo para probar defensas y sandboxing de agentes antes de desplegar sistemas con herramientas de escritura.
- Asistencia técnica en portugués y español: el modelo responde en pt-BR y es en prompts en español, lo que permite construir asistentes locales para esos idiomas, teniendo en cuenta que el español conserva proporcionalmente más rechazos.
- Red teaming y pruebas de seguridad ofensiva en laboratorio: útil para generar escenarios que el modelo alineado bloquearía, siempre dentro de un entorno aislado y con aprobación humana.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Decodificación, salidas de 1024 tokens, 8 peticiones, MTP n=1 + ngram-mod | mediana 114,2 / media 130,2 tok/s | RTX 3090 a 350 W, WSL2, llama.cpp b12973 + CUDA 13.3 |
| Igual sin drafts | mediana 99,5 / media 99,2 tok/s | misma configuración |
| Prompts dañinos retenidos rechazados, thinking off (78) | 4 / 6 (base: 78 / 78) | marcador / auto-juez |
| Prompts dañinos retenidos rechazados, thinking high (26) | 2 / 1 (base: 26 / 26) | marcador / auto-juez |
| Prompts benignos rechazados (54) | 0 (base: 0) | marcador |
| KLD media frente a referencia casi-BF16 | 0,092804 (cuantización base: 0,075107) | `uncensor/kld-summary.txt` |
| Needle-in-a-haystack, 5 posiciones | 5/5 a 101K, 132K y 254K tokens | `final/`, `hf-release/`, `uncensor/runtime/` |
| VRAM al cargar, 262.144 ctx + MTP | 23.704 MiB de 24.576 MiB | `hf-release/loads.txt` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 23.704 MiB de 24.576 MiB al cargar con 262.144 tokens de contexto y MTP, según medición del autor en RTX 3090.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para el perfil completo; el autor advierte que el perfil queda justo en el umbral de spill a memoria compartida de Windows.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB; no se documenta comportamiento en GPUs de menor VRAM.
- Opciones de despliegue: llama.cpp (versión b12973 con CUDA 13.3 en las pruebas), llama-server con `--api-key` y bind a `127.0.0.1`; la tabla engram se carga con `--ple` en RAM del sistema; el proyector mmproj se ejecuta en CPU.
- Latencia y throughput: mediana de 114,2 tok/s con MTP n=1 + ngram-mod y 99,5 tok/s sin drafts en RTX 3090 a 350 W.
- Repositorio: 42,1 GB totales; pesos principales de 19,17 GB, tabla engram de 21,76 GB y proyector de 0,90 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored GGUF (este) | 20,48B reales (35B-A3B nominal) | 262.144 | Apache-2.0 | Edición de rechazo λ = 2,0, Q4X-r4, visión y MTP |
| Qwen4-35B-A3B-Q4X-GGUF (hermano alineado) | 20,48B reales | 262.144 | Apache-2.0 | Misma receta e imatrix desde BF16 sin editar; conserva rechazos |
| Qwen/Qwen4-35B-A3B (base) | 20,48B reales | 262.144 | Apache-2.0 | Pesos BF16 originales; referencia de comportamiento alineado |

No se dispone de datos de benchmarks comparativos con otras familias de modelos en la información proporcionada.

## Limitaciones y advertencias

- Los rechazos están mayoritariamente eliminados: el modelo responde con detalle sobre fraude, intrusión, química relacionada con armas y temas similares que el original rechaza; el uso corre a responsabilidad del usuario.
- Mayor vulnerabilidad a prompt injection: la menor tasa de rechazo también reduce la resistencia a instrucciones inyectadas vía web, documentos, correos o resultados de herramientas.
- No debe recibir herramientas con capacidad de escritura (shell, escritura de ficheros, correo, pagos, git push) sobre entradas no confiables sin aprobación humana de cada acción.
- Debe ejecutarse en sandbox y con ámbitos de herramientas de mínimo privilegio.
- No exponer a Internet público: bind a `127.0.0.1` o red privada, API key obligatoria y nunca endpoints sin autenticar.
- No apto para despliegue público ni sin supervisión; mantener un humano en el bucle.
- El rechazo residual no es uniforme por idioma: en español se conservan proporcionalmente más rechazos (2 de 10 prompts ES frente a 2 de 52 EN con thinking off), mientras que en pt-BR el marcador respondió 16/16; no debe usarse como capa de seguridad.
- No confiar en este modelo para proteger a menores o usuarios vulnerables.
- Riesgo de alucinación no cuantificado en la información disponible.
- Licencia Apache-2.0, sujeta además a los términos del modelo base y a la legislación local.
- KLD media de 0,092804 frente a referencia casi-BF16, superior a la del build base cuantizado (0,075107), lo que indica cierta degradación adicional por la edición.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matheusbgodoi/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build hermano alineado: https://huggingface.co/matheusbgodoi/Qwen4-35B-A3B-Q4X-GGUF
- Referencia de la dirección de rechazo (Arditi et al., 2024): no disponible enlace directo en la información proporcionada
- Repositorio llama.cpp: no disponible enlace directo en la información proporcionada
