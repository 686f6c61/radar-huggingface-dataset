# Mateenkhan1122/alif-urdu-08-100m

## Resumen

MSSE-100M-Urdu-8 es un modelo de generacion de texto en urdu de la familia MSSE (Multi-scale Sparse Expert), un modelo de mezcla de expertos (MoE) disperso de aproximadamente 98,6 millones de parametros totales con unos 61 millones activos por token. Lo desarrolla Abdul Mateen (usuario Mateenkhan1122 en Hugging Face) y esta entrenado desde cero, sin modelo base de partida, sobre el dataset MSSE-Dataset-Urdu con un objetivo de 625 millones de tokens de entrenamiento.

Se trata de un modelo base preentrenado: no ha pasado por fases de ajuste por instrucciones ni de alineamiento de seguridad. Su relevancia es fundamentalmente de investigacion y educativa, ya que se publica como una pieza pequena y reproducible (12 capas, dimension oculta 512, vocabulario de 48.000 tokens) con atencion de contexto multiescala: ventana deslizante local de 4096 tokens y atencion global en las capas 3, 7 y 11. La longitud de contexto configurada es de 8192 tokens, aunque el entrenamiento solo cubrio secuencias de 2048.

El modelo se distribuye en safetensors FP16 con una licencia permisiva CC-BY-4.0, pero requiere cargar su propio codigo (`model.py`) porque no es compatible con `AutoModelForCausalLM`. Sus pesos ocupan aproximadamente 0,2 GB, por lo que se puede ejecutar en CPU o en GPU de consumo con muy pocos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE disperso y atencion multiescala (sliding window de 4096 tokens en capas locales + atencion global en capas 3, 7 y 11) |
| Parametros totales | 98.550.272 |
| Parametros activos | aproximadamente 61 millones por token |
| Longitud de contexto | 2048 tokens entrenados; 8192 configurados |
| Tipos de cuantizacion | no disponible (solo se publican pesos FP16) |
| Idiomas soportados | urdu (ur), unica categoria de entrenamiento |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (FP16) |

Detalle de parametros por componente declarado en la model card:

| Componente | Parametros |
|---|---|
| Expertos (todas las capas) | 66.060.288 |
| Embeddings de tokens (tied) | 24.576.000 |
| Atencion | 7.864.320 |
| Routers | 36.864 |
| Normalizacion | 12.800 |
| Total | 98.550.272 |

## Arquitectura y entrenamiento

El modelo tiene 12 capas, dimension oculta 512, atencion con 8 cabezas de consulta y 2 cabezas clave-valor (grouped-query attention). Cada capa combina un experto compartido que se ejecuta siempre con 6 expertos enrutados, de los que se activan los 2 mejores por token; los bloques de experto usan SwiGLU con tamano intermedio 512. El enrutador se regulariza con una perdida auxiliar de balanceo de carga de coeficiente 0.01. Ademas, emplea RMSNorm pre-norm, rotary position embeddings con theta 500.000, embeddings de entrada y salida atados y capas lineales sin terminos de sesgo. El vocabulario es de 48.000 tokens y el tokenizador es MSSE-Tokenizer.

El entrenamiento objetivo es de 625 millones de tokens con AdamW (betas 0,9 y 0,95), tasa de aprendizaje maxima 6e-4, warmup de 200 pasos y decaimiento coseno hasta el 10% del pico, weight decay 0,1 y clipping de gradiente 1,0. Cada paso de optimizador procesa 131.072 tokens, con aproximadamente 4.769 pasos planificados y precision mixta (bfloat16 o float16). La semilla de inicializacion es 1234 y es la misma en toda la familia. Los datos se construyen tomando el texto de cada registro del dataset (los campos linea como instruccion y respuesta se unen con saltos de linea), se tokenizan, se terminan con el token `</s>` y se empaquetan en secuencias de longitud fija. No se indica que haya habido RLHF, DPO ni etapas de ajuste fino con instrucciones.

## Capacidades

- Generacion de texto en urdu (modelo causal base) mediante completado de prefijos.
- Modelado de lenguaje autonimo y prediccion del siguiente token.
- Atencion multiescala con contexto local de hasta 4096 tokens y capas globales que amplian la vista.
- Mezcla de expertos dispersa que reduce la computacion efectiva: unos 61 millones de parametros activos por token frente a 98,5 millones totales.
- Encodaje y decodificacion con un vocabulario de 48.000 tokens propio.
- No tiene instruccion tuning, por lo que no conviene asumir seguimiento de instrucciones fiable.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles mas alla del urdu.
- Modo de razonamiento (thinking) ni vision ni audio: no disponible.

## Casos de uso

