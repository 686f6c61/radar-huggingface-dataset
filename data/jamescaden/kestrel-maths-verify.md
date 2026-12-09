# jamescaden/Kestrel-Maths-Verify

## Resumen

Kestrel Maths Verify es un paquete de inferencia local orientado a la resolución de problemas matemáticos numéricos, publicado por el autor independiente DudZ (jamescaden en Hugging Face). No es un único modelo entrenado de cero, sino una aplicación que combina dos pesos separados: un especialista compacto llamado Kestrel Maths Light (1,51B parámetros, cuantizado en Q5_K_M con el formato propietario Osmium) y el conocido Qwen3 4B en cuantización Q4_K_M GGUF de bartowski, que actúa como revisor independiente. La suma de ambos ficheros ocupa 3,590 GB.

El sistema resuelve un problema práctico: cuando dos modelos matemáticos discrepan en un resultado numérico, el usuario necesita saber qué respuesta es más fiable y por qué. Verify ejecuta el especialista, contrasta su salida con el revisor Qwen3 y, si los valores no coinciden, solicita una solución adicional o concede más tiempo de cómputo. La interfaz muestra qué modelo propuso cada cifra y aplica aritmética exacta para ciertas expresiones soportadas.

Es relevante ahora porque ejemplifica una tendencia de empaquetado de modelos pequeños con verificación cruzada para uso local sin API, sobre hardware de consumo. Según el autor, en un conjunto propio de 1.000 preguntas numéricas, el modo Verify acertó 928 valores, con una mediana de espera de 6,33 s y una tasa de generación de 367,1 tokens/s medida en una RTX 5090. El paquete está pensado exclusivamente para Windows x64 con GPU NVIDIA y no se ha validado en Linux, macOS ni DGX Spark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no se detalla en la informacion; los pesos base derivan de Qwen2/Qwen3 y DeepSeek segun los tags y creditos) |
| Parametros totales | 4.022.468.096 (suma de ambos componentes segun safetensors) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Kestrel Maths Light en Q5_K_M (formato Osmium); Qwen3 4B en Q4_K_M GGUF; tags indican imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | kestrel-maths-component-terms (licencia personalizada, ver NOTICE) |
| Formato de pesos | Osmium (componente Kestrel) y GGUF (componente Qwen3) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo especialista Kestrel Maths Light. Los tags del repositorio mencionan qwen2 y qwen3, y la seccion de creditos indica que Kestrel Maths utiliza material de Qwen, DeepSeek y Agentica, por lo que es plausible que el especialista derive de una base Qwen, aunque el autor no lo confirma explicitamente. El revisor es la cuantizacion publicada de Qwen3-4B de bartowski, sin modificaciones.

El entrenamiento del componente Kestrel no esta documentado en la model card: no se especifican tokens de entrenamiento, composicion del dataset ni si hubo RLHF, DPO o ajuste supervisado. La innovacion tecnica destacable no reside en la arquitectura del modelo sino en el sistema de orquestacion: el modo Verify combina aritmetica exacta para expresiones soportadas, comparacion cruzada entre dos modelos independientes, extension del tiempo de computo para respuestas incompletas y solicitud de una solucion adicional cuando los valores discrepan. El runtime nativo empaquetado se basa en llama.cpp con kernels CUDA personalizados compilados para el hardware probado.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos numericos, con enfasis en aritmetica y problemas de enunciado verbal.
- Verificacion cruzada: contrasta la respuesta del especialista Kestrel con el revisor Qwen3 y señala que modelo propuso cada valor.
- Aritmetica exacta para un subconjunto de expresiones soportadas.
- Multiples modos de operacion: Verify, Adaptive, Thorough, Check, Fast y Reviewer.
- Razonamiento multi-paso mediante reintentos y solicitud de soluciones adicionales ante discrepancias.
- Capacidad conversacional (tag conversational) y generacion de texto en ingles.
- Inferencia totalmente local en bucle de retorno (loopback), sin servicio de inferencia alojado ni clave de API.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo thinking explicito.

## Casos de uso

- Verificacion de calculos numericos en entornos docentes: el estudiante plantea un problema y el sistema muestra que modelo propuso cada cifra, lo que permite comparar el trabajo y detectar discrepancias antes de aceptar un resultado.
- Comprobacion de resultados en hojas de calculo o informes: ante una cifra dudosa, el modo Verify confronta dos modelos independientes y aplica aritmetica exacta cuando la expresion esta soportada, reduciendo el riesgo de aceptar un valor erroneo.
- Asistencia matematica offline en estaciones de trabajo Windows con GPU NVIDIA: al no requerir API ni conexion a servicios alojados, encaja en entornos con requisitos de privacidad o conectividad restringida.
- Analisis de problemas de enunciado verbal con contexto aritmetico, como el ejemplo de la model card (perimetro y area de un rectangulo), donde el sistema resuelve y explica el resultado.
- Evaluacion comparativa de modelos pequenos: el modo Reviewer aísla el comportamiento de Qwen3-4B bajo los limites de razonamiento de la aplicación, util para estudiar como difiere del especialista.
- Prototipado de pipelines de verificacion cruzada: el diseno de dos pesos separados con arbitraje ante discrepancia sirve como referencia para construir sistemas similares con otros dominios.
- Uso como banco de pruebas de cuantizacion: el autor publica tasas de generacion y latencias en RTX 5090 que permiten calibrar expectativas de rendimiento en hardware de consumo.

