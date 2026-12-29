# Mateenkhan1122/alif-arabic-07-100m

## Resumen

MSSE-100M-Arabic-7 es un modelo de generacion de texto en arabe de la familia MSSE (Multi-scale Sparse Expert), desarrollado desde cero por Abdul Mateen. Se trata de un modelo base causal de tipo Mixture-of-Experts con 98.550.272 parametros totales y aproximadamente 61 millones activos por token, entrenado sobre unos 625 millones de tokens objetivo y con una longitud de secuencia de entrenamiento de 2048 tokens.

Es relevante como caso de estudio de arquitecturas MoE dispersas de escala pequena (menos de 100 M de parametros) con atencion multi-escala: ventana deslizante local de 4096 tokens en la mayoria de capas y atencion global en las capas 3, 7 y 11. Al ser un modelo preentrenado sin ajuste instruccional ni alineacion de seguridad, su interes es principalmente de investigacion, educacion y como punto de partida para fine-tuning en arabe.

El repositorio ocupa 0,2 GB, publica pesos en FP16 safetensors y requiere su propio codigo (`model.py`) en lugar de `AutoModelForCausalLM`. Cuenta con 142 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE dispersa, atencion de grupo de consulta (GQA) y atencion multi-escala (sliding window + global) |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones por token |
| Longitud de contexto | 2048 tokens entrenados; maximo configurado 8192 (no entrenado mas alla de 2048) |
| Tipos de cuantizacion | No disponible (solo se publican pesos FP16 safetensors) |
| Idiomas soportados | Arabe (ar) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16) |

Detalle de componentes del modelo:

| Componente | Parametros |
|---|---|
| Expertos (todas las capas) | 66.060.288 |
| Embedding de tokens (compartido) | 24.576.000 |
| Atencion | 7.864.320 |
| Routers | 36.864 |
| Normalizacion | 12.800 |
| Total | 98.550.272 |

## Arquitectura y entrenamiento

El modelo tiene 12 capas y dimension oculta 512, con 8 cabezas de consulta y 2 cabezas clave-valor (GQA). Cada capa incorpora un experto compartido que siempre se ejecuta y 6 expertos enrutados de los que se seleccionan los 2 mejores por token; el bloque de experto usa SwiGLU con tamano intermedio 512. La atencion combina capas locales con ventana deslizante de 4096 tokens y capas globales en los indices 3, 7 y 11 (contando desde 0). Se usa RMSNorm pre-norm, embeddings posicionales rotatorios con theta 500.000, embeddings de entrada y salida compartidos (tied) y capas lineales sin terminos de sesgo. El router emplea una perdida auxiliar de equilibrado de carga con coeficiente 0,01.

El entrenamiento usa AdamW con betas (0,9, 0,95), tasa de aprendizaje maxima 6e-4, 200 pasos de calentamiento seguidos de decaimiento coseno hasta el 10 % del pico, weight decay 0,1, recorte de gradiente 1,0 y 131.072 tokens por paso de optimizador, con unas 4769 iteraciones planificadas en precision mixta (bfloat16 o float16) y semilla de inicializacion 1234. El pipeline de datos extrae el texto de cada registro, concatena campos como instruccion y respuesta con saltos de linea, tokeniza cada documento, lo termina con el token `</s>` y empaqueta las secuencias a longitud fija. El vocabulario es de 48.000 tokens mediante el tokenizador MSSE-Tokenizer. No hay etapa de ajuste instruccional, RLHF ni DPO.

## Capacidades

