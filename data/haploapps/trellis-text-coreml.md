# HaploApps/trellis-text-coreml

## Resumen

trellis-text-coreml es un paquete de pesos convertidos a Core ML que implementa una pipeline completa de generacion de modelos 3D texturizados a partir de un prompt de texto, ejecutable integramente en un iPhone o un Mac sin conexion a un servidor. Lo publica HaploApps como parte de su motor 3D on-device Kuzco3D. No se trata de un modelo entrenado desde cero: combina Microsoft TRELLIS (etapa de forma, incluyendo el codificador de texto CLIP, el modelo de flujo de estructura dispersa y el decodificador), Stable Diffusion 1.5 con un ControlNet de profundidad para pintar seis vistas del mallado, y un horneado posterior que fusiona las vistas en una unica textura. El resultado se entrega como USDZ.

La relevancia del paquete esta en el despliegue: convierte una pipeline de difusion 3D que normalmente requiere GPU de servidor en algo que cabe en un dispositivo movil, con un total de 2,91 GB en su version 3 y un pico de memoria de unos 1 GB durante la fase de texturizado. Los pesos van comprimidos mediante palettization (6 bits en los modelos de textura), lo que reduce drasticamente el consumo de memoria frente a los 5 GB de las versiones previas.

El repositorio incluye un `manifest.json` con tamano y SHA-256 de cada fichero, fijado al commit correspondiente y con un campo `version` que permite a la app ofrecer actualizaciones de modelo; las versiones antiguas quedan accesibles como etiquetas git (`v1`, `v2`, etc.). La licencia es mixta y remite a las licencias de los modelos base, por lo que su uso comercial exige revisar cada componente por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hibrida: CLIP ViT-L/14 (texto) + TRELLIS flow model de estructura dispersa + decodificador + Stable Diffusion 1.5 con ControlNet de profundidad + horneado de textura |
| Parametros totales | no disponible (repo de 5,4 GB; version 3 de pesos: 2,91 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a esta pipeline) |
| Tipos de cuantizacion | Palettization a 6 bits en los modelos de textura; pesos convertidos a Core ML |
| Idiomas soportados | no disponible (prompts en lenguaje natural, sin lista oficial) |
| Licencia | other / mixed-see-licenses (licencia mixta; ver limitaciones) |
| Formato de pesos | Core ML (.mlpackage / .mlmodelc), con manifest.json de integridad |

## Arquitectura y entrenamiento

La pipeline encadena tres etapas. Primero, un codificador de texto CLIP ViT-L/14 (openai/clip-vit-large-patch14) convierte el prompt en embeddings. Segundo, el modelo de flujo de estructura dispersa de Microsoft TRELLIS (variante text-large) genera la geometria del objeto, y un decodificador la convierte en mallado; el mesher del pipeline (round 13) elimina cascaras huecas, terracing y fragmentos flotantes, y reduce la proporcion de triangulos interiores del 27,5 % a aproximadamente el 8 % de media en los 16 objetos de prueba. Tercero, Stable Diffusion 1.5 con un ControlNet de profundidad (lllyasviel/ControlNet-v1-1) pinta seis vistas del mallado con 12 pasos de difusion y guia de pintor ajustable; un horneado mezclado fusiona las vistas en una textura plana y rellena las zonas no vistas a partir de sus vecinas. La version 3 anade un ancla de color en el horneado que corrige desviaciones cromaticas (por ejemplo, el plateado y melocoton de un coche deportivo azul).

No hay entrenamiento ni fine-tuning: los pesos son los originales de TRELLIS, CLIP, Stable Diffusion 1.5 y ControlNet, convertidos y comprimidos. Las mejoras documentadas (rounds 1 a 13) residen en el codigo de la pipeline alrededor de los modelos. Se probaron y descartaron variantes como 20 pasos de pintura, prompts anti-brillo o matte, guia de pintor 6, 10 y 11, y un selector de formas basado en CLIP; tambien se revirtio una reduccion a 8 pasos porque lavaba el color de la pintura del coche.

## Capacidades

- Generacion de malla 3D a partir de texto, con estructura dispersa y decodificacion a mallado triangular.
- Texturizado multivista: seis vistas pintadas con difusion condicionada por profundidad y fusionadas en una textura unica.
- Exportacion a USDZ lista para usar en apps iOS y macOS.
- Ejecucion on-device sin servidor, con pico de memoria de aproximadamente 1 GB en la fase de textura.
- Gestion de versiones y actualizaciones mediante `manifest.json` con SHA-256 y etiquetas git.
- Presets de calidad (por ejemplo, Balanced) y control de semilla para reproducibilidad.
- No soporta tool calling, agentes ni razonamiento multi-step: es una pipeline de generacion 3D, no un LLM conversacional.
- Capacidades multilingues: no documentadas; el comportamiento depende del codificador CLIP.

## Casos de uso

