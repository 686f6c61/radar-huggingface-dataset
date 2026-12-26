# Mateenkhan1122/alif-math-01-100m

## Resumen

MSSE-100M-Math-1 (publicado en el Hub como `Mateenkhan1122/alif-math-01-100m`) es un modelo de generacion de texto de dominio matematico desarrollado por Abdul Mateen dentro de la familia MSSE (Multi-scale Sparse Expert). Se trata de un transformer causal con arquitectura Mixture-of-Experts dispersa de 98.550.272 parametros totales, de los cuales unos 61 millones se activan por token, entrenado desde cero sin modelo base previo.

El modelo resuelve un problema de investigacion concreto: disponer de un MoE pequeno, entrenable y desplegable en hardware modesto, con el que estudiar el enrutado de expertos y la atencion multi-escala (ventana deslizante local combinada con capas de atencion global) en un dominio acotado como las matematicas. Su vocabulario es de 48.000 tokens, con una longitud de entrenamiento de 2.048 tokens y un maximo configurado de 8.192, aunque no se ha entrenado por encima de 2.048.

Es relevante ahora como pieza de investigacion reproducible: pesos en FP16 safetensors de 0,2 GB, licencia CC-BY-4.0 permisiva, tokenizer propio y un objetivo de entrenamiento de 500 millones de tokens. No es un modelo instructivo ni alineado: es una base pretrained, por lo que su utilidad practica se limita a experimentacion, educacion y punto de partida para fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Experts dispersa (12 capas, hidden size 512, GQA 8 cabezas query / 2 KV, atencion multi-escala) |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones por token |
| Longitud de contexto | 2.048 tokens entrenados; maximo configurado 8.192 (no entrenado mas alla de 2.048); ventana deslizante local de 4.096 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16; no se documentan versiones cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16), tamano del repo 0,2 GB |

Desglose de parametros segun la model card:

| Componente | Parametros |
|---|---|
| Expertos (todas las capas) | 66.060.288 |
| Embedding de tokens (atado) | 24.576.000 |
| Atencion | 7.864.320 |
| Routers | 36.864 |
| Normalizacion | 12.800 |
| Total | 98.550.272 |

## Arquitectura y entrenamiento

La arquitectura son 12 capas con dimension oculta de 512. La atencion usa grouped-query attention con 8 cabezas de consulta y 2 de clave-valor. El diseno multi-escala alterna capas locales con ventana deslizante de 4.096 tokens y capas de atencion global en las capas 3, 7 y 11 (indexadas desde 0). Cada capa incorpora un experto compartido que siempre se ejecuta mas 6 expertos enrutados, de los que se seleccionan los 2 mejores por token; el bloque de experto es SwiGLU con tamano intermedio 512. El enrutado se regulariza con una perdida auxiliar de balanceo de carga con coeficiente 0,01. El resto de detalles incluye RMSNorm con pre-norm, embeddings posicionales rotatorios con theta 500.000, embeddings de entrada y salida atados y ausencia de terminos de sesgo en las capas lineales.

El entrenamiento parte de cero (sin modelo base) con AdamW, betas (0,9, 0,95), learning rate pico 6e-4 con 200 pasos de warmup y decaimiento coseno hasta el 10 % del pico, weight decay 0,1 y recorte de gradiente 1,0. Cada paso de optimizador procesa 131.072 tokens, con unas 3.815 iteraciones planificadas para un objetivo de 500 millones de tokens en precision mixta (bfloat16 o float16). La semilla de inicializacion es 1234, compartida en toda la familia. Los datos provienen del dataset MSSE-Dataset-Math: se toma el texto de cada registro, se unen los campos de instruccion y respuesta con saltos de linea, se tokeniza cada documento con `</s>` final y se empaqueta en secuencias de longitud fija. No se documenta ninguna etapa de RLHF, DPO o instruction tuning. La perdida reportada es aproximada (entre 1,8 y 2), calculada por el autor.

## Capacidades

- Generacion de texto autoregresiva en ingles, orientada al dominio matematico.
- Continuacion de enunciados y expresiones matematicas en formato de texto libre (por ejemplo, resolver una ecuacion lineal paso a paso a partir de un prefijo).
- Modelo base pretrained: no soporta instrucciones ni seguimiento de formato sistematico.
- No dispone de tool calling ni function calling documentado.
- No dispone de capacidades de agente ni de razonamiento multi-paso estructurado.
- Capacidades multilingues practicamente nulas: solo ingles declarado.
- Sin vision, audio ni modo de razonamiento explicito.
- Tokenizer propio (MSSE-Tokenizer, 48.000 tokens) y codigo propio (`model.py`), lo que impide cargarlo con `AutoModelForCausalLM`.

## Casos de uso