- Generacion de texto causal en arabe como modelo base preentrenado.
- Razonamiento y continuacion de texto no instruccional (no es un modelo de chat).
- Vocabulario de 48.000 tokens optimizado para arabe.
- Atencion multi-escala con ventana local de 4096 tokens y capas globales, aunque el entrenamiento se limita a 2048 tokens.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (sin ajuste instruccional).
- Capacidades multilingues: limitadas al arabe; se espera un rendimiento debil fuera de ese idioma.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre MoE dispersas pequenas: sirve para estudiar el comportamiento de routers con 1 experto compartido y top-2 de 6 expertos en un modelo de 98,5 M de parametros, comparando perdidas y estabilidad del enrutado.
- Educacion en entrenamiento de LLM: su codigo propio (`model.py`) y su pipeline de datos documentado permiten reproducir desde cero un modelo causal con GQA, RoPE y MoE en un unico repositorio de 0,2 GB.
- Punto de partida para fine-tuning en arabe: al ser un modelo base con licencia CC-BY-4.0, puede ajustarse con datos propios para tareas concretas (clasificacion de texto, generacion de resumenes o completado de frases) antes de evaluar su calidad.
- Experimentos de completado de texto en arabe: generar continuaciones a partir de prefijos con muestreo por temperatura (el ejemplo de la model card usa temperatura 0,8) para evaluar coherencia y repeticion.
- Comparativas de familias de modelos: forma parte de una familia MSSE-100M (versiones en urdu y arabe) que permite comparar el mismo presupuesto de 625 M de tokens entre idiomas.
- Prototipado de decodificacion y evaluacion: util para probar tecnicas de muestreo, ventanas de contexto y cuantizacion en un modelo lo suficientemente pequeno para ejecutarse en CPU o en una GPU de gama baja con fines de ensenanza.
- Generacion de corpus sinteticos de bajo coste en arabe para filtrado posterior: dado su tamano, puede ejecutarse en grandes lotes, siempre que la salida se revise antes de usarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica cifra de evaluacion reportada por el autor es una perdida aproximada de 2 a 3, sin comparacion con otros modelos. El propio autor advierte que la perdida por si sola no indica la utilidad ni la exactitud de la salida.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: alrededor de 0,2 GB para los pesos (98,55 M de parametros a 2 bytes), mas la memoria de activaciones y la cache KV para secuencias de hasta 2048 tokens.
- En cuantizacion de 8 bits o 4 bits, la huella de pesos se reduciria a aproximadamente 100 MB o 50 MB, aunque no hay ficheros GGUF ni cuantizados publicados en el repositorio.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; tambien puede ejecutarse en CPU para inferencia interactiva.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: el modelo usa codigo propio (`model.py`) con `safetensors` y `tokenizers`, por lo que `AutoModelForCausalLM`, vLLM, llama.cpp, Ollama y TGI no lo cargan de forma nativa; el despliegue requiere adaptar el codigo del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MSSE-100M-Arabic-7 | 98,55 M totales (~61 M activos) | 2048 entrenados, 8192 configurados | MoE causal, arabe | CC-BY-4.0 | Hugging Face |
| MSSE-100M-Urdu-1 a MSSE-100M-Urdu-8 | ~100 M (misma familia) | 2048 entrenados | MoE causal, urdu | No disponible en la informacion | Hugging Face |
| Otras alternativas de tamano comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada es interna a la familia MSSE-100M: las versiones en urdu (de 1 a 8) comparten arquitectura, presupuesto de 625 M de tokens y semilla de inicializacion 1234, diferenciandose por el idioma y los datos. No se dispone de datos de benchmarks que permitan comparar con otros modelos de ~100 M de parametros.

## Limitaciones y advertencias

- Es un modelo base muy pequeno: puede producir texto falso, repetitivo o incoherente.
- No sigue instrucciones al no haber recibido ajuste instruccional ni alineacion.
- Puede reflejar sesgos, errores o contenido ofensivo presente en los datos de entrenamiento.
- Entrenado solo en arabe; el rendimiento fuera de ese idioma sera debil.
- La ventana configurada de 8192 tokens no se ha entrenado: mas alla de 2048 tokens la calidad no esta garantizada.
- La perdida reportada (2-3) es aproximada y no sustituye a una evaluacion por tareas.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; las peticiones de uso responsable de la model card no anaden condiciones a la licencia.
- Fuera de alcance segun el autor: decisiones medicas, legales, financieras o de seguridad y cualquier uso donde un error pueda causar dano.
- Al requerir codigo propio, no es compatible directamente con cargadores estandar ni con ecosistemas de servido como vLLM, llama.cpp, Ollama o TGI.
- Riesgo de alucinacion elevado por el tamano y la ausencia de ajuste; cualquier salida en produccion debe revisarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-arabic-07-100m
- Tokenizador MSSE-Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset MSSE-Dataset-Arabic: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Arabic
- MSSE-100M-Urdu-1: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- MSSE-100M-Urdu-2: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-2
- MSSE-100M-Urdu-3: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-3
- MSSE-100M-Urdu-4: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-4
- MSSE-100M-Urdu-5: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-5
- MSSE-100M-Urdu-6: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-6
- MSSE-100M-Urdu-7: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-7
- MSSE-100M-Urdu-8: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-8 (enlace truncado en la model card original)
