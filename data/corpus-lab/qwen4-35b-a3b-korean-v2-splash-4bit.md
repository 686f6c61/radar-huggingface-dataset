# Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-4bit

## Resumen

Qwen4-35B-A3B-Korean-v2-Splash-4bit es un ajuste fino en coreano del modelo MoE Qwen/Qwen4-35B-A3B, publicado por Corpus-Lab y empaquetado en formato MLX con cuantización MXFP4 de 4 bits para Apple Silicon. El modelo está especializado en extracción de evidencia documental en coreano, cumplimiento estricto de retenciones designadas (etiquetas de "no verificable") y trazabilidad de historiales de revisión y rollback.

El ajuste se realizó en dos etapas (SFT seguido de DPO) sobre el modelo base, con LoRA de 390 módulos y 46,4 millones de parámetros entrenados sobre 1.479 pares durante 93 pasos, seguido de fusión en BF16 antes de la cuantización. El repositorio incluye un arnés de ejecución propio (`splash_ko_serve.py` v4.7) que expone una API compatible con OpenAI en un único puerto, junto con un script de arranque (`run.sh`) y pruebas de regresión de seguridad.

Su relevancia radica en que combina un modelo MoE de gran tamaño con decodificación especulativa DFlash 2 y cuantización 4-bit para Apple Silicon, alcanzando velocidades de streaming de 122,81 tok/s en un Mac Studio M4 Max, lo que lo hace viable para despliegues locales en hardware de consumo profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con mezcla de expertos |
| Parametros totales | 35B (según denominación del modelo base; no verificado) |
| Parametros activos | A3B (aproximadamente 3B activos, según denominación) |
| Longitud de contexto | 32.768 tokens (configuración por defecto del arnés: `--max-context 32768`) |
| Tipos de cuantizacion | MXFP4 4-bit (formato MLX); familia disponible en GGUF Q4_K_M, MXFP8, NVFP4 y MLX 8-bit |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (MXFP4), 28,31 GiB; repo total 30,4 GB |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen4 MoE del modelo base Qwen/Qwen4-35B-A3B, con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. Sobre esa base, Corpus-Lab aplicó un ajuste fino en dos etapas: primero SFT y después DPO, mediante LoRA de 390 módulos y 46,4 millones de parámetros entrenables, sobre un conjunto de 1.479 pares de preferencia durante 93 pasos. Tras el entrenamiento, los pesos se fusionaron en BF16 con precisión completa y posteriormente se cuantizaron a MXFP4 de 4 bits para MLX.

La innovación técnica destacable es la integración de decodificación especulativa DFlash 2 mediante un modelo borrador separado (`incoai/Qwen4-35B-A3B-DFlash2`, revisión `c5a91526`), que debe descargarse aparte y referenciarse con la variable `QWEN4_DRAFT_MODEL`. El arnés incluido soporta además reutilización de caché de prefijo con formato KV int8, aunque el autor advierte que en ese modo la determinismo con `temp=0` en repeticiones da resultado FAIL. El pipeline declarado es `image-text-to-text`, lo que indica soporte multimodal de imagen y texto, aunque la model card no detalla la arquitectura de visión.

## Capacidades

