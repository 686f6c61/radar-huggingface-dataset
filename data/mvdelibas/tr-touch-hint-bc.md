# mvdelibas/tr-touch-hint-bc

## Resumen

`mvdelibas/tr-touch-hint-bc` es una colección de políticas de aprendizaje por imitación (behavior cloning) para una tarea simulada de pick-and-place, desarrollada por el autor mvdelibas. El modelo resuelve un problema concreto: desambiguar el tipo de objeto que el robot manipula (frágil, resbaladizo, pesado o normal) cuando todos los objetos tienen la misma apariencia visual, combinando una señal de lenguaje (una clase de pista derivada de un comando en turco) con lecturas opcionales de fuerza táctil en las yemas de los dedos.

No es un modelo de lenguaje ni un modelo fundacional de robótica: son redes pequeñas (ficheros de aproximadamente 1,7 MB) entrenadas sobre el dataset `mvdelibas/tr-touch-hint` en el entorno Meta-World `pick-place-v3` con una pinza de fuerza controlada. La relevancia es metodológica: sirve como línea base para estudiar cómo integrar pistas semánticas en lenguaje natural (en turco) dentro de políticas de manipulación, y documenta de forma explícita el fenómeno de que una pista errónea perjudica más de lo que ayuda una pista correcta.

La arquitectura es una red convolucional pequeña para la imagen (entrada 96×96 RGB) más un embedding de la clase de pista, fusionados en una cabeza MLP que emite una acción de cuatro dimensiones. El contexto, los parámetros totales y el número de tokens de entrenamiento no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (4 capas convolucionales con GroupNorm y softmax espacial) + embedding de pista (16 dim) + MLP 512-512-4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; entrada de imagen 96×96 RGB y estado de 4 o 7 valores) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión nativa, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | turco (tr), únicamente para la fuente de la pista de lenguaje |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (aproximadamente 1,7 MB por fichero) |

## Arquitectura y entrenamiento

La política procesa dos entradas: una imagen de 96×96 píxeles RGB, recortada de la cámara original de 480×480 del dataset mediante la función `kucult` de `code/veri_topla.py`, y un vector de estado. El codificador de imagen consta de cuatro capas convolucionales con GroupNorm seguidas de un softmax espacial que produce 128 características. La clase de pista se proyecta a un embedding de 16 dimensiones. Ambos vectores se combinan en una cabeza MLP de 512-512-4 que emite una acción compuesta por `dx, dy, dz` y fuerza de agarre, donde el valor +1 corresponde a 40 N.

Existen dos familias de pesos según la entrada de estado: `bcd_temasli_{0,1,2}.safetensors` usan un estado de 7 dimensiones (x, y, z, apertura de pinza, fuerza en yema izquierda, fuerza en yema derecha y fuerza tangencial), mientras que `bcd_temassiz_{0,1,2}.safetensors` usan solo 4 dimensiones (x, y, z y apertura de pinza, sin información táctil). Los sufijos 0, 1 y 2 corresponden a tres semillas de entrenamiento distintas. Las estadísticas de normalización del estado están almacenadas dentro de los propios pesos.

El entrenamiento se realizó mediante behavior cloning durante 30.000 pasos con aumento de datos de desplazamiento de ±4 píxeles. La información proporcionada no detalla el número de trayectorias de demostración, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este contexto de imitación).

## Capacidades

- Control de manipulación robótica en simulación para una tarea de pick-and-place sobre un disco (puck) y un objetivo.
- Discriminación implícita del tipo de objeto (frágil, resbaladizo, pesado, normal) a partir de la clase de pista y, opcionalmente, de las fuerzas táctiles.
- Ajuste de la fuerza de agarre en función de la pista: la salida de fuerza de agarre modula la presión aplicada (hasta 40 N en el extremo +1).
- Modo con y sin entrada táctil: variantes `temasli` (7 dimensiones de estado, con fuerzas) y `temassiz` (4 dimensiones, sin fuerzas).
- Consumo de pistas de lenguaje de forma indirecta: la política no lee texto, sino que recibe un identificador de clase (0 = sin pista, 1 = frágil, 2 = resbaladizo, 3 = pesado, 4 = normal) que debe generar una capa de lenguaje separada.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto; no es un modelo de lenguaje.

## Casos de uso

