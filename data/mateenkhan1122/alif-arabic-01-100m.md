# Mateenkhan1122/alif-arabic-01-100m

## Resumen

MSSE-100M-Arabic-1 es un modelo de generacion de texto en arabe de la familia MSSE (Multi-scale Sparse Expert), desarrollado desde cero por Abdul Mateen. Se trata de un modelo base preentrenado con arquitectura Mixture-of-Experts (MoE) dispersa de aproximadamente 98,55 millones de parametros totales, de los cuales unos 61 millones se activan por token. No ha pasado por fases de ajuste por instrucciones ni de alineacion de seguridad, por lo que su uso previsto es la investigacion y el punto de partida para fine-tuning.

El modelo emplea 12 capas con hidden size de 512, atencion grouped-query (8 cabezas de consulta y 2 de clave-valor) y atencion multi-escala: capas locales con ventana deslizante de 4096 tokens y capas globales en las posiciones 3, 7 y 11. El vocabulario es de 48.000 tokens, con una longitud de secuencia de entrenamiento de 2048 tokens (aunque la configuracion admite hasta 8192, no se entreno por encima de 2048). El objetivo de entrenamiento fue de 625 millones de tokens sobre el dataset MSSE-Dataset-Arabic.

Su relevancia actual es acotada pero clara: sirve como caso de estudio reproducible de un MoE disperso de ~100M entrenado desde cero para una unica lengua (arabe), con pesos liberados en safetensors FP16 y licencia CC-BY-4.0 que permite uso comercial con atribucion. No cuenta con benchmarks publicados; el unico dato de rendimiento facilitado es una perdida aproximada de 2 a 3, por lo que cualquier evaluacion seria debe realizarse por el usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Experts dispersa; atencion grouped-query y atencion multi-escala (sliding window local de 4096 tokens + capas globales) |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones por token (1 experto compartido + top-2 de 6 expertos enrutados por capa) |
| Longitud de contexto | 2048 tokens entrenados; maximo configurado 8192 (no entrenado mas alla de 2048) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | Arabe (ar) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Safetensors (FP16) |

Desglose de parametros por componente (segun la model card):

| Componente | Parametros |
|---|---|
| Expertos (todas las capas) | 66.060.288 |
| Embedding de tokens (con pesos atados a la salida) | 24.576.000 |
| Atencion | 7.864.320 |
| Routers | 36.864 |
| Normalizacion | 12.800 |
| Total | 98.550.272 |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 12 capas y hidden size 512. La atencion utiliza 8 cabezas de consulta y 2 de clave-valor (grouped-query attention). La atencion es multi-escala: las capas locales aplican una ventana deslizante de 4096 tokens, mientras que las capas 3, 7 y 11 (indexadas desde 0) usan atencion global. Dado que las secuencias de entrenamiento fueron de 2048 tokens, no se exploro el comportamiento mas alla de ese tamano durante el preentrenamiento.

Cada capa incorpora un bloque MoE con 1 experto compartido que se ejecuta siempre y 6 expertos enrutados de los que se seleccionan los top-2 por token, con un bloque de experto SwiGLU de tamano intermedio 512. El router se entrena con una perdida auxiliar de equilibrado de carga con coeficiente 0,01. El resto del bloque usa RMSNorm en modalidad pre-norm, embeddings posicionales rotatorios (rotary) con theta 500.000, pesos de entrada y salida atados y sin terminos de sesgo en las capas lineales.

