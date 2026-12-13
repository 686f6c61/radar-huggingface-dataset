# asketeddy/gooo-shared-judgment-tiny-v1

## Resumen

gooo-shared-judgment-tiny-v1 es un modelo minúsculo publicado por el usuario asketeddy en Hugging Face, orientado a la construccion asistida de programas en Gooo, un lenguaje de metaprogramacion basado en Go. El modelo actua como un "juez local" que sugiere una unica direccion de ensamblaje de grafos de programa; una vez construido el grafo compilado, las ejecuciones posteriores sobre nuevas entradas se realizan sin llamadas adicionales al modelo. Esta concepcion lo aleja de los LLM generativos convencionales y lo situa como un componente de decision discreta dentro de un pipeline de compilacion.

El repositorio ocupa aproximadamente 0,1 GB y los pesos publicados son de tipo ternario (trits empaquetados a cinco por byte, es decir, unos 1,6 bits almacenados por elemento de matriz), con sesgos en FP32. La model card describe experimentos de cuantizacion PTQ y QAT con ficheros de pesos de 3.854 bytes cada uno, frente a 74.624 bytes en la cohorte FP32. El modelo declara soporte para ingles y coreano, licencia MIT y etiquetas que lo vinculan a Go, metaprogramacion y modelos tiny.

Su relevancia actual es acotada pero interesante: demuestra un patron de uso en el que un modelo diminuto guia una sola vez la construccion de un artefacto determinista y luego se retira del bucle de ejecucion, reduciendo el coste por peticion a tiempo de CPU. No obstante, no hay informacion publica sobre arquitectura de red, numero de parametros, contexto o benchmarks estandar, por lo que su evaluacion como modelo de proposito general es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decision discreta integrado en el compilador Gooo; no se detalla la topologia de red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ternaria (trits empaquetados a 5 por byte, ~1,6 bits por elemento de matriz); sesgos en FP32; variantes PTQ y QAT |
| Idiomas soportados | en, ko |
| Licencia | MIT |
| Formato de pesos | no disponible (la model card menciona ficheros de pesos de 3.854 bytes con sesgos FP32, sin especificar safetensors ni GGUF) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo (transformer, MoE, SSM u otra). Lo que si se detalla es su funcion: un modelo de eleccion entera que, dado un contexto de ordinal de campo con nombre, transfiere decisiones de seleccion a alternativas de campo dentro de constructores de registro en Gooo. La model card indica que las entradas de caso y las salidas esperadas quedan excluidas del contexto, lo que sugiere un entrenamiento supervisado sobre decisiones de ensamblaje mas que sobre generacion de texto libre.

En cuanto a cuantizacion, se documentan dos pilotos, uno de post-training quantization (PTQ) y otro de quantization-aware training (QAT), que ejecutan una peticion sobre el compilador limpio `cb316851` y alcanzan 15/15 campos de seleccion y 14/14 salidas compiladas con 18.752 bytes de tensor residente cada uno. Las matrices reales empaquetan cinco trits por byte y cada fichero completo de pesos pesa 3.854 bytes incluyendo sesgos FP32. La model card corrige explicitamente una descripcion anterior de "2 bits" y aclara que 1,58 bits describe el contenido de informacion ternaria. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decision de ensamblaje de grafos de programa Gooo: sugiere una direccion de construccion una sola vez por peticion.
- Seleccion de alternativas de campo en constructores de registro, con un presupuesto de intentos configurable (1/2/4/8).
- Transferencia de un modelo de eleccion entera a alternativas de campo mediante contexto de ordinal de campo con nombre.
- Ejecucion determinista posterior: una vez compilado el grafo, las suites en tiempo de ejecucion realizan cero llamadas al modelo.
- Soporte de idiomas en ingles y coreano segun los metadatos del repositorio.
- No se documentan capacidades de generacion de texto libre, codigo general, matematicas, vision, audio, tool calling ni razonamiento multi-paso mas alla del caso de uso especifico descrito.

## Casos de uso

