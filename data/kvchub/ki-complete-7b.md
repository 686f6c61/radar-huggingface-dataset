# KvcHub/Ki-Complete-7B

## Resumen

Ki Complete 7B es un modelo de autocompletado de código desarrollado por KvcHub, un fine-tune de Qwen2.5-Coder-7B orientado exclusivamente a la finalización de código en editores (fill-in-the-middle). Su propósito no es la generación libre de código ni la conversación, sino escribir la sugerencia exacta que un programador necesita en cada momento: completar la línea en curso, abrir un bloque cuando una línea lo inicia, escribir la siguiente línea en una línea vacía o no escribir nada cuando no falta nada.

El modelo parte de la arquitectura transformer densa de Qwen2.5-Coder-7B, con 7.615.616.512 parámetros, y se ha adaptado mediante un LoRA de rango 64 (161 millones de parámetros entrenables) sobre las capas de atención y MLP, posteriormente fusionado en los pesos GGUF. Se distribuye principalmente como cuantización Q8_0 para llama.cpp (8,1 GB) y como adaptador PEFT separado, lo que permite ejecutarlo en local en un equipo de sobremesa con 16 GB de memoria o más.

Su relevancia actual reside en que ofrece un autocompletado de mayor precisión que la variante pequeña Ki Complete 1.5B manteniendo un despliegue totalmente local, sin dependencia de APIs externas. Está pensado para la extensión Ki Complete de VS Code y editores basados en Open VSX como Antigravity. La licencia Apache-2.0 y el formato GGUF facilitan su integración en flujos de desarrollo sin coste por token.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-Coder-7B) con fine-tune LoRA fusionado |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 (GGUF); adaptador LoRA en precisión original para PEFT |
| Idiomas soportados | Inglés (código y comentarios) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q8_0) y safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 7.600 millones de parámetros derivado de Qwen2.5-Coder-7B. Sobre esa base se aplicó un LoRA de rango 64 en todas las capas de atención y MLP, con 161 millones de parámetros entrenables. El entrenamiento se realizó en dos fases (PyTorch y después MLX) durante 396 pasos y 10,8 horas en un Apple M5 Pro, con aproximadamente 20.000 ejemplos vistos. La pérdida se calculó únicamente sobre el código faltante, no sobre el contexto, lo que orienta el modelo a producir exactamente la continuación y detenerse.

Los datos de entrenamiento consisten en 120.000 "momentos de editor" generados en el mismo formato que envía llama.cpp: un 41% a mitad de línea, un 35% en línea nueva, un 9% en huecos de hasta tres líneas y un 15% en situaciones donde no falta nada. Una cuarta parte de los ejemplos incluye fragmentos de otros archivos del mismo proyecto. El código proviene de archivos con licencias permisivas (MIT, Apache-2.0, BSD, ISC y similares) en 15 lenguajes del dataset codeparrot/github-code-clean, más un 10% de proyectos propios de KvcHub, excluyendo archivos de test y copias cercanas. La pérdida de validación en proyectos no vistos bajó de 0,449 a 0,381 tras el fine-tune. El formato de prompt es el fill-in-the-middle nativo de Qwen2.5-Coder, con las etiquetas fim_prefix, fim_suffix y fim_middle, y el modelo termina su respuesta con endoftext o fim_pad.

## Capacidades

- Autocompletado de código en línea (fill-in-the-middle): completa la línea en curso y se detiene, sin añadir texto sobrante.
- Apertura de bloques: cuando una línea inicia una estructura (función, clase, condicional), escribe el bloque correspondiente.
- Continuación en línea nueva: sugiere la siguiente línea coherente en una línea vacía.
- Abstención: no genera sugerencia cuando no falta nada, evitando ruido en el editor.
- Uso de contexto de proyecto: puede recibir fragmentos de otros archivos del mismo proyecto como contexto adicional mediante el separador de archivos.
- Compatibilidad con llama.cpp mediante el endpoint /infill y con PEFT/Hugging Face Transformers a través del adaptador LoRA.
- Soporte de 15 lenguajes de programación en el entrenamiento (Python, JavaScript, HTML, shell, entre otros).
- No es un modelo conversacional ni de razonamiento general: no está orientado a tool calling, agentes ni generación libre de código.

## Casos de uso

- Autocompletado en el editor: integrado en la extensión Ki Complete de VS Code o Antigravity, el modelo sugiere la continuación de la línea mientras se escribe, con una latencia típica de alrededor de 1 segundo en un Apple M5 Pro y reutilización de caché para sugerencias posteriores en la misma línea.
- Finalización de funciones a partir de una firma: al escribir la cabecera de una función, el modelo abre y completa el bloque con la lógica esperada, útil en Python, JavaScript o shell.
- Relleno de huecos en código existente: mediante el endpoint /infill de llama.cpp se puede solicitar la inserción de una o varias líneas entre un prefijo y un sufijo, adecuado para completar fragmentos incompletos en refactorizaciones.
- Asistencia local sin conexión: al ejecutarse con llama.cpp en el propio equipo, encaja en entornos con requisitos de privacidad donde no se permite enviar código a servicios en la nube.
- Integración en pipelines de desarrollo: el servidor llama-server expone una API HTTP local que puede conectarse a herramientas de edición, scripts de generación de código o asistentes internos.
- Contexto entre archivos: en proyectos con múltiples ficheros relacionados, se pueden pasar fragmentos de otros archivos como contexto para mejorar la coherencia de la sugerencia, aunque con un coste de latencia de varios segundos en la primera sugerencia.
- Evaluación de calidad de autocompletado: sirve como referencia para comparar estrategias de fill-in-the-middle con HumanEval-Infilling y con conjuntos de código real.

