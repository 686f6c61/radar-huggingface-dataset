# FINAL-Bench/POCKET-Zimage-CPU

## Resumen

POCKET-Zimage-CPU es un empaquetado optimizado para CPU del modelo de generación de imágenes Tongyi-MAI/Z-Image-Turbo, publicado por FINAL-Bench. Su objetivo es permitir la generación de imágenes fotorrealistas en máquinas sin GPU, sin CUDA y sin entorno Python, usando un único binario de stable-diffusion.cpp junto con tres ficheros de pesos en formato GGUF. El modelo base es un transformer de difusión de aproximadamente 6.150 millones de parámetros, cuantizado en Q4_0 para reducir el consumo de memoria a unos 6,4 GB de RAM en resolución 512×512.

La propuesta de valor es la accesibilidad: un PC de oficina convencional puede producir una imagen 512×512 fotorrealista en unos 46 segundos con solo 3 pasos de muestreo. El modelo está pensado para escenarios de edge computing, prototipado local y despliegue on-device donde no hay acelerador gráfico disponible. La licencia Apache 2.0 del empaquetado facilita su integración en productos comerciales, aunque conviene verificar las condiciones del modelo base.

La relevancia actual radica en la brecha entre la demanda de generación de imágenes y la disponibilidad real de hardware: la mayoría de equipos no tienen GPU dedicada. Este empaquetado demuestra que con cuantización agresiva y un runtime en C++ es posible obtener resultados usables en CPU, a costa de velocidad y resolución máxima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (base: Z-Image-Turbo) |
| Parametros totales | 6.154.908.736 (~6,15 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no aplica ventana de contexto) |
| Tipos de cuantizacion | Q4_0 (empaquetado publicado); otras no documentadas |
| Idiomas soportados | no disponible (prompts en inglés y coreano verificados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (runtime stable-diffusion.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Z-Image-Turbo de Tongyi-MAI, un modelo de difusión de tipo transformer con aproximadamente 6.150 millones de parámetros. POCKET-Zimage-CPU no reentrena el modelo: lo cuantiza a Q4_0 y lo empaqueta para el runtime stable-diffusion.cpp, que implementa la inferencia en C++ sin dependencias de Python ni CUDA. La innovación principal del empaquetado es la reducción de pasos de muestreo: funciona con 3 pasos por defecto, lo que explica los tiempos de 46 segundos en CPU. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

El pipeline incluye decodificación VAE con tiling (`--vae-tiling`) y atención flash (`--fa`) como opciones de ejecución. El VAE consume una parte significativa del tiempo total: 12,5 segundos de los 46,4 segundos en 512×512, y 55,8 segundos de los 192,7 segundos en 1024×1024. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de imágenes text-to-image fotorrealistas a partir de prompts en lenguaje natural.
- Funcionamiento exclusivo en CPU, sin GPU, sin CUDA y sin entorno Python.
- Soporte de prompts en inglés y coreano (verificado en la model card; el prompt coreano mantuvo el tiempo de generación pero perdió precisión en el conteo de objetos).
- Resoluciones soportadas en las pruebas publicadas: 512×512 y 1024×1024.
- Muestreo configurable por pasos (3 pasos por defecto; 4 pasos no aportó ganancia visible según el autor).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- No se documentan capacidades de visión, audio ni edición de imágenes.

## Casos de uso

- Generación de imágenes en equipos de oficina sin GPU: el modelo produce una imagen 512×512 fotorrealista en unos 46 segundos con 6,4 GB de RAM, adecuado para estaciones de trabajo convencionales que necesitan ilustraciones bajo demanda sin infraestructura de aceleración.
- Prototipado local de pipelines de imagen: desarrolladores que quieren validar prompts, seeds y composiciones antes de escalar a un servicio con GPU pueden iterar en su propia máquina con stable-diffusion.cpp y los tres ficheros GGUF.
- Despliegue en edge y dispositivos on-device: el empaquetado está etiquetado para edge y on-device, lo que lo hace apto para entornos con recursos limitados donde no se puede instalar CUDA ni un stack Python completo.
- Generación de contenido para aplicaciones internas: con licencia Apache 2.0, puede integrarse en herramientas corporativas de creación de material gráfico sin depender de APIs externas, manteniendo los datos en local.
- Educación y demostraciones: el espacio de Hugging Face asociado permite probar el modelo sin instalación, útil para talleres y formación sobre modelos de difusión y cuantización.
- Automatización de imágenes de resolución moderada en lotes pequeños: para volúmenes bajos donde 46 segundos por imagen es aceptable, se puede orquestar un script que llame al binario repetidamente sin necesidad de un servidor GPU.
- Experimentación con prompts multilingües: el soporte verificado de coreano permite probar la coherencia del modelo en idiomas distintos del inglés, aunque con cautela en tareas que requieran conteo exacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son mediciones de tiempo y memoria del autor:

| Resolucion | Tiempo total | Muestreo | VAE | RAM pico |
|---|---|---|---|---|
| 512 × 512 | 46,4 s | 32,7 s | 12,5 s | 6,42 GB |
| 512 × 512 (prompt coreano) | 45,3 s | 32,1 s | 12,0 s | 6,42 GB |
| 1024 × 1024 | 192,7 s | 135,1 s | 55,8 s | 6,76 GB |

Condiciones de medida: Intel Xeon Gold 6526Y ×2 (32 núcleos / 64 hilos), 48 hilos, cuantización Q4_0, 3 pasos, flags `--fa --vae-tiling`. Una sola ejecución por fila.

## Requisitos de hardware

- VRAM estimada: 0 GB (no requiere GPU).
- RAM estimada: 6,42 GB en 512×512 y 6,76 GB en 1024×1024, según mediciones del autor.
- GPU recomendadas: ninguna; el modelo está diseñado para CPU exclusivamente.
- Cabe en cualquier PC consumer con al menos 8 GB de RAM; no necesita tarjeta gráfica dedicada.
- CPU de referencia: Intel Xeon Gold 6526Y ×2 con 48 hilos; en CPUs de escritorio con menos núcleos los tiempos serán previsiblemente mayores, aunque no se publican mediciones.
- Opciones de despliegue: stable-diffusion.cpp (runtime oficial del empaquetado); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: 46,4 s por imagen 512×512 y 192,7 s por imagen 1024×1024 en el hardware de referencia; equivale a aproximadamente 0,02 imágenes por segundo en 512×512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| POCKET-Zimage-CPU | ~6,15 mil millones | 512×512, 1024×1024 | 46,4 s en CPU (512×512) | Apache 2.0 | Hugging Face, GGUF |
| Tongyi-MAI/Z-Image-Turbo (base) | ~6,15 mil millones | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face |
| POCKET-Image-Zimage (NF4) | no disponible | no disponible | no disponible | no disponible | Hugging Face (misma familia) |
| Modelos de difusion tipicos con GPU | variable | variable | segundos por imagen en GPU | variable | variable |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada. El empaquetado NF4 de la misma familia (POCKET-Image-Zimage) es la alternativa más directa, pero no se publican sus especificaciones en esta ficha.

## Limitaciones y advertencias

- Resolución máxima verificada de 1024×1024 con tiempos de casi 3 minutos y 2,4 veces más VAE que en 512×512; no se documentan resoluciones superiores.
- El prompt en coreano perdió el conteo de objetos según la propia model card, lo que indica debilidad en instrucciones numéricas y posiblemente en idiomas distintos del inglés.
- Los benchmarks son de una sola ejecución por fila y un único hardware; no hay intervalos de confianza ni pruebas en CPUs de escritorio.
- No se documentan sesgos conocidos, pero al ser un modelo de difusión hereda los sesgos del dataset de entrenamiento del modelo base, no detallado en la información disponible.
- Riesgo de alucinación visual: como todo modelo generativo de imágenes, puede producir contenido incoherente o no solicitado, especialmente con prompts ambiguos.
- La licencia Apache 2.0 se aplica al empaquetado; conviene verificar las condiciones del modelo base Tongyi-MAI/Z-Image-Turbo antes de uso comercial.
- El modelo no soporta tool calling ni agentes; no es adecuado para tareas de razonamiento textual.
- El rendimiento en CPUs consumer con menos hilos que el hardware de referencia (48 hilos) no está medido y podría degradarse significativamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/POCKET-Zimage-CPU
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Runtime stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Demo en Hugging Face Space: https://huggingface.co/spaces/FINAL-Bench/POCKET-Zimage-CPU
- Colección POCKET Models: https://huggingface.co/collections/FINAL-Bench/pocket-models-6a618ee5d23eafb7e185a5c6
- Empaquetado NF4 de la misma familia: https://huggingface.co/FINAL-Bench/POCKET-Image-Zimage
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
