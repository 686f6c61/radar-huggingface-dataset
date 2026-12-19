# minghanw/Tapestry-Qwen3-30B-A3B-Instruct-2507-FedMoE

## Resumen

Tapestry-Qwen3-30B-A3B-Instruct-2507-FedMoE es un paquete de pesos expertos en BF16 desarrollado en el marco del proyecto Tapestry de la Universidad de Monash. No es un modelo completo, sino un conjunto de reemplazos de filas de expertos para el modelo base Qwen/Qwen3-30B-A3B-Instruct-2507, orientado a un escenario de aprendizaje federado (FedMoE) con dos sitios simulados (`site_a` y `site_b`).

El paquete contiene únicamente tensores de expertos y requiere una copia separada del modelo base Qwen3-30B-A3B-Instruct-2507 (arquitectura MoE de Qwen, con 30B parámetros totales y aproximadamente 3B activos según la nomenclatura del modelo base). Los expertos reemplazan filas completas en los bloques 46 y 47 del transformer, manteniendo el router nativo con selección top-8 sobre 128 expertos.

Su relevancia radica en que documenta un flujo de ensamblaje federado reproducible: un manifiesto (`manifest.json`) identifica el modelo base, el tokenizador, la plantilla de chat, los checksums de componentes y los intervalos de filas, permitiendo combinar componentes compartidos (`shared.safetensors`) con componentes privados por sitio (`private_a.safetensors`, `private_b.safetensors`). El repositorio ocupa 3,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Qwen3-30B-A3B-Instruct-2507; reemplazo de filas de expertos en bloques 46 y 47 |
| Parametros totales | 30B (modelo base Qwen3-30B-A3B-Instruct-2507) |
| Parametros activos | ~3B (modelo base, nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el paquete se distribuye en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (se remite a los términos del modelo base) |
| Formato de pesos | safetensors (componentes: `shared.safetensors`, `private_a.safetensors`, `private_b.safetensors`) + `manifest.json` |

## Arquitectura y entrenamiento

El paquete se apoya en la arquitectura MoE del modelo base Qwen3-30B-A3B-Instruct-2507. Sobre esa base, Tapestry sustituye filas completas de expertos en los bloques 46 y 47: cada fichero almacena las proyecciones gate y up empaquetadas en ese orden, junto con una proyección down separada por bloque. El router conserva su selección nativa top-8 sobre los 128 expertos. El manifiesto define intervalos de filas con base cero y extremo exclusivo: filas compartidas 0–87 y filas privadas 88–127.

El entrenamiento se realizó en una simulación de dos sitios con material de benchmarks públicos orientado a question answering basado en evidencia. Las etiquetas privadas identifican actualizaciones específicas de cada sitio simulado. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El método de entrenamiento no ofrece garantía formal de privacidad, y los pesos confidenciales reales deben permanecer en su sitio.

## Capacidades

- Generación de texto y question answering basado en evidencia, heredadas del modelo base Qwen3-30B-A3B-Instruct-2507.
- Razonamiento y código: capacidades propias del modelo base Qwen3 Instruct, no verificadas específicamente en este paquete.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: no disponibles.
- Ensamblaje federado por sitio: permite cargar solo el componente privado del sitio local (`site_a` o `site_b`) junto con el componente compartido.
- Exportación independiente por sitio mediante `python -m fedmoe.assemble --deployment site_a --output ./models/tapestry_site_a`.
- Capacidades especiales (modo thinking, visión, audio): no documentadas en la información disponible.

## Casos de uso

- Question answering basado en evidencia en entornos federados: el paquete está entrenado con material de benchmarks públicos de QA basado en evidencia, por lo que encaja en asistentes que responden citando fuentes documentales, siempre con revisión independiente de texto y citas.
- Despliegue multi-sitio con pesos privados locales: cada sitio carga `shared.safetensors` junto con su propio `private_a.safetensors` o `private_b.safetensors`, de modo que las actualizaciones específicas del sitio no se comparten entre despliegues.
- Investigación en aprendizaje federado de MoE: sirve como referencia reproducible para estudiar el reemplazo de filas de expertos en bloques concretos (46 y 47) y la selección top-8 del router sobre 128 expertos.
- Evaluación de ensamblaje y verificación de integridad: el `manifest.json` con checksums, intervalos de filas y formas de tensor permite auditar qué componentes se han combinado antes de cargar el generador.
- Prototipado de asistentes documentales con controles de acceso separados: el paquete advierte de que el acceso a documentos requiere controles independientes, por lo que es adecuado para pilotos donde el control de acceso se gestiona fuera del modelo.
- Exportación de variantes por sitio para comparativas A/B: el comando de ensamblaje permite generar exportaciones separadas para `site_a` y `site_b` y comparar su comportamiento en la misma tarea de QA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; el modelo base Qwen3-30B-A3B-Instruct-2507 en BF16 requiere del orden de 60 GB de almacenamiento (el propio README indica unos 61 GB para el base).
- Espacio en disco: aproximadamente 61 GB para el modelo base, unos 2,42 GB para un par de componentes (3,17 GB para ambos sitios) y hasta 61 GB por cada exportación independiente.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del base en BF16, cabría esperar GPUs de clase A100/H100 de 80 GB, pero no se confirma en la documentación.
- ¿Cabe en GPU de consumo? No disponible; en BF16 el base de 30B no cabe en GPUs de consumo típicas, y no se documentan cuantizaciones del paquete.
- Opciones de despliegue: ensamblaje mediante `fedmoe.assemble` del repositorio `tapestry_monash_M1` y carga posterior con `transformers`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tapestry-Qwen3-30B-A3B-Instruct-2507-FedMoE | 30B totales / ~3B activos (base) | no disponible | no disponible | no disponible | Paquete de expertos en HF; requiere base separado |
| Qwen/Qwen3-30B-A3B-Instruct-2507 | 30B totales / ~3B activos | no disponible | no disponible | no disponible | Modelo base completo en HF |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El paquete contiene solo tensores de expertos: no es un modelo autónomo y requiere una copia separada del modelo base Qwen3-30B-A3B-Instruct-2507 y el uso del ensamblador antes de cargar un generador.
- El entrenamiento se realizó en una simulación de dos sitios con material de benchmarks públicos; las etiquetas privadas son simuladas y no representan datos confidenciales reales.
- El método de entrenamiento no proporciona garantía formal de privacidad; los pesos confidenciales reales deben permanecer en su sitio.
- Instalar un componente de sitio modifica los pesos del generador; el acceso a documentos requiere controles independientes.
- El texto generado y las citas requieren revisión independiente.
- Licencia no disponible: deben revisarse los términos del modelo base antes de cualquier uso, incluido el comercial.
- Idiomas soportados no disponibles.
- Longitud de contexto no disponible en la información proporcionada.
- Riesgo de alucinación y sesgos: no documentados específicamente para este paquete; deben evaluarse sobre el modelo base.
- Repositorio sin descargas ni likes registrados en el momento de la consulta, lo que limita la evidencia comunitaria de uso.

## Enlaces

- Hugging Face: https://huggingface.co/minghanw/Tapestry-Qwen3-30B-A3B-Instruct-2507-FedMoE
- Repositorio GitHub M1: https://github.com/yuriak/tapestry_monash_M1
- Ensamblaje e inferencia FedMoE: https://github.com/yuriak/tapestry_monash_M1/tree/main/fedmoe
- Modelo base Qwen (revisión fijada): https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507/tree/0d7cf23991f47feeb3a57ecb4c9cee8ea4a17bfe