- Generación de texto en coreano e inglés, con especialización en prosa y documentos coreanos.
- Extracción de evidencia documental con citas literales (verbatim): 99,44 % de coincidencia en el conjunto interno H1.
- Cumplimiento estricto de retenciones designadas: emisión de la etiqueta "확인 불가" (no verificable) con 100 % de adherencia en H2 strict.
- Trazabilidad de historiales de revisión y rollback: 100 % de precisión en H5 Revision.
- Razonamiento sobre documentos largos (hasta 5,5K tokens por sección en las pruebas LongSum).
- Capacidades multimodal imagen-texto según el pipeline declarado (`image-text-to-text`).
- Integración con API compatible con OpenAI mediante el arnés `splash_ko_serve.py` v4.7, con perfiles `document` (temperatura 0 fija, guardas desactivadas) y `writing` (guardas activadas, eliminación automática de caracteres chinos entre paréntesis).
- Decodificación especulativa DFlash 2 para aceleración de inferencia.
- No se menciona soporte explícito de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Extracción de evidencia documental en coreano: el modelo devuelve citas literales con 99,44 % de coincidencia verbatim, adecuado para pipelines de verificación de cumplimiento normativo donde cada afirmación debe estar respaldada por el texto original.
- Atención al cliente en coreano con trazabilidad: la ventana de 32.768 tokens permite mantener conversaciones multi-turno con historial extenso, y la adherencia del 100 % a retenciones designadas evita que el modelo invente respuestas cuando la información no está en el contexto.
- Gestión de historiales de revisión y versionado documental: la precisión del 100 % en H5 Revision y el 0,0 % de retención de valores obsoletos lo hacen apto para sistemas que deben citar la versión vigente de un documento y descartar valores de versiones anteriores.
- Procesamiento de documentos largos con cuantificación numérica: en LongSum alcanza 91,67 % de fundamentación numérica, útil para extraer cifras de informes financieros o técnicos y verificar que las cifras citadas aparecen en el texto fuente.
- Despliegue local en Apple Silicon para prototipado: con 28,31 GiB de pesos en MXFP4 y 122,81 tok/s de streaming en un M4 Max, es viable ejecutar el modelo en un Mac Studio de 48-64 GB sin depender de la nube para tareas de extracción documental sensible.
- Evaluación de calidad de respuesta en coreano: el rendimiento en KorQuAD (EM 80,94 / F1 93,23) y Belebele (89,0 % en modo libre) lo hace utilizable como componente de sistemas de QA sobre corpus coreanos.
- Generación de prosa coreana con control de estilo: el perfil `writing` del arnés activa guardas de higiene y elimina caracteres chinos entre paréntesis, orientado a la producción de texto coreano limpio.

## Benchmarks y rendimiento

Los datos siguientes provienen de la evaluación interna del autor sobre pesos BF16 Step D-93 convertidos a GGUF Q4_K_M como referencia de linaje, no de mediciones directas del artefacto MLX 4-bit. El autor indica que los conjuntos ciegos (Blind-v2.0, Blind-Hard-v2.1) no están abiertos ni medidos.

| Benchmark (interno) | Qwen4 Q4 original | Temporada 1 (imatrix) | Temporada 2 (Step D-93) |
|---|---:|---:|---:|
| H1 Verbatim (coincidencia literal) | 95,56 % | 96,11 % | 99,44 % (179/180) |
| H1 Full (JSON de extracción) | 61,67 % | 71,67 % | 78,33 % (47/60) |
| H5 Revision (trazabilidad) | 92,5 % | 95,0 % | 100,0 % (40/40) |
| H2 strict (etiqueta "확인 불가") | 17,5 % | 100,0 % | 100,0 % (40/40) |
| H3 relación / vínculo de entidad | 100,0 % / 92,5 % | 95,0 % / 93,75 % | 100,0 % / 85,0 % |
| KorQuAD (278 ítems, EM/F1) | 76,26 / 89,39 | 78,78 / 90,78 | 80,94 / 93,23 |
| Belebele (200 ítems, libre/forzado) | 87,0 % / 77,5 % | 87,5 % / 86,5 % | 89,0 % / 87,5 % |
| LongSum (36 ítems, ≤5,5K §) | 24,07 % / 83,33 % | 25,00 % / 80,56 % | 32,41 % / 91,67 % |

