# HaploApps/trellis-text-coreml

## Resumen

Trellis-text-coreml es un paquete de pesos en formato Core ML que implementa una canalización completa de texto a 3D ejecutable en dispositivo (iPhone o Mac), sin servidor. Lo desarrolla HaploApps como parte de su motor 3D nativo Kuzco3D, y combina dos componentes: por un lado, la etapa de forma de Microsoft TRELLIS (codificador de texto CLIP, modelo de flujo de estructura dispersa y decodificador) convertida a Core ML; por otro, Stable Diffusion 1.5 con un ControlNet de profundidad que pinta la malla desde seis vistas y las fusiona en una textura plana.

El resultado es un modelo que recibe un prompt de texto y devuelve un modelo 3D texturizado en formato USDZ. La versión 3 del repositorio ocupa 2,91 GB en total y el pico de memoria de la etapa de texturizado ronda 1 GB en un Mac, gracias al uso de paletización de 6 bits en los modelos de textura. No hay entrenamiento ni ajuste fino: todos los pesos son los originales de TRELLIS, CLIP ViT-L/14, SD 1.5 y ControlNet v1-1, convertidos y comprimidos, y las mejoras de calidad residen en el código de la canalización.

Su relevancia actual es que demuestra una generación 3D multimodal viable en hardware de consumo y en móvil, con un manifiesto versionado (`manifest.json`) que permite a las aplicaciones gestionar actualizaciones de modelo. Está pensado para desarrolladores que integren generación 3D en apps iOS o macOS sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: CLIP ViT-L/14 (texto) + modelo de flujo de estructura dispersa TRELLIS (forma) + Stable Diffusion 1.5 con ControlNet de profundidad (texturizado multi-vista) |
| Parametros totales | No disponible (repo de 5,4 GB; versión 3 desplegable de 2,91 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Paletización de 6 bits en los modelos de textura (versión 3); resto de etapas en Core ML sin detallar |
| Idiomas soportados | No disponible (prompts en inglés en los ejemplos de la model card) |
| Licencia | Other / mixed-see-licenses (licencias mixtas heredadas de los modelos base) |
| Formato de pesos | Core ML (.mlpackage/.mlmodelc), distribuidos vía manifiesto JSON con SHA-256 y versionado por tags git (v1, v2, ...) |

## Arquitectura y entrenamiento

La canalización tiene dos fases. La fase de forma usa TRELLIS-text-large de Microsoft: un codificador de texto CLIP ViT-L/14 genera el embedding del prompt, un modelo de flujo de estructura dispersa produce la estructura 3D y un decodificador la convierte en malla. La fase de texturizado emplea Stable Diffusion 1.5 con un ControlNet v1-1 de profundidad: se renderizan seis vistas de la malla, se pintan con el modelo de difusión y se hornean en una textura plana mediante una fusión ponderada de vistas, con relleno de zonas no vistas a partir de sus vecinas.

No se ha entrenado ni ajustado ningún peso: la model card indica explícitamente que todo son pesos originales convertidos y comprimidos. Las innovaciones están en la canalización: selección de la redacción del prompt de forma por tipo de objeto (ronda 13), anclaje de color en el horneado de textura (build 33), paletización a 6 bits para reducir el pico de memoria de 5 GB a unos 1 GB, y un manifiesto con tamaños, hashes SHA-256 y versión para actualizaciones controladas desde la app. Se probaron y descartaron variantes como 20 pasos de pintado, prompts anti-brillo o un selector de formas basado en CLIP.

## Capacidades

- Generación de mallas 3D a partir de prompts de texto, con topología mejorada en la ronda 13 (sin cascarones huecos, terrazas ni fragmentos flotantes).
- Texturizado multi-vista con seis vistas pintadas y horneado fusionado, con anclaje de color para corregir derivas cromáticas.
- Salida en USDZ lista para usar en apps iOS y macOS.
- Ejecución completamente en dispositivo, sin conexión a servidor.
- Gestión de versiones de modelo mediante `manifest.json` (tamaño, SHA-256, versión y tags git).
- Presets de calidad (por ejemplo, "Balanced") y control de semilla para reproducibilidad.
- No dispone de tool calling, modo de razonamiento, visión de entrada, audio ni capacidades de agente: es un generador texto-a-3D especializado.

## Casos de uso

- Generación de assets 3D en apps iOS: el motor descarga los pesos desde este repo y convierte un prompt en un USDZ en el propio dispositivo, útil para apps de creación de contenido sin backend.
- Prototipado rápido de objetos para realidad aumentada: un desarrollador puede generar una silla, una taza o una torre y colocarla en una escena AR sin salir del iPhone.
- Herramientas de diseño para no expertos: la app ofrece un preset "Balanced" y semilla fija, de modo que un usuario sin conocimientos de modelado obtiene mallas texturizadas reproducibles.
- Docencia y demostraciones de IA generativa 3D: al ejecutarse en local y con pesos públicos, sirve para explicar el pipeline TRELLIS + SD + ControlNet en un portátil Mac.
- Generación de variantes de objetos para catálogos o videojuegos indie: con 16 prompts de referencia y control de semilla se pueden producir lotes pequeños de mallas base para retocar después.
- Evaluación comparativa de canalizaciones 3D: la model card publica métricas por objeto (CLIP score, error de costuras, recuento de triángulos y proporción de triángulos interiores), lo que permite medir cambios de pipeline con datos objetivos.

## Benchmarks y rendimiento

La model card no publica tablas de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), pero sí métricas internas de calidad 3D sobre 16 prompts de referencia:

