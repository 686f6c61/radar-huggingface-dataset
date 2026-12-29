# Mateenkhan1122/alif-urdu-08-100m

## Resumen
MSSE-100M-Urdu-8 es un modelo de generacion de texto en urdu perteneciente a la familia MSSE (Multi-scale Sparse Expert), desarrollado desde cero por Abdul Mateen (publicado en Hugging Face bajo la cuenta Mateenkhan1122). Se trata de un modelo base causal de tipo Mixture-of-Experts con unos 98,55 millones de parametros totales (aproximadamente 61 millones activos por token) y un vocabulario de 48.000 tokens.

El modelo resuelve la generacion de texto en urdu en un rango de parametros muy reducido, lo que permite entrenarlo y ejecutarlo en recursos modestos. Su interes practico esta en servir como base de investigacion para arquitecturas MoE dispersas de escala pequena y como punto de partida para ajuste fino posterior, no como sistema listo para produccion.

Es relevante ahora por su reciente publicacion (diciembre de 2026) y por formar parte de una familia de ocho variantes (MSSE-100M-Urdu-1 a -8) entrenadas con la misma configuracion sobre un objetivo de 625 millones de tokens y un dataset especifico (MSSE-Dataset-Urdu).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Mixture-of-Experts disperso (12 capas, hidden size 512), atencion con 8 cabezas Q y 2 KV (GQA), SwiGLU en expertos, RMSNorm pre-norm, RoPE (theta 500.000), embeddings de entrada y salida compartidos |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones por token |
| Longitud de contexto | Entrenado a 2048 tokens; maximo configurado 8192 (ventana local 4096, capas globales 3, 7 y 11) |
| Tipos de cuantizacion | No disponible el listado oficial; los pesos se publican en FP16 safetensors |
| Idiomas soportados | Urdu (ur) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16) |

Desglose de parametros por componente segun la model card: expertos 66.060.288, embeddings de tokens (compartidos) 24.576.000, atencion 7.864.320, routers 36.864 y normalizacion 12.800.

## Arquitectura y entrenamiento
El modelo usa un transformer causal con atencion de contexto multiescala: las capas locales emplean una ventana deslizante de 4096 tokens y las capas 3, 7 y 11 (contando desde 0) aplican atencion global. Cada capa contiene un experto compartido siempre activo y 6 expertos enrutados, de los cuales se seleccionan los 2 mejores por token mediante un router con perdida auxiliar de equilibrar carga (coeficiente 0.01). El bloque de experto usa SwiGLU con tamano intermedio 512, sin terminos de sesgo en las capas lineales.

El entrenamiento se realizo desde cero (sin modelo base) con AdamW (betas 0.9 y 0.95), tasa de aprendizaje maxima de 6e-4, calentamiento de 200 pasos y decaimiento coseno hasta el 10% del pico, weight decay 0.1 y clipping de gradiente 1.0. Se procesaron 131.072 tokens por paso de optimizador durante unos 4.769 pasos planificados, en precision mixta (bfloat16 o float16), con semilla de inicializacion 1234 compartida por toda la familia. El preprocesado toma el texto de cada registro del dataset, une campos como instruccion y respuesta con saltos de linea, anade el token de fin `</s>` y empaqueta las secuencias a longitud fija. No hay informacion sobre etapas de RLHF ni DPO; el autor indica que es un modelo base sin ajuste por instrucciones ni alineamiento de seguridad.

## Capacidades
- Generacion de texto autoregresiva en urdu (modelo base causal).
- No es un modelo ajustado por instrucciones: no se garantiza seguimiento de instrucciones.
- No soporta tool calling ni function calling documentados.
- No hay modo de razonamiento explicito (sin etiquetas think) ni capacidades de vision o audio.
- Capacidades multilingues limitadas al urdu.
- Uso de contexto efectivo de 2048 tokens; la configuracion admite hasta 8192 pero no se entreno mas alla de 2048.

## Casos de uso
- Investigacion sobre Mixture-of-Experts pequenos: el modelo permite estudiar el comportamiento de enrutadores, balanceo de carga y eficacia de expertos compartidos en un presupuesto de ~99M de parametros totales y ~61M activos.
- Educacion y experimentacion: sirve para reproducir el pipeline de entrenamiento (tokenizer propio, empaquetado de secuencias, precision mixta) con la semilla y los hiperparametros publicados.
- Punto de partida para ajuste fino en urdu: puede continuarse su entrenamiento o adaptarse a tareas especificas (clasificacion de texto, generacion de titulares) con presupuestos reducidos.
- Generacion de texto de baja latencia en CPU o GPU consumer: por su tamano, permite experimentar con decodificacion autoregresiva en entornos sin GPU dedicada.
- Estudio de comportamiento de atencion multiescala: la combinacion de capas locales (ventana 4096) y globales (3, 7 y 11) permite comparar estrategias de contexto en un modelo manejable.
- Banco de pruebas para cuantizacion: al publicarse en FP16 safetensors, sirve para medir perdida de calidad al cuantizar en modelos de este rango de parametros.
- Prototipado de tokenizadores: el uso del tokenizer MSSE-Tokenizer (48.000 tokens) permite validar flujos de tokenizacion en urdu.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica una perdida aproximada de 2 a 3 (cifra del autor) y advierte de que la perdida por si sola no refleja la utilidad o exactitud de la salida del modelo.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: aproximadamente 0,2 GB para los pesos (98,55M x 2 bytes); con activaciones y cache KV el consumo real es mayor pero sigue siendo muy reducido.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el modelo cabe comodamente en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: la model card indica que se usa el codigo propio `model.py` con `safetensors` y `tokenizers`; `AutoModelForCausalLM` no carga el modelo, por lo que no se ha documentado compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de comparativas con modelos de la misma categoria en la informacion proporcionada. Como referencia de la propia familia se listan las ocho variantes entrenadas con los mismos objetivos:

| Modelo | Categoria | Tokens de entrenamiento (objetivo) |
|---|---|---|
| MSSE-100M-Urdu-1 | Urdu | 625M |
| MSSE-100M-Urdu-2 | Urdu | 625M |
| MSSE-100M-Urdu-3 | Urdu | 625M |
| MSSE-100M-Urdu-4 | Urdu | 625M |
| MSSE-100M-Urdu-5 | Urdu | 625M |
| MSSE-100M-Urdu-6 | Urdu | 625M |
| MSSE-100M-Urdu-7 | Urdu | 625M |
| MSSE-100M-Urdu-8 | Urdu | 625M |

Sobre alternativas externas de tipo MoE pequenos o modelos urdu de tamano similar: no disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo base pequeno: puede producir texto falso, repetitivo o incoherente.
- No esta ajustado por instrucciones y puede no seguir ordenes.
- Puede reflejar sesgos, errores o contenido ofensivo presente en los datos de entrenamiento.
- Entrenado solo para urdu; se esperan resultados debiles fuera de ese idioma.
- Contexto efectivo limitado a 2048 tokens pese a permitir hasta 8192 en configuracion.
- Sin alineamiento de seguridad: no deberia usarse en decisiones medicas, legales, financieras ni de seguridad, ni en escenarios donde un error pueda causar dano.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero debe revisarse el cumplimiento de los terminos de atribucion antes de distribuir derivados.
- Requiere codigo propio (`model.py`): no es compatible con frontales estandar como `AutoModelForCausalLM`, lo que anade friccion en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-urdu-08-100m
- Modelo (cuenta del autor): https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-8
- Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Urdu
- Variantes de la familia: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1, -2, -3, -4, -5, -6, -7
