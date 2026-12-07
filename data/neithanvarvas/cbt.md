# Neithanvarvas/CBT

## Resumen

CBT-18.95M (Character-Based Transformer) es un modelo de lenguaje de caracteres de 19 millones de parámetros desarrollado por Neithanvarvas, orientado a resolver un problema concreto: la generalización en longitud en tareas aritméticas. El modelo se entrena con sumas de hasta 25 dígitos y, gracias a un esquema de posiciones bidimensional (2D-RoPE desacoplado), mantiene una precisión alta en sumas de 26, 40 y 55 dígitos, longitudes nunca vistas durante el entrenamiento. Un gemelo de control con posiciones 1D idénticas falla en todos esos casos.

La innovación clave es la codificación posicional: cada token recibe una coordenada (p, tau) donde p identifica la columna decimal (unidades, decenas, etc.) y tau el paso dentro de esa columna del scratchpad. La mitad de cada cabeza de atención se rota según p y la otra mitad según tau, de modo que alinear dígitos de la misma posición se convierte en una relación fija que no cambia al crecer los números. El modelo también ejecuta un conjunto reducido de llamadas a herramientas (clima, búsqueda, calculadora, conversión de unidades) en un formato de chat con etiquetas de control.

Con 18,94M de parámetros, 6 capas aplicadas 3 veces con pesos compartidos (profundidad efectiva 18), anchura 512, 8 cabezas y un contexto de 1024 caracteres, CBT es un experimento de investigación reproducible más que un modelo de propósito general. Su relevancia actual radica en demostrar que un cambio de codificación posicional, sin aumentar parámetros ni datos, produce generalización fuera de distribución en una tarea algorítmica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con 2D-RoPE desacoplado, 6 capas con pesos compartidos aplicadas 3 veces (profundidad efectiva 18) |
| Parametros totales | 19.001.344 (18,94M; 18,89M sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 caracteres |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

CBT es un transformer decoder-only a nivel de carácter con vocabulario de 111 tokens: 97 caracteres ASCII imprimibles más 14 etiquetas de control (BOS, EOS, USER, THINK, CALL, RESULT, ANSWER, entre otras). La anchura es 512, con 8 cabezas de dimensión 64. Las 6 capas comparten pesos y se aplican tres veces, lo que da una profundidad efectiva de 18 con solo 6 conjuntos de parámetros.

La pieza diferencial es el 2D-RoPE desacoplado: cada token recibe una coordenada (p, tau) donde p es la posición estructural (columna decimal en aritmética, segmento de diálogo en chat) y tau la posición dentro de ese segmento. La mitad de cada cabeza se rota por p y la otra mitad por tau. Durante el entrenamiento, p se desplaza aleatoriamente hasta 45 posiciones, de forma que el modelo ve valores de posición de hasta 70 aunque solo se entrene con sumas de 1 a 25 dígitos. El entrenamiento combina una fase de preentrenamiento con varias rondas de ajuste supervisado; la última consta de 23.927 pasos. Los datos son sintéticos y el modelo no usa RLHF ni DPO según la información disponible.

## Capacidades

- Suma de enteros no negativos con scratchpad paso a paso (acarreo + dígito A + dígito B = acarreo de salida y dígito), con generalización a longitudes no vistas.
- Llamada a herramientas en formato de chat: clima, búsqueda, calculadora y conversión de unidades, con argumentos estructurados.
- Razonamiento de un solo turno con segmentos explícitos de pensamiento (etiquetas think), llamada, resultado y respuesta.
- Generación de texto a nivel de carácter en inglés, limitada al formato de diálogo entrenado.
- No soporta visión, audio ni agentes multi-paso: la función `chat` ejecuta como máximo una llamada a herramienta por turno.

## Casos de uso

- Investigación en generalización posicional: servir como referencia reproducible para estudiar cómo la codificación 2D-RoPE afecta a la extrapolación en tareas algorítmicas, comparándolo directamente con el gemelo 1D incluido en `twin_1d/`.
- Verificación aritmética de precisión arbitraria en pipelines de datos: el modelo puede sumar operandos de hasta 55 dígitos de forma fiable y marcar los casos dudosos por encima de esa longitud.
- Docencia y divulgación: el ejemplo de suma con scratchpad y el de llamada a herramienta son demostraciones autocontenidas que corren en CPU, útiles para explicar atención, RoPE y tool calling.
- Pruebas de concepto de tool calling ligero: integrar `cbt/tools.py` con un `tool_executor` propio para validar formatos de llamada en entornos con recursos mínimos.
- Evaluación de robustez de formatos: usar el modelo como banco de pruebas para medir cómo afectan las variaciones de prompt (reformulaciones, entidades fuera de distribución) a la exactitud de la llamada.
- Despliegue en dispositivos sin GPU: al ejecutarse en CPU con 19M de parámetros, encaja en demos interactivas, notebooks y entornos educativos con hardware limitado.

## Benchmarks y rendimiento

Decodificación greedy, 30 problemas aleatorios por longitud. El entrenamiento cubrió sumas de 1 a 25 dígitos.

| Dígitos del operando | ¿Visto en entrenamiento? | CBT (2D) | Gemelo 1D |
| :--- | :---: | :---: | :---: |
| 4, 8, 12, 14, 16 | sí | 150 / 150 | 149 / 150 |
| 20, 25 | sí | 60 / 60 | 57 / 60 |
| 26 | no | 30 / 30 | 0 / 30 |
| 30, 35, 40, 45, 50, 55 | no | 180 / 180 | 0 / 180 |
| 60 | no | 25 / 30 | 0 / 30 |
| 70 | no | 19 / 30 | 0 / 30 |
| Todos los no vistos (26-70) | no | 254 / 270 | 0 / 270 |

| Conjunto de prueba de tool use | Prompts | CBT (2D) | Gemelo 1D |
| :--- | :---: | :---: | :---: |
| Peticiones reformuladas | 26 | 26 | 25 |
| Entidades fuera de distribución | 18 | 18 | 18 |
| Entidades nunca vistas en entrenamiento | 30 | 30 | 30 |

Los resultados de tool use son equivalentes entre ambos modelos, lo que indica que esa capacidad proviene de los datos de ajuste y no de la codificación 2D. Los autores advierten que son ejecuciones únicas con conjuntos de prueba pequeños.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en fp32 (19M de parámetros); el repo ocupa 0,4 GB.
- GPU recomendadas: ninguna imprescindible; funciona en CPU. Cualquier GPU consumer (RTX 3060 o superior) sobra para inferencia.
- Cabe en cualquier GPU consumer e incluso en Raspberry Pi y entornos sin acelerador.
- Opciones de despliegue: scripts propios `chat.py` y API Python `cbt.load`, `cbt.add`, `cbt.chat`; no hay integración publicada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
| :--- | :--- | :--- | :--- | :--- | :--- |
| CBT-18.95M | 19M | 1024 caracteres | Character-level, 2D-RoPE, aritmética y tool calling | MIT | Hugging Face |
| Gemelo 1D (incluido en el repo) | 19M | 1024 caracteres | Idéntico pero con RoPE 1D | MIT | Hugging Face |
| GPT-2 small | 124M | 1024 tokens | Transformer BPE de propósito general | MIT | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2048 tokens | LLM decoder-only de propósito general | Apache 2.0 | Hugging Face |

La comparación con GPT-2 small y TinyLlama es solo orientativa por tamaño y categoría; ninguno de los dos está especializado en generalización aritmética ni en el formato de scratchpad de CBT, por lo que no son intercambiables en la tarea principal.

## Limitaciones y advertencias

- La única operación aritmética entrenada es la suma de enteros no negativos; no hay resta, multiplicación ni decimales.
- La precisión cae por encima de 55 dígitos y el contexto de 1024 caracteres limita las sumas a unos 75 dígitos.
- Las respuestas pueden degradarse en texto garbled después del resultado de la herramienta; la model card cita el ejemplo de "What is the weather in Paris?" con relleno mal escrito.
- La capacidad de chat es estrecha: solo cubre diálogos sintéticos con un conjunto fijo de herramientas y un único turno de usuario.
- Riesgo de alucinación en tool calling fuera del conjunto de herramientas entrenado y en entidades no vistas.
- Solo inglés y a nivel de carácter; no hay tokenizador BPE ni soporte multilingüe.
- Los benchmarks provienen de una única ejecución por configuración y conjuntos de prueba pequeños, sin intervalos de confianza.
- Licencia MIT: permite uso comercial, pero el modelo no está pensado para producción general y no se ofrece garantía de exactitud fuera de su dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neithanvarvas/CBT
- Paper (PDF): https://huggingface.co/Neithanvarvas/CBT/blob/main/paper/CBT-18.95M.pdf
- Paper (Markdown): https://huggingface.co/Neithanvarvas/CBT/blob/main/paper/CBT-18.95M.md
- Código en GitHub: https://github.com/NeithanT/CBT
