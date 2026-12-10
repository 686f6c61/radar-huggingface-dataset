# IdrisKulubi/vehem-1.0

## Resumen

Vehem 1.0 es un modelo de lenguaje conversacional de 110,1 millones de parametros entrenado desde cero por Idris Kulubi como proyecto educativo. Cubre todo el ciclo de vida: recoleccion y limpieza de datos, entrenamiento del tokenizador, diseno de la arquitectura, preentrenamiento, evaluacion, ajuste fino para chat y servicio. El coste total de GPU declarado es de 20 dolares, lo que lo convierte en un caso de referencia para quienes quieren entender como se construye un modelo de lenguaje completo con recursos minimos.

La arquitectura es un transformer decoder-only de estilo Llama con RoPE, RMSNorm en pre-norm, MLP SwiGLU, sin sesgos y con embeddings de entrada y salida compartidos. Tiene 12 capas, 12 cabezas de atencion, dimension de modelo 768 y capa oculta del MLP de 2.048. La longitud de contexto es de solo 1.024 tokens, y el tokenizador es un BPE a nivel de byte con vocabulario de 32.768 entradas.

Es relevante ahora por su caracter didactico y por la transparencia de su informe: documenta 47 problemas resueltos durante el desarrollo, publica curvas de perdida y comparaciones directas con GPT-2 124M usando el mismo codigo de evaluacion. No es un modelo para produccion: el propio autor advierte que a menudo afirma datos falsos con seguridad y que no puede hacer aritmetica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RoPE, RMSNorm pre-norm, SwiGLU, sin sesgos, embeddings atados) |
| Parametros totales | 110.119.680 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache-2.0 (pesos y codigo) |
| Formato de pesos | safetensors (fp32), tokenizer en formato `tokenizers` (tokenizer.json) |

## Arquitectura y entrenamiento

El modelo sigue el diseno de Llama adaptado a escala pequena: 12 capas, 12 cabezas, d_model de 768, MLP con hidden de 2.048, RoPE para posiciones, RMSNorm antes de cada subcapa, activacion SwiGLU y ausencia de sesgos en las proyecciones. Los embeddings de entrada y salida estan atados. El tokenizador es un BPE a nivel de byte con regex de pre-separacion estilo GPT-4 y un vocabulario de 32.768 tokens, entrenado sobre el mismo corpus que el modelo. El formato de chat usa los tokens especiales `endoftext`, `user`, `end` y `assistant`.

El preentrenamiento consumio 2.500 millones de tokens en aproximadamente una epoca sobre texto ingles limpio: 1.170 millones de Wikipedia (746.670 articulos), 730 millones de Project Gutenberg (7.902 libros de dominio publico) y 590 millones de Common Crawl (CC-MAIN-2026-47, 150 ficheros WET, 678.793 paginas retenidas de 3,2 millones tras identificacion de idioma, limpieza por lineas, reglas de calidad y repeticion, y deduplicacion exacta mas MinHash). Se sustituyeron correos, telefonos e IPs por marcadores `<EMAIL>`, `<PHONE>` e `<IP>`. El entrenamiento se ejecuto en una H100 en bf16, 4.768 pasos de 524.288 tokens con AdamW, learning rate 6e-4 con decaimiento coseno hasta 6e-5, durante 1,53 horas a unos 453.000 tokens por segundo.

El ajuste fino conversacional (SFT) uso 102.076 conversaciones de smol-smoltalk (un cuarto del dataset, eliminando el codigo) mas 1.000 conversaciones de identidad. La perdida se calculo solo sobre los tokens del asistente, con 2 epocas, learning rate 5e-5 y aproximadamente 12 minutos en una H100. No se aplico RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles con fluidez y seguimiento del formato de chat.
- Conversacion multi-turno basica con roles `user` y `assistant` delimitados por tokens especiales.
- Continuacion de texto con el modelo base (`base=True`), que no responde en formato conversacional.
- Respuestas de identidad coherentes gracias a las 1.000 conversaciones de identidad anadidas al SFT.
- Inferencia en CPU con cache KV implementada en el propio `vehem.py` (unos 31 tokens/s en un i7-1255U).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No soporta generacion de codigo (el codigo se excluyo del dataset de SFT y no estuvo en el preentrenamiento).
- Multilingue: no, solo ingles.

## Casos de uso

