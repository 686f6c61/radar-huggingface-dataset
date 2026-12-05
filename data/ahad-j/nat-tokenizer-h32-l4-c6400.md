# ahad-j/nat-tokenizer-h32-l4-c6400

## Resumen

NAT action tokenizer es un tokenizador neuronal de acciones para robots, desarrollado por ahad-j (ahadjawaid) en el marco del proyecto NAT (Neural Action Tokenizer). No es un modelo generativo de lenguaje, sino un componente especializado que convierte fragmentos de acciones robóticas en tokens discretos y viceversa, pensado para integrarse en modelos vision-language-action (VLA). Cada bloque de 32 pasos con hasta 7 columnas de acción se comprime en 14 tokens ordenados temporalmente, lo que permite a un VLA generar y ejecutar acciones en streaming antes de completar el bloque entero.

El modelo resuelve el problema de la tokenización de acciones continuas en robótica: en lugar de regresar valores continuos, un VLA puede predecir tokens discretos de un vocabulario de 25.600 entradas (4 escalas FSQ de 6.400 códigos). La innovación principal es su naturaleza causal: los primeros 4 tokens decodifican los primeros 8 pasos, los primeros 7 los primeros 16, y así sucesivamente, de modo que un prefijo decodifica exactamente los mismos pasos iniciales que el bloque completo.

Con 62,9 millones de parámetros y un repositorio de 2 GB, es un componente ligero que se ejecuta en CPU o GPU y se distribuye bajo licencia MIT. Es relevante ahora porque el paper asociado (arXiv:2611.28873) aborda el escalado de tokenizadores de acciones neuronales causales entre distintos embodimentos robóticos, un paso necesario para unificar políticas VLA en plataformas heterogéneas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador neuronal causal (encoder/decoder en PyTorch) con cuantización FSQ de 4 escalas |
| Parametros totales | 62.914.044 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre bloques fijos de 32 pasos de acción) |
| Tipos de cuantizacion | FSQ de 4 escalas x 6.400 códigos (vocabulario de 25.600); pesos en safetensors |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) + config JSON |

## Arquitectura y entrenamiento

El tokenizador se compone de una red encoder-decoder en PyTorch puro que transforma bloques de 32 pasos de acción en 4 latentes por bloque, cada uno cuantizado mediante Finite Scalar Quantization (FSQ) con 4 escalas de 6.400 códigos. La asignación es jerárquica: un token grueso por cada dos latentes y tres tokens más finos por latente, dando 14 tokens por grupo de hasta 7 columnas de acción. Las columnas se agrupan en bloques consecutivos de 7 (8 columnas = 7+1, 14 = 7+7), y cada grupo recibe sus propios 14 tokens.

El entrenamiento se realizó sobre un corpus amplio de datos de acciones de robots y humanos, procesando cada ventana una sola vez con batch de 4.096. Los datos de entrenamiento se normalizan al rango [-1, 1] por columna, y el tokenizador ajusta mínimos y máximos por columna mediante `fit()`. La propiedad causal del diseño (los tokens están ordenados temporalmente dentro de cada grupo) es la innovación técnica central, junto con el soporte de CUDA graphs para capturar el encoder y el decoder una vez por forma de batch.

## Capacidades

- Tokenización de acciones robóticas continuas a tokens discretos y decodificación inversa a las unidades originales.
- Codificación causal con streaming: un prefijo de tokens decodifica exactamente los mismos pasos iniciales que el bloque completo (4 tokens = 8 pasos, 7 = 16, 11 = 24, 14 = 32).
- Decodificación en streaming token a token mediante `stream()`, que devuelve las 8 acciones de cada latente en cuanto se completan sus tokens.
- Troceado en tiempo real con `tokens_starting_with()`, que permite generar el siguiente bloque empezando por las acciones que el robot está ejecutando, evitando saltos.
- Normalización automática por columna (min/max ajustables con `fit()` o pasados directamente).
- Soporte de hasta 7 columnas de acción por grupo, con agrupación automática para dimensiones mayores.
- Ejecución en CPU o GPU, con soporte opcional de CUDA graphs.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es un componente de tokenización, no un modelo de propósito general.