| Metrica | Round 1 | Hoy (ronda 13 + 12 pasos + ancla de color) |
|---|---|---|
| Proporción media de triángulos interiores (16 objetos) | 27,5 % | ~8 % (ronda 11) |
| Error de costuras y parches planos | Visible en las cuatro parejas de ejemplo | Corregido mediante fusión de vistas y relleno de zonas no vistas |
| CLIP score por objeto | Publicado en la rejilla comparativa de la model card | Publicado en la misma rejilla |
| Pico de memoria en texturizado | ~5 GB (versión anterior) | ~1 GB (versión 3, 6 bits) |

No se han publicado resultados de benchmarks estándar de texto a 3D (por ejemplo, evaluaciones tipo T3Bench) en la información disponible.

## Requisitos de hardware

- Almacenamiento: 2,91 GB para la versión 3 desplegable; el repositorio completo ocupa 5,4 GB.
- Memoria: pico de unos 1 GB en la etapa de texturizado en un Mac (versión 3 con paletización de 6 bits); las versiones anteriores alcanzaban unos 5 GB.
- Hardware objetivo: iPhone y Mac con Neural Engine o GPU compatible con Core ML; la model card menciona explícitamente iPhone y Mac.
- GPU de escritorio: no se documentan requisitos para A100, H100 o RTX 4090, ya que el formato Core ML está orientado a Apple Silicon y Neural Engine.
- Despliegue: Core ML nativo; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles; la model card solo indica que 8 pasos de pintado suponen aproximadamente 0,68 veces el tiempo de 12 pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HaploApps/trellis-text-coreml | Texto a 3D en dispositivo (Core ML) | No disponible (2,91 GB desplegable) | No aplica | Mixta (other) | Hugging Face, 94 descargas |
| microsoft/TRELLIS-text-large | Texto a 3D (modelo base, PyTorch) | No disponible en la información | No aplica | No disponible en la información | Hugging Face |
| stable-diffusion-v1-5/stable-diffusion-v1-5 | Texto a imagen (usado aquí para texturizar) | No disponible en la información | No aplica | CreativeML Open RAIL-M (según el modelo base original) | Hugging Face |
| lllyasviel/ControlNet-v1-1 | Control de difusión (profundidad) | No disponible en la información | No aplica | No disponible en la información | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni razonamiento; solo produce mallas 3D texturizadas.
- Calidad variable por objeto: la propia model card reconoce defectos visibles, como parches planos de color rojo en la piel de una manzana.
- La proporción de triángulos interiores varía mucho entre objetos (la media baja al ~8 %, pero objetos como la taza, el sillón o la guitarra se desvían).
- Idiomas: los ejemplos y prompts documentados están en inglés; no se confirma soporte multilingüe.
- Licencia mixta ("mixed-see-licenses"): al heredar pesos de TRELLIS, SD 1.5 y ControlNet, el uso comercial exige revisar las licencias de cada modelo base por separado.
- Dependencia del ecosistema Apple: el formato Core ML limita el despliegue a dispositivos Apple; no hay pesos GGUF ni PyTorch en este repositorio.
- Riesgo de deriva cromática y de brillos: la model card documenta intentos fallidos de corregir brillos y reflejos con prompts, resueltos solo parcialmente con el ancla de color.
- El repositorio se actualiza con frecuencia (builds 30 a 33 en tres días) y algunos archivos de modelo cambian entre versiones; conviene fijar el tag git y verificar los SHA-256 del manifiesto en producción.

## Enlaces

- Hugging Face: https://huggingface.co/HaploApps/trellis-text-coreml
- Manifiesto de modelos: https://huggingface.co/HaploApps/trellis-text-coreml/blob/main/manifest.json
- Modelo base de forma: https://huggingface.co/microsoft/TRELLIS-text-large
- Codificador de texto: https://huggingface.co/openai/clip-vit-large-patch14
- Modelo de difusión: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- ControlNet de profundidad: https://huggingface.co/lllyasviel/ControlNet-v1-1
