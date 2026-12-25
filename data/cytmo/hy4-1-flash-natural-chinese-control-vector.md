# cytmo/Hy4.1-Flash-Natural-Chinese-Control-Vector

## Resumen

Hy4.1-Flash-Natural-Chinese-Control-Vector es un vector de control (control vector) para steering de activaciones, publicado por el usuario cytmo en Hugging Face. No es un modelo de lenguaje en sentido estricto, sino un fichero GGUF de 505.792 bytes que se inyecta en el flujo residual del motor Maya 1.2.40 para modificar el estilo de la prosa china generada por el modelo base Hy4.1-Flash Maya-S Lucid.

El artefacto contiene 41 capas de direcciones de 3072 dimensiones en FP32, extraidas mediante PCA sobre 22 pares de muestras sinteticas de revision en chino. Las direcciones se aplican solo en las capas 16 a 33, sobre 4 flujos residuales, con una intensidad recomendada de 0,7. El objetivo declarado es acercar el registro del modelo a un chino mas natural en tareas cotidianas como conversacion informal, escritura de dialogo y recreacion de escenas costumbristas.

Su relevancia es acotada pero tecnica: demuestra una aplicacion concreta de activation steering con anclas PCA sobre un motor de inferencia propio (Maya), incluyendo un parche en CUDA y un fichero de cabecera que modifican el forward pass del modelo base. La model card incluye ejemplos comparativos con y sin vector bajo el mismo prompt y la misma semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vector de control para steering de activaciones (no es un modelo; se inyecta en el flujo residual del modelo base) |
| Parametros totales | No es un modelo de parametros; fichero de 505.792 bytes (41 capas x 3072 dimensiones, FP32). Metadatos del Hub: 125.952 |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica al vector; el entorno validado uso 131.072 tokens en el modelo base |
| Tipos de cuantizacion | No disponible (el fichero GGUF almacena direcciones FP32) |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible |
| Formato de pesos | GGUF (`pca_anchors.gguf`), acompanado de un parche CUDA (`hy4_model.cu.patch`), un fichero de cabecera (`zh22.cuh`) y un manifiesto `SHA256SUMS` |

## Arquitectura y entrenamiento

El artefacto es una direccion de steering por capas, no una red neuronal. Se construyo a partir de 22 pares de muestras sinteticas de revision en chino: para cada capa se calcula una matriz de diferencias entre anclas, se extrae su primer componente principal y se alinea el signo con la direccion media, normalizando cada vector por separado con norma L2. El resultado son 41 direcciones de 3072 dimensiones en FP32, de las que solo se usan las capas 16 a 33.

La inyeccion se realiza mediante el parche `maya-1.2.40/hy4_model.cu.patch`, que anade la carga del vector (`zh22::load()`), reserva un buffer de vector por GPU y suma la direccion en el flujo residual despues del post-norm de la red feed-forward del bloque Hy4.1. Se emplean 4 flujos residuales con una escala configurable mediante la variable de entorno `HY4F_ZH_SCALE` (valor recomendado 0,7). El entorno validado es Hy4.1-Flash Maya-S Lucid sobre Maya 1.2.40, con contexto de 131.072 tokens y dos GPU NVIDIA. No hay informacion sobre metodos de entrenamiento supervisado ni ajuste por refuerzo: el vector se obtiene por analisis estadistico (PCA) sobre muestras sinteticas.

## Capacidades

- Modulacion del registro de la prosa china generada por el modelo base en conversaciones informales (por ejemplo, mensajes entre amigos).
- Escritura de dialogo y escenas costumbristas con transiciones mas naturales en acciones cotidianas (cocina, mostrador de tienda, tareas domesticas).
- Control fino sobre el estilo sin reentrenamiento del modelo base, alterando solo las activaciones de las capas 16 a 33.
- Posibilidad de desactivar el efecto eliminando la variable de entorno `HY4F_ZH_VECTOR`.
- No es un modelo autonomo: no genera texto por si mismo, no tiene tool calling, ni capacidad de agentes, ni vision, ni modo de razonamiento extendido.
- La model card documenta ejemplos con las etiquetas think desactivadas, de modo que los ejemplos se generan sin modo de razonamiento.

## Casos de uso

