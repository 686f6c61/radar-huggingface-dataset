# kfrancesco1/LoomNano-100K

## Resumen

LoomNano-100K es un transformer extremadamente pequeno (98.112 parametros) entrenado desde cero por kfrancesco1 (Kai Cianflone) con arquitectura Llama (3 capas, anchura 64, 4 cabezas de atencion) y pesos en FP32. No es un modelo de proposito general: es un experimento controlado de aprendizaje de tareas aritmeticas y de manipulacion de cadenas de digitos sobre un espacio de entrada muy acotado.

El modelo recibe una cadena de exactamente 10 caracteres con el formato `<operacion><8 digitos>=` y devuelve el resultado de aplicar esa operacion. Las operaciones soportadas son ordenar ascendente (`S`), copiar (`C`), invertir (`R`), sumar dos numeros de cuatro digitos (`+`) y restar modulo 10.000 (`-`). El autor reporta una tasa de acierto de 114.597 sobre 114.597 en su suite de evaluacion, aunque advierte que los ultimos 45.056 prompts se generaron despues de fijar el modelo y que otras semillas aleatorias produjeron errores.

Su relevancia es metodologica mas que practica: sirve como caso de estudio reproducible de entrenamiento de un transformer minimo con datos sinteticos, tokenizador propio y sin codigo personalizado, cargable directamente con `transformers`. Licencia Apache 2.0 y despliegue viable en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (3 capas, anchura 64, 4 cabezas de atencion) |
| Parametros totales | 98.112 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las entradas tienen 10 caracteres fijos y las salidas hasta 9 tokens) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en FP32 |
| Idiomas soportados | No disponible (el modelo opera sobre simbolos y digitos, no sobre lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP32) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la arquitectura Llama, configurado con 3 capas, dimension de modelo 64 y 4 cabezas de atencion, lo que da un total de 98.112 parametros en FP32. Se carga con `AutoModelForCausalLM` y `AutoTokenizer` de `transformers` sin `trust_remote_code`, lo que indica que el tokenizador y la configuracion son estandar.

El entrenamiento se realizo desde cero sobre datos sinteticos generados por el autor: secuencias de digitos divididas en 90% entrenamiento, 5% validacion y 5% test, con la restriccion de que cada par de numeros de cuatro digitos permanece en el mismo split en ambos ordenes y para las cinco operaciones. El autor indica que uso errores de ejecuciones anteriores para ajustar los ejemplos de entrenamiento, lo que sugiere un bucle iterativo de curacion de datos. No se especifica el numero total de tokens de entrenamiento, la funcion de perdida ni si hubo tecnicas de ajuste posteriores (RLHF, DPO u otras).

## Capacidades

- Ordenacion ascendente de ocho digitos mediante el prefijo `S` (ejemplo: `S40138491=` devuelve `01134489`).
- Copia literal de la secuencia de ocho digitos mediante el prefijo `C`.
- Inversion de la secuencia de ocho digitos mediante el prefijo `R`.
- Suma de dos numeros de cuatro digitos con relleno de ceros a la izquierda y resultado de cinco digitos (`+40138491=` devuelve `12504`).
- Resta modulo 10.000 de dos numeros de cuatro digitos (`-00000037=` devuelve `9963`).
- Generacion de un token de parada al final de cada respuesta.
- Decodificacion determinista con `do_sample=False` (greedy), que es el modo reportado por el autor.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues en lenguaje natural.

## Casos de uso

