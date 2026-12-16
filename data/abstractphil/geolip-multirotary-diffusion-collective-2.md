# AbstractPhil/geolip-multirotary-diffusion-collective-2

## Resumen

`geolip-multirotary-diffusion-collective-2` es un repositorio de investigación alojado en Hugging Face por el usuario AbstractPhil, descrito por su propio autor como un registro de experimentos de difusión modular y no como un modelo publicado. Continúa el repositorio `geolip-multirotary-diffusion-collective`, que alcanzó el límite de número de ficheros permitido por el Hub, y almacena páginas de resultados, registros de ejecución, hojas de imágenes y pesos de ejecuciones experimentales.

El contenido técnico gira en torno a la descomposición del U-Net de Stable Diffusion 1.5 en tres partes reducidas, una por cada tramo del rango de ruido (inicio ruidoso, tramo medio y final limpio), así como a experimentos de condicionamiento con motores pequeños que no comparten pesos. El repositorio ocupa 73,6 GB e incluye pesos derivados de Stable Diffusion 1.5, pero no constituye una versión lista para producción ni una distribución con licencia declarada.

Su relevancia es exclusivamente investigadora: documenta resultados negativos y empates estadísticos sobre recetas de entrenamiento de partes del denoiser, lo que puede resultar útil para quienes estudian factorización de modelos de difusión, flow matching o arquitecturas modulares con mezcla de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión (flow matching) sobre U-Net de Stable Diffusion 1.5, descompuesto en partes modulares; etiquetas del repositorio: mixture-of-experts, rotary-position-embedding |
| Parametros totales | No disponible (no se declara un modelo único; el repo contiene múltiples ejecuciones y pesos parciales) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de difusión de imágenes, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible explícitamente; el repositorio contiene ficheros de pesos de ejecuciones de investigación y derivados del U-Net de Stable Diffusion 1.5 |

## Arquitectura y entrenamiento

El repositorio documenta experimentos de "difusión modular" en los que el U-Net de Stable Diffusion 1.5 se descompone en tres partes reducidas, cada una responsable de un tramo del rango de ruido. La carpeta `modular_diffusion/capture/three_band` contiene dos experimentos: entrenar la parte central durante 9.000 pasos en lugar de 3.000, y emplear una parte central más grande (que conserva el 89 % de los parámetros del modelo original frente al 61 % de la versión actual), entrenada 3.000 pasos. La receta de entrenamiento consiste en que la parte aprenda a igualar las respuestas del modelo original sobre imágenes reales con ruido añadido.

Los resultados publicados indican que ninguno de los dos cambios mejora de forma significativa respecto a la parte actual: la diferencia en coincidencia de prompt (CLIP) es de -0,09 (error estándar 0,10) para el entrenamiento largo y de -0,18 (0,11) para la parte más grande, ambas dentro del margen de empate (0,196 de dispersión por semilla de ruido). Como techo de referencia, sustituir el tramo medio por el modelo original completo aporta +0,55 (0,11). En realismo de imagen (KID x 1000), las diferencias son +0,24 (0,47) y +0,21 (0,53), también empates. El autor concluye que, con esta receta, la parte central deja de mejorar tras 3.000 pasos y que el error propio de la parte no sirve como guía: en la parte grande el error sobre ejemplos retenidos aumentó (de 0,00091 a 0,00165) mientras las imágenes mejoraban.

Otras carpetas documentan un banco de pruebas de condicionamiento (`addressed_collective`) con diez motores pequeños sin pesos compartidos (uno por cada una de nueve condiciones más una base) y una petición capaz de referenciar otra petición por su dirección, con 128 trabajos completados sin fallos; y una "pantalla de respuesta" (`response_screen`) que captura lo que Stable Diffusion 1.5 responde dentro de su denoiser y a su salida para las mismas imágenes con prompt vacío y con su pie de foto, capturada pero pendiente de análisis.

## Capacidades

- Generación de imágenes por difusión, heredada de Stable Diffusion 1.5 en las partes que lo conservan.
- Experimentos de factorización del denoiser por tramos de ruido (tres bandas).
- Condicionamiento modular con múltiples motores independientes y direccionamiento entre peticiones.
- Captura y análisis de respuestas internas del denoiser frente a la salida final.
- No es un modelo de lenguaje: no hay generación de texto, código, matemáticas ni razonamiento multi-paso.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles (los prompts de imagen dependen del codificador de texto de Stable Diffusion 1.5, no declarado aquí).

## Casos de uso

- Investigación sobre factorización de modelos de difusión: el repositorio sirve como referencia reproducible para estudiar si dividir el U-Net por tramos de ruido degrada la calidad y qué tramo concentra la pérdida, con métricas CLIP y KID ya calculadas.
- Estudio de recetas de entrenamiento de submodelos: los resultados de empate tras 9.000 pasos frente a 3.000 permiten a un investigador evitar repetir barridos de hiperparámetros ya documentados.
- Análisis de interpretabilidad del denoiser: la pantalla de respuesta captura activaciones internas y salidas para el mismo estímulo con prompt vacío y con pie de foto, útil para estudiar sesgo de condicionamiento textual.
- Experimentos de condicionamiento multi-motor: el banco `addressed_collective` permite probar composición de condiciones mediante motores sin pesos compartidos y referencias por dirección entre peticiones.
- Reproducción de experimentos: el código que genera cada carpeta está publicado en el repositorio `AbstractEyes/modular-diffusion` (paquete `geolip.modular_diffusion`), lo que facilita replicar las ejecuciones.
- Docencia y divulgación sobre métricas de evaluación en difusión: los datos de CLIP prompt match, KID y dispersión por semilla de ruido sirven como ejemplo práctico de cómo interpretar empates estadísticos.