- Conversacion informal en chino: el vector suaviza el registro del modelo base en respuestas multi-turno con prompts cotidianos (por ejemplo, mensajes de un amigo), sin cambiar la longitud ni la estructura de las respuestas.
- Escritura de dialogo en ficcion realista en chino: los ejemplos de la model card muestran una conversacion entre conyuges con transiciones en acciones domesticas mas naturales cuando el vector esta activo a escala 0,7.
- Prototipado de personajes de ficcion con voz cotidiana: permite comparar el mismo prompt con y sin vector manteniendo la misma semilla y los mismos parametros de muestreo (`temperature=0.85`, `top_p=1`), lo que facilita la evaluacion comparativa.
- Revision de estilo en teclados o asistentes de redaccion en chino: aplicar el vector durante la generacion produce respuestas menos academicas y con marcadores propios del chino hablado.
- Investigacion en steering de activaciones: el repositorio sirve como caso de estudio reproducible de extraccion por PCA con anclas y de inyeccion en un engine CUDA concreto (Maya 1.2.40), incluido el codigo de parche.
- Experimentacion con adiciones de direccion en multiples flujos residuales: la implementacion aplica 4 flujos, y el codigo de `zh22.cuh` es reutilizable para construir otros vectores sobre el mismo backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta comparaciones cualitativas con tres prompts (mensaje de despedida de un piso alquilado durante cinco anos, discusion de pareja en la cocina sobre el cuidado de un padre con un ictus y la devolucion de una carta de renuncia en una tienda de impresion). No hay MMLU, HumanEval, GSM8K ni metricas automaticas de calidad.

## Requisitos de hardware

- El vector en si ocupa 505.792 bytes (menos de 1 MB), sin coste apreciable de VRAM adicional.
- El entorno validado es Hy4.1-Flash Maya-S Lucid sobre Maya 1.2.40 con dos GPU NVIDIA; el contexto de 131.072 tokens es el valor utilizado en las pruebas.
- No se indica el modelo de GPU exacto (A100, H100, RTX 4090, etc.); la model card solo menciona "dos GPU NVIDIA".
- No hay datos de latencia ni throughput con y sin vector.
- Opciones de despliegue: exclusivamente el motor Maya 1.2.40 con el parche `hy4_model.cu.patch` y el fichero `zh22.cuh`. No hay soporte verificado para llama.cpp, vLLM, TGI, Ollama ni pesos PyTorch/safetensors.
- El parche se aplica en el arbol de fuentes del motor y se compila con `cmake --build <Maya构建目录> --target maya-hy4`.

## Comparativa con modelos similares

| Modelo / artefacto | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hy4.1-Flash-Natural-Chinese-Control-Vector | Vector de steering (GGUF) | No es modelo; 505.792 bytes | No aplica (base: 131.072) | No disponible | No disponible | Hugging Face |
| Hy4.1-Flash Maya-S Lucid (modelo base) | LLM (pesos en formato maya-hy4) | No disponible en la informacion proporcionada | 131.072 | No disponible | No disponible | Referenciado en la model card, sin enlace |
| Otros control vectors GGUF | Vector de steering | No aplica | No aplica | No disponible | No disponible | No disponible en la informacion proporcionada |

No se conocen, en la informacion proporcionada, modelos o artefactos comparables que compartan la misma funcion exacta (vector de steering PCA con anclas sobre el motor Maya). Los control vectors de steering de activaciones son una categoria bien conocida en la comunidad, pero sin datos verificables en este documento no es posible aportar comparativas numericas.

## Limitaciones y advertencias

- Validacion estrecha: la model card indica explicitamente que solo se ha verificado Hy4.1-Flash Maya-S Lucid con Maya 1.2.40, contexto 131.072 y dos GPU NVIDIA. No hay pruebas con Hy4-Flash antiguo, otras cuantizaciones de Hy4.1, Maya sin modificar, llama.cpp ni pesos PyTorch/safetensors.
- Requiere recompilar el motor Maya con el parche CUDA: no es un complemento enchufable a un engine estandar.
- Licencia no especificada en la ficha del Hub: antes de un uso comercial es necesario contactar con el autor y revisar la licencia del modelo base y del engine Maya.
- Riesgo de alucinacion: no hay evaluaciones automaticas; los ejemplos comparativos son tres prompts sinteticos y no permiten extrapolar la robustez a produccion.
- Sesgo de muestra: el vector se extrajo de solo 22 pares de muestras sinteticas de revision en chino; puede no capturar la variabilidad dialectal ni registros formales.
- Solo chino: el vector no se ha probado con otros idiomas y no se documentan efectos en generacion en ingles u otras lenguas.
- Sensibilidad a parametros: la escala recomendada es 0,7; no se documentan resultados con otras escalas ni con otras combinaciones de `temperature` y `top_p` distintas de las usadas en los ejemplos.
- Los prompts y salidas de los ejemplos son material de prueba sintetico, no evaluaciones independientes.
- El autor declara que los pesos HSV/GGUF y el propio vector no constituyen un modelo completo: el uso en produccion implica validar todo el pipeline (modelo base, engine, cuantizacion y vector).

## Enlaces

- Hugging Face: https://huggingface.co/cytmo/Hy4.1-Flash-Natural-Chinese-Control-Vector
- No se han encontrado otros enlaces (paper, blog, repositorio, demo) en la informacion proporcionada.
