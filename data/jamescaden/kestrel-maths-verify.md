# jamescaden/Kestrel-Maths-Verify

## Resumen

Kestrel Maths Verify es un paquete de inferencia local para Windows x64 y GPU NVIDIA, publicado por el usuario DudZ (jamescaden) en Hugging Face, orientado a la resolución y verificación de problemas matemáticos numéricos. No es un modelo único, sino una aplicación que combina dos pesos separados: un especialista compacto denominado DudZ Kestrel Maths Light (1,51B parámetros, cuantización Q5_K_M en formato Osmium) y un revisor independiente Qwen3 4B en GGUF Q4_K_M. El conjunto de pesos suma 3,59 GB y el repositorio completo ocupa 3,6 GB.

La propuesta es un asistente matemático que se ejecuta íntegramente en local, sin clave de API, y que expone la procedencia de cada número propuesto por cada modelo. El modo por defecto, Verify, emplea aritmética exacta para ciertas expresiones soportadas y, cuando los dos modelos discrepan, solicita una solución adicional. El modelo declara 4.022.468.096 parámetros totales según los metadatos del Hub.

La relevancia actual radica en su enfoque de verificación cruzada entre modelos pequeños y de ejecución local en GPU de consumo, aunque el alcance está muy acotado: solo inglés, solo entrada de texto, solo Windows x64 con CUDA y con una licencia personalizada de componentes que no es abierta estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (se infiere familia transformer/Qwen por las etiquetas qwen2 y qwen3, sin confirmación del autor) |
| Parametros totales | 4.022.468.096 (metadatos del Hub; componente Kestrel Maths Light: 1,51B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q5_K_M (Kestrel Maths Light, formato Osmium) y Q4_K_M (Qwen3 4B, GGUF); el paquete incluye ficheros imatrix |
| Idiomas soportados | Inglés (en) |
| Licencia | kestrel-maths-component-terms (licencia personalizada, etiquetada como "other") |
| Formato de pesos | GGUF (Qwen3 4B) y Osmium (Kestrel Maths Light); pesos separados |
| Libreria | dudz-kestrel |
| Pipeline | text-generation |
| Inferencia | No soportada en el Hub (inference: false); ejecución local mediante la aplicación incluida |
| Tamano del repositorio | 3,6 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del componente Kestrel Maths Light ni su proceso de entrenamiento: no se indica número de tokens, composición del dataset, ni si hubo RLHF o DPO. Las etiquetas del repositorio apuntan a las familias Qwen2 y Qwen3, y el revisor independiente es explícitamente Qwen3 4B en GGUF Q4_K_M procedente de bartowski. El paquete incluye ficheros imatrix, lo que sugiere cuantización con matrices de importancia, pero no se documenta el método completo.

La innovación técnica destacable no está en el entrenamiento, sino en el sistema de orquestación: el modo Verify combina aritmética exacta para expresiones soportadas con una estrategia de comparación entre dos modelos, concediendo más tiempo a respuestas incompletas y pidiendo una solución adicional cuando los números discrepan. La interfaz muestra qué modelo propuso cada valor y los dos conjuntos de pesos permanecen separados, de modo que abrir solo el GGUF en otro programa deja únicamente al revisor Qwen3. El autor indica que el codificador Osmium, el espacio de entrenamiento y las conversaciones de prueba sin procesar no se incluyen en el paquete público.

## Capacidades

- Generación de texto y razonamiento matemático numérico en inglés.
- Resolución de problemas aritméticos y algebraicos sencillos, con aritmética exacta para ciertas expresiones soportadas.
- Verificación cruzada entre dos modelos con detección de discrepancias numéricas.
- Modos de ejecución diferenciados: Verify, Adaptive, Thorough, Check, Fast y Reviewer.
- Ejecución local en Windows x64 con GPU NVIDIA y CUDA, sin servicio de inferencia alojado ni clave de API.
- Interfaz gráfica en Tk con historial de preguntas en la ventana actual y proceso en loopback.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Verificación de cálculos numéricos en escritorio: un usuario plantea un problema de geometría o aritmética y el modo Verify compara la respuesta de Kestrel con la de Qwen3 4B, mostrando qué modelo propuso cada valor; es adecuado porque reduce el riesgo de aceptar un número erróneo sin revisión.
- Docencia y estudio de matemáticas básicas en local: estudiantes que trabajan sin conexión pueden usar el modo Fast para una respuesta rápida o Check para obtener intentos adicionales con aritmética exacta, sin enviar datos a un servicio externo.
- Validación de problemas con enunciado numérico en inglés: el modo Thorough ejecuta la comparación multi-intento original y el revisor, útil cuando se necesita una segunda opinión sobre un resultado dudoso.
- Evaluación de técnicas de cuantización: investigadores pueden comparar el comportamiento del Q5_K_M en Osmium frente al Q4_K_M en GGUF, aunque el autor advierte que las métricas publicadas corresponden a la configuración completa de la aplicación y no aislán la compresión.
- Entorno de pruebas para inferencia local en GPU de consumo: el paquete sirve como referencia reproducible de despliegue con llama.cpp, runtime nativo empaquetado y verificación de dependencias CUDA antes de su uso.
- Revisión independiente con un modelo generalista: abriendo solo el GGUF en otro programa se obtiene Qwen3 4B como revisor aislado, útil para contrastar respuestas de otros sistemas.
- Recogida de retroalimentación estructurada: la ventana de Maths incluye una opción de feedback que no adjunta prompts, logs ni detalles de hardware, adecuada para reportar fallos de configuración sin filtrar datos privados.

## Benchmarks y rendimiento

Los datos publicados corresponden a un conjunto personalizado de 1.000 preguntas numéricas (900 públicas y 100 variaciones generadas localmente), no a un benchmark estándar.

| Metrica (RTX 5090, configuración completa) | Thorough | Verify |
|---|---:|---:|
| Acierto en el conjunto principal (hasta 12 peticiones concurrentes) | 88,9% | 92,8% |
| Acierto en las 900 preguntas públicas | 823 | 841 |
| Acierto total sobre 1.000 preguntas | 889 | 928 |
| Espera mediana (40 repeticiones de una pregunta) | 7,43 s | 6,33 s |
| Espera media en esas repeticiones | 9,13 s | 11,18 s |
| Velocidad mediana de generación | 404,9 tokens/s | 367,1 tokens/s |

Los tiempos excluyen la carga de modelos. El autor advierte de que estas cifras miden configuraciones completas de la aplicación, no el fichero de 1,092 GB por separado, y que el empaquetado y el arranque pueden afectar al rendimiento. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el autor indica que se necesita memoria de GPU para ambos modelos, contexto y búferes de trabajo, además de unos 6 GB de disco libre para descarga y configuración.
- GPU recomendadas: el entorno validado es una RTX 5090 con controlador compatible con CUDA 13.5; no se han validado otras arquitecturas de GPU.
- GPU de consumo: el paquete está pensado para GPU NVIDIA de consumo, pero solo la RTX 5090 está verificada en esta versión.
- Sistemas operativos: Windows x64 únicamente; Linux, DGX Spark y macOS no están validados.
- Requisitos de software: Python 3.11 o superior con Tk (probado con Python 3.13 de 64 bits) y, si faltan DLL, Microsoft Visual C++ x64 Redistributable.
- Opciones de despliegue: aplicación propia con `launch.py` y `Start Maths.cmd`, runtime nativo empaquetado y dependencias CUDA de unos 426 MB descargadas desde una release fijada de llama.cpp en GitHub; el GGUF de Qwen3 4B puede abrirse por separado en otros programas compatibles con GGUF.
- Latencia y throughput: mediana de 6,33 s y media de 11,18 s por pregunta en Verify; 367,1 tokens/s de generación mediana en las repeticiones medidas (RTX 5090).

## Comparativa con modelos similares

No se dispone de datos comparativos publicados frente a alternativas de la misma categoría. La única comparación interna documentada es entre las configuraciones Thorough y Verify del propio paquete:

| Configuracion | Acierto (1.000 preguntas) | Espera mediana | Velocidad mediana |
|---|---:|---:|---:|
| Thorough | 88,9% | 7,43 s | 404,9 tokens/s |
| Verify | 92,8% | 6,33 s | 367,1 tokens/s |

Frente a otros modelos matemáticos o asistentes locales, la información disponible no permite establecer comparaciones con parámetros, contexto, rendimiento o licencia de terceros.

## Limitaciones y advertencias

- Una respuesta coincidente puede seguir siendo incorrecta: en la prueba principal, Verify produjo 20 respuestas erróneas clasificadas como coincidentes o exactas.
- Un número correcto puede venir acompañado de un razonamiento incorrecto; el autor recomienda verificar independientemente los resultados importantes.
- Problemas que requieren demostraciones, múltiples salidas, diagramas o expresiones simbólicas pueden resultar especialmente difíciles.
- La entrada es únicamente texto; no hay soporte de visión ni de audio.
- Solo se declara inglés como idioma soportado.
- Plataforma muy restringida: Windows x64, GPU NVIDIA con CUDA y Python 3.11+ con Tk; Linux, macOS y DGX Spark no están validados.
- Licencia personalizada (kestrel-maths-component-terms) con restricciones no detalladas en la información disponible; es necesario revisar el fichero NOTICE antes de cualquier uso comercial.
- El paquete público excluye el codificador Osmium, el espacio de entrenamiento, rutas personales y conversaciones de prueba sin procesar; no es un modelo completamente reproducible desde el repositorio.
- La aplicación arranca procesos de inferencia locales en loopback y mantiene el historial en la ventana actual; conviene usar una copia local de confianza y revisar el código descargado antes de ejecutarlo.
- Las métricas publicadas no representan un benchmark estándar ni una clasificación mundial, y no aíslan el efecto de la cuantización.
- No se documenta soporte de tool calling, function calling ni uso como agente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jamescaden/Kestrel-Maths-Verify
- Hilo de feedback: https://huggingface.co/jamescaden/Kestrel-Maths-Verify/discussions/1
- Licencia de componentes (NOTICE): https://huggingface.co/jamescaden/Kestrel-Maths-Verify/blob/main/NOTICE
- Resultados de pruebas (BENCHMARKS.md): https://huggingface.co/jamescaden/Kestrel-Maths-Verify/blob/main/BENCHMARKS.md
- Origen de los modelos (PROVENANCE.md): https://huggingface.co/jamescaden/Kestrel-Maths-Verify/blob/main/PROVENANCE.md
- Verificación y configuración offline (VERIFY.md): https://huggingface.co/jamescaden/Kestrel-Maths-Verify/blob/main/VERIFY.md
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Microsoft Visual C++ x64 Redistributable: https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist
