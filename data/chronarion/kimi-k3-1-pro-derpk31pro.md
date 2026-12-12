# chronarion/Kimi-K3.1-Pro-derpk31pro

## Resumen

Kimi-K3.1-Pro-derpk31pro es un reempaquetado de los pesos oficiales de Moonshot AI del modelo Kimi K3.1 Pro, publicado por el usuario chronarion para su uso exclusivo con el motor de inferencia derpk31pro (versión 1.8 o superior) y su variante derpk31duo. No se trata de un fine-tuning ni de un modelo nuevo: la model card indica explícitamente que son "los propios pesos de Moonshot, empaquetados de otra forma", sin reentrenamiento ni cuantización adicional. Su razón de ser es evitar la descarga del checkpoint original de 1,56 TB y permitir servir el modelo en una única DGX Station GB300.

El repositorio ocupa 1.583,5 GB y se divide en dos directorios: `store/` (1,47 TB), que contiene los 82.432 expertos del modelo, y `stripped/` (115 GB), que agrupa todo lo demás (pesos no-expertos, tokenizador y ficheros de configuración). La innovación del empaquetado está en el tratamiento de los expertos: Moonshot los publica con pesos de 4 bits y aquí cada peso se divide en dos mitades de 2 bits, en dos ficheros por capa, de modo que el motor puede usar solo la primera mitad para los expertos que residen en memoria de CPU o en la segunda GPU, y reconstruir ambas mitades bit a bit para los expertos en memoria de GPU.

Es relevante ahora porque demuestra una estrategia de despliegue de un modelo MoE de gran escala en hardware de una sola estación (DGX Station GB300) mediante offloading selectivo de expertos, algo que el checkpoint oficial no facilita. La ficha se limita a los datos disponibles en la información proporcionada; la mayoría de especificaciones técnicas del modelo base (arquitectura, contexto, benchmarks) no están publicadas en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Kimi K3.1 Pro de Moonshot AI; la model card confirma estructura MoE con 82.432 expertos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos de expertos en 4 bits en el checkpoint original, reempaquetados como dos mitades de 2 bits por peso; resto de pesos sin cuantizacion adicional indicada |
| Idiomas soportados | no disponible |
| Licencia | Kimi K3.1-Pro License (license_name: kimi-k3.1-pro, license: other) |
| Formato de pesos | safetensors, empaquetado propietario para derpk31pro (directorios `store/` y `stripped/`, con MANIFEST.sha256) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada, más allá de que se trata de un modelo de mezcla de expertos (MoE) con 82.432 expertos. El reempaquetado no altera el entrenamiento: la model card afirma que no se ha reentrenado ni redondeado nada adicionalmente, y que los pesos son los de Moonshot AI. Por tanto, no hay datos sobre número de tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones de entrenamiento en la información disponible.

La contribución técnica de este repositorio es puramente de formato y despliegue. Cada peso de experto de 4 bits se parte en dos mitades de 2 bits almacenadas en dos ficheros por capa; el motor derpk31pro usa la primera mitad sola para los expertos que mantiene en memoria de CPU o en la segunda GPU, y recombina ambas mitades de forma exacta (bit a bit) para los expertos que residen en GPU. Esta división permite un reparto granular de expertos entre memoria de GPU y de CPU, lo que hace viable servir el modelo en una DGX Station GB300. La variante derpk31duo permite el mismo esquema de ficheros repartido entre dos DGX Station GB300.

## Capacidades

- Generación de texto: el pipeline declarado es text-generation; no se detallan capacidades específicas adicionales en la información disponible.
- Razonamiento, código, matemáticas o visión: no disponible en la documentación proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no figuran en el repositorio).
- Capacidades especiales (modo thinking, visión, audio): no disponible; la model card no menciona etiquetas think ni modalidades adicionales.
- Compatibilidad de motores: exclusivamente derpk31pro 1.8 o superior y derpk31duo; para cualquier otro motor debe usarse el checkpoint oficial moonshotai/Kimi-K3.1-Pro.

