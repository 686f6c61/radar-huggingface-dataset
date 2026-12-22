# lalihu/Puriri-2M-E128D-raw-v1

## Resumen

Puriri (`puriri-2M-E128D-raw-v1`) es una arquitectura original de red neuronal de impulsos (SNN, *Spiking Neural Network*) desarrollada por el usuario `lalihu`, construida desde cero sin frameworks de alto nivel como snnTorch, SpikingJelly o Norse. En lugar de basarse en multiplicaciones de matrices densas en coma flotante (GEMM), el modelo simula 2.000.000 de neuronas dendríticas personalizadas que operan con una dispersidad orientada a eventos del 0,1 %, empaquetadas en una imagen binaria de cerebro de aproximadamente 104,3 MB preparada para `mmap` sin copia.

La propuesta rompe con el paradigma de los LLM convencionales: en vez de pocas neuronas densas (1.536-8.192) conectadas por matrices enormes, apuesta por un recuento masivo de neuronas, dispersidad extrema, subunidades dendríticas no lineales, topología de grafo de mundo pequeño y consolidación sináptica codificada a nivel de hardware en un solo byte por sinapsis. La versión publicada (`raw-v1`) es una línea base de ingeniería sin entrenar en tareas posteriores de voz o texto, pensada para documentar el motor móvil ARM64/Cython antes de evolucionar a Puriri v2.

Es relevante ahora como experimento de ingeniería de sistemas aplicada a redes neuromórficas: demuestra cómo una SNN de gran escala puede ejecutarse en ARM64 con Cython, sin GPU y con huella de memoria reducida, un enfoque poco habitual frente a los transformers densos dominantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de impulsos (SNN) con dendritas no lineales personalizadas, topología de mundo pequeño (80/20) en formato CSR y consolidación sináptica de 1 byte |
| Parametros totales | 2.000.000 neuronas (somas); número total de sinapsis no disponible |
| Parametros activos | Aproximadamente 2.000 neuronas activas por tick (dispersidad del 0,1 %) |
| Longitud de contexto | No disponible (modelo de estado recurrente por ticks temporales, no basado en ventana de tokens) |
| Tipos de cuantizacion | Pesos sinápticos cuantizados a 6 bits, empaquetados en `uint8` junto a 2 bits de banderas de plasticidad |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Imagen binaria propietaria `puriri_e128d.puriri` (~104,3 MB) con topología CSR lista para `mmap`; motor en Cython (`.pyx`) |
| Libreria | custom |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

Puriri combina plausibilidad biológica con ingeniería de sistemas de bajo nivel. Cada soma actúa como raíz de un árbol dendrítico con un factor de ramificación de 8 a 128 ramas independientes (configuración `E128D`) y una densidad sináptica de 8 a 16 sinapsis por rama. Cada rama dendrítica funciona como un detector local no lineal de coincidencias espacio-temporales, inspirado en los picos NMDA biológicos, de modo que una sola neurona Puriri alcanza la capacidad expresiva de una subred multicapa. Las neuronas silenciosas no consumen ciclos de CPU ni ancho de banda de memoria: solo los eventos de pico activos entran en la cola de procesamiento.

El grafo sigue la regla 80/20: el 80 % de las conexiones son locales (agrupamiento denso que maximiza la localidad de caché L1/L2) y el 20 % son proyecciones de largo alcance que permiten saltos asociativos en 1-2 ticks. La memoria se almacena en formato CSR y se carga con `mmap` del sistema operativo. Cada sinapsis se empaqueta en un byte: 6 bits de peso cuantizado y 2 bits de bandera de consolidación (`00` ranura vacía, `01` memoria lábil, `10` memoria consolidada, `11` núcleo congelado de solo lectura), lo que ofrece protección contra el olvido catastrófico a nivel de hardware. Además, la inserción de ticks internos "silenciosos" permite razonamiento latente recurrente antes de emitir una salida.

No se dispone de datos sobre el número de tokens, la composición del dataset ni si hubo RLHF o DPO: la versión `raw-v1` está explícitamente sin entrenar en benchmarks posteriores de voz o texto.

## Capacidades