- Investigación en integración lenguaje-acción: usar la política como línea base para medir cuánto aporta una pista semántica derivada de comandos en turco frente a no tener pista, comparando las condiciones "hint given" y "hint none" del modelo.
- Estudio de políticas táctiles frente a visuales: comparar las variantes `temasli` y `temassiz` en el mismo entorno Meta-World para cuantificar la contribución de las fuerzas de las yemas en tareas donde el objeto es visualmente indistinguible.
- Evaluación de clasificadores de intención en turco: emplear la política como consumidor aguas abajo de un clasificador de comandos indirectos (por ejemplo, "trátalo como si fuera de cristal") y medir la tasa de éxito final, tal como documenta el autor con clasificadores LLM zero-shot y de n-gramas de caracteres.
- Análisis de robustez ante pistas erróneas: reproducir los experimentos de pista incorrecta (un objeto pesado etiquetado como frágil produce 0/30 éxitos) para estudiar estrategias de abstención o verificación.
- Docencia y prototipado en robótica simulada: el código del entorno (`ortam.py`, `dokunma_olc.py`) y el script `load.py` permiten reconstruir la red y ejecutar la política en Meta-World con una pinza de fuerza controlada, útil para prácticas de behavior cloning.
- Punto de partida para transferencia a otras tareas: la arquitectura compacta (codificador CNN + embedding + MLP) sirve como plantilla para políticas que deban condicionarse en señales discretas adicionales, aunque requeriría reentrenamiento para cada nueva tarea y objeto.

## Benchmarks y rendimiento

Los resultados publicados miden la tasa de éxito sobre 30 episodios por condición; las condiciones "very …" quedan fuera del rango de entrenamiento. Las medias sobre 3 semillas × 30 episodios están en la model card y el dataset card.

| Política | Pista | Global | Frágil | Muy frágil |
|---|---|---|---|---|
| touch | dada | 82% | 78/90 | 58/90 |
| touch | ninguna | 65% | 44/90 | 17/90 |
| no touch | dada | 76% | 58/90 | 29/90 |
| no touch | ninguna | 53% | 6/90 | 0/90 |

Resultados con un clasificador real de comandos en turco en el bucle (125 comandos indirectos, política con tacto):

| Fuente de pista | Tasa de éxito |
|---|---|
| Clasificador LLM zero-shot | 0,761 |
| Pista perfecta | 0,776 |
| Sin pista | 0,712 |
| Clasificador de n-gramas de caracteres | 0,605 |
| Clasificador de n-gramas con abstención | 0,730 |

No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos ocupan aproximadamente 1,7 MB por fichero, por lo que la política cabe holgadamente en cualquier GPU consumer (incluso en CPU para inferencia).
- GPU recomendadas: no se especifican en la información disponible; dado el tamaño, cualquier GPU con soporte PyTorch es suficiente (por ejemplo, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en todas las gamas actuales; también en CPU.
- Opciones de despliegue: PyTorch nativo mediante `load.py` (`load_policy`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de la misma categoría (políticas de behavior cloning táctil condicionadas por lenguaje en simulación) con los que establecer una comparación cuantitativa. Las alternativas internas del propio autor son las variantes `temasli` (con tacto) y `temassiz` (sin tacto), comparadas en la sección de benchmarks.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tr-touch-hint-bc (touch) | no disponible | no aplica | 82% global con pista | Apache 2.0 | Hugging Face |
| tr-touch-hint-bc (no touch) | no disponible | no aplica | 76% global con pista | Apache 2.0 | Hugging Face |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo simulación: las fuerzas de contacto son libres de ruido, por lo que el rendimiento no es directamente transferible a un robot físico.
- Alcance estrecho: una única tarea, una única forma de objeto y una única cámara; no es un modelo general de manipulación.
- La pista debe provenir de una capa de lenguaje separada, ya que la política no lee texto; el rendimiento depende de la calidad de ese clasificador (0,605 con n-gramas frente a 0,776 con pista perfecta).
- Las pistas erróneas son muy perjudiciales: etiquetar un objeto pesado como frágil da 0/30 éxitos y etiquetar uno frágil como pesado da 0-1/30.
- Las condiciones "muy frágil" quedan fuera del rango de entrenamiento y muestran un rendimiento notablemente inferior (58/90 en el mejor caso).
- Sesgos conocidos: no se documentan sesgos demográficos ni sociales; el sesgo relevante es de distribución, al estar entrenado en un único entorno simulado y con un objeto de apariencia uniforme.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo equivalente es una clasificación errónea de la pista que degrade el control.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, sin restricciones adicionales documentadas.
- Caveat para producción: no se recomienda su uso fuera del entorno de evaluación descrito; requiere el entorno Meta-World `pick-place-v3` con pinza de fuerza controlada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mvdelibas/tr-touch-hint-bc
- Dataset: https://huggingface.co/datasets/mvdelibas/tr-touch-hint
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos adicionales.