## Casos de uso

- Despliegue en una única DGX Station GB300: el caso de uso principal del repositorio es servir Kimi K3.1 Pro en una sola estación con memoria unificada, usando derpk31pro para repartir los expertos entre GPU y CPU y evitar el checkpoint de 1,56 TB.
- Despliegue en dos DGX Station GB300: con derpk31duo y los mismos ficheros, se puede escalar el servicio a dos estaciones, útil cuando se necesita mayor capacidad de expertos en GPU o mayor concurrencia.
- Entornos con ancho de banda o almacenamiento limitados: la descarga reanudable (hf download con reanudación) y el manifiesto sha256 permiten desplegar en infraestructuras con cortes de red, verificando la integridad tras la descarga.
- Investigación sobre offloading de expertos MoE: el esquema de mitades de 2 bits por experto sirve como caso de estudio para técnicas de partición de pesos y gestión de memoria en modelos MoE de gran escala.
- Servicio de generación de texto interno: al ser un modelo de text-generation, puede emplearse para tareas de generación en pipelines internos, siempre que el motor sea derpk31pro o derpk31duo.
- Replicación de entornos de evaluación: al mantener los pesos bit a bit respecto al original, permite reproducir resultados del modelo oficial en infraestructura propia sin depender del checkpoint completo de Moonshot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma numérica; el diseño está pensado para una DGX Station GB300 con reparto de expertos entre GPU y CPU.
- GPU recomendadas: DGX Station GB300 (caso de una estación con derpk31pro); dos DGX Station GB300 con derpk31duo. No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible; el tamaño del repositorio (1.583,5 GB) y el requisito de hardware apuntan a que no es viable en GPU de consumo.
- Opciones de despliegue: exclusivamente derpk31pro 1.8 o superior y derpk31duo. No compatible con vLLM, llama.cpp, Ollama ni TGI según la model card.
- Almacenamiento: 1,59 TB para la descarga completa (1,47 TB de expertos y 115 GB del resto).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| chronarion/Kimi-K3.1-Pro-derpk31pro | no disponible (82.432 expertos) | no disponible | safetensors empaquetado para derpk31pro | Kimi K3.1-Pro License | 1-2 DGX Station GB300 |
| moonshotai/Kimi-K3.1-Pro | no disponible | no disponible | safetensors (checkpoint de 1,56 TB) | Kimi K3.1-Pro License | no disponible en esta ficha |
| Otros reempaquetados de Kimi K3.1 Pro | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros solo funcionan con derpk31pro 1.8 o superior y con derpk31duo; para cualquier otro motor debe usarse el checkpoint oficial de Moonshot AI.
- Licencia: se rige por la Kimi K3.1-Pro License (license: other), incluida como fichero LICENSE; es imprescindible revisar sus términos antes de cualquier uso comercial, ya que las condiciones no se detallan en la información disponible.
- Repositorio sin actividad: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- Dependencia de un motor propietario: el rendimiento y la corrección dependen de la implementación de derpk31pro/derpk31duo, no de motores estándar ampliamente testeados.
- Verificación obligatoria: la model card recomienda ejecutar `sha256sum -c MANIFEST.sha256` tras la descarga; una descarga incompleta o corrupta puede producir fallos silenciosos en la reconstrucción de expertos.
- Sesgos, alucinación y limitaciones de idioma: no disponible en la información proporcionada; deben consultarse en la documentación del modelo base.
- Requisito de hardware muy específico: no está pensado para GPU de consumo ni para infraestructura cloud genérica; el despliegue exige DGX Station GB300.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chronarion/Kimi-K3.1-Pro-derpk31pro
- Modelo base oficial: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Motor derpk31pro (repositorio y guía de inicio): https://github.com/chronarion/derpk31pro
- Guía de inicio de derpk31pro: https://github.com/chronarion/derpk31pro#getting-started
- Motor derpk31duo (dos DGX Station GB300): https://github.com/chronarion/derpk31duo