- Investigacion sobre modelos MoE pequenos: permite estudiar el enrutamiento de expertos, el balanceo de carga y la atencion multiescala con un modelo de 98,5 millones de parametros entrenable y ejecutable en recursos modestos.
- Experimentos educativos de tokenizacion y entrenamiento de LM: la familia incluye checkpoints equivalentes (MSSE-100M-Urdu-1 a -8) con la misma semilla inicial, lo que facilita comparar configuraciones de entrenamiento e hiperparametros.
- Punto de partida para preentrenamiento continuo o ajuste fino en urdu: al ser base y con licencia CC-BY-4.0, se puede continuar el preentrenamiento sobre corpus urdu adicionales (siempre proximamente mas datos) o adaptarlo a tareas especificas.
- Generacion de borradores de texto en urdu en entornos de bajo coste: con 0,2 GB en FP16, el modelo puede servir para pruebas de completado de frases y evaluacion de calidad de datos linguisticos.
- Estudio de decodificacion y parametros de muestreo: el ejemplo de la model card usa temperatura 0,8 y corte por el token `</s>`, util para comparar estrategias de generacion con un modelo pequeno.
- Docencia e investigacion reproducibilidad: el pipeline completo (tokenizador, codigo `model.py`, pesos safetensors, dataset descrito) permite reproducir el entrenamiento en una unica GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una perdida aproximada de 2 a 3 del autor y advierte de que no se publican resultados por separado. La perdida aislada no informa sobre la utilidad o exactitud de las salidas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB con los pesos FP16 publicados (unos 98,5 millones de parametros); el modelo cabe ampliamente en cualquier GPU de consumo y puede ejecutarse en CPU.
- GPU recomendadas: no se requieren capacidades de datacenter; cualquier GPU con al menos 1 GB libre basta. Para experimentos de mayor escala por lotes, una GPU de consumo como la gama RTX puede aprovecharse, pero no hay datos de rendimiento especificos publicados.
- Cabe en GPU de consumo: si, en practicamente cualquier tarjeta actual (GTX, RTX, e incluso integradas) y en CPU.
- Opciones de despliegue: no es compatible con `AutoModelForCausalLM`; se debe usar su codigo propio `model.py` con las clases `ALIF` y `Cfg`, cargando pesos con `safetensors.torch.load_file`. No consta soporte nativo de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Benchmarks |
|---|---|---|---|---|---|
| MSSE-100M-Urdu-8 (este modelo) | 98,55 M totales, ~61 M activos | 2048 entrenados, 8192 configurados | CC-BY-4.0 | Hugging Face, 0 descargas | no disponible |
| MSSE-100M-Urdu-1 a -7 (familia MSSE) | ~98,5 M totales (misma configuracion) | igual | CC-BY-4.0 | Hugging Face | no disponible |
| Otros modelos urdu de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se ha identificado en la informacion proporcionada un modelo comparable de terceros en urdu del mismo tamano; la comparacion natural es con los otros checkpoints de la familia MSSE, que comparten arquitectura, tokenizador, dataset y semilla, y difieren en la configuracion de entrenamiento de cada release.

## Limitaciones y advertencias

- Es un modelo base pequeno: puede producir texto falso, repetitivo o incoherente.
- Puede no seguir instrucciones, al no haber pasado por ajuste por instrucciones ni alineamiento.
- Puede reflejar sesgos, errores y contenido ofensivo presentes en los datos de entrenamiento.
- Entrenado solo en urdu; se esperan resultados debiles fuera de ese idioma.
- La ventana configurada de 8192 tokens no se ha entrenado mas alla de 2048, por lo que la prediccion a longitudes mayores no esta garantizada.
- La perdida reportada de 2 a 3 es una cifra aproximada del autor y no equivale a calidad util.
- Licencia CC-BY-4.0: exige atribucion y permite uso comercial y derivados con la misma licencia y condiciones; no hay restricciones adicionales en la licencia, pero el autor pide no usarlo para ataques, malware, fraude, acoso, invasion de la privacidad o desinformacion.
- Fuera de alcance: decisiones medicas, legales, financieras o de seguridad y cualquier uso donde un error pueda causar dano.
- Requiere codigo propio (`model.py`) y tokenizador MSSE-Tokenizer; no es compatible con el cargador generico de Transformers.
- El modelo se publica con muy poca adopcion (0 descargas, 0 likes), por lo que no hay comunidad que haya validado su comportamiento en produccion.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Mateenkhan1122/alif-urdu-08-100m
- Tokenizador: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Urdu
- Familia MSSE-100M-Urdu-1: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- Familia MSSE-100M-Urdu-2: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-2
- Familia MSSE-100M-Urdu-3: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-3
- Familia MSSE-100M-Urdu-4: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-4
- Familia MSSE-100M-Urdu-5: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-5
- Familia MSSE-100M-Urdu-6: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-6
- Familia MSSE-100M-Urdu-7: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-7
