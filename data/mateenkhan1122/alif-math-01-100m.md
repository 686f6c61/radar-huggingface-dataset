# Mateenkhan1122/alif-math-01-100m

## Resumen

Alif-Math-01-100m (denominado MSSE-100M-Math-1 en su model card) es un modelo de generacion de texto especializado en matematicas, desarrollado por Abdul Mateen bajo la familia MSSE (Multi-scale Sparse Expert). Se trata de un transformer causal de tipo Mixture-of-Experts (MoE) con 98.550.272 parametros totales y aproximadamente 61 millones activos por token, entrenado desde cero sin modelo base previo.

Resuelve una tarea muy concreta: la generacion de texto y continuacion de enunciados matematicos en ingles, con una ventana de entrenamiento de 2048 tokens y una configuracion maxima declarada de 8192. Es relevante por su caracter experimental: un MoE pequeño (en el entorno de 100M) publicado con pesos FP16, tokenizador propio y codigo de inferencia propio, orientado a investigacion sobre arquitecturas MoE de baja escala y como punto de partida para fine-tuning.

El modelo es unicamente una base preentrenada, sin etapa de instruction tuning ni alineamiento de seguridad, por lo que su uso se limita a entornos de investigacion, educacion y experimentacion segun su propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE disperso (SwiGLU, GQA, atencion local/global multi-escala) |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones por token |
| Longitud de contexto | 2048 tokens entrenados; maximo configurado 8192 |
| Tipos de cuantizacion | No se publican pesos cuantizados; los pesos se distribuyen en FP16 safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16) |
| Vocabulario | 48.000 tokens (tokenizador MSSE-Tokenizer) |
| Profundidad y anchura | 12 capas, hidden size 512 |
| Atencion | 8 cabezas de consulta, 2 cabezas key-value (GQA) |
| Expertos | 1 experto compartido + 6 enrutados por capa, top-2 activos por token |
| Router loss | Perdida auxiliar de balanceo de carga con coeficiente 0,01 |
| Normalizacion | RMSNorm (pre-norm) |
| Embeddings posicionales | RoPE con theta 500.000 |
| Tied embeddings | Si (input y output) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 12 capas con hidden size 512 que combina atencion multi-escala y MoE disperso. Cada capa incorpora un experto compartido que se ejecuta siempre y seis expertos enrutados de los que se seleccionan los dos mas probables por token (bloques SwiGLU con tamano intermedio 512). El router se entrena con una perdida auxiliar de balanceo de carga de coeficiente 0,01. La atencion usa GQA con 8 cabezas de consulta y 2 de key-value; las capas locales emplean una ventana deslizante de 4096 tokens y las capas 3, 7 y 11 (indexadas desde 0) usan atencion global.

El reparto de parametros es el siguiente: expertos (todas las capas) 66.060.288, embeddings de tokens (tied) 24.576.000, atencion 7.864.320, routers 36.864 y normalizacion 12.800. El entrenamiento se realizo desde cero con AdamW (betas 0,9 y 0,95), learning rate pico de 6e-4 con 200 pasos de warmup y decaimiento coseno hasta el 10% del pico, weight decay 0,1, gradient clipping 1,0 y precision mixta (bf16 o fp16). Se planificaron aproximadamente 3.815 pasos con 131.072 tokens por paso, lo que da un objetivo de unos 500 millones de tokens de entrenamiento. Los datos provienen del dataset MSSE-Dataset-Math: el texto de cada registro se extrae concatenando campos como instruccion y respuesta separados por saltos de linea, se anade el token de fin de secuencia "`</s>`" literal en el texto fuente y se empaqueta en secuencias de longitud fija. La semilla de inicializacion es 1234, compartida en toda la familia.

## Capacidades

- Generacion de texto causal en ingles orientada a contenido matematico: continuacion de enunciados, expresiones y pasos intermedios.
- Modelo base preentrenado: no ha recibido instruction tuning ni alineamiento de seguridad, por lo que no garantiza seguir instrucciones.
- Capacidad de razonamiento matematico limitada al estar entrenado con unos 500 millones de tokens y 98,6 millones de parametros.
- Sin soporte declarado de tool calling, function calling ni agentes.
- Sin soporte multilingue: solo ingles.
- Sin capacidades multimodales (vision, audio) ni modo de razonamiento explicito.
- Compatible con el tokenizador MSSE-Tokenizer, con vocabulario de 48.000 tokens.

## Casos de uso

