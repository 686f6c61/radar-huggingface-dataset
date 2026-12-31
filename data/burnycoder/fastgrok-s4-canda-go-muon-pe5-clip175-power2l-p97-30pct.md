# BurnyCoder/fastgrok-s4-candA-go-muon-pe5-clip175-power2l-p97-30pct

## Resumen

Checkpoint de entrenamiento del estudio "Faster Grokking of Modular Addition in Toy Transformers" (autor: Libor "Burny" Burian, Hypercurious Lab), un trabajo de investigación sobre interpretabilidad mecanicista que estudia el fenómeno del grokking: la transición súbita de memorización a generalización que ocurre en transformers pequeños tras muchas épocas de entrenamiento. Este repositorio concreto corresponde a la variante `candA`, que combina optimizador Go-MUON con RowClip (c=1.75), codificación posicional PE5 y una función de pérdida log1p-CE sobre un dataset de suma modular con módulo 97 y solo un 30 % de pares de entrenamiento.

El modelo es un transformer de 2 capas con dimensión oculta 128 y 4 cabezas de atención, 422.784 parámetros en total, entrenado durante 80 épocas sobre `mod_add_power` con batch de 512. Su relevancia no reside en capacidades de propósito general, sino en servir como objeto de estudio reproducible: alcanza 100 % de precisión en train y test con generalización sostenida (95 % a las 4.400 iteraciones) y documenta métricas de cruce (T_first95 = 430, T_first99 = 480) y tiempos de reloj (381,28 s y 445,85 s respectivamente, a 86,067 ms/paso).

No es un modelo utilizable para generación de texto, código o conversación; es un artefacto de investigación bajo licencia MIT pensado para analizar circuitos internos, dinámica de optimización y fenómenos de grokking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 2 capas (`power_2l`), d_model=128, 4 cabezas de atención |
| Parametros totales | 422.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (tarea de suma modular, secuencias cortas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoint de entrenamiento; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer estándar de 2 capas con d_model=128 y 4 cabezas de atención (422.784 parámetros), configurada como `power_2l`. La codificación posicional empleada es PE5, según el identificador del run (`S4-01B2_p97_30_bs512_candA_go_muon_pe5_clip1.75_s101`, etapa `stage4`, track `1A`).

El entrenamiento se realizó sobre la tarea `mod_add_power` con módulo 97, fracción de entrenamiento del 30 % (split considerado "más difícil" en el estudio), batch de 512 y semilla 101. Se usó el optimizador Go-MUON con PE5, K=4, lr=0.04 y wd=0.25, junto con RowClip (c=1.75) y una pérdida log1p-CE. El modelo alcanzó 100,00 % de precisión tanto en train como en test. Las métricas de grokking registradas son T_train99 = 80, T_first95 = 430, T_first99 = 480, T_sustained95 = 4.400 y T_sustained99 = 5.150 iteraciones. Se documentaron 4 colapsos post-cruce (por debajo del 95 %), con una precisión mínima de test post-cruce del 65,98 %. El tiempo de reloj hasta el 95 % sostenido fue de 381,28 s (445,85 s hasta el 99 %), a 86,067 ms/paso.

## Capacidades

- Suma modular con módulo 97 sobre el rango de entradas de la tarea `mod_add_power`, con precisión de test del 100 % reportada por el autor.
- Predicción de alta confianza: en los ejemplos de la model card, las probabilidades top-1 son 0,9999 o 1,0000.
- No soporta generación de texto libre, razonamiento general, código, matemáticas fuera de la tarea, visión ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (no es un modelo de lenguaje natural).
- Capacidad especial: servir como sujeto de análisis de interpretabilidad mecanicista (circuitos de atención, representaciones de Fourier, transición de memorización a generalización).

## Casos de uso

- Investigación sobre grokking: reproducir la curva de entrenamiento y verificar las métricas de cruce (T_first95/T_first99) y sostenida (T_sustained95/T_sustained99) del estudio original.
- Interpretabilidad mecanicista: analizar las 2 capas y 4 cabezas para identificar circuitos de suma modular y representaciones trigonométricas (base de Fourier) tras el grokking.
- Estudio de optimizadores: comparar Go-MUON con RowClip frente a alternativas (AdamW, Muon puro) bajo el mismo régimen de 30 % de datos y módulo 97.
- Experimentos de regularización: evaluar el efecto de log1p-CE frente a cross-entropy estándar sobre la velocidad de generalización.
- Análisis de estabilidad post-cruce: investigar los 4 colapsos documentados (precisión mínima 65,98 %) y las causas de inestabilidad tras generalizar.
- Reproducción académica de bajo coste: ejecutar el experimento completo en minutos (≈382 s hasta 95 % sostenido) en un único dispositivo, útil para docencia o validación de hipótesis sobre extrapolación algébrica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son las métricas de la tarea `mod_add_power`:

| Metrica | Valor |
|---|---|
| Precisión final en train | 100,00 % |
| Precisión final en test | 100,00 % |
| T_train99 (iteraciones) | 80 |
| T_first95 / T_first99 (iteraciones) | 430 / 480 |
| T_sustained95 / T_sustained99 (iteraciones) | 4.400 / 5.150 |
| Tiempo hasta 95 % sostenido | 381,28 s |
| Tiempo hasta 99 % sostenido | 445,85 s |
| Tiempo por paso | 86,067 ms |
| Colapsos post-cruce (<95 %) | 4 |
| Precisión mínima post-cruce | 65,98 % |

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; con 422.784 parámetros en fp32 el modelo ocupa aproximadamente 1,7 MB, por lo que cabe en cualquier GPU y también en CPU.
- GPU recomendadas: no se especifica ninguna en la model card; el entrenamiento completo tarda 381,28 s hasta el 95 % sostenido a 86,067 ms/paso, lo que sugiere un único dispositivo de gama media o superior.
- Cabe en GPU de consumo (RTX 4090, RTX 3090, RTX 3060, e incluso integradas) sin limitaciones de memoria.
- Opciones de despliegue: PyTorch (el repo está etiquetado como `pytorch` y el código está en el repositorio GitHub de `faster-grokking-of-modular-addition-in-toy-transformer`). No se documentan vLLM, llama.cpp, Ollama ni TGI, y no aplican dado el formato y propósito del modelo.
- Latencia y throughput: no disponibles; las únicas cifras de temporización son las de entrenamiento (86,067 ms/paso).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`S4-01B2_p97_30_candA_go_muon_pe5_clip1.75`) | 422.784 | no disponible | Suma modular mod 97, 30 % train | MIT | Hugging Face (0 descargas) |
| Otros checkpoints del mismo estudio (`faster-grokking-of-modular-addition-in-toy-transformer`) | No disponible | no disponible | Variantes de suma modular | MIT | GitHub |
| Transformers "toy" de experimentos de grokking (Nanda et al., 2023) | Órdenes de 10^4–10^5 (típicamente) | no disponible | Suma modular | No disponible | Literature/repos académicos |

