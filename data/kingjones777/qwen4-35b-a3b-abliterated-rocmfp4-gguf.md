# kingjones777/Qwen4-35B-A3B-abliterated-ROCmFP4-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-ROCmFP4-GGUF es una compilación en formato GGUF del modelo Qwen4-35B-A3B en su variante "abliterated", es decir, con el alineamiento de seguridad sustancialmente reducido. Lo publica el usuario kingjones777, partiendo del modelo abliterado distribuido por orcarouter y de los pesos oficiales BF16 de Qwen. El resultado es un archivo de 4 bits con cuantización ROCmFP4, calibración imatrix y un recetario específico para máquinas AMD "Strix Halo" con GPU integrada gfx1151 (Ryzen AI Max+ 395).

El modelo base es un transformer con mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos por token, con capacidades declaradas de visión, tool calling y modo de razonamiento. La compilación añade un cabezal MTP (multi-token prediction) que actúa como drafter para decodificación especulativa, lo que eleva el rendimiento medido en la máquina de referencia.

La relevancia de esta ficha es doble: por un lado documenta una técnica de reconstrucción de pesos que evita la doble cuantización (se reconstruyen los tensores editados por la abliteración a partir de los pesos BF16 oficiales, aplicando la proyección de subespacio recuperada); por otro, ofrece cifras medidas de throughput en hardware AMD consumer de gama alta, un nicho poco cubierto. El repositorio tiene 35,6 GB y, en el momento de la consulta, cero descargas y cero likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), con tensores SSM, hiperconexiones y cabezal MTP |
| Parametros totales | 35.000 millones (nominal, segun nombre del modelo); el campo safetensors del repo indica 146.882.560, dato no coherente con el nombre y probablemente referido a un subconjunto |
| Parametros activos | 3.000 millones (nominal, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ROCmFP4 de 4 bits con calibracion imatrix; mezcla de tipos (tensores en BF16, Q8_0 y 4 bits segun el tensor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 35.000 millones de parámetros totales y 3.000 millones activos por token. La model card menciona tensores SSM (state space model), hiperconexiones y un cabezal MTP, lo que sugiere una arquitectura híbrida que combina atención con capas de espacio de estados, aunque no se detalla la proporción ni la disposición exacta. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica de esta compilación es el método de construcción. El publicador del modelo abliterado solo distribuyó dos GGUF de tipos mixtos, sin pesos en precisión completa, de modo que recuantizar habría acumulado un segundo redondeo de 4 bits. En su lugar, kingjones777 comparó tensor a tensor el archivo `Mix-33G` con los pesos BF16 oficiales y determinó que la abliteración consiste en una única operación: proyectar fuera del flujo residual (de 2.048 dimensiones) un subespacio tridimensional, el mismo en todas las capas. De los 882 tensores del modelo principal, 760 no están afectados y se toman directamente de los pesos BF16 oficiales (quedan byte-idénticos a los de la compilación ROCmFP4 regular); los 122 restantes se reconstruyen a precisión completa como `W − R Rᵀ W` y después se cuantizan con el mismo recetario e imatrix. Las tres direcciones recuperadas concentran el 99,3 % de la energía de diferencia de los tensores de escritura en 8 bits, y dos estimaciones independientes coinciden con coseno 0,99998. El archivo incorpora además el cabezal MTP del publicador, con la misma proyección visible en `attn_output`, `ffn_down_exps` y `ffn_down_shexp`.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento declarado en las etiquetas del modelo (etiquetas think).
- Procesamiento de visión, según la etiqueta `vision` de la model card.
- Tool calling y function calling, según la etiqueta `tool-calling`.
- Capacidades de agente y razonamiento multi-paso, implícitas en el soporte de tool calling.
- Decodificación especulativa mediante cabezal MTP integrado, con tasas de aceptación de borradores medidas entre el 64,9 % y el 68,4 % en las pruebas servidas.
- Comportamiento abliterado: el alineamiento de seguridad está sustancialmente reducido y el modelo acepta peticiones dañinas, poco éticas, ofensivas o ilegales que el original rechazaría.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad y mecanismos de rechazo: el modelo permite estudiar cómo se representa la negativa a responder y qué subespacios del flujo residual codifican el alineamiento, gracias a que la operación de abliteración está documentada y es reversible en la práctica.
- Red teaming y evaluación de robustez: sirve para generar ataques y respuestas adversarias controladas en un entorno de laboratorio, con la ventaja de que su comportamiento es reproducible y se conoce su procedencia.
- Estudio de cuantización en hardware AMD: la ficha y el repositorio documentan cifras medidas de procesamiento de prompt y generación en gfx1151, útiles para comparar recetas ROCmFP4 frente a Vulkan o ROCm con llama.cpp.
- Despliegue local en Ryzen AI Max+ 395: con 128 GiB de memoria unificada, el archivo de 35,6 GB cabe holgadamente y ofrece 91,9 tok/s de generación con drafter MTP y 2.808 tok/s de procesamiento de prompt en la configuración medida.
- Experimentación con decodificación especulativa: el cabezal MTP integrado y las tasas de aceptación publicadas permiten evaluar el impacto del drafter en latencia y throughput sin entrenar uno propio.
- Análisis de visión y tool calling en pipelines de agente: las etiquetas del modelo indican soporte de ambas capacidades, aunque no se aportan evaluaciones cuantitativas de rendimiento en esas tareas.
- Comparación de fidelidad entre compilaciones: al ser byte-idéntico en 760 tensores a la compilación ROCmFP4 regular, permite aislar el efecto de la abliteración en la calidad de salida sobre texto neutro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos numéricos son medidas de rendimiento de inferencia realizadas el 2026-12-05 en un Ryzen AI Max+ 395 (gfx1151, 128 GiB de memoria unificada) con Super ROC 0.22.1, sobre un prompt de 3.231 tokens, una petición, temperatura 0 y caché fría (media de dos rondas):

| Configuracion | Procesamiento de prompt (tok/s) | Generacion (tok/s) |
|---|---:|---:|
| Este archivo + overlay, Super ROC 0.22.1, drafter MTP | 2.808 | 91,9 |
| `Mix-33G` del publicador, llama.cpp `1579b02` Vulkan, cabezal MTP, 2 tokens de borrador | 931 | 72,2 |
| `Mix-33G` del publicador, llama.cpp `1579b02` ROCm, cabezal MTP, 2 tokens de borrador | 1.122 | 68,3 |
| Valores del publicador recodificados para Super ROC, Super ROC 0.22.1, drafter MTP | 2.151 | 87,3 |
| Qwen4 ROCmFP4 regular + overlay, Super ROC 0.22.1, drafter MTP (referencia) | 2.822 | 98,6 |

En nueve prompts adicionales (una petición nueva cada uno, 256 tokens generados, temperatura 0, los dos archivos alternados en una misma ejecución), este archivo promedió 90,6 y 90,9 tok/s frente a 89,0 y 89,3 tok/s del archivo regular, con la misma aceptación de borradores (67,4 % y 67,0 %). Sin drafter, ambos archivos rinden a la misma velocidad según el benchmark sintético citado, cuyos números no se transcriben en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el archivo pesa 35,6 GB, por lo que requiere al menos 36-40 GB de memoria disponible para el modelo más overhead de contexto y caché KV.
- Hardware de referencia medido: Ryzen AI Max+ 395 con GPU integrada gfx1151 y 128 GiB de memoria unificada.
- GPU discretas: no se han publicado medidas en A100, H100 ni RTX 4090 en la información disponible. Por tamaño, un archivo de 35,6 GB no cabe en una RTX 4090 de 24 GB sin offloading parcial.
- Consumer GPU: cabe en GPUs con 48 GB o más de VRAM (por ejemplo, RTX A6000, RTX 6000 Ada) y en sistemas de memoria unificada de 64 GB o más; no cabe íntegro en GPUs de 24 GB.
- Opciones de despliegue: Super ROC 0.22.1 (motor con el que se midieron las cifras), llama.cpp con backend Vulkan o ROCm, y cualquier runtime compatible con GGUF. No se confirma soporte de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: 91,9 tok/s de generación y 2.808 tok/s de procesamiento de prompt en la configuración de referencia con drafter MTP; sin drafter, la velocidad es similar a la de la compilación regular, aunque no se transcriben las cifras exactas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Rendimiento medido | Licencia |
|---|---|---|---|---|---|
| Este archivo (Qwen4-35B-A3B-abliterated-ROCmFP4-GGUF) | 35B totales, 3B activos | no disponible | GGUF ROCmFP4 4 bits + imatrix | 91,9 tok/s gen; 2.808 tok/s prompt | Apache 2.0 |
| `Mix-33G` del publicador (orcarouter/Qwen4-35B-A3B-abliterated-GGUF) | 35B totales, 3B activos | no disponible | GGUF de tipos mixtos | 72,2 tok/s gen (Vulkan); 68,3 tok/s gen (ROCm); 931-1.122 tok/s prompt | Apache 2.0 |
| Qwen4-35B-A3B ROCmFP4 regular (compilacion del mismo autor) | 35B totales, 3B activos | no disponible | GGUF ROCmFP4 4 bits + imatrix | 98,6 tok/s gen; 2.822 tok/s prompt | Apache 2.0 |
| Qwen4-35B-A3B original (Qwen/Qwen4-35B-A3B) | 35B totales, 3B activos | no disponible | BF16 | no disponible | Apache 2.0 |

La comparación relevante es entre este archivo y el `Mix-33G` del publicador: mismo modelo base y misma abliteración, pero distinta receta de cuantización y distinto motor. La mejora de throughput (91,9 frente a 68,3-72,2 tok/s) procede en parte del motor Super ROC y del drafter MTP, y en parte de la reconstrucción de tensores. Frente a la compilación regular, la diferencia de velocidad es mínima (91,9 frente a 98,6 tok/s en la petición principal; 90,6-90,9 frente a 89,0-89,3 en las nueve adicionales), lo que sugiere que la abliteración no degrada el rendimiento de inferencia.

## Limitaciones y advertencias

- El modelo está abliterado: su alineamiento de seguridad está sustancialmente reducido y cumplirá muchas peticiones dañinas, poco éticas, ofensivas o ilegales que el original rechazaría. No es apto para despliegue directo sin capas propias de moderación y prevención de abuso.
- El comportamiento de rechazo no se midió en este archivo concreto; las cifras de rechazo y capacidad del publicador se midieron sobre su modelo en precisión completa, y esta página solo muestra, sobre texto neutro, cuán fielmente el archivo sigue al GGUF del propio publicador.
- Riesgo de alucinación: no cuantificado en la información disponible; es esperable un comportamiento similar al del modelo base, pero no hay evaluaciones publicadas.
- El campo de parámetros del repo safetensors (146.882.560) no concuerda con el nombre del modelo (35B-A3B) ni con el tamaño del archivo (35,6 GB); debe tomarse con cautela.
- No se especifican la longitud de contexto, los idiomas soportados ni los datos de entrenamiento del modelo base.
- Las capacidades de visión y tool calling solo están declaradas mediante etiquetas; no hay evaluaciones cuantitativas que las respalden en esta ficha.
- La licencia Apache 2.0 se hereda del modelo base, pero el uso debe cumplir además toda la legislación aplicable; los autores declinan responsabilidad por mal uso.
- El rendimiento medido corresponde a un único equipo (Ryzen AI Max+ 395, gfx1151) y a un motor concreto (Super ROC 0.22.1); no es extrapolable a otras GPUs o backends sin verificación.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen4-35B-A3B-abliterated-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF abliterado del publicador: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
- Motor Super ROC: https://github.com/kingjones30/superroc