- Validacion de pipelines de entrenamiento sintetico: el modelo sirve como referencia reproducible para comprobar que un pipeline de generacion de datos, tokenizacion y entrenamiento produce un transformer funcional con una tarea verificable de forma automatica.
- Docencia de arquitecturas transformer: con 98.112 parametros y 3 capas, permite inspeccionar pesos, activaciones y atencion en un portatil sin GPU y explicar el mecanismo completo sin abstracciones.
- Pruebas de integracion de `transformers`: al cargarse con `AutoModelForCausalLM` y `AutoTokenizer` sin codigo personalizado, es util como fixture ligero para verificar versiones de la libreria, tokenizadores y rutas de generacion en CI.
- Experimentos de tokenizacion sobre alfabetos reducidos: el modelo opera sobre un vocabulario minimo de simbolos y digitos, lo que permite estudiar como afecta el diseno del tokenizador a tareas de copia, inversion y ordenacion.
- Benchmark de infraestructura de inferencia en CPU: al ejecutarse offline en CPU con `max_new_tokens=9`, sirve para medir latencia base de `generate` y comparar configuraciones de hilos o backends sin la variabilidad de modelos grandes.
- Estudio de generalizacion y sobreajuste en tareas aritmeticas: el autor documenta que otras semillas aleatorias produjeron errores y que la suite cubre solo parte del espacio de entrada, lo que lo convierte en un caso practico para analizar memorizacion frente a generalizacion.
- Prueba de concepto de calculo modular: la resta con envoltura modulo 10.000 permite ilustrar aritmetica modular en un modelo neuronal sin capas de calculo explicitas.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Acierto en suite de evaluacion | 114.597 / 114.597 | Incluye el token de parada; decodificacion greedy |
| Cobertura de la suite | No disponible | Incluye entradas aleatorias, acarreos y prestamos largos, casos limite y ordenaciones dificiles |
| Prompts generados tras fijar el modelo | 45.056 | Algunos comparten digitos entre operaciones, por lo que los resultados estan correlacionados |
| Otras semillas aleatorias | Con errores | El autor no cuantifica la tasa de fallo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; el modelo no esta disenado para esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en FP32 (98.112 parametros x 4 bytes), mas el overhead del runtime de PyTorch.
- GPU recomendadas: no se requiere GPU; cualquier CPU es suficiente. Cualquier GPU consumer (por ejemplo, RTX 4090) ejecutaria el modelo con latencia dominada por el overhead de Python.
- Cabe en cualquier GPU consumer y en CPU; el autor indica que tras la instalacion puede ejecutarse offline en CPU.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `AutoTokenizer` (metodo documentado por el autor). El repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`, aunque no se documenta una configuracion de despliegue concreta. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput estimados: no disponibles. La generacion esta limitada a 9 tokens nuevos como maximo.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible. LoomNano-100K es un transformer de 98.112 parametros entrenado desde cero para un conjunto cerrado de cinco operaciones sobre cadenas de digitos, una categoria sin equivalencias publicas conocidas en el material proporcionado.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoomNano-100K | 98.112 | No disponible | Aritmetica y manipulacion de digitos (5 operaciones) | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo acepta el formato exacto `<operacion><8 digitos>=` sin espacios; cualquier desviacion del formato puede producir salidas incorrectas.
- La suite de evaluacion muestrea solo una parte del espacio de entrada; el propio autor advierte que entradas nuevas pueden fallar.
- Los resultados de evaluacion estan correlacionados porque algunos prompts comparten digitos entre operaciones.
- Los ultimos 45.056 prompts de evaluacion se generaron despues de elegir el modelo, lo que introduce un sesgo de seleccion en la metrica reportada.
- Otras semillas aleatorias de entrenamiento produjeron errores, lo que sugiere que el resultado perfecto depende de la semilla concreta.
- El autor recomienda usar una calculadora para verificar la aritmetica en lugar de confiar en el modelo.
- No hay informacion sobre sesgos, idiomas ni comportamiento fuera del dominio de digitos; el modelo no procesa lenguaje natural.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no tiene aplicaciones productivas fuera de la investigacion y la docencia.
- No se documenta la longitud de contexto ni el vocabulario del tokenizador, lo que dificulta predecir el comportamiento ante entradas mas largas que el formato previsto.

## Enlaces

- Hugging Face: https://huggingface.co/kfrancesco1/LoomNano-100K
- Licencia Apache 2.0 (referenciada en el repo): https://www.apache.org/licenses/LICENSE-2.0
