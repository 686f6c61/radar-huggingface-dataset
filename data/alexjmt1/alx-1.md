# alexjmt1/ALX-1

## Resumen

ALX-1 es un modelo de lenguaje de tipo GPT, con arquitectura transformer decoder-only, desarrollado por el usuario alexjmt1 y entrenado desde cero para generar codigo Python a partir de una descripcion breve de la tarea en lenguaje natural. Con 17,7 millones de parametros, 6 capas, 4 cabezas de atencion y una dimension de embedding de 256, se posiciona como un ejercicio didactico de pipeline completo (tokenizacion, entrenamiento e inferencia) mas que como una herramienta de generacion de codigo utilizable en produccion.

El modelo se entrena sobre el dataset `iamtarun/python_code_instructions_18k_alpaca`, compuesto por unas 18.000 parejas de instruccion y codigo Python en formato Alpaca. Utiliza el tokenizador GPT-2 BPE mediante `tiktoken` y una ventana de contexto de solo 256 tokens, compartida entre el prompt y la salida generada, lo que limita tanto la longitud de las instrucciones como la del codigo producido.

Su relevancia es fundamentalmente pedagogica: sirve como referencia minima para estudiar como se entrena un modelo pequeno desde cero, comparar estrategias de muestreo y evaluacion, o disponer de una linea base ligera frente a modelos de mayor tamano. La model card advierte explicitamente de que no es apto para uso en produccion ni para tareas donde la correccion o la seguridad del codigo generado sean criticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo GPT) |
| Parametros totales | 17.670.400 (17,7 M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (compartidos entre prompt y salida) |
| Tipos de cuantizacion | no disponible (pesos publicados en F32; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | Ingles (prompts) y Python (salida); segun la model card |
| Licencia | MIT |
| Formato de pesos | `model.safetensors` (F32) |

## Arquitectura y entrenamiento

ALX-1 es un transformer decoder-only clasico con 6 capas, 4 cabezas de atencion y dimension de embedding de 256, lo que da lugar a los 17,7 millones de parametros. Usa el tokenizador GPT-2 BPE a traves de `tiktoken`, lo que facilita la compatibilidad con herramientas del ecosistema GPT-2 y simplifica el preprocesado. El modelo se entrena desde cero, sin inicializacion a partir de pesos preentrenados, sobre el dataset `iamtarun/python_code_instructions_18k_alpaca`, que contiene aproximadamente 18.000 pares instruccion-codigo en formato Alpaca. La mejor perdida de validacion reportada es 2,1852.

La model card no documenta el numero exacto de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado adicional. Tampoco se describen innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. El formato de prompt esperado es `Task:\n<instruction>\nCode:\n`, y el helper `ask` incluido en `model.py` aplica esta plantilla automaticamente. El repositorio incluye unicamente los pesos en safetensors y la definicion del modelo con sus funciones de carga e inferencia, sin scripts de entrenamiento ni de evaluacion.

## Capacidades

- Generacion de codigo Python a partir de instrucciones breves en ingles, orientada a tareas simples de una sola funcion.
- Generacion de texto condicionada por el formato de prompt `Task:` / `Code:`.
- Capacidad limitada de seguir instrucciones cortas dentro del formato Alpaca empleado en el entrenamiento.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de capacidades multimodales (vision, audio) ni de modo thinking.
- Capacidades multilingues no disponibles: el modelo esta orientado a prompts en ingles y salida en Python.

## Casos de uso

- Aprendizaje de pipelines de entrenamiento: el modelo sirve como ejemplo completo y reproducible para estudiar tokenizacion, entrenamiento e inferencia de un transformer decoder-only desde cero, dado que el repositorio incluye la definicion del modelo y los helpers de carga.
- Linea base para experimentos de generacion de codigo: util como referencia minima contra la que comparar modelos mas grandes o estrategias de ajuste fino en tareas de generacion de funciones Python sencillas.
- Experimentacion con estrategias de muestreo: al ser un modelo pequeno y rapido de ejecutar en CPU, permite probar temperatura, top-k, top-p y otras tecnicas de decodificacion sin coste de GPU.
- Docencia y talleres: adecuado para explicar el funcionamiento interno de un modelo GPT, el efecto del contexto limitado y las limitaciones de los modelos pequenos en tareas de codigo.
- Pruebas de integracion de `tiktoken` y safetensors: sirve para validar flujos de carga de pesos y tokenizacion GPT-2 BPE en entornos de desarrollo.
- Evaluacion de riesgos de codigo generado: util para demostrar, en entornos controlados, por que el codigo generado por modelos pequenos debe revisarse y probarse antes de ejecutarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la mejor perdida de validacion (2,1852) durante el entrenamiento. No hay datos de MMLU, HumanEval, GSM8K ni de comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en F32 (17,7 M de parametros suponen aproximadamente 70 MB de pesos); en la practica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se requieren GPU dedicadas; el modelo puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, GTX 1650, RTX 3060 o superiores) es mas que suficiente.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de memoria, e incluso en CPU.
- Opciones de despliegue: el modelo se distribuye como safetensors con una definicion propia en `model.py`, por lo que la inferencia se realiza cargando los pesos con PyTorch y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Por el tamano del modelo y la ventana de 256 tokens, la latencia esperada es muy baja en CPU y practicamente despreciable en GPU, aunque no se aportan cifras medidas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas de la misma categoria (modelos pequenos de generacion de codigo), sin datos de benchmarks:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| ALX-1 | 17,7 M | 256 tokens | MIT | GPT decoder-only entrenado desde cero para Python |
| GPT-2 small | 124 M | 1024 tokens | MIT | GPT-2 preentrenado generalista, no especifico de codigo |
| CodeParrot small | 110 M | 1024 tokens | Apache 2.0 | GPT-2 ajustado para generacion de codigo Python |
| TinyLlama | 1,1 B | 2048 tokens | Apache 2.0 | Llama 2 pequeno preentrenado en gran corpus multilingue |

ALX-1 es considerablemente mas pequeno que cualquiera de estas alternativas y su ventana de contexto es la mas reducida, por lo que su utilidad practica queda limitada a experimentacion y aprendizaje.

## Limitaciones y advertencias

- Escala muy reducida: 17,7 M de parametros y unas 18.000 muestras de entrenamiento limitan seriamente la calidad del codigo generado.
- Correccion: el codigo generado a menudo es incorrecto, incompleto o no ejecutable; debe revisarse y probarse siempre.
- Cobertura estrecha: funciona mejor con tareas simples de una sola funcion; los programas multi-paso, las bases de codigo grandes y otros lenguajes quedan fuera de su alcance.
- Contexto muy corto: 256 tokens compartidos entre prompt y salida restringen tanto la instruccion como la longitud del codigo generado.
- Seguridad: la salida puede contener patrones inseguros o no seguros; no debe ejecutarse codigo generado en entornos sensibles sin revision.
- Sesgos: el modelo hereda los sesgos y peculiaridades presentes en su dataset de entrenamiento.
- Licencia: MIT permite uso comercial, pero la model card desaconseja explicitamente el uso en produccion y en cualquier tarea donde la correccion o seguridad del codigo sea critica.
- Idiomas: no hay soporte documentado para prompts en castellano ni para generacion de codigo en otros lenguajes distintos de Python.
- No documenta cuantizaciones ni integraciones con motores de inferencia optimizados, lo que limita su despliegue fuera de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexjmt1/ALX-1
- Dataset de entrenamiento: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Tokenizador tiktoken: https://github.com/openai/tiktoken
- Licencia MIT: https://opensource.org/licenses/MIT
