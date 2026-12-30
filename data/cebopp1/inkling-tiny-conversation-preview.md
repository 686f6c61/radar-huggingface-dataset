# cebopp1/Inkling-Tiny-Conversation-Preview

## Resumen

Inkling Tiny Conversation Preview es un ajuste experimental de tipo LoRA sobre el checkpoint Ordinary 335 del modelo base `cebopp1/inkling-tiny-preview`, orientado a generacion de texto conversacional en ingles para Apple silicon mediante MLX. Lo publica el usuario cebopp1 y no guarda afiliacion con el laboratorio original: se trata de una modificacion no oficial derivada de Thinking Machines Inkling Small, cuyo runtime `inkling_mlx` llega a traves de Tiny y de la conversion de la comunidad MLX.

El modelo emplea una arquitectura Mixture of Experts (MoE) con 40 capas enrutadas en las que se han entrenado adaptadores de rango 16, junto con expertos restaurados, un ajuste aprendido para el control de razonamiento y un scorer opcional de respuestas. El flujo de generacion incluye un modo por defecto que lanza cuatro generaciones para entradas de hasta 256 tokens y las puntua con activaciones internas; por encima de 256 tokens o en modo de un solo intento solo se realiza una generacion, y las entradas mayores de 2.048 tokens exigen reiniciar la sesion.

Su relevancia es sobre todo metodologica: muestra un protocolo de evaluacion interna con conjuntos de desarrollo reutilizados y un conjunto retenido con restricciones explicitas, y documenta con franqueza que el mejor configuracion fallo la mayoria de sus pruebas conversacionales. El propio autor lo marca como investigacion y desaconseja usos de alto riesgo. El repositorio ocupa 8,5 GB y las descargas y "likes" son cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts con 40 capas enrutadas, adaptadores LoRA de rango 16 por capa y ajuste aprendido de control de razonamiento; runtime `inkling_mlx` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el recuento del Hub no esta verificado y no se debe inferir tamano a partir de el) |
| Longitud de contexto | 2.048 tokens como maximo de entrada en el runner; por encima exige reinicio o mensaje mas corto; 2.048 tokens como tope de generacion por intento |
| Tipos de cuantizacion | base particionada en 4 bits cargada por el runner `chat.py`; no se documentan otros formatos |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors particionados (shards) con adaptador LoRA, ajuste de canal y scorer; libreria `mlx` |

## Arquitectura y entrenamiento

El modelo parte de Ordinary 335, un checkpoint de Inkling Tiny previamente existente, y le anade adaptadores LoRA de rango 16 entrenados en las 40 capas enrutadas, expertos restaurados en los dos shards, pesos de enrutamiento y seleccion de expertos actualizados, un ajuste de control de razonamiento y un scorer de respuestas opcional. El runtime de `inkling_mlx` procede de Tiny y de la conversion `mlx-community/Inkling-Small-mlx-2bit`, incluido el manejo de gradientes de `moe.py`; el codigo de enganche de adaptadores de `chat.py` deriva del runner de Tiny. El modelo base original es `thinkingmachines/Inkling-Small`.

El entrenamiento comparativo consistio en dos continuaciones sobre 648 ejemplos sinteticos de instruccion emparejados con 648 ejemplos previos, usando razonamiento nativo completo cuando estaba habilitado y objetivos visibles revisados. Los resultados no justificaron sustituir Ordinary 335: Continuation 648 paso de 138 a 141 respuestas utiles sobre 400 prompts generales, pero gano 50 y perdio 47 respecto a Ordinary 335 (p exacta bilateral de 0,84), y se descarto por su tasa de finalizacion, seguimiento y utilidad bajo restricciones. Los tres checkpoints superaron 96 de 96 conmutaciones de razonamiento y 144 de 144 comprobaciones de modo; con Ordinary 335, el esfuerzo maximo produjo razonamiento mas largo que el minimo en solo 12 de 24 prompts. No se documenta RLHF ni DPO.

