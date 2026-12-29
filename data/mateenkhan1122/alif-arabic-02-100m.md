# Mateenkhan1122/alif-arabic-02-100m

## Resumen

ALIF Arabic 02 100M (MSSE-100M-Arabic-2) es un modelo de lenguaje causal en arabe desarrollado por Abdul Mateen (usuario de Hugging Face Mateenkhan1122), perteneciente a la familia MSSE (Multi-scale Sparse Expert). Se trata de un Mixture-of-Experts disperso de 98.550.272 parametros entrenado desde cero, con unos 61 millones de parametros activos por token. Su proposito es servir como modelo base preentrenado para investigacion y experimentacion con arquitecturas MoE pequenas en arabe.

El modelo emplea 12 capas con atencion multi-escala: capas locales con ventana deslizante de 4096 tokens y atencion global en las capas 3, 7 y 11. Cada capa combina un experto compartido siempre activo con 6 expertos enrutados de los que se seleccionan los 2 principales por token. Fue entrenado con un objetivo de 625 millones de tokens sobre el dataset MSSE-Dataset-Arabic y no incluye fases de instruccion ni alineacion de seguridad.

Su relevancia es fundamentalmente academica y experimental: un repositorio pequeno (0,2 GB, pesos FP16 en safetensors) con codigo propio (`model.py`) que permite estudiar enrutamiento MoE, atencion global frente a local y entrenamiento de modelos arabes de bajo coste. No cuenta con benchmarks publicados y el autor reporta una perdida aproximada de 2 a 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Experts disperso y atencion multi-escala (sliding window + global) |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones por token (1 experto compartido + top-2 de 6 expertos enrutados por capa) |
| Longitud de contexto | 2048 tokens entrenados; 8192 configurados como maximo (no entrenado mas alla de 2048) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16; no se documentan versiones cuantizadas) |
| Idiomas soportados | Arabe (ar) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16) |

Datos adicionales de arquitectura: 12 capas, hidden size 512, 8 cabezas de consulta y 2 de clave-valor (GQA), vocabulario de 48.000 tokens, RMSNorm con pre-norm, embeddings posicionales rotatorios (theta 500.000), embeddings de entrada y salida compartidos y sin terminos de sesgo en las capas lineales. Distribucion de parametros: expertos 66.060.288, embeddings (compartidos) 24.576.000, atencion 7.864.320, routers 36.864, normalizacion 12.800.

## Arquitectura y entrenamiento

El modelo es un transformer causal con atencion multi-escala. Las capas locales aplican una ventana deslizante de 4096 tokens, mientras que las capas 3, 7 y 11 (empezando a contar desde 0) usan atencion global; como las secuencias de entrenamiento fueron de 2048 tokens, esta por debajo de la ventana local, el comportamiento de la atencion mas alla de 2048 tokens no ha sido entrenado. Cada bloque MoE contiene un experto compartido siempre activo y 6 expertos enrutados, de los que se activan los top-2 por token, con bloques SwiGLU de tamano intermedio 512 y una perdida auxiliar de equilibrio de carga con coeficiente 0,01.

El entrenamiento se realizo con AdamW (betas 0,9 y 0,95), tasa de aprendizaje pico 6e-4, calentamiento de 200 pasos seguido de decaimiento coseno hasta el 10 % del pico, weight decay 0,1, clipping de gradiente 1,0, 131.072 tokens por paso de optimizador y aproximadamente 4.769 pasos planificados, con precision mixta (bfloat16 o float16) y semilla de inicializacion 1234. El objetivo era de 625 millones de tokens. El procesado de datos toma el texto de cada registro (uniendo campos como instruction y answer con saltos de linea), tokeniza cada documento anadiendole `</s>` y empaqueta en secuencias de longitud fija. No se documentan fases de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva en arabe mediante decodificacion por muestreo (el ejemplo de la model card usa temperatura 0,8 con softmax y multinomial).
- Modelo base preentrenado: no dispone de modo de razonamiento, modo de pensamiento ni etiquetas think.
- Capacidad multilingue limitada: entrenado exclusivamente para arabe, con resultados debiles fuera de ese idioma.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de uso agentico o razonamiento multi-paso.
- Sin capacidades de vision, audio ni multimodalidad.
- Sin ajuste por instrucciones: puede no seguir ordenes ni formatos solicitados.

## Casos de uso

