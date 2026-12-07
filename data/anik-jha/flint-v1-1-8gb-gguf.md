# anik-jha/Flint-v1.1-8GB-GGUF

## Resumen

Flint v1.1 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por RecursiveSI, orientado a generación de código y razonamiento. Esta ficha concreta, publicada por el usuario anik-jha, no es el modelo original sino una versión podada a nivel de expertos (expert pruning) y cuantizada en formato GGUF, diseñada específicamente para que el modelo quepa en una GPU de 8 GB manteniendo un contexto de 32K. El modelo base cuenta con 20.848.267.040 parámetros totales según los safetensors del repositorio original.

La innovación principal de esta build es la aplicación de la técnica REAP (explicada en el paper "Half the Experts, All the Code", arXiv:2607.16721): se elimina el 50% de los expertos de cada capa, conservando los 128 de 256 que más contribuyen en texto mayoritariamente de código. Según la model card, los expertos suponen el 95% de los parámetros de Flint, por lo que esta poda es lo que permite reducir el tamaño del archivo de 11,1 GB (UD-IQ2_XXS sin podar) a 6,1 GB.

El resultado es un modelo que, según las mediciones del autor, ocupa 6,8 GB de VRAM con contexto de 32K y caché KV en 8 bits, lo que deja margen en tarjetas de 8 GB. Es relevante ahora porque permite ejecutar localmente un MoE de ~20.000 millones de parámetros en hardware de consumo, algo que el modelo sin podar no permite. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; 47 capas principales con 256 expertos cada una, 6 expertos activos por token y capa, más un experto compartido por capa; las 2 primeras capas no tienen expertos |
| Parametros totales | 20.848.267.040 (modelo base, safetensors); tras poda REAP50 se conserva el 50% de los expertos por capa |
| Parametros activos | 6 expertos de 128 por capa tras la poda (más el experto compartido); número exacto de parámetros activos no disponible |
| Longitud de contexto | 32.768 tokens (32K) en la configuración medida; también se reportan mediciones a 16K |
| Tipos de cuantizacion | GGUF: UD-IQ2_XXS (build de 8 GB) y UD-Q3_K_XL (build de 12 GB); caché KV en q8_0 (8 bits) o 16 bits |
| Idiomas soportados | No disponible (la model card solo menciona inglés para las pruebas; otros idiomas no se medirán) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); requiere release b11803 o superior, verificado con el commit 36cbf415 |

## Arquitectura y entrenamiento

Flint v1.1 es un transformer con arquitectura mixture-of-experts: cada una de sus 47 capas principales contiene un pool de 256 sub-redes (expertos) y, para cada token, el modelo enruta hacia 6 expertos de ese pool, además de un experto compartido que usa siempre. Las dos primeras capas carecen de expertos. Los expertos concentran aproximadamente el 95% de los parámetros del modelo, lo que hace que la poda a nivel de experto sea la vía más eficaz para reducir tamaño sin tocar atención ni capas densas.

