# dubu-stack/gemma-4-31b-it-DUBU

## Resumen

`dubu-stack/gemma-4-31b-it-DUBU` es una conversión cuantizada nativa del modelo `google/gemma-4-31B-it`, publicada por el usuario `dubu-stack` en Hugging Face. El repositorio no entrena un modelo nuevo: transforma la representación de los tensores del checkpoint original y lo empaqueta para su uso con el runtime Dubu, según indica la propia model card.

La ficha disponible es muy escueta. No se documentan detalles sobre la arquitectura interna, el proceso de cuantización, los idiomas soportados ni los benchmarks, más allá de la referencia al modelo base de Google y a la existencia de variantes "Original" y "Heretic" como checkpoints separados. La variante Heretic modifica el comportamiento de rechazo y, según el autor, puede debilitar las salvaguardas del modelo.

Su relevancia es limitada y muy específica: se trata de un artefacto de despliegue para el ecosistema Dubu, con 0 descargas y 0 likes en el momento de la consulta, y con una licencia declarada Apache 2.0 que conviene contrastar con las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de `google/gemma-4-31B-it`) |
| Parametros totales | 31B (según el nombre del checkpoint base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantización nativa; niveles concretos no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (declarada en el repositorio) |
| Formato de pesos | Pesos cuantizados empaquetados para Dubu; formatos concretos no disponibles |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base en la documentación proporcionada. El repositorio es una conversión de pesos: según la model card, el proceso "cambia la representación de los tensores y empaqueta el modelo para Dubu". No se detalla el esquema de cuantización (por ejemplo, si es de tipo entero, de punto flotante de baja precisión o mixta), ni el número de bits, ni si se aplica calibración.

Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación como RLHF o DPO. El autor indica que se trata de un lanzamiento por fases ("staged release") y que los perfiles disponibles bajo `weights/` describen objetivos de compilación, no requisitos reales de memoria; estos dependen de la configuración del runtime y de la longitud de contexto. Se recomienda consultar el catálogo para combinaciones verificadas.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base `google/gemma-4-31B-it`, aunque no se detallan en la documentación disponible.
- Código y matemáticas: no disponible.
- Visión, audio u otras modalidades: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Variante Heretic: modifica el comportamiento de rechazo del modelo original y puede reducir las salvaguardas; debe tratarse como un checkpoint distinto.

## Casos de uso

- Despliegue en el runtime Dubu: el caso principal es ejecutar el modelo dentro del ecosistema Dubu, seleccionando el perfil adecuado bajo `weights/` según el objetivo de compilación y el hardware disponible.
- Evaluación de cuantización: comparar la calidad de las salidas del checkpoint cuantizado frente al modelo base `google/gemma-4-31B-it` en tareas de generación de texto, para medir la degradación introducida por la conversión.
- Pruebas de seguridad y robustez: la variante Heretic permite estudiar cómo cambia el comportamiento de rechazo cuando se modifica esa capa, siempre en entornos controlados y con revisión ética.
- Integración en pipelines internos de inferencia: al estar empaquetado para un runtime concreto, puede incorporarse a servicios propios que ya usen Dubu, evitando conversiones adicionales.
- Investigación sobre formatos de pesos: sirve como ejemplo práctico de conversión de tensores y empaquetado de checkpoints de 31B para un runtime específico.
- Prototipado con modelos de 31B: para equipos que necesiten un modelo de ese tamaño en un entorno Dubu y quieran validar latencia y consumo de memoria antes de adoptar una versión oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del perfil seleccionado bajo `weights/`, de la configuración del runtime y de la longitud de contexto, según advierte el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime Dubu (el empaquetado está orientado a ese entorno). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `dubu-stack/gemma-4-31b-it-DUBU` | 31B (según checkpoint base) | No disponible | Apache 2.0 (declarada) | Hugging Face, 0 descargas |
| `google/gemma-4-31B-it` | 31B | No disponible | No disponible en la información proporcionada | Hugging Face (modelo base) |
| Otras conversiones cuantizadas del mismo base | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base y a este artefacto derivado; no se dispone de datos de rendimiento ni de otros modelos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Documentación mínima: no hay datos de arquitectura, contexto, idiomas, cuantización ni benchmarks, lo que dificulta evaluar el modelo antes de desplegarlo.
- La variante Heretic modifica el comportamiento de rechazo y puede debilitar las salvaguardas; no debe usarse en producción sin revisión de seguridad.
- La licencia Apache 2.0 está declarada en el repositorio, pero conviene verificar que sea compatible con las condiciones del modelo base `google/gemma-4-31B-it`, ya que el autor no aporta detalles al respecto.
- Riesgo de alucinación y sesgos: no disponible; dependen del modelo base y de la cuantización aplicada.
- Los requisitos de memoria reales dependen del runtime y de la longitud de contexto, no de las etiquetas de los perfiles.
- Repositorio sin tracción (0 descargas, 0 likes) y lanzamiento por fases: no hay garantía de que las combinaciones de perfil y runtime estén verificadas fuera del catálogo del autor.
- No se especifican formatos de pesos alternativos (GGUF, safetensors, etc.), lo que limita la portabilidad a otros motores de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dubu-stack/gemma-4-31b-it-DUBU
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