- Simulación de dinámica de impulsos orientada a eventos con 2.000.000 de neuronas y dispersidad del 0,1 %.
- Integración dendrítica no lineal con detección local de coincidencias espacio-temporales.
- Razonamiento latente recurrente mediante ticks internos silenciosos.
- Aprendizaje continuo con consolidación sináptica a nivel de byte (protección contra olvido catastrófico).
- Ejecución móvil en ARM64 mediante motor Cython compilado a extensión nativa.
- Carga de la imagen de cerebro con `mmap` sin copia.
- Prototipo de bucle de diálogo interactivo (`puriri_chat.py`) y experimentos iniciales de interfaz de voz (`puriri_voice_v2.wav`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (solo razonamiento latente por ticks).
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; existe únicamente un prototipo de voz temprano sin validación publicada.

## Casos de uso

- Investigación en neuromórfica y SNN: el modelo sirve como banco de pruebas reproducible para estudiar dispersidad extrema, dendritas no lineales y consolidación sináptica sin depender de frameworks de alto nivel, gracias a su motor Cython y su imagen binaria de 104,3 MB.
- Experimentación en dispositivos móviles ARM64: la imagen `mmap`-ready y el motor Cython permiten desplegar una SNN de 2M de neuronas en Android sin GPU, útil para prototipos de inferencia de bajo consumo.
- Estudio de olvido catastrófico: las banderas de consolidación de 2 bits permiten diseñar experimentos controlados sobre aprendizaje continuo y congelación selectiva de conocimiento sináptico.
- Prototipado de interfaces de voz embebidas: el repositorio incluye un bucle de chat (`puriri_chat.py`) y una muestra de audio (`puriri_voice_v2.wav`) que sirven como punto de partida para experimentos de interfaz de voz en local.
- Docencia y divulgación de redes de impulsos: la arquitectura está documentada con desglose de memoria, empaquetado de sinapsis y topología CSR, lo que facilita explicar conceptos neuromórficos con código ejecutable.
- Base para desarrollo de Puriri v2: la línea base `raw-v1` permite validar el motor antes de migrar a picos graduados enteros, consolidación Gray de 3 bits y entrenamiento en GPU/CUDA, según la hoja de ruta del autor.
- Simulación de redes de mundo pequeño: la regla 80/20 en CSR permite estudiar el efecto de la localidad de caché y las proyecciones de largo alcance en el rendimiento de SNN sobre CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que `raw-v1` es una línea base sin entrenar en tareas posteriores de voz o texto.

## Requisitos de hardware

- VRAM estimada: no aplica en la versión publicada; el motor está diseñado para CPU ARM64 y no requiere GPU.
- GPU recomendadas: no disponibles; el autor menciona entrenamiento en GPU/CUDA solo para la futura Puriri v2.
- Cabe en consumer GPU: no disponible; el despliegue documentado es en CPU ARM64/Linux mediante Cython.
- Huella de memoria: imagen binaria de cerebro de ~104,3 MB cargada con `mmap` sin copia.
- Opciones de despliegue: extensión nativa Cython (`.so`) compilada con `pip install cython numpy`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a esta arquitectura).
- Latencia y throughput estimados: no disponibles; la dispersidad del 0,1 % (~2.000 neuronas activas por tick) y el uso de CSR para localidad de caché son las únicas indicaciones de rendimiento.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de Puriri que permitan una comparación cuantitativa. A continuación se comparan características estructurales con alternativas del ámbito neuromórfico y de SNN:

| Modelo | Tipo | Escala | Contexto / estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Puriri 2M-E128D | SNN con dendritas no lineales, mundo pequeño, consolidación de 1 byte | 2.000.000 neuronas, ~104,3 MB | Estado recurrente por ticks; sin ventana de tokens | Apache 2.0 | Hugging Face (`lalihu/Puriri-2M-E128D-raw-v1`) |
| snnTorch | Framework de SNN en PyTorch | Depende del modelo del usuario | Depende del modelo | MIT (según proyecto original) | PyPI / GitHub |
| SpikingJelly | Framework de SNN en PyTorch | Depende del modelo del usuario | Depende del modelo | Apache 2.0 (según proyecto original) | PyPI / GitHub |
| Norse | Framework de SNN en PyTorch | Depende del modelo del usuario | Depende del modelo | LGPL-3.0 (según proyecto original) | PyPI / GitHub |

La diferencia clave es que Puriri no es un framework sino una arquitectura concreta con motor propio en Cython, orientada a ARM64 y sin dependencia de PyTorch; los datos de rendimiento comparativo no están disponibles.

## Limitaciones y advertencias

- Estado `raw-v1`: el propio autor indica que es una línea base de ingeniería sin pulir y sin entrenar en benchmarks posteriores de voz o texto; no debe usarse en producción para tareas de lenguaje o voz.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado; sin entrenamiento supervisado documentado, no hay métricas de fiabilidad.
- Limitaciones de contexto o idioma: no hay ventana de contexto basada en tokens ni idiomas declarados; la interacción es mediante ticks temporales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de entrenamiento y validación hace inviable su aplicación productiva.
- Dependencias de compilación: requiere Cython y NumPy para compilar el motor `.so`; el formato binario `puriri_e128d.puriri` es propietario y no es portable a otros frameworks.
- Documentación incompleta: la model card está truncada en la sección de compilación y no incluye instrucciones completas de ejecución ni resultados de validación.
- Sin métricas de rendimiento: no hay latencia, throughput ni benchmarks publicados, lo que impide estimar costes en producción.
- Compatibilidad: el enfoque está orientado a ARM64/Linux; el soporte en otras plataformas no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/lalihu/Puriri-2M-E128D-raw-v1
- Repositorio del autor en Hugging Face: https://huggingface.co/lalihu
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