El runner selecciona respuestas mediante un scorer que analiza activaciones internas, rechaza respuestas mal formadas, en bucle, inacabadas o en modo incorrecto, y conserva el razonamiento nativo completo en el historial de sesion. En modo `/paths` por defecto se realizan cuatro generaciones y se ordenan las elegibles; esto mejoro las respuestas utiles de 105 a 127 en dos paneles de 400 prompts con cuatro intentos independientes.

## Capacidades

- Generacion de texto conversacional en ingles con contexto multi-turno de hasta 2.048 tokens de entrada.
- Modos de razonamiento seleccionables mediante el comando `/effort`, con valores `none`, `minimal`, `low`, `medium`, `high` y `max`; la longitud de razonamiento no crece de forma fiable en todos los niveles.
- Razonamiento nativo persistente en el historial de sesion para los turnos aceptados, con salida visible separada.
- Ranking interno de respuestas mediante activaciones y scorer opcional en el modo de multiples intentos.
- Generacion de un solo intento en modo codicioso (`--single`) para pruebas rapidas.
- Ejecucion local sin profesor ni base de datos de respuestas de ejemplo.
- No se documenta soporte de tool calling, vision, audio, agentes ni capacidades multilingues fuera del ingles.

## Casos de uso

- Evaluacion de investigacion sobre control de razonamiento: permite comparar niveles de esfuerzo y medir si la longitud de razonamiento cambia de forma consistente en un Mac con Apple silicon, con registro de metricas (`--status`) en cada turno.
- Experimentos de destilacion y adaptacion LoRA sobre arquitecturas MoE: el repositorio documenta capas enrutadas, rango 16 y pesos de enrutamiento, por lo que sirve como referencia reproducible para probar adaptadores sobre expertos.
- Pruebas de pipelines conversacionales locales en Apple silicon: el runner `chat.py` expone el flujo completo (base 4 bits, adaptador, ajuste de canal y scorer) sin depender de infraestructura en la nube, util para validar el enganche de adaptadores en el runtime MLX.
- Banco de pruebas de filtrado y rechazo de respuestas: el runner descarta respuestas en bucle, inacabadas o en modo incorrecto, lo que permite estudiar heuristica de validacion de salidas en generacion especulativa o multi-intento.
- Analisis de derivas de evaluacion con jueces automaticos: el autor reporta que las valoraciones automatizadas varian entre ejecuciones y aporta conteos detallados, lo que convierte al modelo en un caso de estudio sobre reproducibilidad de evaluacion.
- Prototipado de asistentes de baja criticidad en ingles: usos no sensibles como sugerencias de nombres, ideas o borradores breves en entorno local, siempre con el aviso de que las respuestas utiles son una minoria (141 de 400 en el mejor caso).
- Investigacion sobre scoring de respuestas con activaciones internas: el scorer opcional que reordena cuatro candidatos permite experimentar con seleccion de hipotesis sin modelo recompensa externo.

## Benchmarks y rendimiento

Resultados internos publicados por el autor (decodificacion de un solo intento, conversaciones de desarrollo reutilizadas y conjunto retenido con restricciones; ambas pasadas de evaluacion aleatorizadas tenian que aceptar una respuesta util):

| Checkpoint | Respuestas utiles / 400 | Respuestas finalizadas / 400 | Seguimientos utiles / 160 | Comprobaciones de restriccion superadas / 216 | Respuestas utiles con restricciones / 216 |
|---|---:|---:|---:|---:|---:|
| Ordinary 335 | 138 | 398 | 54 | 120 | 62 |
| Continuation 324 | 130 | 390 | 50 | 132 | 61 |
| Continuation 648 | 141 | 389 | 50 | 140 | 58 |

Otros datos reportados:

