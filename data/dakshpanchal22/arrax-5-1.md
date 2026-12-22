# dakshpanchal22/arrax-5.1

## Resumen

Arrax 5.1 es un modelo de lenguaje a nivel de caracter (character-level) desarrollado por dakshpanchal22 como primera iteracion de su proyecto educativo AI Lab. Se trata de un transformer causal escrito desde cero en PyTorch, sin usar `nn.MultiheadAttention` ni `nn.TransformerEncoder`, entrenado sobre el corpus tiny Shakespeare con 1.825.920 parametros y una longitud de contexto de 256 caracteres.

El modelo no busca competir con LLMs de produccion: su proposito es didactico y reproducible. Toda la ejecucion de entrenamiento (1.600 pasos, 6,52 epocas, 31 minutos en una unica vCPU sin GPU) esta documentada, y el codigo cabe en un unico archivo legible linea a linea. Es relevante como referencia pedagogica para entender la mecanica interna de la atencion causal, el pre-LayerNorm, el weight tying y el ciclo completo de entrenamiento de un transformer.

Su alcance es deliberadamente limitado: solo ingles, solo Shakespeare, sin seguimiento de instrucciones, y con una perdida de validacion de 1,8519 que no llego a converger cuando se agoto el computo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only, pre-LayerNorm, 4 bloques |
| Parametros totales | 1.825.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 caracteres |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision de entrenamiento) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, diccionario con `model`, `config`, `stoi`) |

Dimensiones internas: `d_model` 192, 6 cabezas de atencion, vocabulario de 65 caracteres, dropout 0.1 durante entrenamiento.

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only con 4 bloques, cada uno con pre-LayerNorm, atencion multi-cabeza causal implementada manualmente (proyeccion a q/k/v, particion en 6 cabezas, puntuacion `q @ kᵀ / sqrt(d_head)`, mascara triangular, softmax, ponderacion de valores, concatenacion y proyeccion final) y MLP con activacion GELU. Emplea conexiones residuales y weight tying entre el embedding de entrada y la cabeza de salida. La cabeza de atencion tiene dimension `d_head` = 192 / 6 = 32.

El entrenamiento se realizo con AdamW, 150 pasos de warmup seguidos de cosine decay hasta el 10% del pico, dropout 0.1 y gradient clipping a 1.0. El dataset es tiny Shakespeare: 1.003.854 caracteres de entrenamiento y 111.540 de validacion. Se ejecutaron 1.600 pasos sobre 6.553.600 tokens (6,52 epocas) en una vCPU Xeon Platinum 8375C con 1,9 GB de RAM y sin GPU, en 1.855 segundos (30 min 55 s) a 3.533 tokens/s. La perdida final de entrenamiento fue 1,6785 y la de validacion 1,8519 (2,67 bits por caracter, frente a 4,174 de una prediccion uniforme sobre 65 caracteres). La curva de validacion seguia bajando unos 0,015 cada 100 pasos al terminar el computo, por lo que el modelo no esta convergido.

## Capacidades

- Generacion de texto a nivel de caracter en estilo Shakespeare: continuacion de dialogos, etiquetas de hablante, saltos de linea y puntuacion.
- Aprendizaje de la estructura formal del corpus: nombres reales (ROMEO, LEONTES, CAPULET) aparecen donde corresponde y se inventan palabras de contenido.
- Control de temperatura de muestreo: a 0,5 el texto es repetitivo y seguro; a 0,8 produce texto coherente en forma; a 1,2 inventa hablantes y palabras.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingue: solo ingles y solo el vocabulario de Shakespeare.
- No tiene modo thinking, vision ni audio.
- No sigue instrucciones: continua texto, no responde preguntas.

## Casos de uso