## Benchmarks y rendimiento

Los datos proceden de un conjunto propio de 1.000 preguntas numericas (900 publicas y 100 variaciones generadas localmente para dificultades conocidas). El autor advierte que no constituyen un benchmark estandar ni un ranking mundial.

| Metrica (RTX 5090) | Thorough | Verify |
|---|---:|---:|
| Aciertos en el test principal (1.000 preguntas, hasta 12 peticiones concurrentes) | 88,9% (889) | 92,8% (928) |
| Aciertos solo en las 900 preguntas publicas | 823 | 841 |
| Mediana de espera, 40 repeticiones de una sola pregunta | 7,43 s | 6,33 s |
| Media de espera en esas repeticiones | 9,13 s | 11,18 s |
| Mediana de tasa de generacion en esas repeticiones | 404,9 tokens/s | 367,1 tokens/s |

Los tiempos excluyen la carga de modelos y corresponden a configuraciones completas de la aplicacion, no aisladamente al fichero de 1,092 GB. En el test principal, Verify produjo 20 respuestas erroneas clasificadas como coincidentes o exactas.

## Requisitos de hardware

- Almacenamiento: aproximadamente 6 GB libres para descarga y configuracion, mas memoria de GPU para ambos modelos, contexto y buffers de trabajo.
- VRAM estimada: no disponible de forma explicita; debe alojar simultaneamente los dos pesos (1,092 GB en Q5_K_M Osmium y 2,497 GB en Q4_K_M GGUF) mas contexto y buffers.
- GPU recomendadas: RTX 5090 es el hardware validado por el autor; otras arquitecturas de GPU no han sido validadas en esta version.
- Cabe en GPU de consumo: si, segun el diseno, pero solo se ha probado en RTX 5090.
- Sistema operativo: Windows x64 con Python 3.11 o superior con Tk; el runtime nativo empaquetado y los kernels CUDA personalizados estan compilados para el hardware probado. Linux, macOS y DGX Spark no estan validados.
- Opciones de despliegue: lanzador propio (Start Maths.cmd o launch.py) sobre llama.cpp; el GGUF de Qwen3 puede abrirse por separado en otro programa compatible con GGUF.
- Dependencias: primera ejecucion descarga unos 426 MB de dependencias CUDA desde una release fijada de llama.cpp en GitHub; puede requerir Microsoft Visual C++ x64 Redistributable.
- Latencia y throughput: mediana de 6,33 s y 367,1 tokens/s en modo Verify; 7,43 s y 404,9 tokens/s en modo Thorough, segun las mediciones del autor en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kestrel Maths Verify | 4.022.468.096 (dos componentes) | No disponible | Verificacion cruzada de matematicas numericas en local | kestrel-maths-component-terms | Hugging Face, solo Windows x64 validado |
| Qwen3 4B (bartowski Q4_K_M) | ~4B | No disponible en la informacion | Modelo generalista incluido como revisor | Segun la publicacion de Qwen3 | GGUF ampliamente distribuido |
| Modelos matematicos pequenos especializados | Variable (1B-7B) | No disponible | Razonamiento matematico | Variable | Variable |

La comparacion con alternativas de la misma categoria no puede completarse con datos verificables en la informacion disponible: no se aportan resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) del especialista Kestrel ni de modelos competidores. El unico punto de comparacion interno es el propio Qwen3-4B actuando como revisor dentro de la aplicacion.

## Limitaciones y advertencias

- Una respuesta coincidente puede seguir siendo erronea: en el test principal, Verify dio 20 respuestas incorrectas clasificadas como coincidentes o exactas.
- Un numero correcto puede venir acompañado de razonamiento incorrecto; el autor recomienda verificar independientemente los resultados importantes.
- Dificultad especial con problemas que requieren demostraciones, multiples salidas, diagramas o expresiones simbolicas.
- La entrada es exclusivamente texto.
- Idioma limitado al ingles.
- La licencia kestrel-maths-component-terms es personalizada; es imprescindible revisar el fichero NOTICE antes de cualquier uso comercial.
- Validacion restringida a Windows x64 con RTX 5090, driver compatible con CUDA 13.5 y Python 3.13 de 64 bits con Tk; otras GPU, Linux, macOS y DGX Spark no estan validados.
- El paquete incluye software de inferencia descargable y un runtime que extrae dependencias de GitHub en el primer arranque; el autor aconseja revisar el codigo antes de ejecutarlo y usar una copia local de confianza.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- El encoder Osmium, el espacio de entrenamiento y las rutas personales estan excluidos del paquete publico, lo que limita la reproducibilidad.
- No se documentan sesgos conocidos del modelo especialista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamescaden/Kestrel-Maths-Verify
- Licencia y avisos (NOTICE): https://huggingface.co/jamescaden/Kestrel-Maths-Verify/blob/main/NOTICE
- Resultados de tests (BENCHMARKS.md): https://huggingface.co/jamescaden/Kestrel-Maths-Verify/blob/main/BENCHMARKS.md
- Origen de los modelos (PROVENANCE.md): https://huggingface.co/jamescaden/Kestrel-Maths-Verify/blob/main/PROVENANCE.md
- Verificacion y configuracion offline (VERIFY.md): https://huggingface.co/jamescaden/Kestrel-Maths-Verify/blob/main/VERIFY.md
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Microsoft Visual C++ x64 Redistributable: https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist
