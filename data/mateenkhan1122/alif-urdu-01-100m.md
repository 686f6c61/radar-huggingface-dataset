# Mateenkhan1122/alif-urdu-01-100m

## Resumen
Alif Urdu 01 100M (denominado MSSE-100M-Urdu-1 en la model card) es un modelo de lenguaje causal en urdu desarrollado por Abdul Mateen (usuario Mateenkhan1122 en Hugging Face). Pertenece a la familia MSSE (Multi-scale Sparse Expert) y emplea una arquitectura de mezcla de expertos (MoE) dispersos con 98.550.272 parámetros totales y aproximadamente 61 millones activos por token. Se distribuye como modelo base preentrenado, sin etapas de ajuste por instrucciones ni alineamiento de seguridad.

El modelo se apoya en una arquitectura transformer de 12 capas con atención de consultas agrupadas, ventana deslizante local de 4096 tokens y atención global en las capas 3, 7 y 11. Incluye un experto compartido por capa junto con 6 expertos enrutados, de los cuales se activan los 2 mejores por token. El vocabulario es de 48.000 tokens mediante un tokenizador propio (MSSE-Tokenizer). Fue entrenado con unos 625 millones de tokens en secuencias de 2048, con una longitud máxima configurada de 8192 que no se entrenó más allá de 2048.

Su relevancia reside en ser una implementación pequeña y reproducible de MoE disperso en una lengua con recursos limitados como el urdu, útil como referencia de investigación y como punto de partida para experimentos de ajuste fino o comparativas de eficiencia de MoE. No publica benchmarks y su pérdida reportada (aproximadamente 2 a 3) es una cifra orientativa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con mezcla de expertos dispersos (MoE), atención de consultas agrupadas (GQA), ventana deslizante local de 4096 tokens y atención global en capas 3, 7 y 11 |
| Parametros totales | 98.550.272 (98,6 millones) |
| Parametros activos | Aproximadamente 61 millones por token |
| Longitud de contexto | 2048 tokens de entrenamiento; máximo configurado 8192 (no entrenado más allá de 2048) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | Urdu (ur) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento
El modelo consta de 12 capas y dimensión oculta 512. La atención usa 8 cabezas de consulta y 2 cabezas de clave-valor (GQA). Cada capa incorpora un experto compartido que se ejecuta siempre y 6 expertos enrutados de los que se seleccionan los 2 de mayor puntuación por token. El bloque de experto es SwiGLU con tamaño intermedio 512. El router se regulariza con una pérdida auxiliar de balanceo de carga con coeficiente 0,01. Se emplean RMSNorm en pre-normalización, embeddings posicionales rotatorios con theta 500.000, embeddings de entrada y salida compartidos y capas lineales sin sesgo. La distribución de parámetros es: expertos 66.060.288, embedding de tokens (compartido) 24.576.000, atención 7.864.320, routers 36.864 y normalización 12.800.

El entrenamiento usó AdamW con betas (0,9, 0,95), tasa de aprendizaje pico de 6e-4, calentamiento de 200 pasos seguido de decaimiento coseno hasta el 10 % del pico, weight decay de 0,1, recorte de gradiente de 1,0 y 131.072 tokens por paso de optimizador durante aproximadamente 4.769 pasos planificados (objetivo de 625 millones de tokens). Se entrenó en precisión mixta (bfloat16 o float16) con semilla de inicialización 1234. Como procesamiento de datos, se extrae texto de cada registro, se concatenan campos como instrucción y respuesta con saltos de línea, se tokeniza cada documento añadiendo `</s>` al final y se empaqueta en secuencias de longitud fija. El conjunto de datos es MSSE-Dataset-Urdu. No consta ninguna fase de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto causal en urdu en modalidad base (autocompletado y continuación de secuencias).
- Modelado de lenguaje con vocabulario de 48.000 tokens adaptado al urdu.
- Enrutamiento disperso de expertos con activación selectiva de 2 de 6 expertos por token, más un experto compartido.
- Atención híbrida local/global (ventana deslizante de 4096 tokens y atención global en 3 capas).
- No dispone de ajuste por instrucciones, tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Soporte multilingüe limitado al urdu; el autor advierte de resultados débiles fuera de este idioma.
- No es compatible con `AutoModelForCausalLM`, ya que requiere el código propio `model.py` del repositorio.

## Casos de uso

