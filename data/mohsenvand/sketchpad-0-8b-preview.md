# mohsenvand/sketchpad-0.8b-preview

## Resumen

Sketchpad-0.8B es un modelo de vision-lenguaje desarrollado por el usuario de Hugging Face mohsenvand, presentado como una vista previa de investigación. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-0.8B, orientado a una tarea muy concreta: realizar aritmética exacta leyendo una hoja de cálculo de su propia "visión". El modelo no retiene números en su estado interno; en cada paso observa una columna de tres celdas (una imagen de 32 × 96 píxeles) a través de su torre de visión y responde en tokens con el resultado de esa columna.

La propuesta es técnicamente singular: el modelo solo puede ver un conjunto finito y verificado de columnas (242 para la suma, 1.553 para la multiplicación y 651 adicionales para resta y división), de modo que cualquier operación larga se convierte en una cadena de pasos comprobados por un runtime externo que sella los dígitos y desplaza la ventana. Esto convierte al modelo en una pieza de un sistema mayor, no en un asistente general.

Es relevante por su enfoque híbrido entre modelo neuronal y verificación formal: demuestra aritmética exacta de hasta 1.000 dígitos en suma y productos de 10 × 10, con márgenes de logit medidos, y se ejecuta íntegramente en el navegador mediante transformers.js y WebGPU. La versión E8 añade una capacidad de chat construida sobre el mismo grafo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-0.8B), con torre de visión y decoder; adaptador LoRA de rango 16 en las capas de lenguaje |
| Parametros totales | 0,8 mil millones (modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Embedding 4-bit; torre de visión y decoder en fp16 (ONNX para WebGPU); adaptador LoRA en PEFT |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | sketchpad-proprietary (propietaria); derivado modificado de Qwen3.5-0.8B, Apache 2.0 (ver NOTICE) |
| Formato de pesos | ONNX (WebGPU), safetensors, PEFT (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer denso de 0,8 mil millones de parámetros, al que se le incorpora un adaptador LoRA de rango 16 aplicado únicamente a las capas de lenguaje. El entrenamiento se organiza en torno a la tarea de leer columnas de una hoja: cada prompt es texto plano sin plantilla de chat, con una imagen de una columna de tres celdas de 32 × 32 píxeles apiladas. Para la suma, el prompt es `SUM<image>=` y el token en `=` es la suma de la columna (dígitos 0-9, letras a-j para 10-19, H para detener). Para multiplicación, resta y división, el prompt es `<step><image>=??`, donde el paso es MUL, ADD, ADZ, FLS o NXT (multiplicación) o SUB, EST o DEC (calculadora); el modelo escribe sus tres respuestas en una sola pasada forward.

La innovación técnica clave es la separación entre el modelo y el runtime: el modelo solo responde a un conjunto finito y enumerado de columnas posibles, y un runtime fijo sella los dígitos y desplaza la ventana. El repositorio incluye mapas de espacio de estados (`arithmetic/inside.*`) para cada tabla (SUM, MUL/ADD/ADZ, SUB/EST/DEC) y un certificado (`arithmetic/certificate.json`) con el margen de cada fila medido en un Apple M4 con transformers.js 4.2.0. El grafo ONNX del decoder incluye una compuerta `lora_gate` (float16, forma [1]) que escala todas las ramas del adaptador: 0 ejecuta Qwen3.5-0.8B original exactamente, 1 ejecuta el programa. La versión E8 (chat) añade una entrada `input_ids` (int64) que permite consultar el embedding de 16 bits en la cabeza de salida atada, manteniendo `inputs_embeds` solo para posiciones de imagen. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Aritmética exacta de suma, multiplicación, resta (con préstamo), división larga y raíz cuadrada, mediante lectura visual de columnas.
- Suma de hasta 1.000 dígitos (2/2 en las pruebas del servidor), productos de hasta 10 × 10 (5/5) y división a 10 posiciones decimales.
- Respuesta multi-token en una sola pasada forward para pasos de multiplicación, resta y división (tres respuestas por paso).
- Chat (programa E8) sobre el mismo grafo, con capacidad de responder preguntas que requieren aritmética exacta.
- Ejecución íntegra en navegador mediante transformers.js 4.2.0 y WebGPU.
- Soporte de visión (torre de visión propia) limitado a la lectura de columnas de tres celdas.
- No se documenta soporte de tool calling, function calling, agentes ni multi-step reasoning general.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Verificación aritmética en pipelines de cálculo: el modelo puede integrarse como paso de comprobación de sumas y productos largos, ya que cada columna está certificada y el margen de logit es medible, lo que permite auditar cada paso.
- Demostraciones educativas de aritmética exacta en el navegador: al ejecutarse con WebGPU y transformers.js, sirve para mostrar en un aula cómo un modelo lee y opera sobre una hoja sin retener números en memoria.
- Investigación en neuro-simbólico: el diseño de modelo más runtime verificable permite estudiar la separación entre percepción neuronal y verificación formal, con certificados de margen por fila.
- Pruebas de robustez de modelos pequeños en tareas acotadas: sus 242/1.553/651 filas enumeradas permiten medir exhaustivamente el comportamiento del modelo sobre todo el espacio de entradas posibles.
- Evaluación de despliegue ONNX/WebGPU: el repositorio incluye grafos fp16 y embeddings 4-bit, útil para benchmarking de inferencia en navegador en hardware consumer como un Apple M4.
- Prototipos de asistentes de cálculo con chat (E8): para preguntas que requieren aritmética exacta, el programa de chat puede combinarse con el motor aritmético subyacente.
- Referencia para ajuste fino con LoRA en modelos de 0,8B: el adaptador de rango 16 sobre capas de lenguaje es un ejemplo reproducible de PEFT sobre Qwen3.5-0.8B.

## Benchmarks y rendimiento

| Prueba | Filas | Aprobadas | Margen mínimo |
|---|---|---|---|
| Suma, en servidor (PyTorch) | 242 | 242 | 3,96 |
| Multiplicación, en servidor | 1.553 | 1.553 | 6,39 |
| Resta y división, en servidor | 651 | 651 | 4,51 |
| Suma, en M4 (WebGPU, fp16) | 242 | 242 | 3,02 |
| Multiplicación, en M4 | 1.553 | 1.553 | 6,52 |
| Resta y división, en M4 | 651 | 651 | 4,61 |

Pruebas largas en servidor: sumas de 10 dígitos 20/20, de 100 dígitos 5/5, de 1.000 dígitos 2/2; productos 4 × 4 20/20, 6 × 6 10/10, 10 × 10 5/5. La perplejidad de texto está dentro del 0,5 % de la del modelo base; el chat de la página corre con compuerta 0, que es el modelo base bit a bit. En un M4, un producto 6 × 6 tarda unos 6 segundos y uno de 12 × 12 unos 19; dividir a 10 posiciones unos 7 segundos y una raíz cuadrada a 6 posiciones unos 10 (medianas de 50 ejecuciones).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 2,1 GB y el modelo base es de 0,8 mil millones de parámetros, por lo que en fp16 requiere del orden de 1,6 GB de pesos más overhead.
- GPU recomendadas: Apple M4 (medido en la model card); cualquier GPU compatible con WebGPU para el despliegue en navegador.
- Cabe en GPU consumer: sí, por tamaño; el despliegue previsto es WebGPU en navegador, no requiere GPU de datacenter.
- Opciones de despliegue: transformers.js 4.2.0 con ONNX/WebGPU (vía oficial); PEFT sobre Qwen/Qwen3.5-0.8B para el adaptador LoRA; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en M4, producto 6 × 6 unos 6 s, 12 × 12 unos 19 s, división a 10 posiciones unos 7 s y raíz cuadrada a 6 posiciones unos 10 s (medianas de 50).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sketchpad-0.8B | 0,8B | no disponible | Aritmética exacta por visión más runtime verificado | sketchpad-proprietary | Hugging Face (ONNX, WebGPU) |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | Asistente general | Apache 2.0 | Hugging Face |
| Modelos VLM pequeños de propósito general | no disponible | no disponible | Vision-lenguaje general | variable | Hugging Face |

No se dispone en la información proporcionada de resultados de benchmarks comparativos con otros modelos de la misma categoría; la comparación se limita al modelo base y a la naturaleza de la tarea.

## Limitaciones y advertencias

- Vista previa de investigación: no es un asistente general ni está ajustado para seguridad.
- Solo puede ver un conjunto finito de columnas (242 para suma, 1.553 para multiplicación, 651 para resta y división); fuera de ese espacio no hay garantía.
- Depende de un runtime externo que sella dígitos y desplaza la ventana; el modelo por sí solo no completa una operación larga.
- Licencia propietaria (sketchpad-proprietary): es un derivado modificado de Qwen3.5-0.8B (Apache 2.0); revisar LICENSE y NOTICE antes de cualquier uso comercial.
- Riesgo de alucinación en el programa de chat (E8), aunque la parte aritmética está certificada por filas.
- Capacidades multilingües no documentadas; los prompts son texto plano sin plantilla de chat y con formato muy específico.
- Longitud de contexto no disponible; el diseño está pensado para ventanas de una columna, no para contexto largo.
- No se documentan sesgos conocidos; al ser un modelo de tarea acotada, su comportamiento fuera de ella no está caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohsenvand/sketchpad-0.8b-preview
- Página del proyecto: https://neovand.github.io/sketchpad/
- Demostración: https://neovand.github.io/sketchpad/demo
- Película: https://youtu.be/RTVMdf301sg
- Paper: https://neovand.github.io/sketchpad/paper
- PDF del paper: https://neovand.github.io/sketchpad/sketchpad.pdf
- arXiv: https://arxiv.org/abs/2611.04434
- Código: https://github.com/NeoVand/sketchpad
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
