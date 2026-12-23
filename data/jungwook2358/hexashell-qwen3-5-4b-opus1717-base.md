# jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Base

## Resumen

HexaShell-Qwen3.5-4B-Opus1717-Base es un modelo multimodal de tipo image-text-to-text obtenido mediante ajuste supervisado (SFT) sobre Qwen/Qwen3.5-4B, publicado por el usuario jungwook2358 en Hugging Face. El modelo está orientado a robótica: su corpus de entrenamiento proviene de la colección LIBERO, un conjunto de referencia de tareas robóticas, y genera respuestas completas que incluyen literales numéricos, lo que sugiere su uso para producir acciones o comandos numéricos a partir de entradas visuales y textuales.

El ajuste se realizó con 13.183 ejemplos procedentes de 1.717 pares de tarea y semilla, durante una época y 412 actualizaciones de optimizador, con tamaño de lote global de 32 y congelando el codificador de visión y el merger del modelo base. El repositorio contiene los pesos finales en BF16 y el procesador, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de investigación en robótica.

Su relevancia radica en que ofrece una alternativa abierta y de tamaño moderado (4,5 mil millones de parámetros) para tareas de robótica basadas en visión y lenguaje, entrenada específicamente sobre datos de manipulación de LIBERO y con instrucciones de rol propias del ecosistema HexaShell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen3.5-4B; codificador de visión y merger congelados durante el ajuste |
| Parametros totales | 4.539.265.536 (aproximadamente 4,54 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio publica pesos en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); tamaño del repositorio: 9,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal con codificador de visión, y aplica un ajuste supervisado (SFT) específico para robótica. Durante el entrenamiento se mantuvieron congelados el codificador de visión y el merger, de modo que el ajuste se concentra en la parte lingüística y de generación de respuestas. El corpus de entrenamiento consta de 1.717 pares de tarea y semilla exitosos de la colección LIBERO, que se expandieron a 13.183 ejemplos; se realizó una única época con 412 actualizaciones de optimizador, lote global de 32 y lote final parcial.

El modelo está diseñado para generar la respuesta completa, incluidos los literales numéricos, lo que encaja con la producción de acciones o valores discretos en entornos de manipulación robótica. El corpus incluye 66 episodios con índices de estado inicial 25 o 26, un detalle relevante para interpretar comparaciones en tareas y entornos concretos. No se documentan técnicas adicionales como RLHF, DPO o decodificación especulativa en la información disponible.

## Capacidades

- Generación de texto condicionada por imagen (pipeline image-text-to-text), orientada a la interpretación de escenas y la producción de respuestas accionables.
- Generación de literales numéricos completos, adecuada para emitir acciones o parámetros numéricos en tareas robóticas.
- Ajuste específico sobre tareas de manipulación de LIBERO, lo que le confiere especialización en ese dominio.
- Capacidad conversacional declarada en las etiquetas del repositorio.
- Soporte de instrucciones de rol propias del ecosistema HexaShell y de un protocolo de generación específico.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento (etiquetas think), visión adicional o audio: no disponible en la información proporcionada.

## Casos de uso

- Manipulación robótica en simulación: el modelo recibe observaciones visuales y una instrucción en lenguaje natural y genera la respuesta completa con literales numéricos, lo que permite mapear directamente la salida a comandos de acción en entornos LIBERO.
- Evaluación de políticas robóticas: al estar ajustado sobre pares tarea-semilla exitosos de LIBERO, sirve como línea base para comparar políticas de manipulación en tareas y entornos concretos, teniendo en cuenta los índices de estado inicial 25 y 26 presentes en el corpus.
- Generación de datos sintéticos para entrenamiento: puede producir trayectorias o respuestas numéricas a partir de entradas visuales, útiles para ampliar conjuntos de datos de robótica antes de validarlos en simulación.
- Investigación en visión-lenguaje-acción: su tamaño moderado (4,54 mil millones de parámetros) y su licencia Apache 2.0 lo hacen adecuado para experimentos académicos reproducibles en entornos con recursos limitados.
- Integración en pipelines de transformers: al publicarse en safetensors con librería transformers y el procesador correspondiente, puede cargarse directamente en flujos de inferencia existentes para prototipado rápido.
- Validación previa a hardware: el propio autor recomienda validar las acciones generadas en simulación antes de cualquier uso en hardware real, por lo que encaja en fases de verificación de políticas antes del despliegue físico.
- Asistencia conversacional especializada en robótica: las etiquetas indican capacidad conversacional, lo que permite diálogos multi-turno sobre tareas de manipulación, siempre que se respete el protocolo de generación del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,54 mil millones de parámetros en BF16, los pesos ocupan aproximadamente 9,1 GB, por lo que se necesita algo más de esa cantidad de VRAM para cargar el modelo completo en precisión BF16.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el modelo es compatible con GPU de gama alta de consumo y con GPU de centro de datos, pero no se documentan modelos concretos.
- Cabe en GPU de consumo: no disponible de forma explícita; el tamaño de pesos en BF16 (aproximadamente 9,1 GB) sugiere que requiere GPU con al menos 12-16 GB de VRAM en BF16, aunque no se confirma en la información.
- Opciones de despliegue: transformers (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus1717-Base | 4,54 mil millones | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (jungwook2358) |
| Qwen/Qwen3.5-4B (modelo base) | No disponible en la información | No disponible | No disponible | No disponible en la información | Hugging Face (Qwen) |
| Alternativas de robótica visión-lenguaje-acción | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa disponible es con el modelo base Qwen/Qwen3.5-4B, del que este modelo es un ajuste supervisado con codificador de visión y merger congelados. No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta de forma explícita; al generar literales numéricos completos, existe riesgo de producir acciones incorrectas, por lo que el autor recomienda validar en simulación antes de usar en hardware.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles; las etiquetas del repositorio no especifican idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveat de producción: el modelo está ajustado sobre un corpus específico de LIBERO (1.717 pares tarea-semilla, 13.183 ejemplos) y su rendimiento fuera de ese dominio no está documentado; el corpus incluye 66 episodios con índices de estado inicial 25 o 26, lo que debe tenerse en cuenta al interpretar comparaciones.
- Requiere usar la misma revisión del modelo y del procesador, junto con las instrucciones de rol de HexaShell y el protocolo de generación correspondiente; no hacerlo puede degradar los resultados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso o validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Base
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