Rendimiento de inferencia medido en Mac Studio M4 Max con Splash 1.8.0 y DFlash 2: carga de 1,71 s, streaming de prosa coreana a 122,81 tok/s (TTFT 0,074 s) y pico de 362,8 tok/s en JSON H1 (5,0-6,8 tok/ciclo). En QA en vivo: H1 4/4, H2 3/3, H5 3/3 y pureza de prosa 4/4.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: 28,31 GiB para los pesos MXFP4 4-bit; el autor recomienda Apple Silicon de 48-64 GB.
- GPU recomendadas: Apple Silicon (Mac Studio M4 Max como referencia medida). La familia incluye variantes para NVIDIA Blackwell (RTX 5090, DGX Spark, PRO 6000) en formato Basalt MXFP8/NVFP4, y GGUF Q4_K_M para uso general en Mac, Linux y Windows con llama.cpp.
- Cabe en GPU de consumo: sí, en Apple Silicon de 48-64 GB. Para NVIDIA de consumo, la variante NVFP4 de 32,02 GiB está orientada a RTX 5090.
- Opciones de despliegue: MLX con el arnés incluido (`splash_ko_serve.py` v4.7, API OpenAI en `http://127.0.0.1:18480/v1`), llama.cpp (variante GGUF), y el formato Basalt para NVIDIA Blackwell.
- Latencia y throughput: carga 1,71 s, TTFT 0,074 s, 122,81 tok/s en prosa coreana y pico de 362,8 tok/s en JSON H1 en M4 Max. En la variante Basalt NVFP4 sobre RTX 5090 el autor reporta 263,6 tok/s (pico 896,4).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Korean-v2-Splash-4bit (este) | 35B totales / 3B activos | 32.768 | H1 Verbatim 99,44 %; 122,81 tok/s en M4 Max | Apache 2.0 | MLX 4-bit, 28,31 GiB |
| Qwen4-35B-A3B-Korean-v2-Splash-8bit | 35B totales / 3B activos | 32.768 | 89,71 tok/s en M4 Max (pico 287,9) | Apache 2.0 | MLX 8-bit, 54,16 GiB |
| Qwen4-35B-A3B-Korean-v2-Basalt (NVFP4/MXFP8) | 35B totales / 3B activos | 32.768 | 263,6 tok/s en RTX 5090 (pico 896,4) | Apache 2.0 | NVIDIA Blackwell, 32,02 / 57,62 GiB |
| Qwen4-35B-A3B-Korean-v2-GGUF Q4_K_M | 35B totales / 3B activos | 32.768 | No disponible | Apache 2.0 | llama.cpp, 30,64 GiB + mmproj 586 MiB |

No se dispone de datos de benchmarks frente a modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El autor declara el modelo como experimental y recomienda usar la temporada 1 para ensayos libres y el modelo original para programación.
- Los conjuntos de evaluación ciegos (Blind-v2.0, Blind-Hard-v2.1) no están abiertos ni medidos, por lo que las cifras publicadas proceden de conjuntos internos de desarrollo.
- La reproducibilidad determinista con `temp=0` en repeticiones da FAIL cuando se usa caché de prefijo con `--kv-format int8`.
- El modelo borrador DFlash 2 debe descargarse por separado y configurarse con `QWEN4_DRAFT_MODEL`; sin él no se obtienen las velocidades reportadas.
- En H3 de vínculo de entidad el rendimiento cae 8,75 puntos respecto a la temporada 1 (85,0 % frente a 93,75 %), con un 40 % en la política de nivel inferior.
- El modelo está especializado en coreano e inglés; no se declara soporte para otros idiomas.
- El pipeline `image-text-to-text` indica capacidades multimodales, pero la model card no detalla el alcance ni la calidad de las mismas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el borrador DFlash 2 tienen sus propias condiciones que deben verificarse por separado.
- El contexto máximo por defecto del arnés es de 32.768 tokens; no se especifica si el modelo base soporta ventanas mayores.
- Al ser un ajuste fino con DPO sobre un conjunto pequeño (1.479 pares), existe riesgo de sobreajuste a los estilos y formatos de ese conjunto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador DFlash 2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2 (revisión c5a9152602aa9af9165e518f1df3aa09688217fe)
- Variante GGUF Q4_K_M: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-GGUF
- Variante Basalt MXFP8 + NVFP4: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Basalt
- Variante Splash MLX 8-bit: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-8bit
- Variante Splash MLX 4-bit: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-4bit