## Casos de uso

- Integración en un VLA para robótica de manipulación: el modelo de lenguaje-visión-acción predice tokens del vocabulario de 25.600 en lugar de valores continuos, y el tokenizador los decodifica a comandos articulares o del efector final de 7 dimensiones.
- Control en tiempo real con streaming: el robot ejecuta los primeros 8 pasos en cuanto se generan los primeros 4 tokens, reduciendo la latencia de reacción frente a esperar el bloque completo de 32 pasos.
- Generación de bloques solapados sin saltos: usando `tokens_starting_with()`, el siguiente bloque arranca con las acciones que el robot está ejecutando, lo que permite encadenar bloques de forma continua en tareas de seguimiento de trayectorias.
- Estandarización entre embodimentos: al normalizar por columna y agrupar dimensiones, un mismo tokenizador puede servir para brazos de 7, 8, 14 o 21 grados de libertad, facilitando el entrenamiento de políticas multi-robot.
- Compresión de datasets de acciones: convertir trayectorias continuas a secuencias de enteros reduce el almacenamiento y permite entrenar modelos de acciones con objetivos de modelado de lenguaje estándar.
- Aceleración en producción con CUDA graphs: capturar el encoder y el decoder una vez por forma de batch reduce el overhead de lanzamiento de kernels en bucles de control a alta frecuencia.
- Investigación en tokenizadores de acciones: servir como baseline reproducible (MIT, pesos abiertos) para comparar esquemas de cuantización de acciones en robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 62,9 millones de parámetros; en FP32 ocupa aproximadamente 250 MB de pesos, y el repositorio completo es de 2 GB (incluye posibles checkpoints adicionales). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas RTX 3060, RTX 4090, A100 y H100; también funciona en CPU para inferencia sin requisitos de tiempo real.
- Cabe en GPU consumer: sí, en todas las GPU modernas con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: paquete `nat-tokenizer` (pip), PyTorch nativo, ejecución en CPU o GPU con `to("cuda")`, y CUDA graphs opcionales con `to("cuda", cuda_graphs=True)`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; el uso de CUDA graphs sugiere que el overhead por llamada es relevante en bucles de control.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NAT action tokenizer (este) | 62,9 M | Bloques de 32 pasos | Tokenizador causal FSQ para VLA | MIT | Hugging Face + pip |
| Tokenizadores de acciones basados en VQ-VAE | no disponible | no disponible | Cuantización vectorial no causal | variable | variable |
| Regresión continua en políticas VLA (p. ej. RT-2, OpenVLA) | no aplica | no aplica | Predicción directa de acciones continuas | variable | variable |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un VLA completo: solo tokeniza y decodifica acciones; requiere un modelo generativo externo que prediga los tokens.
- Los bloques deben ser exactamente de 32 pasos; no admite longitudes arbitrarias.
- El streaming solo funciona con acciones de hasta 7 columnas (un único grupo); dimensiones mayores requieren procesar varios grupos.
- El tokenizador se entrenó con acciones en [-1, 1]; si se usa `normalize=False` con acciones fuera de ese rango, la codificación puede saturarse o perder precisión.
- Puede haber discrepancias de un token en fronteras de cuantización entre CPU y GPU por diferencias de coma flotante.
- No se documentan sesgos, pero al entrenarse con datos de robots y humanos, puede heredar sesgos de las distribuciones de movimiento de esos corpus.
- Riesgo de alucinación no aplicable directamente, pero los tokens generados por el VLA pueden decodificar a acciones físicamente inválidas si el modelo generativo produce secuencias fuera de distribución.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar las licencias de los datos de entrenamiento originales, no detalladas en la model card.
- No se especifican los idiomas ni la composición exacta del corpus de entrenamiento, lo que limita la evaluación de su generalización entre embodimentos.

## Enlaces

- Hugging Face: https://huggingface.co/ahad-j/nat-tokenizer-h32-l4-c6400
- Paper: https://arxiv.org/abs/2611.28873
- Código: https://github.com/ahadjawaid/nat
- Paquete pip: `pip install nat-tokenizer`