No disponible una comparación cuantitativa detallada con modelos alternativos, ya que la información proporcionada no incluye resultados de otros repositorios ni benchmarks comparativos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles (no es un modelo de lenguaje natural; el autor no documenta sesgos).
- Riesgo de alucinación: no aplica en el sentido habitual, pero el modelo puede producir predicciones incorrectas o de baja confianza dentro de la tarea `mod_add_power` en las regiones menos representadas del 30 % de datos de entrenamiento.
- Limitaciones de contexto e idioma: no hay ventana de contexto documentada; el modelo no está entrenado en ningún idioma.
- Restricción de licencia: MIT, permite uso comercial sin restricciones, pero el valor del artefacto es exclusivamente académico.
- Caveat de producción: con 0 descargas y 0 likes, el repo es un checkpoint de investigación; no existen garantías de soporte, mantenimiento ni estabilidad de la API.
- La model card reporta 4 colapsos post-cruce con precisión mínima del 65,98 %, lo que indica que la generalización alcanzada no es monotónicamente estable durante el entrenamiento.
- El repo pesa 0,0 GB según Hugging Face; la descarga real puede requerir revisar el código del repositorio GitHub para reproducir la configuración exacta (etapa `stage4`, track `1A`, seed 101).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/fastgrok-s4-candA-go-muon-pe5-clip175-power2l-p97-30pct
- Repositorio de código: https://github.com/BurnyCoder/faster-grokking-of-modular-addition-in-toy-transformer
- Model card del autor: https://huggingface.co/BurnyCoder/fastgrok-s4-candA-go-muon-pe5-clip175-power2l-p97-30pct/blob/main/README.md
