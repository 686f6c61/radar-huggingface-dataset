# AiArtLab/ra2

## Resumen

Ra2 es un modelo de difusion latente texto-a-imagen desarrollado por AiArtLab, entrenado desde cero y publicado bajo licencia MIT. Se trata de la segunda generacion del diseno Ra: a diferencia de su predecesor, el transformer ya no incorpora un refinador en espacio de pixeles, de modo que el modelo es un difusion latente puro cuya imagen se decodifica mediante un VAE asimetrico independiente (encoder f8 / decoder f16), que genera 512x512 a partir de un latente de 32x32.

El cuerpo del modelo es un U-transformer piramidal de 240 millones de parametros (40 bloques) que aplica flow matching en un latente de 8x de compresion y 32 canales. Se acompana de un codificador de texto Ettin-150M congelado, con un mezclador de capas aprendible de 10,0 millones de parametros, y del VAE asimetrico ya mencionado. El total de parametros del repositorio asciende a 250.084.903.

Es relevante ahora como artefacto de investigacion: demuestra un pipeline completo de entrenamiento desde cero (flow matching latente, grafting de bloques con preservacion bit-exacta de la salida, VAE asimetrico) con un coste computacional modesto. No obstante, el checkpoint publicado corresponde a una etapa de investigacion ajustada a un unico dataset estrecho (especimenes de mariposa), por lo que no debe confundirse con un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-transformer piramidal (40 bloques) con flow matching en espacio latente; VAE asimetrico separado (AsymmetricAutoencoderKL) |
| Parametros totales | 250.084.903 (cuerpo 240M + mezclador de capas 10,0M; texto y VAE empaquetados aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (prompts cortos; captions de entrenamiento de 3 palabras) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el codificador de texto es Ettin-150M; la model card no detalla cobertura idiomatica) |
| Licencia | MIT (codigo y pesos; VAE AsymmetricAutoencoderKL y text encoder tambien MIT) |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El cuerpo es una pila en U en la que la anchura crece a medida que se reducen los tokens: la atencion costosa opera sobre 16-64 tokens mientras la rejilla de 1024 tokens mantiene convoluciones 3x3, y las conexiones residuales reincorporan cada nivel en el decoder. Los anchos de nivel son 192, 512, 1024 y 1536, con 40 bloques distribuidos como L0: 6 conv + 8 atencion, L1: 9, L2: 9 y L3: 4. Un bloque de atencion en L0 cuesta 0,86 GMAC (3,9 % del cuerpo) con 0,37M de parametros, motivo por el que se anadieron bloques adicionales a resolucion completa en lugar de en profundidad. Las posiciones combinan RoPE 2D dentro de la atencion con un embedding absoluto 2D sin/cos proyectado al ancho del nivel mediante una capa lineal inicializada a cero, lo que permite injertar bloques sobre un modelo entrenado sin alterar su salida (verificado bit-identico mediante `Body.graft`).

