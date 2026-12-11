# GDALabs/Bonsai-2-2B-Local-Android

## Resumen

Bonsai 2 2B Local for Android es una aplicación Android instalable desarrollada por GDA Labs que permite ejecutar localmente el modelo Ternary Bonsai 2 2B de PrismML en teléfonos ARM64, sin cuenta, sin nube y sin conexión a red. No se trata de un modelo nuevo entrenado por GDA Labs, sino de un runner no oficial que empaqueta el fork de llama.cpp de PrismML compilado con el NDK de Android para ejecución en CPU, junto con una interfaz Kotlin/Compose y una capa JNI propia. El modelo subyacente es un transformer ternario de 2B parámetros en formato GGUF, con cuantización Q2_0 como opción por defecto.

La relevancia del proyecto es práctica: demuestra inferencia offline real en hardware de gama media. El autor reporta 4,51 tokens/s, 2,8 s de TTFT y 832 MiB de memoria pico de proceso en un Redmi Note 13 5G con 6 GB de RAM física, con contexto configurable de 2K o 4K tokens. El APK principal (575,6 MB) incluye el modelo Q2_0 oficial, por lo que no requiere descarga adicional tras la instalación.

El proyecto se distribuye bajo licencia Apache 2.0 con código fuente incluido, y declara explícitamente que no reclama afiliación ni respaldo de PrismML. La aplicación no solicita permisos de INTERNET, Bluetooth ni ubicación, y no arranca ningún servidor HTTP local. Es una preview temprana: la validación en teléfono físico del paquete nuevo, la ejecución de tests de instrumentación Android y la firma de producción están pendientes según la propia documentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ternario (modelo subyacente Ternary Bonsai 2 2B de PrismML); runner sobre fork de llama.cpp compilado para ARM64 |
| Parametros totales | 2B (modelo subyacente) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2K / 4K configurables en la app |
| Tipos de cuantizacion | Q2_0 (por defecto, incluida en el APK); PQ2_0 y PTQ1_0 mediante importación externa con manifiestos fijados |
| Idiomas soportados | Inglés (UI en inglés; precisión multilingüe del modelo no establecida) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 0,6 GB |
| Plataforma | Android 9 / API 28 o superior, ARM64 |
| Permisos de red | Ninguno (sin INTERNET, Bluetooth ni ubicación) |

## Arquitectura y entrenamiento

El modelo subyacente, Ternary Bonsai 2 2B de PrismML, es un transformer de 2B parámetros con pesos ternarios, distribuido en GGUF y pensado para inferencia eficiente en CPU. GDA Labs no entrena ni modifica los pesos: empaqueta el fork de llama.cpp de PrismML sin modificar, compilado con Android NDK para ejecución ARM64 en CPU, y lo conecta mediante una capa JNI específica de la aplicación y un adaptador C++ sobre la interfaz de inferencia upstream. La app añade una capa Kotlin/Compose para la interfaz de chat, gestión de modelos y ajustes.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. La model card del runner no documenta innovaciones de decodificación especulativa ni atención lineal. Lo que sí se documenta es la validación heredada del núcleo nativo sin cambios: 3 salidas exactas de prompt renderizado que coinciden con la referencia de escritorio oficial, 34 casos Hadamard y 450 casos de operaciones ternarias. Estas comprobaciones son independientes del informe de rendimiento en teléfono del propietario.

## Capacidades

- Generación de texto conversacional multi-turno en local, sin conexión a red.
- Inferencia exclusivamente de texto en CPU (sin visión).
- Contexto configurable de 2K o 4K tokens desde la interfaz.
- Control de generación con streaming y botón de parada, límites de salida de 256, 512 o 1024 tokens sin descargar el modelo.
- Carga y descarga explícita del modelo, verificación SHA-256 en la importación y cancelación en segundo plano.
- Historial de conversaciones cifrado localmente.
- Modo de bajo consumo de memoria.
- Importación de GGUF compatibles con verificación de integridad.
- Interfaz en inglés con temas claro y oscuro.
- No incluye tool calling, function calling, agentes, razonamiento multi-paso declarado, visión, audio ni aceleración Vulkan.

## Casos de uso

- Asistente de chat totalmente offline en movilidad: la app funciona en modo avión con Wi-Fi desactivado y USB desconectado, adecuada para entornos sin cobertura o con requisitos de privacidad estrictos, ya que no hay cuenta ni telemetría.
- Demostración y evaluación de inferencia LLM en dispositivo: útil para investigadores que quieran medir latencia y memoria en hardware Android de gama media con un modelo ternario de 2B, usando las métricas reportadas como referencia inicial.
- Procesamiento de texto sensible sin salida de datos: al no tener permiso de INTERNET ni servidor HTTP local, el contenido del chat no abandona el dispositivo, lo que encaja en escenarios de borradores o notas confidenciales.
- Pruebas de cuantización ternaria en ARM64: el runner permite importar PQ2_0 y PTQ1_0 con manifiestos fijados, lo que facilita comparar formatos de pesos en el mismo dispositivo.
- Base para desarrollo de aplicaciones Android con LLM embebido: el código fuente incluye scripts de compilación, dependencias fijadas y snapshot del código nativo, lo que sirve como punto de partida para integrar el runtime en otras apps.
- Validación de pipelines de build Android con NDK y JNI: el proyecto documenta compilaciones Debug y Release, 15 tests JVM por variante, lint con 0 errores y comprobaciones de alineación de 16 KiB, útil como referencia de empaquetado.
- Chat de texto en dispositivos con 6 GB de RAM: el modo de bajo consumo y el pico de 832 MiB reportado permiten plantear su uso en teléfonos de gama media, siempre con verificación previa en el hardware concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, HumanEval) en la información disponible. La model card indica explícitamente que no se reclama ninguna puntuación MMLU/MGSM ni paridad multilingüe.