- Creacion de assets 3D para apps iOS: un estudio puede generar props texturizados (muebles, frutas, edificios) desde prompts y cargarlos como USDZ en SceneKit o RealityKit sin backend.
- Prototipado rapido en diseno de producto: generar variantes de un objeto (por ejemplo, "a red wooden chair") con semilla fija para comparar formas y texturas antes de modelar en detalle.
- Filtros y experiencias de realidad aumentada: generar un modelo en el dispositivo y colocarlo en AR de inmediato, sin latencia de red ni subida de datos.
- Educacion y demostraciones: explicar el pipeline texto-a-3D en un aula o taller ejecutandolo en un Mac, con pico de 1 GB de memoria.
- Herramientas de accesibilidad offline: crear objetos 3D bajo demanda en entornos sin conectividad, como kioscos o dispositivos de campo.
- Pruebas de regresion de pipelines de difusion: el repositorio incluye 16 prompts de benchmark con puntuacion CLIP y error de costura, utiles para validar cambios en el horneado o en el mesher.
- Generacion de contenido para juegos indie: producir modelos de baja complejidad texturizados para prototipos, aceptando la calidad limitada del texturizado actual.

## Benchmarks y rendimiento

La model card no publica tablas numericas de benchmarks estandar (MMLU, HumanEval, GSM8K no aplican). Si documenta una evaluacion interna sobre 16 prompts con puntuacion CLIP por item y error de costura, comparando el round 1 con el estado actual (shape round 13, 12 pasos, ancla de color, build 33). Los valores concretos no se transcriben en la informacion disponible; solo se indica que la costura y las zonas rellenas planas del round 1 se corrigen con la fusion de vistas y el relleno desde vecinos. La proporcion de triangulos interiores baja del 27,5 % al 8 % aproximado de media. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Inferencia on-device en iPhone y Mac; tamano total de la version 3: 2,91 GB de pesos.
- Pico de memoria en texturizado: aproximadamente 1 GB (frente a 5 GB en versiones anteriores con modelos de textura sin palettizar).
- GPU recomendadas: no disponibles; el diseno apunta a hardware Apple (Neural Engine y GPU integrada via Core ML).
- Cabe en hardware consumer Apple; no se documentan requisitos para GPU NVIDIA ni CUDA.
- Despliegue: Core ML en iOS y macOS a traves del motor Kuzco3D; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a esta pipeline).
- Latencia y throughput: no disponibles en cifras absolutas; la model card menciona que 8 pasos de pintura suponen aproximadamente 0,68x el tiempo de 12 pasos, pero se revirtio por perdida de calidad.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trellis-text-coreml (este) | Pipeline texto-a-3D texturizado, Core ML on-device | no disponible (2,91 GB v3) | no aplica | Mixta (other) | Hugging Face, 121 descargas |
| microsoft/TRELLIS-text-large | Modelo base de forma 3D | no disponible | no aplica | Ver licencia original de Microsoft | Hugging Face |
| Stable Diffusion 1.5 + ControlNet v1-1 | Difusion 2D para pintado de vistas | no disponible | no aplica | CreativeML OpenRAIL-M (SD 1.5) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada; la comparativa se limita a la relacion de dependencia (este paquete envuelve y comprime los tres modelos base).

## Limitaciones y advertencias

- Licencia mixta: cada componente (TRELLIS, CLIP, SD 1.5, ControlNet) tiene su propia licencia; el uso comercial requiere revision legal individual y el campo `license: other` no aclara los terminos.
- Calidad de textura imperfecta: la model card reconoce parches planos de color rojo en la piel de una manzana como defecto visible.
- Sin entrenamiento propio: no hay garantias de mejora sobre los modelos base mas alla de la pipeline; los fallos de TRELLIS o SD 1.5 se heredan.
- Dependencia de hardware Apple: al ser Core ML, no es portable a CUDA sin reconversion.
- Riesgo de alucinacion geometrica: el mesher puede producir artefactos en objetos complejos; la proporcion de triangulos interiores varia por objeto (mug, armchair y guitarra se mencionan como casos particulares).
- Idiomas no documentados: prompts fuera del ingles pueden degradar la calidad via CLIP.
- Sin soporte de tool calling, agentes ni contexto largo; no es un LLM.
- Versionado por etiquetas git: la app debe respetar `manifest.json` y los SHA-256 para evitar pesos corruptos o desactualizados.

## Enlaces

- Hugging Face: https://huggingface.co/HaploApps/trellis-text-coreml
- Modelo base de forma: https://huggingface.co/microsoft/TRELLIS-text-large
- Codificador de texto: https://huggingface.co/openai/clip-vit-large-patch14
- Modelo de difusion: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- ControlNet de profundidad: https://huggingface.co/lllyasviel/ControlNet-v1-1
- Manifest del repositorio: https://huggingface.co/HaploApps/trellis-text-coreml/blob/main/manifest.json