## Benchmarks y rendimiento

Los únicos datos publicados son comparativas internas del ensamblaje de tres bandas frente a la versión actual, sobre 500 prompts:

| Configuración del tramo medio | Coincidencia de prompt (CLIP) menos el ensamblaje actual | Realismo (KID x 1000) menos el ensamblaje actual |
|---|---|---|
| Parte actual, 3.000 pasos | 0 | 0 |
| La misma parte, 9.000 pasos | -0,09 (error estándar 0,10): empate | +0,24 (0,47): empate |
| Parte más grande, 3.000 pasos | -0,18 (0,11): empate | +0,21 (0,53): empate |
| Modelo original en el tramo medio (techo) | +0,55 (0,11) | No disponible |

Se considera empate una diferencia dentro de la dispersión de una semilla de ruido (0,196) o dentro de dos veces su error estándar. En KID, un valor menor indica mayor realismo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 73,6 GB en total, pero contiene múltiples ejecuciones, capturas y pesos parciales, no un único modelo cargable.
- GPU recomendadas: no disponible. Al derivar de Stable Diffusion 1.5, las partes reducidas del U-Net serían presumiblemente ligeras, pero no se publican requisitos.
- Cabe en GPU de consumo: no disponible; no se especifica.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de difusión). El código de generación de experimentos está en el repositorio de GitHub `AbstractEyes/modular-diffusion`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geolip-multirotary-diffusion-collective-2 | Registro de investigación de difusión modular (derivado de SD 1.5) | No disponible | No aplica | No disponible | Hugging Face, 73,6 GB, 0 descargas |
| Stable Diffusion 1.5 | Difusión de imágenes (U-Net) | Aproximadamente 860 M en el U-Net (dato externo al repositorio) | No aplica | CreativeML OpenRAIL-M (según su propia licencia) | Ampliamente disponible |
| geolip-multirotary-diffusion-collective | Registro de investigación predecesor | No disponible | No aplica | No disponible | Hugging Face |

La comparación con alternativas de la misma categoría (registros de investigación de difusión modular) no está disponible más allá del repositorio predecesor del mismo autor.

## Limitaciones y advertencias

- El propio autor declara que el repositorio "no es un modelo publicado", sino un registro de investigación; no debe tratarse como un artefacto listo para producción.
- No se declara licencia, lo que impide determinar si el uso comercial es permisible; además, los pesos derivan de Stable Diffusion 1.5, cuyas condiciones de licencia podrían aplicar.
- Los resultados publicados son en su mayoría empates estadísticos o resultados negativos; no hay evidencia de mejora sobre el modelo base.
- El error de la parte entrenada sobre ejemplos retenidos aumentó durante el entrenamiento mientras las imágenes mejoraban, lo que indica que las métricas internas no son fiables como criterio de selección.
- La pantalla de respuesta está capturada pero no analizada, por lo que sus conclusiones no están disponibles.
- No hay información sobre sesgos, riesgo de alucinación (no aplica a un modelo de difusión en el sentido habitual), idiomas soportados ni cuantizaciones.
- El tamaño del repositorio (73,6 GB) y su estructura en carpetas por experimento dificultan su uso directo como modelo único.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AbstractPhil/geolip-multirotary-diffusion-collective-2
- Repositorio predecesor: https://huggingface.co/AbstractPhil/geolip-multirotary-diffusion-collective
- Código fuente: https://github.com/AbstractEyes/modular-diffusion
- Carpeta `three_band`: https://huggingface.co/AbstractPhil/geolip-multirotary-diffusion-collective-2/tree/main/modular_diffusion/capture/three_band
- Página de `three_band`: https://huggingface.co/AbstractPhil/geolip-multirotary-diffusion-collective-2/blob/main/modular_diffusion/capture/three_band/README.md
- Carpeta `addressed_collective`: https://huggingface.co/AbstractPhil/geolip-multirotary-diffusion-collective-2/tree/main/modular_diffusion/conditioning/addressed_collective
- Página de `addressed_collective`: https://huggingface.co/AbstractPhil/geolip-multirotary-diffusion-collective-2/blob/main/modular_diffusion/conditioning/addressed_collective/README.md
- Tablas finales de `addressed_collective`: https://huggingface.co/AbstractPhil/geolip-multirotary-diffusion-collective-2/blob/main/modular_diffusion/conditioning/addressed_collective/_verdict/final_tables.md
- Carpeta `response_screen`: https://huggingface.co/AbstractPhil/geolip-multirotary-diffusion-collective-2/tree/main/modular_diffusion/capture/response_screen/sd15_rows1000-2999_levels12_twins250
- Carpeta `_smoke`: https://huggingface.co/AbstractPhil/geolip-multirotary-diffusion-collective-2/tree/main/modular_diffusion/capture/response_screen/_smoke
- Comprobaciones con datos sintéticos: https://huggingface.co/AbstractPhil/geolip-multirotary-diffusion-collective-2/tree/main/modular_diffusion/reads/response_screen/planted_checks_2026-11-29
- Página de comprobaciones: https://huggingface.co/AbstractPhil/geolip-multirotary-diffusion-collective-2/blob/main/modular_diffusion/reads/response_screen/planted_checks_2026-11-29/README.md
