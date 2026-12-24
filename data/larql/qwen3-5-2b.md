# larql/qwen3.5-2b

## Resumen

`larql/qwen3.5-2b` es un contenedor VINDEX3 que empaqueta íntegramente, sin modificar, el modelo `Qwen/Qwen3.5-2B` de la familia Qwen con el fin de ejecutarlo dentro de LARQL, un runtime orientado a la inspección e intervención del grafo computacional del modelo. No es un fine-tuning ni una variante de pesos: el autor del contenedor es larql y el modelo base es Qwen/Qwen3.5-2B, con licencia Apache 2.0.

El interés de este repositorio está en el formato: además de los pesos originales en BF16 y BF16+F32, incluye la estructura del modelo como un grafo ejecutable e inspeccionable, lo que permite capturar activaciones e intervenir sobre ellas mediante el lenguaje de consulta LQL. Es relevante para trabajos de interpretabilidad mecánica, edición de conocimiento y depuración de comportamiento de modelos pequeños que pueden ejecutarse en CPU.

El modelo base Qwen3.5-2B emplea una arquitectura híbrida que combina capas de atención con capas Gated DeltaNet, con 2 000 millones de parámetros. La model card no detalla datos de entrenamiento, longitud de contexto ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: atención + capas Gated DeltaNet (modelo base Qwen3.5-2B) |
| Parámetros totales | 2B (según el nombre del modelo base; no se detalla el desglose) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 y BF16+F32 (pesos almacenados sin modificar); no se documentan GGUF ni cuantizaciones de menor precisión |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor VINDEX3 (librería `larql`), con pesos BF16 y BF16+F32 y grafo ejecutable; no se documenta safetensors ni GGUF |
| Tamaño del repositorio | 4,4 GB |
| Requisito de runtime | LARQL v0.8.0 o superior |
| Backend soportado | CPU (Metal no soportado en v0.8.0) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-2B, descrito por el autor del contenedor como un híbrido de capas de atención y capas Gated DeltaNet. Las capas Gated DeltaNet no tienen cabezas de atención, por lo que las sentencias LQL de tipo head solo operan sobre las capas con atención. El contenedor no entrena ni modifica los pesos: los repackage tal cual, e incluye el grafo estructural para permitir su inspección y la aplicación de intervenciones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, las fases de alineamiento (RLHF, DPO u otras) ni innovaciones de inferencia como decodificación especulativa. El contenedor fue codificado a partir de la revisión `Qwen/Qwen3.5-2B@15852e8c16360a2fea060d615a32b45270f8a8fc`, y la verificacion e integridad se documentan en el archivo PROVENANCE.md del repositorio.

## Capacidades

- Generación de texto en CPU mediante `larql run` y `larql chat`.
- Aplicación automática de la plantilla de chat del modelo: está ajustado para uso conversacional.
- Captura de activaciones y consultas con LQL.
- Intervenciones sobre el grafo computacional (por ejemplo, sobre capas de atención) mediante LQL.
- Análisis estructural del modelo: el grafo es ejecutable e inspeccionable.
- Limitaciones explícitas de v0.8.0: Metal no soportado, parcheo de aristas (`WITH EDGE`) no soportado y entrada de imágenes no soportada; Metal y el parcheo de aristas se rechazan con un motivo.
- Soporte multilingüe: no disponible.
- Capacidades de razonamiento, código, matemáticas, tool calling o modo thinking: no documentadas en la información disponible.

## Casos de uso