Esta build concreta no reentrena el modelo: parte de los archivos cuantizados de unsloth (UD-IQ2_XXS de 11,1 GB para la variante de 8 GB y UD-Q3_K_XL de 17,3 GB para la de 12 GB) y aplica una selección de expertos basada en REAP. Para puntuar los expertos se pasaron 6,4 millones de tokens por el archivo de 8 bits de unsloth: 2.047 conversaciones en el formato de chat propio de Flint (35% instrucciones de código, 30% chat general, 17,5% logs de sesiones de agente de código, 17,5% conversaciones de tool-use) más 768 respuestas de razonamiento del propio Flint v1.1. Cada experto recibió una puntuación REAP que combina la dependencia del modelo respecto a ese experto por token y la magnitud de su contribución, promediada sobre los tokens en que se usó. Se conservaron los 128 mejores de cada capa (llama.cpp exige el mismo número por capa). La verificación tensor a tensor (779 tensores) confirma que los expertos conservados y el resto de pesos coinciden byte a byte con el archivo de unsloth. La selección resultó estable: al dividir el corpus en dos mitades, las dos selecciones coincidían en 123 de 128 expertos en la capa mediana y en 121 en la capa menos similar. No se dispone de información sobre el entrenamiento original de Flint v1.1 (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento: Flint siempre razona antes de responder; su plantilla de chat no incluye interruptor para desactivar ese modo.
- Generación de código: es el foco declarado de la build; el autor verificó que responde a un prompt de código con una función Python correcta en las 12 entradas de prueba.
- Tool calling / function calling: el corpus de selección de expertos incluyó un 17,5% de conversaciones de tool-use.
- Uso como agente de código: el corpus incluyó logs de sesiones de agente de programación (17,5%).
- Conversación multi-turno: soportada mediante la plantilla de chat de Flint y la caché KV configurable.
- Capacidades multilingües: no disponibles; la model card advierte que idiomas distintos del inglés no se medirán y pueden degradarse más que el código.
- Conocimiento general: presente pero no medido en esta build; el autor avisa de que puede cambiar más que el rendimiento en código.

## Casos de uso

- Asistencia de código en local sobre GPU de consumo: con 6,8 GB de VRAM a 32K de contexto, el modelo puede ejecutarse en una tarjeta de 8 GB mediante llama-server, permitiendo autocompletado y generación de funciones sin depender de la nube.
- Agente de programación con tool calling: al haberse conservado los expertos más usados en conversaciones de function calling y logs de agentes, es adecuado para pipelines que encadenan llamadas a herramientas y edición de archivos en sesiones multi-paso.
- Revisión y refactorización de código en contexto largo: la ventana de 32K permite cargar módulos completos o varios archivos y pedir cambios coherentes entre ellos.
- Generación de tests unitarios: el modo de razonamiento obligatorio favorece la descomposición del problema antes de escribir el test, útil en flujos de CI que generan pruebas a partir de especificaciones.
- Prototipado en estaciones de trabajo sin GPU dedicada grande: el build de 12 GB (9,5 GB de archivo, 10,0 GB de VRAM a 32K con KV de 8 bits) encaja en tarjetas de 12 GB para tareas de código con más margen de memoria.
- Experimentación con poda de expertos: los archivos `selections/flint11-reap50.json` y `eval/provenance.json` permiten reproducir la selección y auditar el proceso, útil para investigadores que estudian técnicas REAP.
- Sustitución local de modelos densos en tareas de código: al mantener el 50% de expertos con un MoE de ~20.000 millones de parámetros totales, ofrece una alternativa con mayor capacidad nominal que modelos densos pequeños que cabrían en la misma VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las puntuaciones de HumanEval+, MBPP+ y LiveCodeBench para ambos builds y para el modelo sin podar están "being measured" y se añadirán más adelante. Como única verificación cualitativa, el autor reporta que cada build arranca en llama.cpp y responde a un prompt de código con una función Python correcta en las 12 entradas de prueba, y que las builds podadas de Flint 1.0 a veces razonaban más tiempo que el modelo completo.

## Requisitos de hardware

- VRAM estimada (build de 8 GB, contexto 32K, caché KV q8_0): 6,8 GB; con caché KV de 16 bits: 7,2 GB; a 16K de contexto con KV de 8 bits: 6,5 GB.
- VRAM estimada (build de 12 GB, contexto 32K, caché KV q8_0): 10,0 GB; con KV de 16 bits: 10,5 GB; a 16K con KV de 8 bits: 9,8 GB.
- Tamaño de archivo: 6,1 GB (8 GB) y 9,5 GB (12 GB); Hugging Face muestra 6,58 GB para el primero porque cuenta 1 GB como 1.000 MB.
- GPU: cabe en tarjetas de 8 GB (con aproximadamente 1,2 GB de margen según la medición del autor) y de 12 GB. Las mediciones se realizaron en una NVIDIA DGX Spark, con memoria unificada CPU/GPU, no en una tarjeta dedicada de 8 o 12 GB.
- Despliegue: llama.cpp release b11803 o superior (verificado con el commit 36cbf415). Ejemplo de la model card: `llama-server -m Flint-v1.1-8GB-REAP50-UD-IQ2_XXS.gguf -ngl 99 -c 32768 -ctk q8_0 -ctv q8_0 -fa on --temp 1.0 --top-p 0.95 --top-k 20`.
- Parámetros de muestreo recomendados por Recursive: temperatura 1.0, top-p 0.95, top-k 20.
- LM Studio y Ollama no han sido probados según el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint v1.1 8GB (esta build, REAP50) | ~20,8 B totales (50% de expertos conservados) | 32K | Código y razonamiento, MoE podado | Apache 2.0 | GGUF en Hugging Face |
| Flint v1.1 12GB (REAP50) | ~20,8 B totales (50% de expertos conservados) | 32K | Código y razonamiento, MoE podado | Apache 2.0 | GGUF en Hugging Face |
| Flint v1.1 sin podar (unsloth UD-IQ2_XXS) | 20,8 B totales | 32K | Código y razonamiento, MoE completo | Apache 2.0 (modelo base) | GGUF en unsloth |
| Flint v1.1 sin podar (unsloth UD-Q3_K_XL) | 20,8 B totales | 32K | Código y razonamiento, MoE completo | Apache 2.0 (modelo base) | GGUF en unsloth |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de otros desarrolladores; la comparación anterior se limita a variantes del mismo modelo base. Modelos comparables de otros autores: no disponible en la información proporcionada.

## Limitaciones y advertencias

- La poda del 50% de expertos puede degradar tareas distintas del código; el autor advierte que el uso multi-paso con herramientas, el contexto largo, el conocimiento general y los idiomas distintos del inglés no se medirán y pueden cambiar más que el código.
- El modo de razonamiento es obligatorio y no se puede desactivar desde la plantilla de chat; conviene fijar un límite de longitud de respuesta (`max_tokens` o `-n`) porque las builds podadas de Flint 1.0 a veces seguían razonando sin terminar y razonaban más que el modelo completo.
- Las puntuaciones de benchmarks de código (HumanEval+, MBPP+, LiveCodeBench) no estaban disponibles en el momento de la ficha; la única validación publicada es cualitativa (12 entradas de prueba).
- Las mediciones de memoria se hicieron en una DGX Spark con memoria unificada, no en una GPU dedicada de 8 o 12 GB; el consumo real en tarjetas dedicadas puede diferir.
- La selección de expertos se optimizó con un corpus mayoritariamente de código; el sesgo hacia código en la poda es una limitación estructural de esta build.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento tras la poda en dominios no medidos.
- Requiere llama.cpp b11803 o superior; LM Studio y Ollama no han sido probados, lo que limita la integración con herramientas de despliegue habituales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anik-jha/Flint-v1.1-8GB-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Paper de referencia (método REAP): https://arxiv.org/abs/2607.16721
- Archivos de selección y procedencia incluidos en el repo: `selections/flint11-reap50.json` y `eval/provenance.json`
- llama.cpp (release b11803 o superior): no disponible en la información proporcionada
- Archivos cuantizados de unsloth para Flint v1.1: no disponible en la información proporcionada
