# llaa33219/CWEM-KAN-LM-9.98k-ko-base

## Resumen

CWEM-KAN-LM-9.98k-ko-base es un modelo de lenguaje de escala experimental (9.984 parámetros) desarrollado por el usuario independiente llaa33219, que opera directamente sobre bytes UTF-8 sin tokenizador. Forma parte de una serie de 30 modelos (5 tamaños × 3 recetas × {inglés, coreano}) construida sobre un backbone CWEM-KAN V7 (Chebyshev-Wavelet Evaluation Matrix Kolmogorov-Arnold Network), una variante de red Kolmogorov-Arnold con base de wavelets compactas y polinomios de Chebyshev de primera especie.

El modelo es un checkpoint **base** (solo preentrenamiento) para coreano, entrenado sobre el subconjunto `kor_Hang` de `HuggingFaceFW/fineweb-2`. No es un modelo conversacional: genera continuaciones de texto bruto y carece de plantilla de diálogo. Su interés es fundamentalmente de investigación: demuestra que una arquitectura KAN con mezcla de canales por evaluación matricial puede aprender la estructura de sílabas coreanas (3 bytes UTF-8 por carácter) sin tokenizador y sin atención, usando solo mezcladores FIR causales.

Con 128 bytes de contexto y 9.984 parámetros, está muy lejos de ser útil en producción, pero sirve como banco de pruebas reproducible de la familia CWEM-KAN y como referencia de escalado dentro de la serie (desde 1.000 hasta 10,8 millones de parámetros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CWEM-KAN V7 (Kolmogorov-Arnold Network con base Chebyshev-wavelet) + harness causal LM con 2 mezcladores FIR depthwise causales y LayerNorm; sin atención |
| Parametros totales | 9.984 (medidos, semilla 0) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 bytes |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Parámetros de configuración: `d_model=16`, `hidden_dim=16`, `degree=2` (orden local 2 por arista), `levels=2` → `N=4` soportes wavelet por característica.

## Arquitectura y entrenamiento

El modelo es byte-level puro: el vocabulario son los 256 valores de byte UTF-8, sin BPE, tokenizador ni fichero de vocabulario. Los documentos se separan con un byte EOS (`byte 0`, NUL), que es un byte normal del vocabulario de 256 vías y no un token especial. El núcleo feedforward es un CWEM-KAN V7 en forma de ejecución fusionada: `N = 2^levels` wavelets compactas dividen el dominio de entrada `[-1,1]`; en el soporte `n` la coordenada local es `z_n(x) = N*x - (2*n + 1 - N)` y la base local normalizada `E_m(x) = s1 * T_m(z_n(x))`, con `T_m` el polinomio de Chebyshev de primera especie. La rejilla es aprendida mediante un warping free-knot (anchos de nudo softmax por característica de entrada) y un solve de continuidad c0 garantiza que las funciones de arista empalmen en las fronteras de soporte. El producto de la base con los coeficientes aprendidos forma la matriz de evaluación `Y = Psi @ W`, evaluada matricialmente sin bucles Python por arista. Todo se ejecuta en fp32 con TF32 desactivado.

El harness envuelve el backbone en un LM causal estilo TinyStories: embeddings de token y posición, dos mezcladores FIR depthwise causales (convoluciones 1D con padding izquierdo aprendido, mezcla de secuencia sin atención) con LayerNorm, el FFN V7 dentro de conexiones residuales y una cabeza de salida atada que reutiliza la matriz de embeddings de bytes. El entrenamiento usó el subconjunto `kor_Hang` de fineweb-2, con un límite de 100 MB de UTF-8 bruto: 29.997 documentos y 104.857.600 bytes totales (102.760.448 de entrenamiento / 2.097.152 de validación), sha256 `54256a89119b73fcd2bcb056221eb64e906506d94b6e0668ad598605b34247d1`. Se realizaron 37.632 pasos, 616.562.688 bytes de entrenamiento (unos 5,9 epochs del subconjunto), con batch 128 × contexto 128 bytes, lr 3e-3 y semilla 0. Tiempo total de entrenamiento: 172,1 s (0,05 ms/paso). No se aplicó RLHF ni DPO: es solo preentrenamiento.

## Capacidades

- Generación de texto por continuación de bytes: predice el siguiente byte UTF-8, no tokens.
- Aprendizaje implícito de la estructura silábica coreana: compone sílabas de 3 bytes sin tokenizador (las muestras generadas contienen hangul válido, con algún carácter de reemplazo U+FFFD cuando el presupuesto de generación corta una sílaba a medias).
- Modelado de estructura gramatical básica: en las muestras del autor aparecen partículas coreanas (`-를`, `-이`, `-는`) en posiciones plausibles.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades multimodales (visión, audio) ni modo thinking.
- Multilingüismo: únicamente coreano; el modelo hermano equivalente en inglés es otro checkpoint de la serie.

## Casos de uso

- Investigación sobre modelos byte-level sin tokenizador: permite estudiar cómo una red KAN aprende la composición de sílabas UTF-8 de 3 bytes con solo 9.984 parámetros, en un entrenamiento de menos de 3 minutos.
- Reproducibilidad de arquitecturas KAN: el checkpoint y la receta (semilla 0, hiperparámetros documentados, hash del dataset) permiten replicar exactamente el resultado y comparar variantes del backbone V7.
- Referencia de escalado dentro de la serie CWEM-KAN: sirve como punto intermedio entre el modelo de 1.000 y el de 100.048 parámetros para trazar curvas de perplejidad frente a tamaño.
- Docencia y divulgación: ejemplo mínimo y ejecutable de un LM causal completo (embeddings, mezcladores FIR, FFN KAN, cabeza atada) que cabe en cualquier portátil.
- Pruebas de infraestructura de inferencia byte-level: banco de pruebas para pipelines que operan sobre bytes crudos sin vocabulario, útil para validar tokenizadores alternativos o ausentes.
- Generación de texto de relleno estilizado: las continuaciones tipo "옛날 옛적에" producen texto con ritmo narrativo verosímil aunque sin sentido, aprovechable como material sintético de prueba en demos de UI.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| HuggingFaceFW/fineweb-2 (kor_Hang) | Perplejidad de validación byte-level | 7,76 |

Trayectoria de pérdida de validación registrada durante el entrenamiento (semilla 0):

| Paso | Pérdida de validación |
|---:|---:|
| 8 | 4,7668 |
| 4.712 | 2,0867 |
| 9.416 | 2,0684 |
| 14.120 | 2,0649 |
| 18.824 | 2,0621 |
| 23.528 | 2,0576 |
| 28.232 | 2,0556 |
| 32.936 | 2,0554 |
| 37.632 | 2,0489 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable; con 9.984 parámetros en fp32 el checkpoint ocupa del orden de decenas de kilobytes.
- GPU recomendadas: ninguna en particular; funciona en CPU sin problema.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: la librería declarada es safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y la arquitectura KAN personalizada probablemente requiere el código del repositorio del autor.
- Latencia y throughput: no disponibles; el entrenamiento completo tardó 172,1 s a 0,05 ms por paso, lo que da una idea del orden de magnitud de la computación implicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (fineweb-2) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| CWEM-KAN-LM-9.98k-ko-base (este) | 9.984 | 128 bytes | 7,76 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-100k-ko-base | 100.048 | 256 bytes | 5,47 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-1.11M-ko-base | 1.112.096 | 256 bytes | 4,78 (ext) | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-9.98k-ko-chat | 9.984 | 128 bytes | 5,51 | Apache 2.0 | Hugging Face |

La comparación más informativa es interna a la serie: el salto de 9.984 a 100.048 parámetros reduce la perplejidad de 7,76 a 5,47 con el mismo dataset y familia arquitectónica. No se dispone de comparaciones con modelos byte-level de terceros en la información proporcionada.

## Limitaciones y advertencias

- Escala experimental: 9.984 parámetros y 128 bytes de contexto hacen inviable cualquier uso en producción real.
- No es conversacional: es un modelo base de continuación de texto; no sigue instrucciones ni mantiene diálogos.
- Genera texto sin sentido semántico: las muestras del autor son gramaticalmente plausibles pero incoherentes, como corresponde a su tamaño.
- Puede emitir el carácter de reemplazo U+FFFD si la generación se corta a mitad de una sílaba de 3 bytes.
- Sesgos: al entrenarse sobre web coreana de fineweb-2, puede reproducir sesgos presentes en ese corpus; no se documentan análisis de sesgo.
- Riesgo de alucinación: alto en el sentido de que produce texto fluido sin fundamento factual; no debe usarse para generar información.
- Limitación idiomática: solo coreano; el rendimiento en otros idiomas no está evaluado.
- Licencia Apache 2.0: permite uso comercial, pero el tamaño del modelo limita su utilidad práctica.
- Dependencia de código propio: al ser una arquitectura KAN personalizada, la inferencia requiere el repositorio del autor; no hay soporte documentado en frameworks estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-9.98k-ko-base
- Repositorio del proyecto (referenciado en el logo de la model card): https://github.com/llaa33219/cwem-kan
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
