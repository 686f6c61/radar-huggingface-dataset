# Mateenkhan1122/alif-arabic-04-100m

## Resumen

MSSE-100M-Arabic-4 es un modelo de generacion de texto en arabe desarrollado por Abdul Mateen, integrado en la familia MSSE (Multi-scale Sparse Expert) y entrenado desde cero. Se trata de un modelo base de tipo causal language model con arquitectura de mezcla de expertos dispersa (sparse MoE), entrenado sobre unos 625 millones de tokens y orientado a investigacion y experimentacion con modelos MoE pequenos.

Con 98,6 millones de parametros totales y aproximadamente 61 millones activos por token, el modelo combina atencion de multiples escalas (ventanas locales de 4096 tokens con capas globales en las posiciones 3, 7 y 11) y atencion con consultas agrupadas (GQA). Incluye un tokenizador propio de 48.000 entradas y emplea embeddings de entrada y salida compartidos.

Es relevante como ejemplo educativo de construccion de un modelo MoE en un idioma de bajos recursos y como punto de partida para fine-tuning. Al ser un modelo base sin ajuste por instrucciones ni alineacion de seguridad, sus capacidades de seguimiento de instrucciones son limitadas y no se recomienda su uso directo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de mezcla de expertos dispersa (MoE) con atencion de multiples escalas |
| Parametros totales | 98.550.272 |
| Parametros activos | ~61 millones por token |
| Longitud de contexto | 2048 tokens entrenados; maximo configurado 8192 (no entrenado mas alla de 2048) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | Arabe (ar) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16) |

Detalle de parametros por componente:

| Componente | Parametros |
|---|---|
| Expertos (todas las capas) | 66.060.288 |
| Embedding de tokens (compartido) | 24.576.000 |
| Atencion | 7.864.320 |
| Routers | 36.864 |
| Normalizacion | 12.800 |
| Total | 98.550.272 |

## Arquitectura y entrenamiento

La arquitectura tiene 12 capas con tamano oculto de 512, 8 cabezas de consulta y 2 cabezas de clave-valor (atencion con consultas agrupadas). Las capas locales usan una ventana deslizante de 4096 tokens, mientras que las capas 3, 7 y 11 emplean atencion global. Cada capa incorpora un experto compartido que se ejecuta siempre y 6 expertos enrutados, de los que se usan los 2 de mayor puntuacion por token. El bloque de experto usa SwiGLU con tamano intermedio de 512 y una perdida auxiliar de equilibrado de carga con coeficiente 0.01. Aplica RMSNorm (pre-norm), embeddings posicionales rotatorios (theta 500.000), embeddings de entrada y salida compartidos y ninguna capa lineal con sesgo.

El entrenamiento se realizo con AdamW (betas 0.9, 0.95), pico de tasa de aprendizaje de 6e-4, 200 pasos de calentamiento seguidos de decaimiento coseno hasta el 10% del pico, decaimiento de pesos de 0.1, recorte de gradiente de 1.0, 131.072 tokens por paso, aproximadamente 4.769 pasos planificados y precision mixta (bfloat16 o float16) con semilla de inicializacion 1234. El objetivo de tokens de entrenamiento es de 625 millones. Los datos provienen del dataset MSSE-Dataset-Arabic; cada documento se tokeniza y termina con `</s>`, empaquetado en secuencias de longitud fija. No hay ajuste por instrucciones ni alineacion de seguridad.

## Capacidades

- Generacion de texto autoregresiva en arabe.
- Modelo base de investigacion: no esta ajustado para instrucciones, por lo que el seguimiento de consignas no es fiable.
- Capacidades de razonamiento y generacion de codigo: limitadas y no verificadas (modelo pequeno de 98M).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo arabe; fuera del arabe el rendimiento es debil.
- Capacidad especial: arquitectura MoE dispersa con atencion de multiples escalas; sin modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Investigacion sobre modelos MoE pequenos: sirve como sujeto de estudio para analizar el comportamiento de enrutadores, expertos compartidos y equilibrio de carga en un modelo de ~100M de parametros.
- Experimentacion educativa: permite reproducir y comprender un pipeline de entrenamiento desde cero (tokenizacion, empaquetado de secuencias, precision mixta) en un idioma de bajos recursos.
- Punto de partida para fine-tuning: al ser un modelo base con licencia CC-BY-4.0, puede adaptarse a tareas especificas del arabe como clasificacion o generacion acotada tras un ajuste supervisado.
- Prototipado de completado de texto en arabe: integrable en scripts que generan continuaciones de un texto dado para pruebas de concepto.
- Analisis comparativo de atencion multi-escala: permite evaluar el impacto de combinar ventanas locales y capas globales frente a atencion completamente global.
- Generacion de datos sinteticos de bajo coste: puede usarse en pipelines experimentales para explorar datos de entrenamiento o aumento de corpus, siempre con revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor informa de una perdida aproximada de 2 a 3, una cifra orientativa que no demuestra utilidad ni precision de las salidas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,2 GB de pesos (98,6M parametros) mas memoria para activaciones, KV-cache y contexto; cabe sobradamente en GPUs de consumo y puede ejecutarse incluso en CPU.
- GPUs recomendadas: cualquier GPU de consumo (por ejemplo RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en plataformas modestas o en CPU.
- Opciones de despliegue: el modelo usa su propio codigo (`model.py`) y no es compatible con `AutoModelForCausalLM`; la carga se hace con `safetensors.torch.load_file` y el tokenizador con la libreria `tokenizers`. No se indica integracion directa con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MSSE-100M-Arabic-4 | 98,6M (MoE) | 2048 entrenados / 8192 configurado | CC-BY-4.0 | Hugging Face |
| MSSE-100M-Urdu-1 a 8 | ~100M (misma familia) | no disponible | no disponible | Hugging Face |
| Otros modelos arabe de ~100M comparables | no disponible | no disponible | no disponible | no disponible |

La familia MSSE-100M-Urdu comparte arquitectura y objetivos de entrenamiento (625M tokens objetivo). No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base pequeno (98,6M parametros): puede producir texto falso, repetitivo o incoherente.
- No esta ajustado por instrucciones; puede no seguir consignas del usuario.
- Puede reflejar sesgos, errores o contenido ofensivo presentes en los datos de entrenamiento.
- Entrenado solo en arabe; el rendimiento fuera del arabe es debil.
- Contexto efectivo limitado a 2048 tokens (aunque el maximo configurado sea 8192, no se entreno mas alla de 2048).
- Sin alineacion de seguridad: no adecuado para decisiones medicas, legales, financieras o de seguridad.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; no se anaden condiciones en las recomendaciones de uso responsable del autor mas alla de la legislacion aplicable.
- Requiere codigo propio (`model.py`) para cargar el modelo; no funciona con `AutoModelForCausalLM`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-arabic-04-100m
- Tokenizador: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset Arabic: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Arabic
- Familia MSSE-100M-Urdu-1: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- Familia MSSE-100M-Urdu-8: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-8
