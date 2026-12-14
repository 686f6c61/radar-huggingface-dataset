# Jxc518/FrankLM-V1-25M

## Resumen

FrankLM-V1-25M es un modelo de lenguaje de tipo decoder-only Transformer desarrollado de forma independiente por el autor Jxc518 bajo el nombre de proyecto FrankLM. Se trata de un ejercicio de ingenieria de modelos fundacionales implementado desde cero en PyTorch, cuyo objetivo es demostrar el ciclo completo de desarrollo: tokenizacion, empaquetado de secuencias, preentrenamiento con prediccion del siguiente token, evaluacion de perdida y perplexidad, y persistencia de checkpoints. No es un modelo orientado a produccion, sino un proyecto de investigacion y aprendizaje reproducible.

El modelo cuenta con 25.696.768 parametros (25,70 millones), un vocabulario de solo 1.024 tokens y una longitud de contexto de 128 tokens, lo que lo situa en la categoria de modelos pequenos (small language models) con capacidades muy limitadas. El corpus de entrenamiento son 400.000 historias, empaquetadas en 929.610 secuencias, lo que equivale a 118,99 millones de slots de tokens por epoca, con 5 epocas planificadas.

En el momento de redactar esta ficha, el preentrenamiento esta en curso y los artefactos del modelo estan previstos para el 14 de diciembre de 2026, sujetos a validacion final. Por tanto, no hay pesos publicados disponibles para descarga ni resultados de evaluacion definitivos. FrankLM-V1-25M se presenta como la version ampliada de FrankLM-V1-10M (10,16 millones de parametros), escalando tanto el tamano del modelo como el corpus de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (implementacion propia en PyTorch) |
| Parametros totales | 25.696.768 (25,70 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (checkpoint PyTorch previsto) |
| Vocabulario | 1.024 tokens |
| Framework | PyTorch |
| Corpus de entrenamiento | 400.000 historias |
| Secuencias empaquetadas | 929.610 |
| Slots de tokens por epoca | 118,99 millones |
| Epocas planificadas | 5 |
| Metodo de entrenamiento | Preentrenamiento desde cero |

## Arquitectura y entrenamiento

FrankLM-V1-25M es un Transformer decoder-only con atencion causal autoimplementada, sin dependencia de librerias de alto nivel para la definicion del modelo. El pipeline de entrenamiento incluye tokenizacion propia con un vocabulario de 1.024 tokens, empaquetado de secuencias (sequence packing) para maximizar la ocupacion de las ventanas de contexto de 128 tokens, y preentrenamiento mediante prediccion del siguiente token. El autor documenta explicitamente la implementacion de atencion causal, la persistencia y recuperacion de checkpoints, y la evaluacion mediante perdida de validacion y perplexidad.

El corpus esta compuesto por 400.000 historias, lo que produce 929.610 muestras empaquetadas y 118,99 millones de slots de tokens por epoca, con 5 epocas planificadas. No se especifica la composicion linguistica del corpus, el origen de las historias ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado; el modelo es exclusivamente un preentrenamiento base. La innovacion tecnica declarada es la reproducibilidad del proceso de ingenieria de modelos fundacionales a pequena escala, no una arquitectura novedosa.

## Capacidades

- Generacion de texto autoregresiva basica mediante prediccion del siguiente token.
- Modelado de lenguaje a nivel de caracteres o subpalabras limitado a un vocabulario de 1.024 tokens.
- Capacidad de continuacion de texto dentro de ventanas de 128 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles (idiomas no declarados).
- No se documenta modo de razonamiento (thinking mode), vision ni audio.
- Evaluacion de perplexidad y perdida de validacion como capacidades de analisis del propio modelo.

## Casos de uso

- Investigacion educativa sobre preentrenamiento: el modelo sirve como referencia didactica para estudiar el ciclo completo de entrenamiento de un Transformer decoder-only desde cero, incluyendo tokenizacion, empaquetado y evaluacion de perplexidad.
- Experimentacion con modelos de juguete: util para probar pipelines de inferencia, tecnicas de muestreo y decodificacion en un modelo de 25 M de parametros con bajo coste computacional.
- Reproducibilidad de ingenieria: permite validar flujos de persistencia y recuperacion de checkpoints, asi como la reproducibilidad de la inferencia declarada por el autor.
- Generacion de texto creativo a muy corta escala: continuacion de historias breves dentro del dominio de entrenamiento (historias), limitada a 128 tokens de contexto.
- Estudio de escalado de modelos: la comparacion con FrankLM-V1-10M permite analizar el efecto del escalado de parametros y datos sobre la perdida de validacion en un entorno controlado.
- Docencia y formacion: ejemplo practico para cursos de aprendizaje automatico que cubran implementacion de atencion causal y preentrenamiento en PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las curvas de entrenamiento y los resultados de evaluacion se publicaran tras la validacion final del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: con 25,70 M de parametros, el modelo en precision FP32 ocupa aproximadamente 103 MB, en FP16 unos 51 MB y en cuantizacion INT8 unos 26 MB, sin contar overhead de activaciones y contexto (ventana de solo 128 tokens).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en GPUs de gama baja e incluso en CPU para inferencia.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, etc.), asi como en inferencia por CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un checkpoint PyTorch previsto, el despliegue requeriria la implementacion propia del autor o una conversion manual a otros formatos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FrankLM-V1-25M | 25,70 M | 128 | 1.024 | no disponible | preentrenamiento en curso |
| FrankLM-V1-10M | 10,16 M | 128 | 1.024 | no disponible | no disponible en la informacion |
| Modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos de terceros comparables en la informacion proporcionada, por lo que la comparativa se limita a la version anterior del propio proyecto.

## Limitaciones y advertencias

- Modelo en fase de preentrenamiento: los artefactos no estan publicados y no hay pesos disponibles para descarga en el momento de la ficha.
- Ventana de contexto muy reducida (128 tokens), insuficiente para conversaciones multi-turno o documentos largos.
- Vocabulario de solo 1.024 tokens, lo que limita severamente la cobertura linguistica y la calidad de la tokenizacion.
- Ausencia de datos sobre idiomas soportados; el corpus son historias sin composicion linguistica declarada.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- El autor declara explicitamente que el modelo no esta destinado a la toma de decisiones en produccion.
- Riesgo de alucinacion y de generacion incoherente esperado por el reducido tamano, el bajo numero de tokens de entrenamiento y la ausencia de ajuste por instrucciones.
- No se documentan sesgos conocidos, pero un corpus de historias sin filtrar puede introducir sesgos narrativos y culturales.
- Sin soporte documentado de tool calling, agentes ni tecnicas de razonamiento avanzado.

## Enlaces

- Hugging Face: https://huggingface.co/Jxc518/FrankLM-V1-25M
- Modelo relacionado FrankLM-V1-10M: https://huggingface.co/Jxc518/FrankLM-V1-10M