El entrenamiento se realizo con AdamW (betas 0,9 y 0,95), pico de learning rate 6e-4, 200 pasos de warmup y decaimiento coseno hasta el 10 % del pico, weight decay 0,1 y clipping de gradiente en 1,0. Cada paso de optimizador procesa 131.072 tokens, con aproximadamente 4.769 pasos planificados y un objetivo de 625 millones de tokens, en precision mixta (bfloat16 o float16) y semilla de inicializacion 1234. Los datos provienen del MSSE-Dataset-Arabic: se toma el texto de cada registro, se unen campos como instruccion y respuesta con saltos de linea, se tokeniza cada documento anadiendo `</s>` al final y se empaqueta en secuencias de longitud fija. No se documenta ninguna etapa de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva en arabe, en modo base (continuacion de prompt sin formato de instrucciones).
- Modelado de lenguaje causal sobre secuencias de hasta 2048 tokens entrenados.
- Atencion global en capas concretas (3, 7 y 11), lo que permite cierto acceso a contexto lejano dentro de la ventana entrenada.
- Capacidad multilingue: no disponible; el modelo esta entrenado solo en arabe y no se documenta soporte para otros idiomas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento tipo thinking: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Investigacion sobre MoEs de juguete: el modelo permite estudiar el comportamiento de un MoE disperso de ~100M con expertos compartidos y top-2 enrutado, con pesos abiertos y entrenamiento reproducible (semilla 1234 y configuracion documentada).
- Experimentos de fine-tuning en arabe: al ser un modelo base sin alineacion, sirve como inicializacion para tareas especificas (clasificacion, generacion de resenas, resumen) con datasets en arabe, siempre respetando la licencia CC-BY-4.0.
- Educacion y docencia: util para explicar en un curso o taller como se implementa un transformer MoE con atencion grouped-query, sliding window y routers con perdida de equilibrado, cargando los pesos con el codigo propio del modelo (`model.py`).
- Estudio de tokenizacion en arabe: el tokenizador asociado MSSE-Tokenizer (vocabulario 48.000) permite analizar la fragmentacion de texto arabe y su impacto en el empaquetado de secuencias de 2048 tokens.
- Generacion de texto exploratoria en arabe: completar prompts cortos (por ejemplo, continuar frases o parrafos) en entornos de investigacion, con revision humana obligatoria por la tasa esperada de incoherencias.
- Evaluacion comparativa de arquitecturas pequenas: sirve como linea base de un MoE de ~100M frente a transformers densos del mismo orden para estudiar el compromiso entre parametros activos, coste por token y calidad aproximada (perdida ~2-3).
- Reproduccion de experimentos: la configuracion de entrenamiento y el dataset vinculado permiten reproducir el preentrenamiento a pequena escala como validacion de pipelines de entrenamiento propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica unicamente una perdida aproximada de 2 a 3 y advierte que la perdida por si sola no muestra la utilidad o precision de la salida.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: alrededor de 0,2 GB de pesos mas activaciones; el tamano del repositorio es de 0,2 GB, por lo que cabe holgadamente en cualquier GPU con mas de ~1 GB de VRAM libre.
- GPU recomendadas: cualquier GPU consumer (GTX/RTX con mas de 2 GB), integradas con soporte ROCm/CUDA o incluso CPU. No requiere A100, H100 ni RTX 4090.
- Cabida en GPU consumer: si, en practicamente todas las GPU consumer modernas.
- Opciones de despliegue: la model card proporciona carga manual con `safetensors` y el codigo propio `model.py` (no compatible con `AutoModelForCausalLM`). Con el codigo propio se puede ejecutar en PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles (el modelo decodifica token a token con `torch.multinomial` en el ejemplo de la model card, pero no se reportan mediciones).

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MSSE-100M-Arabic-1 | 98,55 M (MoE) | ~61 M | 2048 entrenados (8192 configurado) | CC-BY-4.0 | Hugging Face, codigo propio |
| MSSE-100M-Urdu-1 (misma familia) | ~100 M (MoE) | No disponible | 2048 entrenados | CC-BY-4.0 | Hugging Face |
| Otros modelos arabes de ~100M | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica alternativa directamente comparable documentada es la propia familia MSSE-100M-Urdu (repositorios MSSE-100M-Urdu-1 a -8), con la misma arquitectura y objetivo de 625 millones de tokens, pero orientada al urdu. No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con modelos similares.

## Limitaciones y advertencias

- Modelo base pequeno sin ajuste por instrucciones: puede producir texto falso, repetitivo o incoherente y no puede seguir instrucciones de forma fiable.
- Riesgo de alucinacion: al no existir alineacion ni RLHF, la generacion puede contener afirmaciones incorrectas con alta probabilidad.
- Sesgos: puede reflejar sesgos, errores o contenido ofensivo presentes en el dataset de entrenamiento; no se documentan analisis de sesgo.
- Contexto limitado: entrenado solo con secuencias de 2048 tokens; el maximo configurado de 8192 no fue entrenado y su comportamiento es incierto.
- Idioma: solo arabe; se esperan resultados debiles fuera de esa lengua.
- Licencia: CC-BY-4.0, que permite uso comercial con atribucion; sin embargo, el autor declara usos fuera de alcance (decisiones medicas, legales, financieras o de seguridad).
- Integracion: requiere el codigo propio `model.py` y el tokenizador MSSE-Tokenizer; no carga con `AutoModelForCausalLM` ni se garantiza compatibilidad con herramientas estandar.
- Sin benchmarks: no hay forma objetiva de conocer su calidad sin evaluacion propia.
- Tamano reducido (98,55 M): la capacidad de modelado linguistico y factual es limitada; no apta para aplicaciones de produccion sin validacion humana.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Mateenkhan1122/alif-arabic-01-100m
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
