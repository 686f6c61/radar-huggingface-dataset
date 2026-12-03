# MadhuniKarunaratne/gpt2-reuters-from-scratch

## Resumen

gpt2-reuters-from-scratch es un modelo de lenguaje causal entrenado desde cero por MadhuniKarunaratne sobre un corpus de articulos de Reuters. No se trata de un ajuste fino de GPT-2, sino de una inicializacion aleatoria con la arquitectura GPT-2 reducida: 6 capas, 8 cabezas de atencion, dimension de embedding 512 y ventana de contexto de 256 tokens, lo que resulta en 45,7 millones de parametros. El tokenizador es propio, con un vocabulario de 52.000 entradas.

El modelo se publica como parte de una asignacion academica (Assignment 02) y esta pensado como ejercicio de entrenamiento reproducible sobre un dominio concreto: el periodismo de agencia. El corpus de entrenamiento combina titulo y cuerpo del articulo separados por el delimitador " | ", una decision documentada por el autor tras comprobar colisiones y coste de tokens.

Su relevancia es limitada fuera del ambito didactico: el contexto de 256 tokens y los 45,7 millones de parametros lo sitúan muy por debajo de los modelos de produccion actuales. Aun asi, resulta util como referencia para estudiar el pipeline completo de entrenamiento (tokenizacion, curriculum de epocas, curvas de perdida) y para tareas de generacion de texto corto en ingles especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only causal) |
| Parametros totales | 45.670.400 (45,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | Q4 disponible en las variantes `epochs_2/` y `batch_16/`; pesos principales en safetensors (precision completa) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Capas | 6 |
| Cabezas de atencion | 8 |
| Dimension de embedding | 512 |
| Vocabulario | 52.000 tokens |
| Tokenizador | `ingeniumacademy/gpt2-reuters-tokenizer` |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clasica en configuracion pequena: 6 bloques transformer decoder-only con atencion multi-cabeza de 8 cabezas, embedding de 512 dimensiones y contexto de 256 tokens. La inicializacion es aleatoria, sin pesos preentrenados, lo que lo convierte en un entrenamiento from scratch completo. El tokenizador asociado se entreno especificamente para el corpus, con un vocabulario de 52.000 tokens.

El entrenamiento se realizo durante 5 epocas con tamano de lote 32, tasa de aprendizaje 5e-4 y un scheduler coseno. El texto de entrada combina titulo y cuerpo mediante el separador " | ", elegido tras un analisis de colisiones y coste de tokens. El repositorio incluye variantes entrenadas con 2 epocas (`epochs_2/`) y con lote de 16 (`batch_16/`), ambas en cuantizacion Q4, ademas de registros de entrenamiento, curvas de perdida, generaciones y resultados de prediccion del siguiente token. No se documenta el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto causal en ingles, orientada a estilo periodistico de agencia.
- Prediccion del siguiente token y continuacion de fragmentos con la estructura `titulo | cuerpo`.
- Generacion condicionada por titulo: dado un titular, el modelo puede producir un cuerpo de articulo coherente con el formato de entrenamiento.
- Capacidad multilingue: no disponible (solo ingles).
- Tool calling / function calling: no soportado.
- Razonamiento multi-paso y uso como agente: no soportado.
- Modo thinking, vision o audio: no disponible.
- Razonamiento matematico o generacion de codigo: no documentado; el corpus de entrenamiento es exclusivamente periodistico, por lo que no cabe esperar rendimiento en esos dominios.

## Casos de uso

- Generacion de titulares y entradillas: el modelo puede producir variaciones de titulares a partir de un cuerpo de texto, aprovechando el formato `titulo | cuerpo` con el que fue entrenado. Adecuado para experimentar con resumenes periodisticos de frases cortas.
- Prototipado de pipelines de generacion de texto: util como modelo de referencia ligero para validar infraestructura de inferencia (tokenizacion, decodificacion, serving) antes de pasar a modelos mayores.
- Docencia e investigacion sobre entrenamiento from scratch: el repositorio incluye logs, curvas de perdida y generaciones, lo que permite estudiar el efecto de epocas y tamano de lote en un modelo pequeno.
- Clasificacion y etiquetado ligero de texto periodistico: la representacion interna del modelo puede servir como extractor de caracteristicas para tareas de analisis de articulos en ingles.
- Generacion de texto de relleno controlado: para entornos de prueba que necesitan texto en ingles con apariencia periodistica sin coste de API externa.
- Experimentos de cuantizacion: las variantes Q4 publicadas permiten comparar calidad y latencia frente a los pesos completos en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (45,7 M de parametros ocupan unos 183 MB en fp32 y unos 46 MB en Q4), mas el coste del contexto y del tokenizador.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060 o superior es mas que suficiente, e incluso es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre, y tambien en CPU.
- Opciones de despliegue: transformers (con `GPT2LMHeadModel.from_pretrained`), llama.cpp si se convierte a GGUF, y servidores ligeros basados en transformers. vLLM y TGI son compatibles en teoria pero sobredimensionados para este tamano.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo, la latencia sera de milisegundos en GPU y de decenas de milisegundos por token en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gpt2-reuters-from-scratch | 45,7 M | 256 | MIT | Hugging Face |
| GPT-2 small (OpenAI) | 124 M | 1.024 | MIT | Hugging Face |
| DistilGPT-2 | 82 M | 1.024 | MIT | Hugging Face |
| GPT-2 medium | 355 M | 1.024 | MIT | Hugging Face |

Frente a GPT-2 small, este modelo tiene menos de la mitad de parametros y un contexto cuatro veces menor, aunque esta especializado en el dominio de noticias de Reuters y se ofrece en cuantizacion Q4. DistilGPT-2 ofrece un tamano intermedio con contexto mayor. No se dispone de datos de rendimiento comparativo para establecer diferencias de calidad.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (256 tokens), insuficiente para articulos completos o conversaciones multi-turno largas.
- Entrenado exclusivamente en ingles y sobre un unico dominio (noticias de Reuters), lo que limita su generalizacion.
- Riesgo elevado de alucinacion: al ser un modelo pequeno y con pocos datos, las continuaciones pueden ser factualmente incorrectas o incoherentes.
- Sesgos potenciales heredados del corpus de Reuters (sesgo editorial, geografico y tematico), no documentados por el autor.
- No soporta tool calling, agentes ni instrucciones complejas; no debe usarse como asistente conversacional.
- Licencia MIT permite uso comercial, pero la calidad del modelo hace desaconsejable su uso en produccion sin una evaluacion exhaustiva.
- El modelo se publica en el contexto de una asignacion academica; no hay garantia de mantenimiento ni soporte.
- Las variantes `epochs_2/` y `batch_16/` estan en Q4 y pueden presentar degradacion adicional respecto a los pesos completos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MadhuniKarunaratne/gpt2-reuters-from-scratch
- Tokenizador: https://huggingface.co/ingeniumacademy/gpt2-reuters-tokenizer
- Dataset de entrenamiento: https://huggingface.co/datasets/ingeniumacademy/reuters_articles
