# Mateenkhan1122/alif-arabic-01-100m

## Resumen

Alif Arabic 01 100M (nombre interno MSSE-100M-Arabic-1) es un modelo de generacion de texto en arabe de la familia MSSE (Multi-scale Sparse Expert), desarrollado por Abdul Mateen (usuario de Hugging Face Mateenkhan1122). Se trata de un modelo base preentrenado desde cero, con arquitectura de mezcla de expertos dispersos (MoE) y 98.550.272 parametros totales, de los cuales unos 61 millones se activan por token. No ha pasado por fases de ajuste por instrucciones ni de alineacion de seguridad.

El modelo esta pensado para investigacion sobre MoE de pequeno tamano, educacion y experimentacion, y como punto de partida para fine-tuning. Usa un tokenizador propio (MSSE-Tokenizer) con vocabulario de 48.000 tokens y fue entrenado con 625 millones de tokens objetivo sobre el dataset MSSE-Dataset-Arabic. Su relevancia actual es limitada pero util: ofrece una implementacion abierta y ligera de MoE con atencion multi-escala (ventana deslizante local de 4096 tokens y capas globales) para estudiar tecnicas de enrutamiento disperso en un idioma de bajos recursos como el arabe.

La ficha se publica con fecha de diciembre de 2026, pocos dias despues del lanzamiento del modelo (creado el 26 de diciembre de 2026), con 153 descargas acumuladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE disperso, atencion GQA y atencion multi-escala (sliding window + global) |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones por token |
| Longitud de contexto | 2048 tokens de entrenamiento; maximo configurado 8192 (no entrenado mas alla de 2048) |
| Tipos de cuantizacion | No disponible (solo se publican pesos FP16 en safetensors) |
| Idiomas soportados | Arabe (ar) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16) |

Detalle de componentes:

| Componente | Parametros |
|---|---|
| Expertos (todas las capas) | 66.060.288 |
| Embedding de tokens (atado) | 24.576.000 |
| Atencion | 7.864.320 |
| Routers | 36.864 |
| Normalizacion | 12.800 |
| Total | 98.550.272 |

## Arquitectura y entrenamiento

El modelo tiene 12 capas y dimension oculta de 512. La atencion usa 8 cabezas de consulta y 2 cabezas clave-valor (grouped-query attention). La atencion es multi-escala: las capas locales emplean una ventana deslizante de 4096 tokens y las capas 3, 7 y 11 (indexadas desde 0) usan atencion global. Como las secuencias de entrenamiento fueron de 2048 tokens, la ventana deslizante no llego a activarse en todo su rango durante el preentrenamiento. Cada capa incorpora un experto compartido que siempre se ejecuta y 6 expertos enrutados, de los que se seleccionan los 2 mejores por token (bloque experto SwiGLU con tamano intermedio 512). El router usa una perdida auxiliar de balanceo de carga con coeficiente 0.01. Otros detalles: RMSNorm pre-norm, embeddings posicionales rotatorios (rotary) con theta 500.000, embeddings de entrada y salida atados, y capas lineales sin sesgo.

El entrenamiento se realizo sobre 625 millones de tokens objetivo con AdamW (betas 0.9, 0.95), learning rate pico 6e-4 con 200 pasos de warmup y decaimiento coseno hasta el 10 % del pico, weight decay 0.1, gradient clipping 1.0, 131.072 tokens por paso de optimizador y unas 4.769 iteraciones planificadas, en precision mixta (bfloat16 o float16) con semilla de inicializacion 1234 compartida en toda la familia. Los datos provienen de MSSE-Dataset-Arabic: se extrae el texto de cada registro, se unen campos como instruccion y respuesta con saltos de linea, se tokeniza cada documento terminado en `</s>` y se empaqueta en secuencias de longitud fija. No hay etapa de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva en arabe (modelo base, sin ajuste por instrucciones).
- Razonamiento basico y continuacion de texto; el autor no reporta capacidades de razonamiento avanzado ni modo de pensamiento.
- No soporta tool calling ni function calling de forma nativa.
- No tiene soporte de agentes ni razonamiento multi-paso estructurado.
- Capacidad multilingue muy limitada: entrenado solo en arabe y debil fuera de ese idioma.
- No dispone de vision, audio ni capacidades multimodales.
- Separador de fin de secuencia `</s>`; muestreo con temperatura y top-k a criterio del usuario (el ejemplo de la model card usa temperatura 0.8 con muestreo multinomial).

## Casos de uso