- Investigación sobre modelos MoE pequeños: el modelo permite estudiar el comportamiento de un MoE disperso de ~98,6 M de parámetros con 2 de 6 expertos por token, comparando pérdida, balanceo de carga y activación de expertos con arquitecturas densas equivalentes.
- Experimentos educativos de preentrenamiento: sirve como proyecto de referencia completo (tokenizador propio, dataset, configuración de entrenamiento y código de inferencia) para aprender el flujo de entrenamiento de un modelo de lenguaje desde cero.
- Punto de partida para ajuste fino en tareas de urdu: al ser un modelo base, puede adaptarse por ajuste supervisado a tareas concretas como clasificación de texto, resumen o generación con plantilla, siempre que se respete la licencia CC-BY-4.0.
- Generación de continuaciones de texto en urdu para explorar calidad de salida: mediante el código de muestreo del repositorio (temperatura 0,8) se pueden evaluar capacidades básicas de coherencia y repetición sobre prompts en urdu.
- Comparativas de eficiencia de inferencia: al consumir ~61 millones de parámetros activos frente a ~98,6 millones totales, permite medir ahorro de cómputo y comparar latencia entre arquitecturas MoE y densas en el mismo rango de tamaño.
- Evaluación de tokenizadores en urdu: el MSSE-Tokenizer con 48.000 entradas permite analizar la segmentación de texto en urdu y su impacto en la generación, integrándolo en estudios de cobertura léxica.
- Reproducción de pipelines de datos en bajo recurso: el repositorio documenta el empaquetado con terminador `</s>` y el dataset MSSE-Dataset-Urdu, útil como plantilla para construir corpus de entrenamiento en lenguas con pocos datos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente una pérdida aproximada de 2 a 3, cifra orientativa del autor, y advierte de que la pérdida por sí sola no refleja la utilidad ni la precisión de la salida.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~98,6 millones de parámetros en FP16, los pesos ocupan alrededor de 0,2 GB; con la caché KV y buffers de inferencia se estima un uso por debajo de 1 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria funciona; RTX 3060, RTX 4090, A100 y H100 son suficientes, siendo estas últimas sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna (incluidas GTX/RTX con más de 2 GB de VRAM) y también en CPU.
- Opciones de despliegue: el modelo no es compatible con `AutoModelForCausalLM`; debe desplegarse con el código propio (`model.py`) y `safetensors`/`tokenizers` de Hugging Face. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alif Urdu 01 100M (MSSE-100M-Urdu-1) | ~98,6 M totales / ~61 M activos (MoE) | 2048 entrenados, 8192 configurado | Urdu | CC-BY-4.0 | Hugging Face, código propio requerido |
| MSSE-100M-Urdu-2 a 8 (misma familia) | ~98,6 M (mismo diseño) | 2048 entrenados, 8192 configurado | Urdu | CC-BY-4.0 (indicado en la lista de familia) | Hugging Face; no se detallan benchmarks |
| Alternativas de ~100 M en urdu | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo base pequeño: puede producir texto falso, repetitivo o incoherente; el autor lo advierte explícitamente.
- No sigue instrucciones, al no existir ajuste supervisado ni alineamiento.
- Puede reflejar sesgos, errores o contenido ofensivo presentes en los datos de entrenamiento.
- Entrenado solo en urdu; los resultados fuera de este idioma serán débiles.
- Contexto efectivo limitado a 2048 tokens aunque la configuración permita 8192; no se entrenó más allá de 2048.
- Requiere el código propio del repositorio y no es cargable mediante `AutoModelForCausalLM`, lo que complica la integración con pipelines estándar.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el autor solicita no emplearlo en ataques no autorizados, malware, fraude, acoso, invasión de privacidad ni desinformación (peticiones responsables, no condiciones de licencia).
- Uso fuera de alcance: decisiones médicas, legales, financieras o de seguridad y cualquier aplicación donde un error pueda causar daño.
- No se han publicado benchmarks; la pérdida aproximada de 2 a 3 no es un indicador fiable de calidad en tareas reales.
- Sólo 0 descargas y 0 me gusta registrados; no consta validación independiente del modelo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Mateenkhan1122/alif-urdu-01-100m
- Tokenizador MSSE-Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset MSSE-Dataset-Urdu: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Urdu
- Familia MSSE-100M-Urdu-1: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- Familia MSSE-100M-Urdu-2: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-2
- Familia MSSE-100M-Urdu-3: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-3
- Familia MSSE-100M-Urdu-4: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-4
- Familia MSSE-100M-Urdu-5: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-5
- Familia MSSE-100M-Urdu-6: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-6
- Familia MSSE-100M-Urdu-7: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-7
- Familia MSSE-100M-Urdu-8: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-8
