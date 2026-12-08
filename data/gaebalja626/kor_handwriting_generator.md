# gaebalja626/Kor_HandWriting_Generator

## Resumen

Kor_HandWriting_Generator es un modelo generativo de síntesis de escritura manuscrita desarrollado por el usuario gaebalja626 y publicado en Hugging Face. Su función es tomar una única línea de escritura real de referencia y generar nuevas líneas manuscritas con el mismo estilo, cubriendo coreano (hangul), inglés y fórmulas matemáticas. Se trata de un modelo de flow matching latente de 76,4 millones de parámetros (7.640만 en la model card original), acoplado a un VAE de Stable Diffusion congelado (`stabilityai/sd-vae-ft-mse`) que actúa como codificador y decodificador de imagen.

El modelo resuelve un problema concreto de escasez de datos: los corpus públicos de escritura manuscrita coreana proceden mayoritariamente de apuntes escolares y carecen de terminología universitaria, contenido en inglés o notación matemática. La síntesis a partir de fuentes tipográficas no reproduce la variabilidad real de la escritura humana. Este generador permite aumentar datos de entrenamiento para modelos OCR de escritura manuscrita con estilos auténticos y vocabulario controlado.

Es relevante ahora porque demuestra que un modelo de tamaño contenido (76 M de parámetros, pesos de 153 MB en fp16) puede resolver una tarea de síntesis condicionada por estilo con calidad utilizable en producción, ejecutándose en una GPU de gama media-alta (RTX A4000) a 4 líneas en 2,2 segundos. La licencia Apache-2.0 facilita su integración en pipelines comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet latente con flow matching y cross-attention sobre tokens de carácter y de estilo; VAE externo congelado (`stabilityai/sd-vae-ft-mse`) |
| Parametros totales | 76,4 M (generador) + VAE de Stable Diffusion (congelado, no entrenado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada limitada a 24 caracteres por línea |
| Tipos de cuantizacion | No disponible (pesos publicados en fp16) |
| Idiomas soportados | Coreano (ko), inglés (en); notación matemática |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pytorch, diffusers) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de flow matching latente. Un VAE de Stable Diffusion codifica la línea manuscrita de referencia y un codificador convolucional pequeño extrae 14 tokens de estilo. Cada carácter de entrada se representa mediante un embedding combinado con la imagen de su glifo impreso en 32 x 32 píxeles, lo que permite aproximar la forma de caracteres poco vistos en entrenamiento. Además, se incorpora una condición de posición que indica dónde debe colocarse cada carácter en la línea; durante el entrenamiento estas posiciones se obtienen mediante alineamiento forzado CTC y en inferencia se estiman a partir de la anchura media de cada carácter, lo que elimina duplicaciones y omisiones. Un UNet latente aplica cross-attention sobre los tokens de carácter y de estilo en cada bloque y se entrena con el objetivo de flow matching: predecir la velocidad entre el ruido $x_0$ y el latente real $x_1$. Se aplica classifier-free guidance eliminando ambas condiciones con probabilidad del 10 por ciento.

El entrenamiento utilizó exclusivamente 507.359 líneas manuscritas reales, sin datos sintéticos ni fuentes tipográficas: 438.642 líneas de apuntes escolares de AI Hub (primaria, secundaria y bachillerato), 51.722 de fórmulas manuscritas de AI Hub, 8.010 de Google MathWriting (train) y 8.985 de otras fuentes. Se añadió una pérdida contrastiva (peso 0,1) para que el modelo distinga si la línea de referencia y la objetivo pertenecen al mismo escritor. La optimización empleó AdamW con tasa de aprendizaje 1e-4, warmup de 1.000 pasos, batch de 128 y pesos EMA. El entrenamiento se realizó en tres fases: 32.000 pasos base, continuación hasta 38.000 con mayor peso de palabras inglesas y símbolos, y extensión hasta 52.000 pasos al incorporar la condición de posición de caracteres (inicializada a cero para preservar la salida previa al inicio de esa fase). Se reservaron 28.491 líneas con sílabas no vistas para evaluar la generalización a caracteres nuevos.

## Capacidades

- Generación de líneas manuscritas en coreano, inglés y notación matemática a partir de una única línea de referencia del mismo escritor.
- Transferencia de estilo de escritura: imita el trazo, la inclinación y la proporción del escritor de referencia.
- Cobertura de 11.395 caracteres (sílabas hangul, alfabeto inglés, dígitos y símbolos matemáticos), con aviso y omisión de los caracteres no soportados.
- Aproximación de la forma de caracteres poco frecuentes en entrenamiento gracias a la condición de glifo impreso en 32 x 32.
- Generación de páginas completas mediante el script `page.py`, que divide el texto por espacios para superar el límite de 24 caracteres por línea.
- Control de la intensidad de estilo mediante CFG (`--cfg`, por defecto 3,0) y de la velocidad de muestreo (`--steps`, 10 a 20 pasos).
- Muestreo con Euler o Heun y distintos seeds por línea para seleccionar la mejor salida entre varias.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes; es un modelo puramente generativo de imagen condicionada.
- No dispone de modo de razonamiento ni de capacidades de audio o visión general más allá de la imagen de referencia.