El entrenamiento se estructura en cuatro etapas: (1) FLUX-Reason-6M a 256² con un AE f8c32 antiguo y refinador en espacio de pixeles (23,9M), 560.142 pasos; (2) mismos datos, grafting de capacidad de 26 a 36 bloques y rama de PE absoluta, 404.000 pasos; (3) cambio al VAE asimetrico (latente 32x32 hacia 512²), perdida solo en latente y shard MJ, 5.000 pasos; (4) fine-tune sobre mariposas con 966 imagenes, grafting con inicializacion a cero de 36 a 40 bloques (3+3 atencion en L0) mas EMA, 25.000 pasos. El objetivo es un MSE en espacio latente limpio; el decodificado se realiza en una sola pasada por el decoder del VAE, con el coste de que el detalle fino debe residir en el latente de 32x32. El sampler usa 16 pasos Euler con cfg 2,5.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512x512 a partir de un latente de 32x32.
- Flow matching latente con muestreo Euler de 16 pasos y escala de guiado 2,5.
- Condicionamiento por prompt de texto mediante codificador Ettin-150M congelado y mezclador de capas aprendible.
- Inyeccion de bloques sobre modelos entrenados sin cambiar la salida (grafting con PE absoluta inicializada a cero).
- Entrenamiento y fine-tune reproducibles a partir de shards TFRecord (PNG 256² con captions).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en difusion latente desde cero: sirve como referencia reproducible de un pipeline completo (flow matching, grafting de bloques, VAE asimetrico) con un presupuesto de computo modesto, util para estudiar decisiones de diseno como el injerto de bloques a resolucion completa.
- Experimentos de grafting arquitectonico: la propiedad de que `Body.graft` produzca salidas bit-identicas permite investigar escalado de capacidad sobre checkpoints entrenados sin reentrenar desde cero.
- Estudio de VAE asimetricos: el esquema encoder f8 / decoder f16 con 32 canales latentes y decodificado en una sola pasada es un caso de analisis para medir el compromiso entre perdida latente limpia y detalle fino.
- Fine-tune sobre dominios estrechos: con 966 imagenes y captions de 3 palabras, el modelo demuestra un flujo de ajuste a una unica clase de objeto, replicable para otros catalogos pequenos (especimenes, productos, piezas).
- Generacion de ilustracion cientifica controlada: dentro de su dominio de mariposas, puede producir imagenes de especimenes para documentacion, siempre con revision humana por la deriva de color y la fidelidad aproximada del patron de venas.
- Docencia y formacion: util como ejemplo didactico de difusion latente con flow matching, sampler Euler y cfg, y de las etapas de entrenamiento por fases.
- Prototipado de pipelines de inferencia con diffusers: al publicarse en formato diffusers con safetensors, permite validar integraciones de carga, muestreo y decodificado antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 250M de parametros totales y pesos en safetensors, el modelo es ligero y cabe holgadamente en GPU de consumo, aunque el consumo exacto depende del VAE y del codificador de texto empaquetados.
- GPU recomendadas: no disponible; por tamano, una RTX 4090 o incluso GPU de gama media serian suficientes, pero no hay datos oficiales.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 250M de parametros y un repo de 1,0 GB; sin confirmacion del autor.
- Opciones de despliegue: libreria diffusers (pipeline text-to-image); el autor proporciona `src/sample.py` para muestreo. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion).
- Latencia y throughput estimados: no disponibles; el sampler emplea 16 pasos Euler con cfg 2,5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ra2 (AiArtLab) | 250M (cuerpo 240M) | 512x512 desde latente 32x32 | MIT | Hugging Face (diffusers) | Entrenado desde cero, dominio estrecho (mariposas), artefacto de investigacion |
| Modelos texto-a-imagen de proposito general (p. ej. SD, FLUX) | no disponible en esta ficha | no disponible | variable | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones verificadas de alternativas en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Dominio extremadamente estrecho: solo mariposas, con 966 imagenes de entrenamiento y captions de 3 palabras.
- Deriva de color hacia estereotipos de especies saturadas; el patron de venas es aproximado, no fiel.
- Sin renderizado de texto, sin rostros y sin escenas generales.
- Artefacto de investigacion sin ajuste de seguridad (no safety tuning).
- Riesgo de alucinacion visual: al no haber sido entrenado en dominios generales, puede producir salidas incoherentes fuera de su distribucion.
- El detalle fino debe residir en el latente de 32x32, lo que limita la nitidez en texturas complejas.
- Cobertura idiomatica del codificador de texto no documentada; los prompts largos o en idiomas distintos del de entrenamiento pueden degradar el resultado.
- Licencia MIT para codigo y pesos, lo que permite uso comercial, pero el estado de investigacion y la ausencia de safety tuning desaconsejan su uso en produccion sin validacion y filtros adicionales.
- El checkpoint empaquetado corresponde a la etapa 4 (paso 61.000 del contador actual), no a un modelo final de proposito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AiArtLab/ra2
- Codificador de texto Ettin-150M: https://huggingface.co/jhu-clsp/ettin-encoder-150m