## Benchmarks y rendimiento

Resultados publicados por el autor, sobre tareas no vistas en entrenamiento, con la lógica de sugerencia de Ki Complete en llama.cpp (Q8_0, Apple M5 Pro):

| Métrica | Qwen2.5-Coder-7B | Ki Complete 7B | Ki Complete 1.5B |
|---|---|---|---|
| Código real (700 puntos, dos mitades): resto de la línea exacto | 47,4% / 36,6% | 49,7% / 37,7% | 43,1% / 35,7% |
| Igual, similitud con la respuesta correcta | 77,7% / 70,3% | 78,8% / 72,1% | No disponible |
| Igual, con fragmentos de archivos relacionados como contexto | 50,0% / 41,7% | 52,9% / 41,7% | 45,1% / 38,9% |
| Respuestas con líneas extra no solicitadas | 42% | 4% | 3% |
| Tokens escritos por sugerencia | 24 | 11 | 11 |
| HumanEval-Infilling, una línea faltante (1.033): tests superados | 94,6% | 95,0% | 89,4% |
| HumanEval-Infilling, varias líneas faltantes (1.000): tests superados | 54,1% | 53,5% | 53,4% |
| HumanEval-Infilling, hueco que empieza a mitad de línea (164): tests superados | 48,2% | 46,3% | 40,9% |
| Espera típica de una sugerencia en código real | 1,18 s | 1,00 s | 0,23 s |
| Espera típica con archivos relacionados como contexto | 5,2 s | 4,5 s | 1,1 s |

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 9 GB de memoria para la cuantización Q8_0 (archivo de 8,1 GB); el autor recomienda un equipo con 16 GB de memoria o más.
- GPU recomendadas: no se especifican modelos concretos; el autor reporta pruebas en Apple M5 Pro. Por tamaño, cabe en GPUs consumer con 12-16 GB de VRAM (por ejemplo, RTX 4070 Ti, RTX 4080, RTX 4090) y en GPUs profesionales como A100 o H100 con holgura.
- Cabe en GPU consumer: sí, en tarjetas con al menos 12 GB de VRAM para Q8_0; con cuantizaciones menores no documentadas podría reducirse el requisito.
- Opciones de despliegue: llama.cpp (llama-server con endpoint /infill), PEFT sobre Transformers con el adaptador LoRA, y la extensión Ki Complete para VS Code y editores Open VSX. No se documentan integraciones con vLLM, Ollama o TGI.
- Latencia y throughput: alrededor de 1,00 s por sugerencia en código real y 4,5 s con contexto de archivos relacionados en un Apple M5 Pro; las sugerencias posteriores en la misma línea son más rápidas gracias a la reutilización de caché del servidor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ki Complete 7B | 7.615.616.512 | No disponible | Autocompletado FIM | Apache-2.0 | GGUF Q8_0 y LoRA en Hugging Face |
| Qwen2.5-Coder-7B | 7.600 millones (aprox.) | No disponible | Generación de código general | Apache-2.0 | Hugging Face |
| Ki Complete 1.5B | No disponible | No disponible | Autocompletado FIM | No disponible | Hugging Face |

Frente a su modelo base, Ki Complete 7B mejora la precisión en el resto de la línea (49,7% frente a 47,4%) y reduce drásticamente las respuestas con líneas extra (4% frente a 42%), a costa de un rendimiento algo inferior en huecos que empiezan a mitad de línea (46,3% frente a 48,2%). Frente a Ki Complete 1.5B, es más preciso pero aproximadamente cuatro veces más lento (1,00 s frente a 0,23 s por sugerencia).

## Limitaciones y advertencias

- Velocidad: es más lento que Ki Complete 1.5B; alrededor de 1 segundo por sugerencia nueva en un Apple M5 Pro y más en equipos antiguos.
- Huecos arbitrarios: al estar entrenado para terminar líneas y detenerse, rinde ligeramente peor que el modelo base cuando se le piden rellenos que empiezan y acaban en puntos aleatorios a mitad de línea.
- Idioma: entrenado principalmente con código y comentarios en inglés; el soporte de otros idiomas naturales no está documentado.
- Contexto: la longitud máxima de contexto no se especifica en la información disponible.
- Uso comercial: licencia Apache-2.0, que permite uso comercial; el modelo es una versión modificada de Qwen2.5-Coder-7B, también Apache-2.0, y debe conservarse la atribución correspondiente.
- Sesgos y alucinación: no se documentan sesgos específicos; como modelo de autocompletado, puede generar código sintácticamente plausible pero incorrecto, por lo que requiere revisión humana.
- Seguridad: el autor indica que los archivos de entrenamiento se escanearon en busca de claves y tokens, y que la extensión no sugiere cadenas con forma de clave que no estén ya en el archivo; esta garantía aplica a la extensión, no necesariamente a un uso directo del modelo.
- Contexto entre archivos: la primera sugerencia con contexto de archivos relacionados tarda varios segundos, por lo que la extensión lo desactiva por defecto para este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KvcHub/Ki-Complete-7B
- Modelo base Qwen2.5-Coder-7B: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Ki Complete 1.5B: https://huggingface.co/KvcHub/Ki-Complete-1.5B
- Extensión en Visual Studio Marketplace: https://marketplace.visualstudio.com/items?itemName=KvcHub.ki-complete
- Extensión en Open VSX: https://open-vsx.org/extension/kvchub/ki-complete
- Sitio del autor: https://kvchub.com/#ki-complete
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/github-code-clean
