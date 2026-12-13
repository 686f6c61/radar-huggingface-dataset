# fairfieldt/Kimi-K3.1-Pro-IQ2_XXS-Q2_K-GGUF

## Resumen

Kimi K3.1 Pro IQ2_XXS / Q2_K GGUF es una cuantizacion de solo texto del modelo Kimi K3.1 Pro de Moonshot AI, publicada por el usuario fairfieldt y orientada especificamente a la rama DS4 Kimi del runtime de Antirez. No se trata de un modelo nuevo, sino de una conversion de pesos a formato GGUF con una mezcla de cuantizaciones de 2 bits (IQ2_XXS para las puertas y proyecciones up de los expertos enrutados, Q2_K para las proyecciones down), pensada para hacer viable la inferencia de un modelo de gran escala en hardware de escritorio de gama alta.

El resultado es un unico fichero GGUF de 859.117.793.472 bytes (800,12 GiB), distribuido en 13 rangos de bytes consecutivos que deben reensamblarse mediante un script incluido. La relevancia de esta publicacion radica en que demuestra una via practica para ejecutar un modelo de la clase de Kimi K3.1 Pro en configuraciones multi-Mac con memoria unificada de 512 GiB, algo impensable con los pesos originales en precision completa.

La model card documenta un experimento de inferencia en dos maquinas (un M3 Ultra y un M5 Ultra de 512 GiB cada una, conectadas por Thunderbolt) con resultados medidos de prefill y decodificacion. No se proporcionan datos sobre arquitectura interna, numero de parametros, contexto maximo ni composicion del dataset de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Kimi K3.1 Pro de Moonshot AI; presumiblemente transformer con mezcla de expertos, no confirmado en la informacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han medido prefill con 512 y 2.048 tokens, sin indicar el maximo soportado) |
| Tipos de cuantizacion | IQ2_XXS (puertas y proyecciones up de expertos enrutados) y Q2_K (proyecciones down de expertos enrutados) |
| Idiomas soportados | no disponible |
| Licencia | Kimi K3.1 Pro License (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (un unico fichero de 800,12 GiB, dividido en 13 partes para su descarga) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Kimi K3.1 Pro: no se especifica si emplea atencion lineal, mezcla de expertos, atencion completa o una combinacion hibrida, ni el numero de capas, dimensiones ocultas o cabezas de atencion. La presencia de "expertos enrutados" (routed expert gate, up y down weights) en la descripcion del conversor confirma que el modelo base utiliza una arquitectura de mezcla de expertos (MoE), pero se desconoce el numero total de expertos, cuantos se activan por token y el reparto de parametros entre componentes densos y dispersos.

Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. La innovacion tecnica destacable de esta publicacion no esta en el modelo en si, sino en el proceso de cuantizacion: el conversor `k3-quantize.c` del repositorio DS4 aplica una estrategia mixta que reserva IQ2_XXS para las matrices mas sensibles (gate y up de los expertos) y Q2_K para las proyecciones down, buscando un equilibrio entre tamano y calidad. Ademas, el runtime DS4 permite repartir las capas del modelo entre dos maquinas mediante un esquema de residencia en Metal por rangos de pesos, con activaciones de 32 bits en la frontera entre nodos.

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation, por lo que la funcion principal es la produccion de texto autoregresiva.
- Razonamiento y codigo: no hay informacion especifica en la model card sobre capacidades de razonamiento, matematicas o generacion de codigo; se desconoce si el modelo base las soporta y en que grado.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se listan idiomas soportados.
- Capacidades especiales (modo thinking, vision, audio): la cuantizacion es explicitamente de solo texto ("text-only quantization"), por lo que no conserva ninguna capacidad multimodal que pudiera tener el modelo base. No se menciona modo thinking ni etiquetas think.
- Inferencia distribuida: el formato esta optimizado para el runtime DS4 con reparto de capas entre dos nodos conectados por Thunderbolt.

## Casos de uso

- Experimentacion e investigacion en inferencia de gran escala: el paquete permite cargar un modelo de clase frontera en dos estaciones con 512 GiB de memoria unificada, lo que sirve para estudiar tecnicas de cuantizacion extrema a 2 bits y su impacto en la calidad de generacion.
- Evaluacion de runtimes alternativos: al estar ligado a la rama DS4 Kimi, es util para comparar el rendimiento de DS4 frente a otras implementaciones de GGUF en cuanto a velocidad de prefill y decodificacion en hardware Apple Silicon.
- Pruebas de pipeline de cuantizacion: el repositorio incluye el procedimiento completo para reproducir la cuantizacion desde los pesos originales, lo que lo convierte en un caso de referencia para validar conversores propios.
- Prototipado de asistentes conversacionales de contexto corto: con velocidades de decodificacion de aproximadamente 5 tokens por segundo, es viable para demostraciones interactivas donde la latencia no sea critica.
- Generacion de texto por lotes en entornos con recursos limitados de GPU: al no requerir GPUs de datacenter, puede emplearse en flujos de generacion offline sobre Macs de gran memoria.
- Validacion de integridad y reensamblado: el script de reensamblado con verificacion de checksums y reanudacion sirve como ejemplo de distribucion fiable de artefactos de cientos de gigabytes.
- Formacion y docencia: permite ilustrar en un entorno real los compromisos entre cuantizacion, memoria y velocidad de inferencia en modelos de mezcla de expertos.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Los unicos datos de rendimiento publicados son mediciones de throughput en la configuracion de dos Macs:

| Contexto | Tokens prellenados nuevos | Prefill (tok/s) | Decodificacion (tok/s) |
|---|---:|---:|---:|
| 512 | 512 | 69,93 | 4,99 |
| 2.048 | 1.536 | 83,22 | 4,77 |

Estas cifras corresponden a una prueba con 64 pasos de decodificacion forzada (teacher-forced) en cada frontera, excluyen el tiempo de carga de pesos desde disco y se obtuvieron con el parche de keepalive de la cola Metal (`DS4_METAL_QUEUE_KEEPALIVE_MS=250`) y fragmentos de prefill de 512 tokens.

## Requisitos de hardware

- VRAM/memoria estimada: el GGUF ocupa 800,12 GiB, por lo que se necesita al menos esa cantidad de memoria total entre los nodos, mas espacio para el estado de inferencia y las activaciones.
- Configuracion probada: dos Macs de 512 GiB de memoria unificada (M3 Ultra y M5 Ultra) conectadas por Thunderbolt, con reparto de capas `0:46` y `47:output` respectivamente.
- GPU recomendadas: no se documentan GPUs discretas; el runtime DS4 esta orientado a Metal en Apple Silicon. No hay datos sobre A100, H100 o RTX 4090 para este paquete.
- Cabe en GPU de consumo: no. El tamano del fichero excede con mucho la memoria de cualquier GPU consumer actual.
- Opciones de despliegue: el unico runtime documentado es la rama DS4 Kimi de Antirez, con el parche de keepalive de la cola Metal. No se menciona compatibilidad con llama.cpp, vLLM, Ollama o TGI, y dada la cuantizacion mixta especifica es probable que no sean directamente compatibles.
- Latencia y throughput: aproximadamente 70-83 tok/s de prefill y 4,8-5,0 tok/s de decodificacion en la configuracion de dos Macs descrita.
- Almacenamiento: se necesitan unos 800,12 GiB de espacio de salida para el reensamblado, ademas del espacio temporal para las 13 partes si se descargan por separado.

## Comparativa con modelos similares

No se dispone de informacion sobre otros modelos comparables en la documentacion proporcionada. No obstante, por categoria (cuantizaciones GGUF de 2 bits de modelos de gran escala para hardware de gran memoria), podrian considerarse alternativas como las cuantizaciones IQ2 de modelos de la familia DeepSeek o Llama, pero no se han proporcionado datos de parametros, contexto, rendimiento ni licencia de esas alternativas en la informacion disponible, por lo que la comparacion cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3.1 Pro IQ2_XXS/Q2_K (este) | no disponible | no disponible | Kimi K3.1 Pro License | GGUF (800,12 GiB) | Hugging Face, 0 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 2 bits (IQ2_XXS y Q2_K) implica una perdida de calidad significativa respecto a los pesos originales; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- La licencia "Kimi K3.1 Pro License" es de tipo "other" y no se detalla en la informacion disponible; es imprescindible revisar el fichero LICENSE antes de cualquier uso comercial.
- El modelo es de solo texto: no conserva capacidades multimodales del modelo base, si las hubiera.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- La decodificacion a unos 5 tok/s es lenta para aplicaciones interactivas en tiempo real.
- El despliegue esta ligado a un runtime concreto (rama DS4 Kimi) y a un parche especifico; no hay garantia de compatibilidad con herramientas GGUF estandar.
- La distribucion en 13 partes exige reensamblado manual o mediante script, con riesgo de errores si no se verifican los checksums.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No hay informacion sobre el contexto maximo real del modelo ni sobre su comportamiento mas alla de los 2.048 tokens medidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fairfieldt/Kimi-K3.1-Pro-IQ2_XXS-Q2_K-GGUF
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro (revision 6d0a0202956796543364d666ab19c6ad1a494ee1)
- Repositorio DS4: https://github.com/antirez/ds4
- Rama DS4 Kimi: https://github.com/antirez/ds4/tree/bc9334c7c75fe346ab0fec0e1b6defe71a5003c1
- Conversor de cuantizacion: https://github.com/antirez/ds4/blob/bc9334c7c75fe346ab0fec0e1b6defe71a5003c1/gguf-tools/k3-quantize.c
- Licencia del modelo: https://huggingface.co/fairfieldt/Kimi-K3.1-Pro-IQ2_XXS-Q2_K-GGUF/blob/main/LICENSE
- Licencia DS4: https://huggingface.co/fairfieldt/Kimi-K3.1-Pro-IQ2_XXS-Q2_K-GGUF/blob/main/DS4-LICENSE
- Parche Metal keepalive: https://huggingface.co/fairfieldt/Kimi-K3.1-Pro-IQ2_XXS-Q2_K-GGUF/blob/main/ds4-k3-metal-keepalive.patch
- Script de reensamblado: https://huggingface.co/fairfieldt/Kimi-K3.1-Pro-IQ2_XXS-Q2_K-GGUF/blob/main/reassemble.py