- Investigacion sobre MoE pequenos: estudiar el comportamiento de enrutamiento top-2 con experto compartido, la perdida auxiliar de equilibrio y el impacto de la atencion global en capas concretas sobre un modelo de menos de 100 millones de parametros.
- Experimentacion educativa con tokenizadores y modelos arabes: usar el modelo junto al MSSE-Tokenizer para analizar la fragmentacion de texto arabe con un vocabulario de 48.000 tokens.
- Punto de partida para fine-tuning: inicializar un modelo arabe de bajo coste y ajustarlo a tareas concretas (clasificacion de texto, generacion de titulares o completado de frases) siempre que se respete la licencia CC-BY-4.0.
- Estudio de atencion multi-escala: comparar el efecto de las capas globales (3, 7 y 11) frente a las locales con ventana de 4096 tokens en tareas de modelado de lenguaje, dado que el codigo propio (`model.py`) permite modificar la configuracion.
- Generacion de texto exploratoria en arabe para prototipos de investigacion, evaluando cualitativamente la coherencia y la repetitividad de las salidas con la perdida reportada de 2 a 3.
- Benchmarking de implementaciones: servir el modelo con scripts propios en PyTorch para medir latencia y throughput de inferencia de un MoE de 98,5 millones de parametros en GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta unicamente una perdida aproximada de 2 a 3 y advierte de que la perdida por si sola no indica la utilidad ni la exactitud de las salidas.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos FP16 y 98,55 millones de parametros, el peso ocupa aproximadamente 0,2 GB; sumando estados de activacion y KV cache, cabe holgadamente en cualquier GPU con 2 GB o mas de VRAM.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien funciona en CPU para pruebas.
- Cabe en GPU de consumo: si, en practicamente todas las GPU actuales, dado el tamano reducido del modelo (repositorio de 0,2 GB).
- Opciones de despliegue: no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI; el modelo requiere su propio codigo (`model.py`) y no carga con `AutoModelForCausalLM`. La inferencia se realiza con PyTorch, safetensors, tokenizers y huggingface_hub.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

Los modelos de la familia MSSE son las alternativas directas, pero la model card no incluye resultados comparativos de rendimiento.

| Modelo | Categoria | Parametros totales | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ALIF Arabic 02 100M (MSSE-100M-Arabic-2) | Arabe | 98.550.272 | 2048 entrenados (8192 configurados) | 625M tokens objetivo | CC-BY-4.0 | Publico en Hugging Face |
| MSSE-100M-Urdu-1 a 8 | Urdu | Aproximadamente 100M (no detallado por version) | No disponible | 625M tokens objetivo | No disponible en la informacion | Publicos en Hugging Face |
| Otras alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo base pequeno: puede generar texto falso, repetitivo o incoherente; el autor indica que la perdida de 2 a 3 no garantiza exactitud.
- No esta ajustado por instrucciones: puede ignorar ordenes, formatos y restricciones explicitas.
- Puede reproducir sesgos, errores o contenido ofensivo presente en los datos de entrenamiento (MSSE-Dataset-Arabic).
- Entrenado para una unica categoria (arabe): se esperan resultados debiles fuera de ese idioma.
- Contexto efectivo limitado a 2048 tokens: aunque la configuracion admite 8192, el modelo no fue entrenado mas alla de 2048, y la ventana local de 4096 nunca se supero en entrenamiento.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero las peticiones de uso responsable del autor (no usar para ataques, malware, fraude, acoso, invasion de privacidad o desinformacion) no anaden condiciones a la licencia; sigue aplicando la legislacion vigente.
- Fuera de alcance segun el autor: decisiones medicas, legales, financieras o de seguridad y cualquier uso donde un error pueda causar dano.
- Requiere codigo propio (`model.py`): no es compatible con `AutoModelForCausalLM`, lo que complica la integracion en frameworks estandar de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-arabic-02-100m
- Tokenizador MSSE-Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset MSSE-Dataset-Arabic: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Arabic
- Familia MSSE-100M-Urdu-1: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- Familia MSSE-100M-Urdu-2: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-2
- Familia MSSE-100M-Urdu-3: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-3
- Familia MSSE-100M-Urdu-4: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-4
- Familia MSSE-100M-Urdu-5: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-5
- Familia MSSE-100M-Urdu-6: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-6
- Familia MSSE-100M-Urdu-7: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-7
- Familia MSSE-100M-Urdu-8: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-8
- Paper, blog y demo: no disponibles en la informacion proporcionada.
