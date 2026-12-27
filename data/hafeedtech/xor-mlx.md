# hafeedtech/xor-mlx

## Resumen

`hafeedtech/xor-mlx` es una red neuronal mínima entrenada con MLX para resolver la función lógica XOR, publicada por el autor hafeedtech como material complementario de un artículo técnico sobre el paso del perceptrón a XOR. El modelo consta de dos entradas, dos neuronas ocultas con activación tanh y una neurona de salida con activación sigmoide, lo que suma nueve parámetros en total (dos pesos y un sesgo en la capa oculta, más dos pesos y un sesgo en la capa de salida).

No es un modelo de lenguaje ni un sistema con capacidades generativas: es un ejemplo didáctico que demuestra por qué una red con una capa oculta puede resolver un problema no linealmente separable, algo que un perceptrón simple no puede hacer. Su relevancia es exclusivamente pedagógica: permite ilustrar line-by-line la arquitectura, el entrenamiento con descenso de gradiente y la exportación de pesos en formato safetensors, con equivalencia de tensores entre MLX y PyTorch.

El repositorio se publicó el 26 de diciembre de 2026, ocupa 0,0 GB y no tiene descargas ni likes registrados. Su utilidad práctica se limita a entornos de aprendizaje, pruebas de carga de pesos o validación de pipelines de inferencia con MLX.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (MLP) de dos capas: 2 entradas, 2 neuronas ocultas con tanh y 1 neurona de salida con sigmoide |
| Parámetros totales | 9 (según la model card: dos pesos y un sesgo en la capa oculta, dos pesos y un sesgo en la salida) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | No disponible (pesos en float32; no se documentan cuantizaciones) |
| Idiomas soportados | No disponibles |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (tensores `hidden.weight`, `hidden.bias`, `output.weight`, `output.bias`) |

## Arquitectura y entrenamiento

La red es un MLP clásico de dos capas: la entrada de dimensión 2 se proyecta a dos neuronas ocultas con activación tanh, y estas se proyectan a una única salida con activación sigmoide. La inferencia consiste en `h = tanh(x @ hidden.weight.T + hidden.bias)` y `p = sigmoid(h @ output.weight.T + output.bias)`. Los nombres y formas de los tensores son idénticos a los del repositorio gemelo `hafeedtech/xor-pytorch`, de modo que ambos frameworks pueden leer los archivos de pesos del otro.

El entrenamiento utiliza la tabla de verdad completa de XOR (4 ejemplos) en cada paso, durante 1000 épocas de descenso de gradiente con tasa de aprendizaje 0,5 y entropía cruzada binaria. La pérdida pasa de 0,695 a 0,008. Los pesos iniciales se generan con semilla 0, y la model card advierte de que aproximadamente uno de cada tres inicializaciones no aprende XOR con solo dos neuronas ocultas. No se emplean técnicas de RLHF, DPO ni datos externos: el dataset de entrenamiento coincide con el de validación.

## Capacidades

- Evaluación de la función lógica XOR sobre entradas binarias: (0, 0) devuelve 0,010; (0, 1) y (1, 0) devuelven 0,994; (1, 1) devuelve 0,011.
- Ejecución de inferencia en MLX mediante carga directa del archivo safetensors.
- Interoperabilidad de pesos con PyTorch gracias a la nomenclatura y formas idénticas de los tensores.
- No soporta generación de texto, razonamiento, código, matemáticas avanzadas, visión, audio ni llamadas a herramientas.
- No dispone de modo de razonamiento, capacidades de agente ni soporte multilingüe.
- Las entradas fuera del dominio binario, como (0,5, 0,5), no tienen significado según la propia model card.

## Casos de uso

- Docencia de redes neuronales: ilustra el problema de la no separabilidad lineal de XOR y cómo una capa oculta con activación no lineal lo resuelve; el artículo de hafeed.tech explica el código línea por línea.
- Validación de instalaciones de MLX: permite comprobar rápida y determinísticamente que un entorno MLX puede cargar un safetensors, ejecutar operaciones matriciales y aplicar activaciones.
- Pruebas de interoperabilidad entre frameworks: al compartir nombres y formas de tensor con `xor-pytorch`, sirve para verificar que los pesos se leen igual en MLX y en PyTorch.
- Ejemplo mínimo de entrenamiento reproducible: el código del repositorio de GitHub permite reproducir el entrenamiento de 1000 épocas con semilla 0 y comparar la curva de pérdida de 0,695 a 0,008.
- Material de pruebas unitarias para pipelines de carga de modelos: un modelo de 9 parámetros y 0,0 GB de tamaño es útil como fixture en tests de integración de descarga y ejecución.
- Demostración de los límites de generalización: sirve para mostrar por qué una red entrenada y evaluada sobre los mismos cuatro ejemplos no generaliza a entradas no vistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta las salidas del modelo sobre la tabla de verdad de XOR y la evolución de la pérdida durante el entrenamiento.

## Requisitos de hardware

- VRAM estimada: despreciable. El modelo tiene 9 parámetros en float32 y el repositorio ocupa 0,0 GB; puede ejecutarse en CPU o en cualquier GPU, incluida la integrada.
- GPU recomendadas: no requiere GPU. Puede ejecutarse en Apple Silicon mediante MLX o en cualquier CPU compatible con las operaciones necesarias.
- Cabe en cualquier GPU consumer y en hardware sin GPU dedicada.
- Opciones de despliegue: el único soporte documentado es MLX (`mlx.core` y `huggingface_hub` para la descarga). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; dada la naturaleza del modelo, las operaciones son matriciales de dimensiones mínimas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Formato | Framework |
|---|---|---|---|---|---|---|
| hafeedtech/xor-mlx | MLP 2-2-1 (tanh, sigmoide) | 9 | No aplica | AGPL-3.0 | safetensors | MLX |
| hafeedtech/xor-pytorch | MLP 2-2-1 (tanh, sigmoide) | 9 (no verificado) | No aplica | No disponible | safetensors | PyTorch |

Los dos repositorios implementan la misma red y comparten los mismos nombres de tensor, por lo que son funcionalmente equivalentes y difieren únicamente en el framework de entrenamiento. No se conocen otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Modelo estrictamente didáctico: solo conoce las cuatro entradas de la tabla de verdad de XOR y no generaliza a otros valores; sus respuestas a entradas como (0,5, 0,5) carecen de significado.
- Sobreajuste por construcción: se entrenó y se comprobó sobre el mismo conjunto de cuatro ejemplos, sin partición de validación.
- Inestabilidad en el entrenamiento: aproximadamente una de cada tres inicializaciones no aprende XOR con solo dos neuronas ocultas.
- Licencia AGPL-3.0: impone obligaciones de copyleft en el uso y distribución de software derivado, algo a tener en cuenta si se incorpora a productos o servicios.
- No es un modelo de lenguaje: no admite prompts, generación de texto, tool calling ni ninguna capacidad asociada a modelos de IA generativa.
- No hay información sobre sesgos, idiomas ni cuantificaciones porque no aplican o no se documentan.

## Enlaces

- Hugging Face: https://huggingface.co/hafeedtech/xor-mlx
- Repositorio gemelo en PyTorch: https://huggingface.co/hafeedtech/xor-pytorch
- Artículo de hafeed.tech: https://hafeed.tech/writing/from-the-perceptron-to-xor/
- Código en GitHub: https://github.com/hafeedtech/hafeed.tech/tree/main/packages/xor
