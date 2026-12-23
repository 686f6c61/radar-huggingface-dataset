# glyth/GoldFish-1.5K

## Resumen

GoldFish 1.5K es un modelo de generacion de texto a nivel de caracter desarrollado por glyth (SnoPlay) como una parodia deliberada de los grandes modelos de lenguaje. Se trata de una GRU de una sola capa con exactamente 1.500 parametros y un tamano de estado oculto de 10, disenada para ejecutarse en cualquier entorno, incluido un unico archivo HTML sin llamadas a API. Su lema, "Intelligence without continuity", resume su proposito: un modelo entrenado de forma real pero intencionadamente minusculo y olvidadizo.

El modelo se entrena sobre 90 pares de dialogo parodico en ingles, con un formato de chat concreto (`user:` / `fish:`) y una perdida final de 0.6726. No pretende resolver tareas de razonamiento ni mantener coherencia conversacional; su relevancia radica en ser una herramienta educativa y de demostracion: un modelo de lenguaje completo, legible de principio a fin, que sirve como linea base para explorar el limite minimo de un sistema capaz de "responder".

La version 2.0, denominada Living Aquarium, anade un segundo cerebro independiente de 1.500 parametros: una politica MLP entrenada por refuerzo que vive en un acuario virtual, percibe comida, paredes y hambre, y elige entre cinco acciones. Es un modelo separado, no una conversion de los pesos del modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU a nivel de caracter, 1 capa |
| Parametros totales | 1.500 (incluido el estado oculto inicial aprendido) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.500 tokens de caracter con ventana deslizante (no implica memoria fiable a largo plazo) |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | ingles (vocabulario de 81 caracteres) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) y model.json (exportacion completa) |

Especificaciones adicionales de la version 2.0 (Living Aquarium):

| Parametro | Valor |
|---|---|
| Arquitectura | MLP policy: 17 entradas -> 65 ocultas (tanh) -> 5 acciones |
| Parametros totales | 1.500 exactos |
| Memoria de experiencia | Archivo de repeticion deslizante de 600.000 registros (37 bytes/registro, 22,2 MB a capacidad); es un buffer de experiencia, no una ventana de contexto de texto |
| Formato de pesos | aquarium.safetensors (float32) y aquarium-weights.json |

## Arquitectura y entrenamiento

La version principal es una GRU (Gated Recurrent Unit) de una sola capa con tamano de estado oculto 10, vocabulario de 81 caracteres y cabeza de salida atada a la embedding de tokens. El estado oculto inicial es un parametro aprendido. El entrenamiento se realizo sobre 90 pares de dialogo parodico originales, con una perdida final de 0.6726. El formato de chat es `\nuser: <mensaje>\nfish: <respuesta>` en minusculas, y la generacion se detiene en el primer salto de linea. La temperatura por defecto es 0.75; con decodificacion voraz el modelo colapsa en su frase favorita, "i forgot.".

La implementacion `goldfish.py` utiliza unicamente la biblioteca estandar de Python y reproduce exactamente el runtime original en JavaScript (verificado con una diferencia maxima de logits de aproximadamente 1e-14 en prompts de prueba). La integracion con Transformers se realiza mediante `modeling_goldfish.py` y `configuration_goldfish.py`, con `trust_remote_code=True`.

La version 2.0 (Living Aquarium) es una politica MLP entrenada por refuerzo en un acuario simulado. Percibe 17 senales (comida, paredes, hambre, senales de alimentacion) y elige entre cinco acciones (Up, Right, Down, Left, Hover). Aprende en linea a partir de recompensas y penalizaciones. Las transiciones aversivas reciben hasta 3 veces mas prioridad de muestreo en la repeticion, y cada tercer paso de aprendizaje puede muestrear una transicion archivada. El checkpoint de mejor validacion corresponde al paso 8.000 de una ejecucion de 18.000 pasos, con 157 comidas ingeridas durante el entrenamiento.

## Capacidades

