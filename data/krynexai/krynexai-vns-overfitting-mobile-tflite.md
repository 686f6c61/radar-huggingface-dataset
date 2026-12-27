# KrynexAI/KrynexAI-vNS-Overfitting-Mobile-TFLite

## Resumen
KrynexAI-vNS-Overfitting-Mobile-TFLite es una ficha de KrynexAI, un autor independiente, de un modelo GPT escrito desde cero en NumPy puro y pensado como ejemplo deliberado de sobreajuste extremo. El modelo se entreno sobre 420 caracteres correspondientes a una unica cadena ("hello how are you. " repetida) y se lleva hasta un estado de memorizacion total: repite esa frase de forma indefinida y no generaliza. Su valor es pedagogico y de humor tecnico, no funcional.

El repositorio declara 1.003.680 parametros, 4 capas transformer, 4 cabezas de atencion, d_model = 144 y d_ff = 576, con optimizador Adam y retropropagacion implementada a mano. La model card lo etiqueta explicitamente como "overfitting", "useless" y "meme"; ademas, las etiquetas mencionan TensorFlow, TFLite y LiteRT, aunque el unico fichero descrito es `model.npz` y la libreria declarada es `numpy`.

Es relevante ahora unicamente como referencia didactica: demuestra de forma contundente la diferencia entre memorizacion y generalizacion (loss de entrenamiento 0,03 frente a 0 % de generalizacion declarada). No es una SLM utilizable en produccion ni como base para tareas reales de generacion de texto. El tamano del repositorio aparece como 0,0 GB, sin descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo GPT (4 capas, 4 cabezas, d_model = 144, d_ff = 576, LayerNorm, GELU, codificacion posicional) |
| Parametros totales | 1.003.680 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la configuracion usa un parametro `block`, sin valor publicado) |
| Tipos de cuantizacion | no disponible (pesos en NPZ sin cuantizacion documentada) |
| Idiomas soportados | en, ru (segun metadatos; en la practica, el vocabulario tiene 11 tokens y solo produce la frase de entrenamiento) |
| Licencia | MIT |
| Formato de pesos | NPZ (`model.npz` con pesos, vocabulario `_stoi`/`_itos` y configuracion `_cfg`) |

## Arquitectura y entrenamiento
El modelo es un transformer causal pequeño implementado integramente en NumPy, sin PyTorch ni TensorFlow en la inferencia. Segun la model card, consta de 4 capas de atencion con 4 cabezas, dimension de modelo 144 y dimension feed-forward 576, con normalizacion LayerNorm, activacion GELU, mascara causal y codificacion posicional. El bucle de entrenamiento usa el optimizador Adam con tasa de aprendizaje 1e-3 y retropropagacion escrita a mano.

El dataset de entrenamiento son 420 caracteres de la cadena "hello how are you. ", repetida, con 11 tokens unicos en el vocabulario y 800 epocas. No hay conjunto de validacion ni particion de datos; la model card lo declara explicitamente ("we don't split data"). No se documenta ningun proceso de RLHF, DPO ni ajuste por preferencias. El resultado es un caso extremo de sobreajuste: la loss de entrenamiento baja a 0,03 y la memorizacion se declara al 100 %, mientras la generalizacion es 0 %. Algunas etiquetas del repositorio mencionan TFLite, LiteRT y TensorFlow, pero la model card no detalla ningun flujo de conversion ni ficheros de despliegue movil; el unico artefacto descrito es `model.npz`.

## Capacidades
- Generacion de texto: unicamente reproduce la secuencia "hello how are you." de forma repetida a partir de un prompt compatible.
- Memorizacion exacta de la cadena de entrenamiento, con fidelidad practicamente total.
- No dispone de razonamiento, matematicas, generacion de codigo ni comprension de instrucciones.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento en varios pasos.
- Multilingue: los metadatos listan en y ru, pero el vocabulario de 11 tokens no permite generar texto real en ninguno de los dos idiomas.
- No tiene modo de pensamiento ni capacidades de vision o audio.
- Su utilidad didactica es el caso de uso real: mostrar sobreajuste y la diferencia entre memorizar y generalizar.