- Investigacion sobre MoE de baja escala: el modelo sirve como banco de pruebas reproducible para estudiar el efecto de routers, expertos compartidos y perdidas de balanceo en modelos de ~100M de parametros.
- Educacion y demostraciones en aula: se puede usar para ilustrar como un MoE disperso activa solo una fraccion de parametros por token (unos 61M activos de 98,5M totales) y comparar con un modelo denso equivalente.
- Generacion de ejercicios matematicos sinteticos: continuando prefijos de enunciados, puede producir borradores de problemas que luego se revisan y filtran antes de publicar en un banco de ejercicios.
- Punto de partida para fine-tuning supervisado: su licencia CC-BY-4.0 permite adaptarlo con un dataset propio de matematicas en ingles y estudiar el impacto del ajuste en un MoE pequeño.
- Experimentos con atencion multi-escala: su combinacion de ventana deslizante de 4096 y capas globales (3, 7 y 11) permite evaluar el efecto de la atencion global en tareas de contexto medio.
- Reproduccion de pipelines de preentrenamiento: el codigo propio (`model.py`) y la configuracion documentada (optimizador, schedule, tokens por paso) facilitan reproducir el entrenamiento en entornos academicos con pocos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es una perdida aproximada de 1,8 a 2, indicada por el autor como cifra estimada; no hay resultados de MMLU, GSM8K, HumanEval ni de evaluaciones matematicas estandar.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: alrededor de 0,2 GB para los pesos (98,5M parametros a 2 bytes) mas el estado de la cache KV; con contexto de 2048 tokens y GQA (2 cabezas KV de 64 dimensiones) la cache es del orden de decenas de MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. Tambien es viable en CPU para pruebas puntuales.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna con al menos 2-4 GB de VRAM.
- Opciones de despliegue: no usa `AutoModelForCausalLM`; requiere cargar `model.py` y los pesos safetensors con `safetensors.torch.load_file` y el tokenizador `MSSE-Tokenizer` con `tokenizers`. No se documenta compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI; al ser pesos safetensors y codigo propio, su despliegue en esos servidores no esta soportado de serie.
- Latencia y throughput estimados: no disponibles. El ejemplo de la model card indica 100 iteraciones de decodificacion autoregresiva por token con muestreo multinomial y temperatura 0,8, lo que sirve como referencia funcional pero no como dato de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad | Benchmarks |
|---|---|---|---|---|---|---|
| Alif-Math-01-100m | 98,55M | ~61M | 2048 entrenados / 8192 max | CC-BY-4.0 | Hugging Face, pesos FP16 | No publicados |
| Modelos de ~100M densos (referencia generica) | ~100M | ~100M | Variable | Variable | Comun en el Hub | No disponible en la informacion |
| Miembros de la familia MSSE-100M-Urdu-1 a 8 | ~100M (misma arquitectura) | ~61M | 2048 entrenados | No especificada en la informacion | Hugging Face | No publicados |

No se dispone de datos comparativos de benchmarks frente a alternativas de la misma categoria, ya que el autor no publica resultados de evaluacion de este modelo ni de la familia MSSE.

## Limitaciones y advertencias

- Modelo base pequeño: puede generar texto falso, repetitivo o incoherente, especialmente fuera de dominio matematico.
- No sigue instrucciones al no haber recibido instruction tuning; su uso como asistente conversacional no esta garantizado.
- Puede reflejar sesgos, errores u contenido ofensivo presente en los datos de entrenamiento.
- Entrenado solo en ingles y para una unica categoria (matematicas); el rendimiento fuera de ese ambito sera debil.
- Riesgo elevado de alucinacion matematica: no debe usarse para decisiones medicas, legales, financieras o de seguridad, tal como indica el propio autor.
- La longitud de contexto entrenada es 2048 tokens, aunque la configuracion admita 8192; el comportamiento mas alla de 2048 no esta validado.
- No es compatible con `AutoModelForCausalLM`; requiere el codigo `model.py` del repositorio, lo que anade friccion en despliegues estandar.
- La licencia CC-BY-4.0 permite uso comercial y modificaciones, pero exige atribucion; las peticiones de uso responsable de la model card no anaden condiciones legales.
- No hay resultados de benchmarks publicados, por lo que no es recomendable confiar en el modelo para tareas de produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-math-01-100m
- Tokenizador MSSE-Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset MSSE-Dataset-Math: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Math
- Miembros de la familia MSSE-100M-Urdu (repositorio ejemplo): https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- Repositorios adicionales de la familia MSSE-100M-Urdu-2 a MSSE-100M-Urdu-8: referenciados en la model card bajo el mismo espacio `mateenkhan1122`