- Conmutaciones de razonamiento superadas: 96 de 96 en los tres checkpoints; comprobaciones de modo: 144 de 144.
- Con Ordinary 335, el esfuerzo maximo genero razonamiento mas largo que el minimo en solo 12 de 24 prompts.
- El flujo de cuatro intentos con scorer mejoro las respuestas utiles de 105 a 127 en dos paneles de 400 prompts.
- En una prueba de historial en vivo, solo 5 de 24 conversaciones lograron tres turnos utiles en cualquiera de las dos configuraciones.
- No se informan MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- Entorno recomendado: Mac con Apple silicon, Python 3.12 y el runtime MLX del repositorio; la maquina de desarrollo tenia 16 GB de memoria unificada y el autor recomienda cerrar aplicaciones que consuman memoria antes de cargar el modelo.
- El repo ocupa 8,5 GB en disco; la base se carga particionada en 4 bits junto con adaptador, ajuste de canal y scorer.
- No se documenta VRAM para GPU dedicadas ni compatibilidad con CUDA; el despliegue fuera de Apple silicon no esta soportado por el runner incluido.
- Opciones de despliegue: el runner propio `chat.py` (con `/reset`, `/quit` y `/effort`) y la libreria MLX; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se indica que en modo de multiples intentos se realizan cuatro generaciones para entradas de hasta 256 tokens, y una sola por encima de ese umbral; la generacion se detiene como maximo tras 2.048 tokens por intento.
- Los cargadores genericos del modelo base pueden omitir pesos aprendidos esenciales; es necesario usar el runner incluido.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling Tiny Conversation Preview | MoE + LoRA rango 16 sobre 40 capas enrutadas, 4 bits | no disponible | 2.048 tokens de entrada | Apache 2.0 | Hugging Face, libreria MLX, solo Apple silicon |
| `cebopp1/inkling-tiny-preview` (base) | Inkling Tiny | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| `thinkingmachines/Inkling-Small` | Inkling Small, MoE | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| `mlx-community/Inkling-Small-mlx-2bit` | Inkling Small en MLX, 2 bits | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos; los unicos numeros publicados son las tres filas internas de la tabla de benchmarks de esta misma familia.

## Limitaciones y advertencias

- Modelo marcado como uso de investigacion: el autor indica que a menudo no capta el punto, pierde detalles, inventa hechos o se repite, y que la mejor configuracion fallo la mayoria de sus pruebas conversacionales (141 respuestas utiles de 400 en el mejor caso).
- No se ha realizado evaluacion de seguridad; deben evitarse los usos de alto riesgo.
- Riesgo alto de alucinacion documentado de forma explicita por el autor.
- Solo ingles; sin capacidades multilingues declaradas.
- Ventana de entrada limitada a 2.048 tokens; las entradas mayores exigen reinicio o mensaje mas corto.
- El control de esfuerzo de razonamiento no es fiable: la longitud no aumenta de forma consistente en cada nivel y, con Ordinary 335, solo 12 de 24 prompts mostraron razonamiento mas largo en `max` frente a `minimal`.
- Los resultados internos no establecen preparacion para chat general; los juicios automatizados varian entre ejecuciones y las evaluaciones se hicieron sobre conjuntos parcialmente reutilizados.
- Dependencia del runner propio: cargadores genericos pueden omitir pesos esenciales, y el runtime de MLX no esta documentado para plataformas fuera de Apple silicon.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo es una modificacion no oficial sin afiliacion ni endoso de Thinking Machines; conviene atribuir la procedencia de `Inkling-Small` y de los componentes de Tiny y MLX Community.
- Repositorio recien publicado con cero descargas y cero "likes": no existe validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cebopp1/Inkling-Tiny-Conversation-Preview
- Modelo base: https://huggingface.co/cebopp1/inkling-tiny-preview
- Modelo original (Thinking Machines Inkling Small): https://huggingface.co/thinkingmachines/Inkling-Small
- Conversion MLX de la comunidad: https://huggingface.co/mlx-community/Inkling-Small-mlx-2bit