## Casos de uso
- Docencia en aprendizaje automatico: utilizar el modelo para mostrar de forma visual y reproducible la diferencia entre un modelo sobreajustado y uno con capacidad de generalizacion. Su baja carga computacional permite ejecutarlo en clase sin GPU.
- Demostracion de metricas de evaluacion: servir de ejemplo para explicar por que la loss de entrenamiento baja no implica calidad del modelo, contrastando el 0,03 de loss con el 0 % de generalizacion.
- Pruebas de infraestructura de inferencia en NumPy: validar tuberias propias de carga de ficheros NPZ con vocabulario y metadatos embebidos antes de migrar a modelos reales.
- Ejercicio de retropropagacion manual: usar el codigo como base para que estudiantes implementen o depuren gradientes en operaciones de atencion y LayerNorm sin dependencias de frameworks.
- Material divulgativo sobre "meme ML": acompañar articulos o charlas sobre expectativas infladas en IA; el propio autor lo presenta como meme.
- Maqueta de interfaz LoRA o de integracion con la API de generacion: simular un pipeline de "text-generation" de principio a fin cuando no se necesita calidad de texto, por ejemplo en pruebas de interfaz.

## Benchmarks y rendimiento
Los datos siguientes proceden del `model-index` declarado por el autor (no estan verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Train Loss | custom "hello how are you. (x20)" | 0,03 |
| Memorization (accuracy) | custom "hello how are you. (x20)" | 100 % |
| Generalization (accuracy) | custom "hello how are you. (x20)" | 0 % |

No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. El autor tampoco reporta perplexity, perplejidad de validacion ni curvas de perdida sobre datos externos.

## Requisitos de hardware
- VRAM estimada para inferencia: practicamente despreciable; con aproximadamente 1 millon de parametros en precision de punto flotante de 32 bits el peso ocupa unos 4 MB, y menos en formatos comprimidos.
- GPU recomendadas: no se requiere GPU; la carga e inferencia en NumPy funciona en CPU y en entornos muy basicos.
- Cabe sobradamente en cualquier GPU de consumo, incluso integradas, y en Raspberry Pi o dispositivos moviles si se convirtiera a un formato movil (aunque esa conversion no esta documentada).
- Opciones de despliegue: ejecucion directa con NumPy a partir de `model.npz`, con el bucle de generacion de la model card. No hay pesos GGUF ni integracion publicada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; por el tamano, la generacion es inmediata en CPU, pero no se publican cifras medidas.

## Comparativa con modelos similares
El autor compara de forma nominal con GPT-4 y LLaMA 3, pero las cifras de esos modelos provienen de su propia tabla divulgativa y no son equivalentes. La comparacion realista es con modelos diminutos de fines pedagogicos o de prueba:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KrynexAI-vNS-Overfitting-Mobile-TFLite | 1,00 M | no disponible | Memorizacion 100 %, generalizacion 0 % | MIT | Hugging Face, NPZ, NumPy |
| TinyStories (modelos de ~1-10 M) | ~1-10 M | cientos de tokens | Generacion narraciones simples | variable (MIT/Apache segun modelo) | Hugging Face |
| GPT-2 (117 M, variantes pequenas) | 117 M | 1024 | Texto generico de calidad baja | variable | Hugging Face y frameworks |
| GPT-4 / LLaMA 3 (referencia del autor) | ~1,8 T / hasta 70 B | miles de tokens | Conversacion general | propietaria / otras | API / Hugging Face |

No hay benchmarks comparables publicados con los que confrontar los datos del autor; las cifras de GPT-4 y LLaMA 3 de su tabla no incluyen metricas verificables.

## Limitaciones y advertencias
- Sobreajuste extremo y declarado: la generalizacion es 0 % y el modelo solo sabe repetir una frase. No sirve para ninguna tarea real de generacion de texto.
- Sesgos: no se documentan, pero el entrenamiento sobre una unica cadena de 11 tokens no permite hablar de distribucion representativa; cualquier prompt ajeno produce salidas incoherentes.
- Riesgo de alucinacion: en lugar de alucinar, el modelo falla reproduciendo su frase; no hay evaluacion de robustez ni de seguridad.
- Idiomas: aunque en los metadatos figuran en y ru, no hay capacidad multilingue efectiva.
- Licencia MIT: permite uso comercial, modificacion y redistribucion, pero el propio autor advierte explicitamente de no usar el modelo en produccion.
- Caveats de produccion: no tiene conjunto de validacion, no hay informe de conversion a TFLite/LiteRT pese a las etiquetas, no hay pesos GGUF y el repositorio aparece con tamano 0,0 GB, lo que puede indicar que los artefactos no estan realmente publicados o estan vacios.
- La model card incluye etiquetas y advertencias de caracter humoristico ("useless", "meme", "do not apply to Y Combinator") que deben tomarse como la declaration de intencion del autor.

## Enlaces
- Hugging Face: https://huggingface.co/KrynexAI/KrynexAI-vNS-Overfitting-Mobile-TFLite
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