| Métrica | Valor reportado por el propietario |
|---|---|
| Dispositivo | Xiaomi Redmi Note 13 5G, Android 14, 6 GB RAM |
| Velocidad de generación | 4,51 tokens/s |
| Tiempo hasta el primer token | 2,8 s |
| Memoria pico de proceso | 832 MiB |
| Límite de salida configurado | 256 tokens |

Estas cifras son observaciones del propietario, no un benchmark reproducido de forma independiente ni una media entre ejecuciones. No se han confirmado la versión de la app, el formato exacto del modelo, el prompt, la longitud de contexto, el número de hilos, el modo de razonamiento, el número de ejecuciones ni los registros en bruto. La memoria pico es un máximo del proceso, no la memoria exclusiva del modelo ni el uso total del dispositivo.

## Requisitos de hardware

- VRAM/RAM estimada: el autor reporta 832 MiB de memoria pico de proceso en un dispositivo con 6 GB de RAM física; no se establece un mínimo universal de RAM.
- GPU: no se usa GPU; la inferencia es exclusivamente en CPU ARM64. No hay aceleración Vulkan.
- Cabe en móviles consumer ARM64 con Android 9 / API 28 o superior; el caso validado es un Redmi Note 13 5G con 6 GB de RAM.
- Almacenamiento: el APK con modelo incluido ocupa 575,6 MB; la instalación guarda además una copia privada del modelo y sobrecarga de instalador, nativo e historial, por lo que el tamaño del APK no equivale al tamaño instalado.
- Despliegue: aplicación Android propia con runtime llama.cpp embebido; no se documenta soporte para vLLM, TGI, Ollama ni llama.cpp de escritorio en esta ficha.
- Latencia y throughput: 2,8 s de TTFT y 4,51 tokens/s según el propietario, sin reproducibilidad independiente ni resultados térmicos o de batería.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Bonsai 2 2B Local for Android (GDA Labs) | 2B (ternario) | 2K / 4K | GGUF + APK Android | Apache 2.0 | App Android ARM64 CPU |
| Ternary Bonsai 2 2B (PrismML) | 2B (ternario) | no disponible | GGUF | no disponible en esta ficha | llama.cpp / escritorio |
| Alternativas de 2B en GGUF para móvil | no disponible | no disponible | GGUF | no disponible | llama.cpp, Ollama |

No se dispone de datos de benchmarks comparativos ni de otras alternativas verificadas en la información proporcionada.

## Limitaciones y advertencias

- Proyecto preview temprano: la instalación, la interfaz y la inferencia del paquete nuevo en teléfono físico están pendientes de probar, al igual que los tests de instrumentación Android, la firma de producción y una comparación de rebuild independiente.
- Cifras de rendimiento no reproducidas de forma independiente: son observaciones del propietario sin logs en bruto ni configuración confirmada; no garantizan el comportamiento en otros teléfonos.
- Solo texto y solo CPU: sin visión, sin aceleración Vulkan y sin mensajería mesh.
- Contexto limitado a 2K o 4K tokens; las respuestas largas alcanzaron el límite de 256 tokens y el aumento por defecto a 512 no se ha probado aún en el teléfono del propietario.
- Idioma: interfaz solo en inglés y precisión multilingüe del modelo no establecida; las traducciones generadas pueden ser inexactas.
- Sin benchmarks estándar publicados (MMLU, GSM8K) ni paridad multilingüe verificada; riesgo de alucinación inherente a un modelo de 2B sin evaluación pública disponible.
- Sin soporte universal de RAM declarado ni resultados térmicos o de batería.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto es un runner no oficial sin afiliación ni respaldo de PrismML; verificar la licencia del modelo subyacente antes de distribuirlo.
- No se incluyen pesos editados ni sin censura; cualquier modificación de pesos queda fuera del alcance del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/GDALabs/Bonsai-2-2B-Local-Android
- Modelo original de PrismML: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-gguf
- Documentación de build y validación: archivos BUILD.md y PROGRESS.md incluidos en el repositorio
- Inventario de artefactos: artifact-inventory.json y SHA256SUMS en el repositorio
- Código fuente: Bonsai-Local-0.2.3-source.zip en el repositorio