- Generacion de texto a nivel de caracter en ingles, con respuestas cortas en formato de dialogo.
- Conversacion de un solo turno o multi-turno muy limitada; el modelo olvida turnos anteriores por defecto.
- Ejecucion sin dependencias en Python (biblioteca estandar) y en un unico archivo HTML sin llamadas a API.
- Integracion con Transformers mediante codigo remoto (`trust_remote_code=True`).
- Version 2.0: politica de refuerzo en linea con memoria de experiencia persistente (IndexedDB) y exportacion/importacion de pesos y registros.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Educacion sobre modelos de lenguaje: GoldFish 1.5K permite leer el codigo completo de un modelo de lenguaje de principio a fin, incluidos pesos, vocabulario y runtime, para explicar conceptos de GRU, embeddings atadas y decodificacion en un aula o taller.
- Demostracion de inferencia sin dependencias: al ejecutarse con la biblioteca estandar de Python o en un archivo HTML unico, sirve para mostrar como funciona un modelo generativo en entornos sin GPU, sin red y sin frameworks.
- Linea base para experimentos de "tamano minimo": investigadores pueden usar sus 1.500 parametros como referencia para medir cuanto puede reducirse un modelo antes de perder la capacidad de producir respuestas inteligibles.
- Pruebas de integracion con Transformers: el modelo permite validar flujos de carga con `trust_remote_code=True`, exportacion a safetensors y generacion con `generate_text` en pipelines de prueba.
- Simulacion de agentes por refuerzo: la version Living Aquarium sirve para demostrar aprendizaje por refuerzo en linea con repeticion priorizada en un entorno controlado de 17 sensores y 5 acciones.
- Demostraciones interactivas y contenido divulgativo: el Space de Hugging Face permite colocar comida, entrenar 10.000 pasos y comparar el cerebro entrenado con la linea base, lo que resulta util para charlas y articulos sobre IA.
- Pruebas de robustez de tokenizacion a nivel de caracter: al convertir cualquier caracter fuera del vocabulario en espacio, el modelo es util para ilustrar los efectos de vocabularios reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica evaluacion cuantitativa corresponde a la version 2.0 (Living Aquarium) en 3.000 pasos emparejados con el aprendizaje desactivado:

| Modelo | Comida ingerida | Colisiones |
|---|---|---|
| Cerebro entrenado | 65 | 89 |
| Politica aleatoria | 20 | 227 |
| Sin entrenar | 5 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en float32 para los 1.500 parametros; cabe en cualquier dispositivo.
- GPU recomendadas: no requiere GPU; funciona en CPU, navegador o microcontrolador.
- Cabe en cualquier GPU de consumo, incluida cualquier RTX, e incluso en entornos sin GPU.
- Opciones de despliegue: `goldfish.py` (solo biblioteca estandar), Transformers con `trust_remote_code=True`, archivo HTML unico y Space de Gradio (`app.py`).
- Latencia y throughput: no se han publicado mediciones; por el tamano del modelo, la inferencia es practicamente instantanea en CPU.

## Comparativa con modelos similares

No se dispone de modelos comparables de la misma categoria (modelos de lenguaje a nivel de caracter con 1.500 parametros y proposito de parodia) en la informacion proporcionada. Como referencia estructural, cualquier modelo de lenguaje basado en Transformers supera ampliamente este tamano, pero no es una comparativa directa por arquitectura y proposito.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GoldFish 1.5K | 1.500 | 1.500 caracteres (ventana deslizante) | MIT | Hugging Face y demo HTML |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Con 1.500 parametros, el modelo no puede razonar, recordar ni mantener el hilo de una conversacion; las respuestas son frecuentemente incoherentes.
- Solo maneja caracteres ingleses de su vocabulario de 81 simbolos; cualquier otro caracter se convierte en espacio.
- El limite de 1.500 tokens de entrada con ventana deslizante no constituye una memoria fiable a largo plazo; el modelo olvida turnos anteriores por defecto.
- Con decodificacion voraz colapsa en la frase "i forgot."; se recomienda temperatura 0.75.
- Es un modelo de parodia y no debe utilizarse en aplicaciones con consecuencias reales.
- La licencia MIT permite uso comercial, pero el modelo no ofrece garantias de calidad ni de adecuacion para produccion.
- La version 2.0 (Living Aquarium) no es un cerebro biologico ni evidencia de conciencia; es una politica de refuerzo de 1.500 parametros.
- El recuento de parametros figura como no verificado en los metadatos de Hugging Face; no se deben inferir tamanos de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/glyth/GoldFish-1.5K
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/glyth/GoldFish-1.5K
