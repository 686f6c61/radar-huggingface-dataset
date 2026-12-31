# atse-ai/qwen3.6-35b-a3b-atse

## Resumen

ATSE Qwen3.6 35B-A3B es una conversión cuantizada del modelo Qwen/Qwen3.6-35B-A3B al formato propietario ATSE, publicada por atse-ai. El objetivo es ejecutar un modelo de mezcla de expertos (MoE) de 36.000 millones de parámetros totales con solo 3.000 millones activos por token en un ordenador de sobremesa, incluyendo equipos con GPU de 6 GB o 16 GB combinadas con memoria RAM del sistema. El formato ATSE permite que los expertos menos utilizados residan en RAM y se ejecuten en CPU, de modo que el modelo no necesita caber íntegramente en VRAM.

La relevancia del artefacto es precisamente su estrategia de despliegue: reduce el peso de 72 GB en bf16 a 21,7 GB en disco (media de 5,1 bits por peso), manteniendo una divergencia KL de 0,021 frente al original y un 96,7 % de coincidencia en el token más probable. Está pensado para el motor ATSE en Windows y Linux con GPU NVIDIA, e incluye un cabezal MTP para decodificación especulativa cuando resulta rentable.

La ficha describe los datos publicados en la model card y los metadatos de Hugging Face; muchos detalles de arquitectura y entrenamiento del modelo base no se detallan en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), 8 de 256 expertos activos por capa; modelo base transformer, detalles no disponibles |
| Parámetros totales | 36B (35B-A3B en el nombre del repositorio) |
| Parámetros activos | 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Formato ATSE propietario: variante Summa (~5,1 bits por peso de media; expertos en 5 bits con niveles desiguales para los más usados y matrices down, 4 bits calibrados con matriz de importancia para el resto, atención y cabeza en 8 bits, expertos compartidos en bf16); también versión completa bf16 sin pérdida (71,9 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.atse` (formato propietario del motor ATSE); no es SafeTensors ni GGUF. El original de Qwen está en SafeTensors |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.6-35B-A3B, una arquitectura MoE con 36B de parámetros totales y 3B activos por token, con 8 de 256 expertos activados en cada capa. El artefacto de atse-ai es una conversión cuantizada: el archivo Summa ocupa 22,7 GB en disco y combina expertos en 5 bits con niveles desiguales para los más utilizados y matrices down, expertos en 4 bits calibrados con matriz de importancia, atención y cabeza en 8 bits y expertos compartidos en bf16. El repo incluye un archivo `qwen3.6-35b-a3b-summa.route.json` con la frecuencia de uso de cada experto, que sirve para decidir qué expertos se mantienen en la GPU. También incluye una capa de borrador procedente del cabezal MTP del modelo base para decodificación especulativa.

El repositorio ofrece además una versión completa en bf16 en el formato ATSE (71,9 GB, 1.045 tensores) que la model card describe como idéntica byte a byte a los archivos SafeTensors de Qwen (revisión 345d467), verificada con `atse compare`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base, ya que la información proporcionada no los detalla.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, `conversational`).
- Razonamiento y explicaciones, medido a 150 tok/s en un RTX 5070 Ti de 16 GB según la model card.
- Generación de código: la calibración de calidad cubre ventanas de prosa, código y chat.
- Decodificación especulativa mediante el cabezal MTP incluido en el archivo.
- Gestión adaptativa de memoria: los expertos menos usados se ejecutan en CPU desde RAM.
- API compatible con OpenAI mediante `atse serve` en `http://127.0.0.1:8080/v1`.
- Aplicación de escritorio ATSE y enlace `atse://open?model=atse-ai/qwen3.6-35b-a3b-atse`.
- Soporte de tool calling, agentes o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en un PC de escritorio con GPU de 16 GB (por ejemplo, RTX 5070 Ti) y 32 GB de RAM: la model card reporta 150 tok/s y 0,19 s hasta el primer token con un usuario, lo que permite chat interactivo con un MoE de 36B sin GPU profesional.
- Chat en equipos con GPU de 6 GB: la división automática entre VRAM y RAM permite ejecutar el modelo a 35-46 tok/s en un GTX 1660 Ti con 32 GB de RAM (medición con una versión anterior del archivo y del motor).
- Integración con herramientas compatibles con la API de OpenAI: `atse serve` expone un endpoint local `http://127.0.0.1:8080/v1` que permite conectar el modelo a clientes y SDK ya existentes sin modificar código.
- Procesamiento de prompts largos: la lectura de prompts de 4K a 12K tokens alcanza 6.150 tok/s en RTX 5070 Ti, adecuado para resúmenes o análisis de documentos extensos.
- Atención a varios usuarios simultáneos: la model card reporta 173-181 tok/s with 4 usuarios y 223-243 tok/s con 8 usuarios en un RTX 5070 Ti (ATSE 0.1.9), aunque no indica si es un caso de uso recomendado.
- Escenarios con memoria muy restringida: el modelo arranca con GPU ≥ 6 GB y un mínimo conjunto de ~22 GB entre VRAM y RAM libre, lo que permite ejecutarlo en portátiles o estaciones con poca VRAM siempre que tengan RAM abundante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta medidas de fidelidad respecto al modelo bf16 y de velocidad:

| Métrica | Valor |
|---|---|
| Divergencia KL frente a bf16 | 0,021 (96 ventanas de texto: prosa, código, chat) |
| Coincidencia en el token más probable | 96,7 % |
| Generación con un usuario (RTX 5070 Ti 16 GB, ATSE 0.1.10) | 150 tok/s, primer token 0,19 s |
| Lectura de prompt de 4K-12K tokens (RTX 5070 Ti) | 6.150 tok/s |
| 4 usuarios / 8 usuarios (RTX 5070 Ti 16 GB, ATSE 0.1.9) | 173-181 / 223-243 tok/s totales |
| GTX 1660 Ti 6 GB + 32 GB RAM (archivo y motor anteriores) | 35-46 tok/s |

## Requisitos de hardware

- VRAM + RAM libre combinadas: ≥ ~22 GB para la variante Summa; la GPU debe tener al menos 6 GB.
- 24 GB de GPU o más: el modelo cabe casi por completo en VRAM; velocidad no medida.
- 16 GB de GPU + 16 GB de RAM o más: funciona por división; 150 tok/s en RTX 5070 Ti con 32 GB de RAM.
- 8-12 GB de GPU + 16-32 GB de RAM: funciona por división; velocidad no medida.
- 6 GB de GPU + 32 GB de RAM: funciona por división; 35-46 tok/s en GTX 1660 Ti.
- 6 GB de GPU + 16 GB de RAM: no funciona (solo ~12 GB de RAM libre, por debajo de los ~22 GB necesarios).
- Versión completa bf16: requiere ~72 GB entre VRAM y RAM, soporte ATSE ≥ 0.1.7; no probada a tamaño completo en el PC de pruebas del autor.
- Sistemas operativos: Windows y Linux con GPU NVIDIA y driver 580 o superior.
- Opciones de despliegue: motor ATSE (`atse pull`, `atse run`, `atse serve`) y aplicación de escritorio ATSE; no hay soporte conocido en llama.cpp, vLLM, Ollama ni TGI en la información disponible.
- Contexto más largo requiere algo más de memoria según la model card, sin cifra concreta.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Formato y tamaño | Licencia | Disposición |
|---|---|---|---|---|
| atse-ai/qwen3.6-35b-a3b-atse (Summa) | 36B / 3B | `.atse`, 22,7 GB (5,1 bits/parámetro) | Apache 2.0 | Motor ATSE en Windows y Linux |
| atse-ai/qwen3.6-35b-a3b-atse (bf16) | 36B / 3B | `.atse`, 71,9 GB | Apache 2.0 | Motor ATSE |
| Qwen/Qwen3.6-35B-A3B (original) | 36B / 3B | SafeTensors bf16, ~72 GB | Apache 2.0 | Mayoría de frameworks estándar |
| Otras alternativas MoE de tamaño similar | No disponible en la información proporcionada | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: no se aporta evaluación de alucinación ni de exactitud factual; como cualquier LLM, puede generar contenido incorrecto con aparente seguridad.
- Fidelidad cuantizada: la variante Summa tiene una divergencia KL de 0,021 y coincide en el token más probable el 96,7 % de las veces, por lo que existen diferencias menores frente al modelo original en algunas generaciones.
- Idiomas: no se especifica qué idiomas soporta el modelo base ni la conversión.
- Contexto: no se indica la longitud máxima de contexto del modelo; 12K tokens es el máximo ensayado en las medidas de velocidad.
- Dependencia del motor ATSE: los archivos `.atse` no son legibles por llama.cpp, vLLM, Ollama o TGI; requieren el motor ATSE y sus versiones recientes (0.1.9 o superiores para poder descargar este modelo).
- Requisitos de memoria agregados: aunque la GPU tenga 6 GB, el sistema necesita al menos ~22 GB entre VRAM y RAM libre; 6 GB de GPU con 16 GB de RAM no es suficiente.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base es de Alibaba/Qwen y conviene revisar las notas de licencia del repositorio original.
- Datos de benchmarks ausentes: no hay resultados públicos de MMLU, HumanEval ni GSM8K en la información disponible, por lo que las comparaciones de calidad con otros modelos no se pueden hacer con datos duros.
- Las mediciones de velocidad proceden de un único equipo de prueba (Ryzen 9 7900, 32 GB de RAM) y no son extrapolables a todas las configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/atse-ai/qwen3.6-35b-a3b-atse
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Revisión de referencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/tree/345d467b117d1fd5eda9b879a5988de9ae5f47a7
- Repositorio del motor ATSE: https://github.com/atse-ai/ATSE
- Instalador de Windows: https://raw.githubusercontent.com/atse-ai/ATSE/main/install.ps1
- Instalador de Linux: https://raw.githubusercontent.com/atse-ai/ATSE/main/install.sh
