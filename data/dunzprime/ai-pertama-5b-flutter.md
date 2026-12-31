# DUNZPRIME/ai-pertama-5b-flutter

## Resumen
`DUNZPRIME/ai-pertama-5b-flutter` es un adaptador LoRA en formato PEFT (no fusionado) entrenado sobre el modelo base `unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit` de Alibaba (familia Qwen3) por el usuario DUNZPRIME. El adaptador esta especializado en generacion de codigo Flutter/Dart (Dart 3, Material 3), con 999.161.856 parametros de adaptador (rank 484, alpha 484) distribuidos en 7 modulos lineales por capa en las 36 capas del transformer base, que permanece congelado con sus 4.022.468.096 parametros.

El autor presenta el conjunto como un modelo de "5,02B" sumando base y adaptador, aunque los pesos desplegables en este repositorio son el adaptador LoRA (4,0 GB) mas el modelo base cuantizado a 4 bits al que hay que aplicarlo. El entrenamiento se hizo con TRL y Unsloth en una GPU Kaggle T4, con `max_len=2048`, 260 pasos, batch efectivo 8 y `train_loss` de 0.2094 en 3780 s, sobre los datasets `DUNZPRIME/ai-pertama-flutter-2` (14.363 filas) y 4.000 ejemplos aumentados de `DUNZPRIME/ai-pertama-flutter-1m`.

Es relevante porque combina un base instruct ligero y economico (Qwen3-4B Instruct 2507) con una especializacion intensiva en un framework concreto, y el autor publica variantes derivadas fusionadas en 16 bits y en GGUF Q4_K_M para llama.cpp/Ollama. Por ahora el repositorio tiene 0 descargas y 1 like, es de reciente creacion (diciembre de 2026) y no aporta evaluacion cuantitativa, por lo que su utilidad practica esta sin verificar de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3) con adaptador LoRA PEFT (no fusionado) |
| Parametros totales | ~5,02 B en el computo del autor (4,022 B base congelado + 0,999 B adaptador LoRA); los pesos base efectivos tras fusion son 4,02 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens declarados como `max_len` de entrenamiento; la ventana nativa del base Qwen3-4B no se indica en el repositorio |
| Tipos de cuantizacion | Base de entrenamiento en 4 bits (bnb-4bit) aplicada sobre el base Instruct-2507; variante publicada en GGUF Q4_K_M y en 16 bits fusionado; no se documentan otras cuantizaciones |
| Idiomas soportados | indonesio (id) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); hay publicaciones derivadas en GGUF y en 16 bits fusionado |

## Arquitectura y entrenamiento
El modelo base es Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 36 capas con 4.022.468.096 parametros, cargado en la version `unsloth-bnb-4bit` para el entrenamiento. Sobre el se aplica un LoRA de rank 484 y alpha 484 en 7 modulos lineales por capa (36 capas), que suma 999.161.856 parametros, aproximadamente el 25 % del total base. La topologia de atencion, la normalizacion y las innovaciones propias de Qwen3 (entre ellas, por ejemplo, el modo de razonamiento del base) no se documentan en la model card; el autor unicamente describe el uso de etiquetas think por parte del base sin detallar su tratamiento en el adaptador.

El entrenamiento indica 14.363 filas de `DUNZPRIME/ai-pertama-flutter-2` y 4.000 ejemplos aumentados del dataset `DUNZPRIME/ai-pertama-flutter-1m`, con configuracion `max_len=2048`, 260 pasos, batch 1×8, learning rate `2e-4`, fp16 en una GPU Kaggle T4 y una duracion de 3780,3 s (`train_samples_per_second` 0,55, `train_steps_per_second` 0,069, `train_loss` 0,2094). No se documenta la composicion de los datasets, el numero de tokens consumidos, si se aplico RLHF/DPO/SFT adicional sobre el base ni criterios de evaluacion. Los datos representan una carga muy baja en terminos de pasos y tokens: es suficiente para una especializacion acotada en sintaxis y ejemplos Flutter, pero no para un ajuste profundo del comportamiento del base.

## Capacidades
- Generacion de texto general e instrucciones: hereda las capacidades instruct del base Qwen3-4B-Instruct-2507, sin evaluacion propia.
- Generacion de codigo en Dart y Flutter: widgets, arquitectura de aplicaciones, ajustes segun Dart 3 y Material 3, segun afirma el autor.
- Soporte bilingue indonesio-ingles, declarado en los metadatos y en el dataset.
- Tool calling y function calling: no documentado; se desconoce si la especializacion LoRA conserva el comportamiento del base en este aspecto.
- Agentes y razonamiento multi-paso: no documentado.
- Vision, audio u otras modalidades: no disponibles.
- Modo de razonamiento: el base Qwen3 suele usar etiquetas think; en esta model card no se describe como funciona tras el LoRA.

