# clothes-pin/Qwen4-35B-A3B-NVFP4-Strata

## Resumen

Qwen4-35B-A3B-NVFP4-Strata es una conversión del cuantizado NVFP4 de RadixArk sobre el modelo base Qwen/Qwen4-35B-A3B, empaquetada específicamente para Strata, un motor de inferencia local que transmite los expertos de un modelo de mezcla de expertos (MoE) a través de la GPU. El autor del empaquetado es el usuario clothes-pin. El objetivo es permitir ejecutar un MoE de 35.037.668.480 parámetros totales en una tarjeta de consumo con 24 GB de VRAM, en concreto una RTX 4090, manteniendo la mayor parte de los pares de expertos en la tarjeta y transmitiendo el resto desde la RAM del sistema.

La relevancia del modelo es doble. Por un lado, demuestra que el formato NVFP4 (4 bits en coma flotante de NVIDIA, originalmente pensado para hardware Blackwell) puede ejecutarse en tarjetas `sm_89` sin soporte FP4 nativo, porque Strata implementa sus propios kernels para leer los números de 4 bits. Por otro, el paquete incluye un arreglo en la plantilla de chat que mitiga el bucle de razonamiento (thinking loop) característico de Qwen4-35B-A3B, un problema documentado por el autor con evidencia empírica.

El repositorio contiene todo lo necesario para la inferencia: los pesos en formato GGUF con los expertos enrutados en NVFP4 y el resto en Q8_0 o BF16, la tabla de ngramas en FP8, el proyector de visión en BF16, un modelo borrador DFlash2 para decodificación especulativa y dos configuraciones (una petición con contexto de hasta 1M y tres peticiones en paralelo). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, según modelo base Qwen4-35B-A3B; formato de pesos "qwen4exp" de Strata |
| Parametros totales | 35.037.668.480 |
| Parametros activos | no disponible (el nombre indica A3B, aproximadamente 3B activos, pero el dato exacto no figura en la informacion proporcionada) |
| Longitud de contexto | hasta 1M tokens en la configuración de una petición |
| Tipos de cuantizacion | NVFP4 para expertos enrutados; Q8_0 o BF16 para el resto; tabla de ngramas en FP8; proyector de visión en BF16; borrador DFlash2 en Q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variante "qwen4exp" de Strata), más ficheros auxiliares `.pack` y `.bin` |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos de aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token (según la nomenclatura A3B). El paquete de clothes-pin no entrena ni modifica los pesos: aplica la cuantización NVFP4 de RadixArk a los expertos enrutados y conserva el resto de componentes en Q8_0 o BF16. El formato resultante, denominado "qwen4exp", está diseñado para que Strata pueda mantener en la GPU aproximadamente 9.600 de los 10.240 pares de expertos y transmitir el resto desde la RAM del sistema.

La innovación técnica principal del paquete no está en los pesos, sino en la plantilla de chat. El autor documenta que Qwen4-35B-A3B puede quedarse atrapado en un bucle de razonamiento: un bloque se llena de cientos de líneas cortas ("Let me go.", "OK.", "Let me write.") y no termina, degradando la sesión. La causa es la reproducción del propio razonamiento anterior del modelo. La plantilla incluida añade 33 líneas que cortan un bloque de razonamiento reproducido en la segunda vez que repite una de sus propias líneas cortas. Según las mediciones del autor, con la plantilla estándar un prompt registrado entraba en bucle en 10 de 30 respuestas, y con la protección en 0 de 30; un bucle que acababa de ocurrir se propagaba al turno siguiente en 20 de 20 respuestas con la plantilla estándar y en 0 de 20 con la protegida. La protección afecta al 0,1% del texto de bloques sanos (2 de 87 en la sesión analizada).