- Construccion asistida de grafos Gooo en un compilador: el modelo propone una direccion de ensamblaje para los inputs actuales y el compilador retiene el grafo compilado, de modo que las ejecuciones posteriores no requieren inferencia.
- Seleccion de campos en constructores de registro: con un presupuesto de intentos de 1 a 8, el modelo elige entre alternativas de expresion declaradas, alcanzando 15/15 campos de seleccion y 14/14 salidas compiladas en el presupuesto completo.
- Optimizacion de coste en pipelines de compilacion: al eliminar las llamadas al modelo tras la primera construccion, el coste por comando se reduce a tiempo de CPU (medianas de comando de unos 323-349 ms frente a predicciones de 18-31 microsegundos).
- Despliegue en entornos con memoria muy restringida: los pesos ternarios de 3.854 bytes por fichero permiten incluir el modelo en binarios o artefactos de compilacion sin dependencias de GPU.
- Validacion de decisiones de ensamblaje en CI: la model card documenta cohortes instaladas con 24 controles frescos y seis repeticiones guardadas, lo que encaja con verificaciones automatizadas de que las decisiones del modelo coinciden con las esperadas.
- Experimentacion en cuantizacion extrema: los pilotos PTQ y QAT con empaquetado de cinco trits por byte sirven como referencia para estudiar el impacto de la cuantizacion ternaria en tareas de decision discreta.
- Investigacion en metaprogramacion con modelos tiny: el patron de "una sugerencia, luego ejecucion determinista" es replicable en otros lenguajes o DSL con presupuestos de intentos acotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card unicamente reporta metricas internas de los experimentos de ensamblaje:

| Metrica | Valor reportado |
|---|---|
| Campos de seleccion completados (presupuesto 1/2/4/8) | 6/9/12/15 de 15 |
| Casos de seleccion completos (presupuesto total) | 5/5 |
| Salidas compiladas con nombre (presupuesto total) | 14/14 |
| Campos de salida de registro (presupuesto total) | 21/21 |
| Mediana de prediccion FP32 fresca (construccion de campos) | 18,792 microsegundos |
| Mediana de prediccion a presupuesto completo (ensamblaje de campos) | 31,625 microsegundos |
| Mediana de comando completo (modelo/determinista) | 323,462 ms / 324,194 ms |
| Bytes de tensor residente por peticion ternaria | 18.752 bytes (frente a 74.624 bytes en FP32) |
| Tamano de fichero de pesos ternario | 3.854 bytes (incluye sesgos FP32) |
| Mediana de prediccion ternaria fresca | 18,792 microsegundos |

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; los pesos ternarios ocupan 3.854 bytes por fichero y el tensor residente 18.752 bytes, por lo que la inferencia puede ejecutarse en CPU.
- GPU recomendadas: no se especifica ninguna; el modelo esta disenado para ejecutarse junto al compilador Gooo en el mismo proceso, sin aceleracion por GPU documentada.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU, dado el tamano de los pesos.
- Opciones de despliegue: integracion directa en el compilador Gooo y sus ejecutables locales; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: medianas de prediccion de 18-31 microsegundos; medianas de comando completo de 323-349 ms, que incluyen compilaciones nativas de Go y procesos hijos. El uso de CPU a nivel de host no se ha medido.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada modelos comparables de la misma categoria (modelos tiny de decision integrados en compiladores de lenguajes de metaprogramacion con pesos ternarios). Los modelos generativos de proposito general no son alternativas equivalentes por funcion ni por regimen de despliegue.

## Limitaciones y advertencias

- Ambito muy restringido: el modelo no es un LLM generativo de proposito general y no se documentan capacidades de texto, codigo o razonamiento fuera del ensamblaje de programas Gooo.
- Datos ausentes: no se publican arquitectura, numero de parametros, longitud de contexto ni composicion del dataset de entrenamiento, lo que impide evaluar sesgos y robustez con rigor.
- Rendimiento no validado fuera del ecosistema Gooo: las metricas reportadas son internas y dependen de compiladores concretos (`7acccf56`, `f6da667e`, `48f70275`, `cb316851`).
- Riesgo de alucinacion no medido: al tratarse de un modelo de decision discreta, el fallo se manifiesta como seleccion incorrecta de campos o direcciones de ensamblaje, no como texto inventado; no hay tasas de error publicadas fuera de las cohortes descritas.
- Limitaciones de idioma: solo se declaran ingles y coreano; no hay garantia de comportamiento en castellano.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- Madurez: repositorio con cero descargas y cero likes en el momento de la consulta, creado en octubre de 2026; no hay evidencia de adopcion externa.
- Dependencia de versiones concretas del compilador: los resultados pueden no reproducirse con otras revisiones de Gooo.

## Enlaces

- Hugging Face: https://huggingface.co/asketeddy/gooo-shared-judgment-tiny-v1
- Compiler PR1228: https://github.com/kimjooyoon/meta-ontology-go/pull/1228
- Compiler PR1225: https://github.com/kimjooyoon/meta-ontology-go/pull/1225
- Followup PR14 (gooo-neural-decision-experiments): https://github.com/kimjooyoon/gooo-neural-decision-experiments/pull/14
- Papers referenciados en los tags: arxiv:2006.08381, arxiv:1611.01989, arxiv:2402.17764