- Investigacion sobre Mixture-of-Experts con enrutado top-2 y expertos compartidos: el modelo permite reproducir experimentos de balanceo de carga y comparar la perdida auxiliar (coeficiente 0,01) frente a otras configuraciones de enrutado con un coste computacional de ~61 millones de parametros activos por token.
- Estudio de atenciones hibridas local/global: las capas 3, 7 y 11 con atencion global frente a la ventana deslizante de 4.096 tokens ofrecen un banco de pruebas controlado para medir el efecto de la agregacion global en tareas de continuacion.
- Fine-tuning especifico de dominio matematico: los pesos FP16 en safetensors, la licencia CC-BY-4.0 y el objetivo de 500 millones de tokens lo hacen adecuado como punto de partida para SFT sobre un corpus matematico propio.
- Educacion y demostraciones en aula o laboratorio: el repositorio de 0,2 GB cabe en cualquier portatil con GPU de gama media y permite ilustrar el funcionamiento interno de un MoE sin infraestructura de servidor.
- Generacion de continuaciones de problemas aritmeticos y algebraicos basicos: con prompts del tipo "2x + 5 = 15, so x =" el modelo completa la resolucion, util como linea base de comparacion en trabajos academicos.
- Experimentacion con decoding por muestreo: el ejemplo oficial usa temperatura 0,8 con muestreo multinomial, un escenario repetible para comparar estrategias de decodificacion y medir la tendencia a la repeticion en modelos pequenos.
- Desarrollo de infraestructura de inferencia para MoE de pequeno tamano: sirve para medir latencia y memoria en el rango de ~100 millones de parametros y validar kernels o runtimes propios antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de entrenamiento aproximada, entre 1,8 y 2, que el propio autor advierte que no indica utilidad ni precision de la salida.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP16 ocupan aproximadamente 0,2 GB (98,55 millones de parametros, ~197 MB en FP16). Con cache KV para la ventana de 2.048 tokens y overhead del runtime, el consumo total es de aproximadamente 0,5 a 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no hay demanda de utilidad para A100, H100 o similares, salvo en experimentos de entrenamiento o lotes grandes.
- Cabe en GPU de consumo: si, en GTX 1650, RTX 3050, RTX 4060, RTX 4090 y tambien en CPU.
- Opciones de despliegue: no es compatible con `AutoModelForCausalLM` ni con cargadores estandar como vLLM, TGI, llama.cpp u Ollama, porque requiere el codigo propio `model.py` y la clase `ALIF` con su `Cfg`. El despliegue documentado es mediante PyTorch, `safetensors`, `tokenizers` y `huggingface_hub`.
- Latencia y throughput estimados: no disponible (no se publican mediciones de latencia ni de tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MSSE-100M-Math-1 (este modelo) | 98,55 M | ~61 M | 2.048 entrenados / 8.192 configurados | CC-BY-4.0 | Hugging Face, codigo propio |
| MSSE-100M-Urdu-1 a 8 | No disponible en la informacion | No disponible | No disponible | No disponible | Hugging Face (misma familia, dominio urdu) |
| Alternativas equivalentes en ingles | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye modelos comparables de otros autores en el mismo rango de tamano, ni resultados de evaluacion que permitan establecer una comparacion de rendimiento con ellos. La unica referencia comparativa disponible es interna a la familia MSSE, cuyos modelos de urdu se entrenan con un objetivo de 625 millones de tokens frente a los 500 millones de este modelo matematico.

## Limitaciones y advertencias

- Riesgo alto de alucinacion y de texto repetitivo o incoherente: es un modelo base de menos de 100 millones de parametros con una perdida de entrenamiento de 1,8 a 2.
- No sigue instrucciones: al carecer de instruction tuning y de alineamiento de seguridad, la salida debe tratarse como continuacion estadistica de texto.
- Rendimiento debil fuera del dominio matematico, segun el propio autor.
- Sesgos presentes en los datos de entrenamiento, incluidos errores y contenido ofensivo potenciales, sin ninguna mitigacion documentada.
- Cobertura idiomatica limitada al ingles; no se declara soporte de castellano.
- Contexto efectivo de 2.048 tokens aunque la configuracion permita 8.192: no se ha entrenado mas alla de 2.048, por lo que extender la generacion por encima de ese limite degrada la coherencia.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el autor incluye solicitudes de uso responsable que no anaden condiciones legales.
- Uso fuera de alcance segun el autor: decisiones medicas, legales, financieras o de seguridad, y cualquier aplicacion donde un error pueda causar dano.
- Requiere codigo propio (`model.py`) y el tokenizer MSSE-Tokenizer: no funciona con el pipeline estandar de transformers ni con herramientas de cuantizacion convencionales.
- No se publican benchmarks, casos de evaluacion ni mediciones de latencia, lo que impide verificar su calidad de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-math-01-100m
- Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Math
- Familia MSSE (urdu), ejemplo: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- Repositorios de la familia MSSE-100M-Urdu-2 a MSSE-100M-Urdu-8: referenciados en la model card del autor bajo https://huggingface.co/mateenkhan1122