El paquete incorpora además decodificación especulativa mediante el modelo borrador DFlash2 de RadixArk, empaquetado para Strata, y una tabla de ngramas de 20.000 millones de valores en FP8 (19,1 GiB) que el motor mantiene en memoria. Los pesos fuera de la plantilla de chat son idénticos byte a byte a los originales, con sumas de verificación en `SHA256SUMS`.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline declarado como text-generation y etiqueta conversational.
- Razonamiento con modo de pensamiento (thinking), sujeto al arreglo de bucle descrito; las etiquetas think se gestionan en la plantilla de chat.
- Procesamiento de imágenes mediante el proyector de visión incluido (`mmproj-Qwen4-35B-A3B-BF16.gguf`, BF16, 0,9 GB).
- Contexto largo de hasta 1M tokens en la configuración de una sola petición.
- Decodificación especulativa con el borrador DFlash2 para aumentar la velocidad de salida.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE de 35B en una RTX 4090: el paquete está diseñado y probado para ejecutarse en 24 GB de VRAM con unos 55 GB de RAM de sistema, lo que permite disponer de un modelo de gran tamaño en un equipo de sobremesa sin GPUs de centro de datos.
- Asistentes conversacionales de contexto largo: la configuración de una petición admite hasta 1M tokens, adecuada para mantener historiales extensos o analizar documentos completos en una sola sesión.
- Análisis de imágenes con texto: el proyector de visión BF16 incluido permite tareas de descripción, extracción de información o pregunta-respuesta sobre imágenes.
- Despliegue con múltiples usuarios ligeros: la configuración de tres peticiones en paralelo permite atender a varios usuarios simultáneos con un consumo de RAM de 53,2 GB en lugar de 55,0 GB.
- Evaluación de cuantizaciones NVFP4 en hardware no Blackwell: sirve para medir el rendimiento y la calidad de pesos de 4 bits en tarjetas `sm_89` mediante los kernels propios de Strata.
- Investigación sobre bucles de razonamiento: el paquete incluye la plantilla estándar, la protegida, el parche y un script de aplicación, lo que facilita reproducir y estudiar el fenómeno del thinking loop en modelos Qwen4.
- Prototipado de pipelines de generación de texto con decodificación especulativa: el borrador DFlash2 empaquetado permite comparar velocidades con y sin decodificación especulativa en el mismo equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor únicamente reporta mediciones operativas: el empaquetado del motor tarda 22 segundos en un equipo con NVMe y escribe 19 GB; el motor alcanza un pico de 55,0 GB de RAM con configuración de una petición y 53,2 GB con tres peticiones en un PC de 93 GB; y la protección de la plantilla reduce los bucles de razonamiento de 10 de 30 a 0 de 30 respuestas en el prompt registrado. No se proporcionan cifras de tokens por segundo ni latencias.

## Requisitos de hardware

- GPU NVIDIA con 24 GB de VRAM; probado en RTX 4090 (24 GB, `sm_89`). No probado en tarjetas más pequeñas.
- No se requiere hardware FP4: Strata implementa kernels propios para leer los números de 4 bits.
- RAM de sistema: aproximadamente 55 GB además del sistema operativo; el pico medido del motor es de 55,0 GB con una petición y 53,2 GB con tres peticiones en un PC de 93 GB.
- Almacenamiento: 43,5 GB de descarga más un paquete de motor de un solo uso de 19 GB, en total unos 62 GB de disco.
- Con 24 GB de VRAM se mantienen en la tarjeta aproximadamente 9.600 de los 10.240 pares de expertos; el resto se transmite desde la RAM del sistema. Con menos RAM libre, el motor lee la tabla de ngramas desde SSD (no probado).
- Software: Strata 0.2.29 o superior (motor Qwen4 0.1.77), en Linux o Windows; probado en Linux con CUDA 13.0. La versión 0.1.74 del motor carga el modelo pero rechaza el borrador DFlash2.
- Opciones de despliegue: Strata; el paquete no menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI, aunque la plantilla de chat puede pasarse como argumento en servidores que lo soporten (se cita llama.cpp).
- Latencia y throughput: no disponibles; el autor indica que funciona "a las velocidades mostradas" pero no incluye cifras en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Strata (este) | 35.037.668.480 | hasta 1M (config. una petición) | Apache 2.0 | Hugging Face, requiere Strata |
| Qwen/Qwen4-35B-A3B (base) | 35.037.668.480 | no disponible | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables de otros fabricantes en la información proporcionada, por lo que no es posible comparar rendimiento.

## Limitaciones y advertencias

- El modelo puede entrar en bucles de razonamiento; la plantilla incluida limita la propagación de un bucle al siguiente turno, pero no impide el primer bucle de una sesión ni actúa sobre una cola de líneas cortas que no se repiten.
- La protección de la plantilla está siempre activa en Strata, que no pasa argumentos de plantilla por petición; para desactivarla hay que restaurar la plantilla estándar en `pack/tokenizer/chat_template.jinja`.
- Si se construyó un paquete de motor con el GGUF anterior, hay que reconstruirlo o copiar la nueva plantilla, porque Strata lee la plantilla del paquete y no del GGUF.
- Requiere hardware específico: GPU NVIDIA con 24 GB de VRAM y unos 55 GB de RAM de sistema; no probado en tarjetas menores ni en configuraciones con poca RAM.
- Dependencia de un motor concreto (Strata 0.2.29 o superior); no se documenta compatibilidad con otros motores de inferencia.
- Idiomas soportados no disponibles; no se puede garantizar un comportamiento multilingüe concreto.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; se aplican los del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base y del cuantizado de RadixArk antes de desplegar en producción.
- El rendimiento real (tokens por segundo, latencia) no está cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/clothes-pin/Qwen4-35B-A3B-NVFP4-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizado de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Motor Strata: https://github.com/Niko1221/Strata
- Documentación de instalación de Strata: https://github.com/Niko1221/Strata/blob/main/docs/AI_SETUP.md
- Evidencia y materiales del arreglo de bucle: https://github.com/clothespin/qwen4-35b-a3b-looping-fix