- Investigacion sobre MoE de pequeno tamano: permite estudiar el enrutamiento top-2 de 6 expertos enrutados mas 1 compartido con solo 98,6 millones de parametros, sin el coste de un modelo de escala industrial.
- Experimentacion educativa sobre atencion multi-escala: util para comparar sliding window (4096) y capas globales (3, 7 y 11) en un modelo abierto y reproducible.
- Punto de partida para fine-tuning supervisado en arabe: al ser un modelo base con licencia CC-BY-4.0, se puede partir de estos pesos para ajustar tareas concretas si se dispone de datos propios.
- Generacion de texto en lengua arabe para pruebas de concepto: continuaciones de frases, generacion de parrafos cortos, validacion de tokenizacion con MSSE-Tokenizer.
- Benchmark interno de tokenizadores arabe: con 48.000 tokens de vocabulario, sirve para medir presion de tokens sobre corpus arabe frente a tokenizadores de otros modelos.
- Estudio de balanceo de carga en MoE: el coeficiente 0.01 de perdida auxiliar en el router permite analizar empiricamente como se reparte la carga entre expertos.
- Despliegue en entornos con recursos muy limitados (FP16 de unos 0,2 GB) para pipelines de inferencia de texto en arabe que toleren calidad baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta unicamente una perdida aproximada de 2 a 3 durante el entrenamiento, y advierte de que la perdida por si sola no indica la calidad de las salidas.

## Requisitos de hardware

- VRAM estimada: alrededor de 0,2 GB en FP16 para los pesos; en la practica la inferencia ocupa mas por los estados intermedios y el KV cache (2 cabezas KV, 12 capas, hasta 8192 tokens configurados).
- Cabe sin problema en GPU de consumo (RTX 3060, RTX 4060, RTX 4090) e incluso en entornos CPU con tiempo de generacion mayor.
- GPU profesionales (A100, H100) no son necesarias; son desproporcionadas para este tamano.
- Despliegue: no disponibilidad oficial de vLLM, llama.cpp, Ollama ni TGI mediante auto-clases; el modelo requiere el codigo propio `model.py` y no se carga con `AutoModelForCausalLM`. Se puede servir con un script PyTorch propio usando `safetensors` y `tokenizers`.
- Latencia y throughput: no disponibles (no publicados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Alif Arabic 01 100M (MSSE-100M-Arabic-1) | 98,55 M (61 M activos, MoE) | 2048 entrenado / 8192 config | CC-BY-4.0 | arabe | Modelo base, sin benchmarks publicados |
| MSSE-100M-Urdu-1 a -8 (misma familia) | 98,55 M (MoE) | 2048 entrenado / 8192 config | CC-BY-4.0 | urdu | Misma arquitectura y datos equivalentes para urdu |
| Alternativas de 100 M en arabe | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

Compara principalmente con los otros miembros de la familia MSSE de urdu (MSSE-100M-Urdu-1 a 8), identicos en arquitectura y tamano de entrenamiento. No se han facilitado modelos comparables de otros autores para el mismo tamano y tarea.

## Limitaciones y advertencias

- Modelo base pequeno: puede producir texto falso, repetitivo o incoherente.
- No sigue instrucciones de forma fiable, al no haber ajuste por instrucciones ni alineacion de seguridad.
- Riesgo alto de alucinacion y de reflejar sesgos, errores o contenido ofensivo de los datos de entrenamiento.
- Entrenado solo en arabe; resultados debiles fuera de ese idioma.
- Ventana de entrenamiento real de 2048 tokens: aunque el modelo este configurado para 8192, mas alla de 2048 el comportamiento no esta garantizado.
- Licencia CC-BY-4.0: uso comercial permitido con atribucion; sin clausulas adicionales del autor, pero revisar el cumplimiento normativo aplicable.
- Codigo propio obligatorio (`model.py`), no compatible con `AutoModelForCausalLM`; la integracion en servidores estandar de inferencia requiere trabajo adicional.
- No usar para decisiones medicas, legales, financieras o de seguridad, ni en escenarios donde un error pueda causar dano.
- No hay resultados de benchmark publicados, por lo que cualquier evaluacion de calidad debe realizarse de forma empirica antes de usar en produccion.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/Mateenkhan1122/alif-arabic-01-100m
- Dataset: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Arabic
- Tokenizador MSSE-Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Familia MSSE-100M-Urdu-1: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- Familia MSSE-100M-Urdu-2: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-2
- Familia MSSE-100M-Urdu-3: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-3
- Familia MSSE-100M-Urdu-4: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-4
- Familia MSSE-100M-Urdu-5: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-5
- Familia MSSE-100M-Urdu-6: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-6
- Familia MSSE-100M-Urdu-7: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-7
- Familia MSSE-100M-Urdu-8: enlace recortado en la model card; accesible en https://huggingface.co/mateenkhan1122 (listado del autor)
