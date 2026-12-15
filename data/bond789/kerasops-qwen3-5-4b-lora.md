# Bond789/kerasops-qwen3.5-4b-lora

## Resumen

KerasOps es un adaptador LoRA para el modelo base Qwen/Qwen3.5-4B, desarrollado por Bond789 (Dhiraj Matam) y entrenado con Adaption AutoScientist. Su proposito es muy concreto: generar el helper de fallback privado (`def _<op>(...)`) que necesita un backend de Keras 3 cuando no implementa nativamente una operacion, construido unicamente a partir de otras operaciones de Keras. Esto ataca un problema real del ecosistema Keras 3 (issue keras-team/keras#24167), donde cada nuevo backend debe reimplementar decenas de operaciones.

El adaptador se evalua de forma inusualmente rigurosa: las respuestas se injertan en Keras (commit 5c5480d) y se ejecuta la propia suite de tests de Keras sobre cuatro backends (numpy, jax, mlx y openvino). El salto respecto al modelo base es notable en el conjunto sintetico held-out (de 7,8% a 88,3% de pass@1 greedy) y mas modesto pero significativo en operaciones reales de Keras (de 1,9% a 18,9% de pass@1 estricto, con hasta 24,5% usando un sistema verified@8).

Es relevante porque demuestra un caso de uso de fine-tuning muy especializado con evaluacion reproducible y publicacion completa de resultados, incluyendo resultados negativos y controles. El tamano del repositorio es de 0,4 GB, coherente con un adaptador LoRA sobre un modelo de 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base Qwen3.5-4B; el adaptador LoRA ocupa 0,4 GB en el repo) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; existen variantes `lora` y `merged` en Kaggle) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); existe version merged en Bond789/kerasops-qwen3.5-4b |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parametros. El adaptador se entreno mediante SFT (supervised fine-tuning) con Adaption AutoScientist sobre el dataset Bond789/kerasops-backend-agnostic-ops. La tarea de entrenamiento es generar funciones Python que implementen operaciones de Keras 3 usando exclusivamente otras operaciones de Keras, de modo que funcionen en cualquier backend (numpy, jax, mlx, openvino) sin llamar a la operacion nativa.

La innovacion metodologica principal no esta en la arquitectura sino en el protocolo de evaluacion: las respuestas se injertan en el codigo fuente de Keras y se validan con la suite de tests oficial del propio framework en cuatro backends. Ademas, el autor publica un verificador test-blind que detecta respuestas que pasan los tests de Keras pero son incorrectas (por ejemplo, un `arccosh` implementado con log2, o un `rgb_to_grayscale` que devuelve float32 para imagenes enteras). La seleccion de hiperparametros y criterios de exito se pre-registro en git, y se incluyeron controles como un modelo de 397B sin ajustar. El adaptador se publica tambien en version merged (sin necesidad de PEFT) en Bond789/kerasops-qwen3.5-4b, verificada contra el adaptador con coincidencia del 99,96% en 74.794 posiciones.

## Capacidades

- Generacion de codigo Python especializado en operaciones de Keras 3.
- Escritura de helpers de fallback backend-agnostic (`def _<op>(...)`) construidos solo con otras operaciones de Keras.
- Razonamiento sobre contratos de operaciones: formas, dtypes, gradientes y compatibilidad con JIT en jax.
- Generacion de codigo compatible con cuatro backends: numpy, jax, mlx y openvino.
- Capacidad de abstencion mediante el sistema verified@8: muestrear 8 respuestas y conservar la primera que el verificador acepta, o descartar la operacion si ninguna pasa.
- Soporte conversacional y de generacion de texto (pipeline text-generation).
- Capacidades multilingues: solo ingles segun la model card.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Implementacion de fallbacks para nuevos backends de Keras 3: al portar Keras a un backend nuevo (por ejemplo, un runtime propietario o un acelerador emergente), el modelo genera las funciones de fallback para las operaciones no implementadas nativamente, a partir de operaciones ya disponibles. El sistema verified@8 ofrece fallbacks para 18 de 53 operaciones reales, de las cuales 13 (72%) pasan toda la suite de Keras en cuatro backends.
- Revision asistida de contribuciones a Keras: el modelo puede proponer implementaciones de operaciones que luego se validan con la suite de tests oficial, reduciendo el trabajo manual de escribir fallbacks para el issue #24167.
- Generacion de codigo con verificacion automatica en pipelines de CI: el patron de muestrear 8 respuestas y filtrar con un verificador test-blind es directamente integrable en un pipeline que ejecute los tests de Keras con el fallback forzado antes de fusionar.
- Prototipado de operaciones en entornos con backends multiples: util para equipos que necesitan que una operacion funcione de forma identica en numpy, jax, mlx y openvino sin escribir cuatro implementaciones.
- Investigacion sobre evaluacion de modelos de codigo: el modelo y su dataset sirven como caso de estudio reproducible (notebook en Kaggle, ~25 minutos en una T4 gratuita) de evaluacion con tests reales en lugar de benchmarks sinteticos.
- Formacion y docencia en Keras 3: el modelo puede generar ejemplos de implementaciones de operaciones que ilustran el contrato de cada op (formas, dtypes, gradientes) y que se validan con los tests oficiales.
- Generacion de codigo especializado con modelos pequenos: demuestra que un adaptador LoRA sobre un modelo de 4B puede superar ampliamente al base en una tarea de nicho (de 7,8% a 88,3% en operaciones sinteticas held-out), lo que es util para equipos con presupuesto de GPU limitado.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Tarea / conjunto | Metrica | Base Qwen3.5-4B | KerasOps (run 3) |
|---|---|---|---|
| Held-out v2 (103 ops sinteticas; 5 checks en numpy, jax, mlx, openvino) | pass@1 greedy (%) | 7,8 | 88,3 |
| 53 ops reales de Keras (tests oficiales en 4 backends) | pass@1 greedy estricto (%) | 1,9 | 18,9 |
| 53 ops reales de Keras | verified@8 (%) | no disponible | 24,5 |
| Clean queue (32 ops pre-registradas, headline) | pass@1 greedy | 0 | 5 (15,6%) |
| Clean queue (32 ops pre-registradas) | verified@8 (%) | no disponible | 25,0 |