- Docencia de transformers desde cero: el modelo y su codigo sirven para explicar atencion causal, pre-LayerNorm, weight tying y el ciclo de entrenamiento completo en una sesion practica, ya que el codigo cabe en un archivo y el entrenamiento se reproduce en una vCPU.
- Experimentos de caracterizacion de la perdida y el sobreajuste: con 6,52 epocas sobre 1 MB de corpus y una curva de validacion aun descendente, es un banco de pruebas para estudiar el efecto de la longitud de contexto, el dropout o el numero de cabezas en modelos pequenos.
- Demostracion interactiva en navegador: el modelo se ejecuta en el navegador y como Space, por lo que sirve para mostrar generacion autoregresiva a nivel de caracter con temperatura ajustable sin infraestructura GPU.
- Pruebas de muestreo y decodificacion: permite comparar temperaturas (0,5, 0,8, 1,2) y semillas sobre un mismo prompt (`ROMEO:`) para ilustrar el compromiso entre diversidad y repetitividad.
- Referencia para implementaciones manuales de atencion: util para validar una implementacion propia de multi-head attention contra una version de referencia que evita `nn.MultiheadAttention` y `nn.TransformerEncoder`.
- Base para ejercicios de extension: al ser un checkpoint PyTorch con `config`, `stoi` y `model` en un diccionario, se puede reentrenar con mas pasos, mas capas o un corpus mayor para estudiar escalado en modelos de juguete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas reportadas por el autor son de entrenamiento y validacion:

| Metrica | Valor |
|---|---|
| Parametros | 1.825.920 |
| Pasos | 1.600 |
| Tokens vistos | 6.553.600 (6,52 epocas) |
| Perdida final de entrenamiento | 1,6785 |
| Perdida final de validacion | 1,8519 |
| Bits por caracter | 2,67 |
| Linea base uniforme (65 caracteres) | 4,174 |
| Throughput de entrenamiento | 3.533 tokens/s en 1 vCPU |
| Tiempo de pared | 1.855 s (30 min 55 s) |

Evolucion de la perdida de validacion por paso: 200 → 2,4737; 400 → 2,3968; 600 → 2,2054; 800 → 2,0605; 1000 → 1,9819; 1200 → 1,9129; 1400 → 1,8743; 1600 → 1,8519.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB en precision de entrenamiento (1,8 M de parametros en float32); el checkpoint cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; el autor lo entreno en 1 vCPU Xeon Platinum 8375C con 1,9 GB de RAM. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es sobrada.
- Cabe en CPU y en cualquier GPU consumer, y tambien en el navegador segun el autor.
- Opciones de despliegue: inferencia directa con PyTorch cargando el checkpoint `.pt` y la clase `CharTransformer` del repositorio ai-lab; demo en navegador y Space. No hay pesos GGUF ni soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no se reportan cifras de inferencia; el throughput de entrenamiento fue de 3.533 tokens/s en una vCPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia cualitativa de la misma categoria (transformers character-level educativos entrenados sobre tiny Shakespeare), el propio autor enmarca Arrax 5.1 como un experimento didactico de 1,8 M de parametros y contexto de 256 caracteres; no se han encontrado en la informacion disponible tablas comparativas con alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Arrax 5.1 | 1.825.920 | 256 caracteres | MIT | Hugging Face, codigo y demo publicos |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tiene la forma pero no el vocabulario: las etiquetas de hablante, lineas en blanco, saltos de verso y puntuacion se aprenden, pero la mayoria de las palabras de contenido son inventadas.
- No esta convergido: 6,52 epocas de un corpus de 1 MB es una ejecucion limitada por computo; la perdida de validacion seguia bajando al terminar.
- Solo ingles y solo Shakespeare: no conoce nada fuera de ese corpus.
- No sigue instrucciones: continua texto, no responde preguntas.
- Riesgo de alucinacion alto en terminos de contenido: genera palabras inexistentes de forma sistematica.
- Sesgos: no se documentan sesgos especificos, pero el corpus tiny Shakespeare refleja el sesgo de genero, epoca y registro del texto original.
- Restricciones de licencia: MIT, mismo que el repositorio, permite uso comercial y modificacion con atribucion; el corpus tiny Shakespeare tiene su propia consideracion de uso.
- Caveat para produccion: no es apto para tareas de produccion; su valor es educativo y de investigacion sobre modelos pequenos.
- El checkpoint se carga con `weights_only=False`, lo que implica ejecutar codigo pickle; conviene verificar la procedencia antes de cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/dakshpanchal22/arrax-5.1
- Writeup: https://github.com/dakshpanchal22/ai-lab/blob/main/experiments/001-arrax-5-1/README.md
- Codigo: https://github.com/dakshpanchal22/ai-lab/tree/main/experiments/001-arrax-5-1
- Demo en vivo: https://dakshpanchal22.github.io/ai-lab/
- Repositorio AI Lab: https://github.com/dakshpanchal22/ai-lab