- Docencia y aprendizaje de LLMs: el repositorio incluye el codigo completo de modelo, cache KV, muestreo y carga en un unico fichero, lo que permite estudiar cada componente de un transformer sin depender de `transformers`.
- Experimentacion con tokenizadores: al incluir el `tokenizer.json` y el corpus de entrenamiento descrito, sirve para reproducir el efecto del BPE y del regex de pre-separacion en la calidad del modelo.
- Pruebas de infraestructura de inferencia propia: al ser un modelo PyTorch plano sin arquitectura `transformers`, es util para validar cargas personalizadas, gestion de cache KV y bucles de muestreo en entornos controlados.
- Generacion de texto creativo de baja exigencia en ingles (relleno de plantillas, variaciones de parrafos) donde la exactitud factual no sea critica.
- Benchmark de referencia para modelos desde cero: la comparacion publicada con GPT-2 124M bajo el mismo codigo de evaluacion permite usar Vehem como linea base en experimentos academicos de escala pequena.
- Demostraciones educativas en CPU: con 31 tokens/s en un portatil, se puede desplegar en aulas o talleres sin GPU para mostrar el funcionamiento de un chat basado en transformer.
- Prototipado de pipelines de SFT: el script y la receta de ajuste sobre smol-smoltalk sirven como plantilla para experimentar con formato de chat y enmascarado de perdida.

## Benchmarks y rendimiento

| Benchmark | Vehem 1.0 (base) | GPT-2 124M |
|---|---|---|
| HellaSwag acc_norm (10.042 ejemplos de validacion) | 26,68 % | 29,55 % (mismo codigo de evaluacion) |
| Perdida de validacion (13,05 M tokens reservados) | 3,241 (Wikipedia 3,02; libros 3,38; web 3,48) | no comparable (tokenizador distinto) |

El azar en HellaSwag es del 25 %. El autor comprobo que solo 3 ejemplos del conjunto de validacion tenian solapamiento por citas con el entrenamiento; excluirlos no cambia el resultado (26,69 %). No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (110 M de parametros, unos 440 MB de pesos mas cache KV para 1.024 tokens); el repositorio ocupa 0,9 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entreno en una H100 pero la inferencia no la necesita.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y funciona en CPU.
- Despliegue: no es compatible con vLLM, TGI ni llama.cpp porque no usa la arquitectura de `transformers`; se ejecuta con el propio `vehem.py` (PyTorch + tokenizers + safetensors) o cargando los pesos manualmente.
- Latencia y throughput: unos 31 tokens/s en CPU con un Intel i7-1255U; no se documentan cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HellaSwag acc_norm | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vehem 1.0 | 110,1 M | 1.024 | 26,68 % | Apache-2.0 | Hugging Face, PyTorch plano |
| GPT-2 124M | 124 M | 1.024 | 29,55 % (mismo codigo) | MIT (pesos originales) | Hugging Face, `transformers` |
| SmolLM-135M | 135 M | 2.048 | no disponible en la informacion | Apache-2.0 | Hugging Face, `transformers` |

La comparacion con GPT-2 es la unica con datos homogeneos publicados por el autor. SmolLM-135M se incluye como referencia de la misma categoria por tamano y licencia, pero no se dispone de resultados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Exactitud factual muy baja: el modelo base produce afirmaciones falsas con seguridad (por ejemplo, que la Segunda Guerra Mundial termino en 1935); el modelo de chat acierta hechos simples pero inventa detalles.
- Sin capacidad aritmetica ni de razonamiento: el ejemplo del autor con "3 manzanas, come una" devuelve 4.
- Solo ingles: los demas idiomas se filtraron del corpus y el codigo nunca se incluyo en el entrenamiento.
- Datos web: a pesar del filtrado, Common Crawl puede contener sesgos, contenido ofensivo o informacion falsa que el modelo puede reproducir.
- Sin ajuste de seguridad: no se aplico RLHF ni DPO, por lo que no hay alineacion ni rechazo de peticiones daninas.
- Contexto muy limitado (1.024 tokens), insuficiente para documentos largos o conversaciones extensas.
- Prueba de memorizacion muy limitada: el modelo base no reprodujo literalmente ninguno de 28 pasajes de entrenamiento, pero la muestra es pequena.
- Licencia Apache-2.0 para pesos y codigo, pero los datos de entrenamiento conservan sus propios terminos (Wikipedia CC BY-SA, Gutenberg de dominio publico en EE. UU., Common Crawl con sus condiciones, smol-smoltalk Apache-2.0); el uso comercial debe revisar esas condiciones.
- No es un modelo de produccion: el propio autor lo posiciona como material de aprendizaje y experimentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IdrisKulubi/vehem-1.0
- Repositorio con codigo, informe completo y los 47 problemas resueltos: https://github.com/IdrisKulubi/vehem
- Perfil del autor en GitHub: https://github.com/IdrisKulubi
- Dataset de ajuste fino: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Cita BibTeX: Kulubi, Idris (2026), "Vehem 1.0: a 110M-parameter language model trained from scratch", https://github.com/IdrisKulubi/vehem