Notas del autor: en las 53 operaciones reales, 10 de 53 pasan todos los tests de Keras con una unica respuesta greedy (frente a 1 del base; p = 0,004), de las cuales 8 son genuinas (no llaman a la operacion nativa) y 2 pasan los tests pero son incorrectas segun el verificador test-blind. En el headline pre-registrado de 32 operaciones, 5 pasan con greedy (frente a 0 del base; p = 0,06, no significativo). Con verified@8 el sistema ofrece fallbacks para 18 operaciones y se abstiene en 35; 13 de las 18 (72%) pasan todos los tests de Keras. Se incluyo un control con un modelo de 397B sin ajustar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base es Qwen3.5-4B; en cuantizacion de 16 bits ocuparia aproximadamente 8 GB de pesos, y en 8 bits unos 4 GB, pero estos valores son estimaciones genericas no confirmadas por el autor.
- GPU recomendadas: no disponible. El autor menciona que la reproduccion completa de resultados tarda unos 25 minutos en una T4 gratuita de Kaggle, y que el verificador corre en unos 5 minutos en CPU gratuita.
- Cabe en GPU consumer: si, segun la referencia del autor a una T4 (16 GB) para reproducir los resultados; no se detallan otras GPU consumer.
- Opciones de despliegue: el adaptador usa la libreria PEFT; existe una version merged (Bond789/kerasops-qwen3.5-4b) que no requiere PEFT y puede cargarse como un modelo estandar de transformers. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KerasOps (este modelo) | Base 4B + LoRA | No disponible | 88,3% held-out sintetico; 18,9% pass@1 en 53 ops reales; 24,5% verified@8 | Apache 2.0 | Hugging Face y Kaggle (variantes lora y merged) |
| Qwen3.5-4B (base) | 4B | No disponible | 7,8% held-out sintetico; 1,9% pass@1 en 53 ops reales | Apache 2.0 (segun la informacion disponible) | Hugging Face (Qwen/Qwen3.5-4B) |
| Modelo control de 397B sin ajustar | 397B | No disponible | Resultados incluidos como control en el informe del autor; valores concretos no disponibles en la informacion proporcionada | No disponible | No disponible |

No se dispone de datos de otros adaptadores LoRA comparables para generacion de operaciones de Keras 3 en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento en operaciones reales de Keras es bajo en terminos absolutos: solo 18,9% de pass@1 greedy y 24,5% con verified@8 sobre 53 operaciones. No es un modelo para generar codigo de produccion sin verificacion.
- El resultado headline pre-registrado (5 de 32 operaciones, p = 0,06) no alcanza significacion estadistica; el autor lo senala explicitamente.
- El verificador test-blind detecta respuestas incorrectas que pasan los tests de Keras (por ejemplo, `arccosh` con log2 y `rgb_to_grayscale` devolviendo float32 para imagenes enteras), lo que implica que los tests oficiales por si solos no garantizan correccion.
- Dos de las 10 operaciones que pasan los tests de Keras en modo greedy son incorrectas, y 2 de las 10 simplemente llaman a la operacion nativa; solo 6 de 10 pasan ambos criterios.
- El modelo esta entrenado y evaluado unicamente en ingles.
- El ambito es extremadamente estrecho: generacion de fallbacks de operaciones de Keras 3. No se debe esperar buen rendimiento en otras tareas de codigo o generacion de texto.
- Los resultados son declarados por el autor y marcados como `verified: false` en el model-index; no hay verificacion independiente en la informacion disponible.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B.
- Riesgo de alucinacion en contratos de operaciones (formas, dtypes, gradientes) no mitigado fuera del protocolo de verificacion; el autor recomienda usar el modelo como herramienta de borrador con dos comprobaciones (verified@8 y tests de Keras con el fallback forzado).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bond789/kerasops-qwen3.5-4b-lora
- Version merged: https://huggingface.co/Bond789/kerasops-qwen3.5-4b
- Dataset: https://huggingface.co/datasets/Bond789/kerasops-backend-agnostic-ops
- Version en Kaggle: https://www.kaggle.com/models/dhirajmatam/kerasops-qwen3.5-4b
- Verificador en Kaggle: https://www.kaggle.com/code/dhirajmatam/kerasops-verifier
- Notebook de reproduccion: https://huggingface.co/datasets/Bond789/kerasops-backend-agnostic-ops/blob/main/kaggle_reproduce.ipynb
- Numeros detallados: https://huggingface.co/datasets/Bond789/kerasops-backend-agnostic-ops/blob/main/docs/NUMBERS.md
- Codigo en GitHub: https://github.com/Dhiraj099/kerasops
- Issue de Keras: https://github.com/keras-team/keras/issues/24167
- Adaption AutoScientist: https://docs.adaptionlabs.ai/autoscientist/running-autoscientist/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