## Casos de uso

- Aumento de datos para OCR de escritura manuscrita: generar decenas de miles de líneas con vocabulario controlado (términos técnicos, inglés, fórmulas) en estilos reales para entrenar modelos de reconocimiento. El autor reportó un aumento de la cobertura de terminología universitaria del 76,3 al 86,9 por ciento en su corpus de entrenamiento.
- Mejora de la precisión OCR en palabras poco frecuentes: el autor observó que la precisión en palabras inglesas presentes más de diez veces en los datos generados subió de 0,622 a 0,726.
- Creación de fuentes manuscritas personalizadas: a partir de una línea de referencia se pueden generar glifos y muestras para construir una tipografía con el estilo del usuario.
- Investigación sobre estilos de escritura: estudiar variabilidad inter e intra-escritor, análisis forense de trazos o generación condicionada por estilo en entornos académicos.
- Generación de material didáctico y ejercicios: producir líneas de práctica caligráfica o enunciados matemáticos manuscritos con estilos variados.
- Pruebas de robustez de sistemas de digitalización: alimentar pipelines de captura y reconocimiento de documentos con entradas sintéticas controladas para evaluar su tolerancia a estilos y ruido.
- Prototipado de interfaces creativas: aplicaciones de notas, tarjetas o ilustración que necesiten texto manuscrito generado al vuelo con un estilo dado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí reporta métricas de fidelidad de reconstrucción medidas con su propio OCR (KoHandOCR) sobre 16 generaciones por frase y por cada uno de dos escritores:

| Entrada | Líneas leídas idénticas a la entrada |
|---|---|
| Frase en coreano | 31/32 |
| `P(X|Y) = 10/3` | 32/32 |
| Frase en inglés | 19/32 |
| Fórmula con superíndice | 15/32 |

Además, el autor reporta que la incorporación de datos generados no produjo diferencias en la evaluación sobre apuntes escolares sin terminología universitaria, lo que sugiere que el beneficio se concentra en la cobertura de vocabulario más que en la calidad intrínseca del reconocimiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño (76,4 M de parámetros en fp16, 153 MB) y el VAE de Stable Diffusion, la inferencia cabe holgadamente en GPUs consumer de 8 GB o menos.
- GPU recomendadas: el autor cita una RTX A4000 para las mediciones de velocidad; cualquier GPU con soporte CUDA es suficiente. También admite `mps` (Apple Silicon) y `cpu`.
- Cabe en GPU consumer: sí, con amplio margen; no se especifica el mínimo exacto.
- Opciones de despliegue: scripts `pen.py` y `page.py` del repositorio, con PyTorch, diffusers, transformers, safetensors, pillow y numpy. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 4 líneas en 2,2 segundos con 20 pasos en una RTX A4000, más 4 segundos de carga del modelo. Con 10 pasos la generación es aproximadamente el doble de rápida.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, la familia de modelos de síntesis de escritura manuscrita basados en GAN o en difusión condicionada por estilo comparte el mismo objetivo, pero no se aportan datos de parámetros, contexto ni rendimiento que permitan una comparación rigurosa.

| Modelo | Parámetros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kor_HandWriting_Generator | 76,4 M + VAE | ko, en, matemáticas | Apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Límite de 24 caracteres por línea; los textos más largos requieren el script `page.py`, que divide por espacios.
- El superíndice (`^`) no se genera correctamente, lo que afecta a fórmulas con exponentes.
- Tasa de acierto limitada en inglés (19/32) y en fórmulas con superíndice (15/32); se recomienda generar varias líneas con `--n` y seleccionar la mejor.
- Los caracteres fuera del conjunto de 11.395 se avisan y se omiten, lo que puede alterar el texto de entrada.
- La referencia debe ser nítida y con trazo de grosor medio; referencias muy finas, desvaídas o con bolígrafo de color producen un estilo menos fiel.
- La salida es siempre una imagen en blanco y negro limpia, sin textura de papel ni fondo.
- Riesgo de alucinación: el modelo puede generar caracteres deformados o ilegibles, especialmente en inglés y notación matemática.
- Sesgos: el corpus de entrenamiento procede mayoritariamente de apuntes escolares coreanos de AI Hub, por lo que los estilos están sesgados hacia la escritura de estudiantes y profesores de ese contexto; la representación de escritores adultos, caligrafías formales o variantes regionales puede ser limitada.
- Restricciones de uso: la licencia Apache-2.0 permite uso comercial, pero el autor prohíbe expresamente emplear el modelo para suplantar la escritura de una persona con fines de engaño (firmas, falsificación de documentos, notas atribuidas falsamente). Esta restricción es ética y no está reflejada en la licencia formal.
- Los datos de entrenamiento provienen de AI Hub y están sujetos a las condiciones de dicha plataforma; conviene revisarlas antes de un uso comercial intensivo.
- No se han publicado evaluaciones independientes ni benchmarks estándar, por lo que las métricas reportadas proceden del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gaebalja626/Kor_HandWriting_Generator
- AI Hub (origen de los datos de entrenamiento): https://aihub.or.kr
- VAE utilizado: https://huggingface.co/stabilityai/sd-vae-ft-mse