- Interpretabilidad mecánica: ejecutar Qwen3.5-2B en CPU con LARQL y capturar activaciones de capas concretas con LQL para estudiar cómo se representa un concepto o una relación durante la generación.
- Edición de conocimiento local: aplicar intervenciones sobre las capas de atención para modificar respuestas concretas del modelo sin reentrenar, aprovechando que el contenedor separa el grafo de los pesos sin modificar.
- Depuración de comportamiento conversacional: usar `larql chat` con la plantilla del modelo para reproducir conversaciones y trazar qué componentes contribuyen a una respuesta problemática.
- Docencia y divulgación: el grafo ejecutable permite mostrar en una máquina sin GPU cómo se estructura internamente un transformer híbrido de 2B, con pesos BF16 en un repositorio de 4,4 GB.
- Verificación de reproducibilidad: la revisión concreta del modelo base y el PROVENANCE.md con digests permiten comprobar que los pesos son idénticos a los publicados por Qwen, algo relevante en auditorías de dependencias de modelos.
- Análisis de arquitecturas híbridas: inspeccionar la disposición de capas Gated DeltaNet frente a capas de atención y medir el impacto de intervenir solo sobre estas últimas mediante LQL.
- Pruebas de prototipado en entornos sin acelerador: generar texto y ejecutar consultas LQL íntegramente en CPU, útil en servidores de desarrollo o contenedores sin acceso a GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Repositorio de 4,4 GB, lo que acota la huella en disco de los pesos BF16 y BF16+F32 incluidos.
- Inferencia soportada en CPU en LARQL v0.8.0; no se documenta requisito de VRAM ni soporte de GPU (Metal no soportado en v0.8.0).
- No se indican GPU recomendadas ni compatibilidad con GPU de consumo, por lo que no puede confirmarse el encaje en RTX 4090, A100 u H100.
- Opciones de despliegue documentadas: LARQL v0.8.0 o superior con los comandos `larql run` y `larql chat`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| larql/qwen3.5-2b | 2B | no disponible | Contenedor VINDEX3 (LARQL) | Apache 2.0 | Pesos de Qwen3.5-2B sin modificar más grafo inspeccionable; ejecución en CPU con LARQL ≥ v0.8.0 |
| Qwen/Qwen3.5-2B | 2B | no disponible | Pesos del modelo base en Hugging Face | Apache 2.0 | Modelo base original; orientado a inferencia estándar, sin grafo inspeccionable ni LQL |
| Otros formatos de cuantización de Qwen3.5-2B | 2B | no disponible | no disponible | Apache 2.0 | No se dispone de datos sobre repositorios de cuantización de esta versión |

La comparación se limita al propio modelo base, ya que la información disponible no incluye otros contenedores ni variantes de la misma familia.

## Limitaciones y advertencias

- El contenedor no es un modelo nuevo: hereda todas las limitaciones de Qwen/Qwen3.5-2B, cuyos detalles no se documentan en esta información.
- Riesgo de alucinación: no disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Restricción técnica relevante: solo funciona con LARQL v0.8.0 o superior; no es directamente utilizable en vLLM, llama.cpp, TGI ni Ollama.
- En v0.8.0 no hay soporte de Metal, ni de parcheo de aristas (`WITH EDGE`), ni de entrada de imágenes; el runtime rechaza las dos primeras con un motivo explícito.
- Las sentencias LQL sobre cabezas de atención no se aplican a las capas Gated DeltaNet, que carecen de cabezas de atención; las intervenciones deben limitarse a las capas de atención.
- La licencia Apache 2.0 permite uso comercial y modificación, pero el contenedor republica pesos de terceros sin modificar; conviene conservar los avisos de la licencia y consultar la licencia del modelo base.
- El repositorio no presenta descargas ni likes en el momento de la consulta, y fue creado el 24 de diciembre de 2026, por lo que no existe historial de uso que permita validar su estabilidad en producción.
- La biblioteca `larql` no aparece documentada en el ecosistema estándar de los tags del Hub; la portabilidad fuera de ese runtime no está garantizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larql/qwen3.5-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Formato VINDEX3: https://vindex3.org
- Repositorio LARQL: https://github.com/chrishayuk/larql
- Revisión del modelo base codificada: `Qwen/Qwen3.5-2B@15852e8c16360a2fea060d615a32b45270f8a8fc`
- Archivo de verificación y digests: PROVENANCE.md (dentro del repositorio)