## Casos de uso
- Autocompletado y generacion de widgets Flutter en el editor: el adaptador se incorpora sobre un base Qwen3-4B cargado localmente y se usa para sugerir `StatefulWidget`, `StatelessWidget`, `ThemeData` o `ListView.builder` a partir de un prompt corto, con 2.048 tokens de contexto suficiente para un fichero Dart y su cabecera de imports.
- Migracion de codigo a Material 3: revisar pantallas existentes y proponer cambios a componentes M3 (`NavigationBar`, `FilledButton`, `ColorScheme.fromSeed`), aprovechando que el entrenamiento se declara dirigido a Material 3.
- Generacion de pruebas de widget en Flutter: a partir de un `Widget` objetivo, producir un `testWidgets` con `pumpWidget` y `find.byKey`, tarea tipica de projectos Flutter y con formato muy repetitivo para un modelo microespecializado.
- Asistente de mantenimiento de repositorios: integrar el modelo en un script que analice diffs Dart/Flutter y proponga correcciones de API deprecadas en Dart 3, usando tool calling si se confirma que el base lo conserva.
- Explicacion de errores de compilacion de Flutter: introducir el mensaje de error del compilador y el fragmento relevante y pedir una causa probable y un parche, con la ventana de 2.048 tokens como limite.
- Formacion y onboarding de desarrolladores en Indonesia: con soporte id/en, sirve para generar explicaciones de conceptos Flutter en indonesio mientras el codigo permanece en ingles, algo util en equipos de outsourcing.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica del autor es el entrenamiento: `train_runtime` 3780,2956 s, `train_samples_per_second` 0,55, `train_steps_per_second` 0,069 y `train_loss` 0,2094. No hay datos de MMLU, HumanEval, GSM8K ni de evaluacion especifica de Dart/Flutter.

## Requisitos de hardware
- VRAM para el adaptador: el adaptador se aplica sobre el base Qwen3-4B; la model card no da cifras. La base usada en entrenamiento es bnb-4bit (aprox. 2,3-2,5 GB en pesos, mas overhead de activaciones y KV cache). En 16 bits fusionado, serian del orden de 8 GB de pesos, mas KV cache y overhead de runtime.
- GPU recomendadas: el autor solo menciona Kaggle GPU T4 (16 GB) para el entrenamiento; para inferencia, cualquier GPU consumer con 8-16 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) es una opcion razonable con cuantizacion 4 bits; A100/H100 se reservan para despliegue con lotes grandes y contexto mayor al entrenado.
- Consumer GPU: probablemente si en 4 bits y con contexto acotado a 2.048 tokens, pero no hay mediciones publicadas.
- Opciones de despliegue: transformers con el adaptador PEFT sobre el base; vLLM con la variante fusionada 16 bits `DUNZPRIME/ai-pertama-5b-flutter-merged`; llama.cpp/Ollama con la variante `DUNZPRIME/ai-pertama-5b-flutter-GGUF` (Q4_K_M); text-generation-inference aparece en las etiquetas del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| `DUNZPRIME/ai-pertama-5b-flutter` | 4,02 B base + 0,999 B LoRA (computo del autor: 5,02 B) | 2.048 (entrenamiento declarado) | Flutter/Dart, id/en | Apache 2.0 | Solo loss de entrenamiento |
| `unsloth/Qwen3-4B-Instruct-2507` | 4,02 B | no disponible en esta ficha | Proposito general | Apache 2.0 | no disponible en esta ficha |
| `DUNZPRIME/ai-pertama-5b-flutter-merged` | 4,02 B fusionado | no disponible | Flutter/Dart | Apache 2.0 | no disponible |
| `DUNZPRIME/ai-pertama-5b-flutter-GGUF` | 4,02 B en GGUF | no disponible | Flutter/Dart | Apache 2.0 | no disponible |

No se dispone de otros modelos comparables de codigo especializados en Flutter dentro de la informacion proporcionada.

## Limitaciones y advertencias
- El adaptador no esta fusionado: para usar el repositorio se deben cargar base mas LoRA; el titular "5B" del autor suma parametros base y adaptador, pero no implica una capacidad equivalente a un modelo denso de 5 B tras fusionar.
- Entrenamiento muy corto en terminos de pasos y datos (260 pasos, 14.363 filas mas 4.000 aumentadas, T4): la calidad real en generacion de codigo Flutter no esta validada ni por el autor ni externamente.
- Riesgo alto de alucinacion de APIs Dart/Flutter y de paquetes inexistentes, no mitigado con herramientas de compilacion; conviene validar con `dart analyze` o `flutter test`.
- Solapamiento de idiomas restringido a indonesio e ingles: el rendimiento en castellano no esta declarado ni evaluado.
- Contexto efectivo limitado por `max_len=2048`, insuficiente para ficheros Dart grandes o repositorios enteros.
- El texto del README esta en indonesio y la documentacion tecnica (arquitectura, evaluacion, comportamiento de tool calling) esta incompleta.
- Licencia Apache 2.0 permite uso comercial, pero el repositorio no incluye condiciones adicionales ni clausulas de responsabilidad documentadas por el autor.
- Con 0 descargas y 1 like, no hay uso en produccion ni senales publicas de calidad.
- Aplicar el LoRA sobre una cuantizacion distinta a la usada en entrenamiento puede cambiar el comportamiento; la model card no detalla restricciones al respecto.

## Enlaces
- Modelo (HUgging Face): https://huggingface.co/DUNZPRIME/ai-pertama-5b-flutter
- Variante fusionada 16 bits: https://huggingface.co/DUNZPRIME/ai-pertama-5b-flutter-merged
- Variante GGUF Q4_K_M: https://huggingface.co/DUNZPRIME/ai-pertama-5b-flutter-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- Dataset v2: https://huggingface.co/datasets/DUNZPRIME/ai-pertama-flutter-v2
- Dataset 1m: https://huggingface.co/datasets/DUNZPRIME/ai-pertama-flutter-1m
