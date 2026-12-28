# ambitionmagician/drbrentallenjensen-cell-biology

## Resumen

`drbrentallenjensen-cell-biology` es un modelo de lenguaje especializado en biología celular, desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se construye a partir de SmolLM3-3B de Hugging Face TB, al que se le ha integrado un adaptador especializado y posteriormente se ha cuantizado a GGUF en formato Q4_K_M. El resultado es un modelo de 3.075.098.624 parámetros (aproximadamente 3,1 mil millones) con licencia Apache-2.0 y soporte exclusivo para inglés.

El modelo está diseñado para responder consultas sobre división celular, cascadas de señalización, dinámica de membranas y función de orgánulos, con el objetivo de servir como herramienta de estudio y referencia offline. Su relevancia radica en que se distribuye como un archivo GGUF de aproximadamente 1,9 GB, lo que permite ejecutarlo localmente en equipos de consumo sin depender de servicios en la nube ni de cuentas de usuario.

Se trata de una iteración de demostración gratuita, según indica el autor, y no de un modelo de producción. El propio autor advierte de que puede ser fluido pero incorrecto, por lo que debe emplearse como apoyo al estudio y no como sustituto del juicio profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B, con adaptador especializado fusionado; detalles de la arquitectura base no disponibles) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B, un transformer de 3.075.098.624 parámetros desarrollado por Hugging Face TB. Sobre esa base, el autor ha integrado un adaptador especializado en biología celular que posteriormente se fusiona con el modelo base y se cuantiza a GGUF Q4_K_M. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset del adaptador ni sobre si se emplearon técnicas de RLHF o DPO.

El autor reporta una mejora de +0,7304 en F1 medio de conjuntos de tokens (token-set F1) sobre el modelo base en un examen de biología celular mantenido fuera del conjunto de entrenamiento, compuesto por ejercicios con plantilla dentro de la distribución. El propio autor matiza que esta métrica de ejercicio no garantiza el rendimiento en un contexto real. No se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés orientada a biología celular: división celular, cascadas de señalización, dinámica de membranas y función de orgánulos.
- Explicación de conceptos de forma sencilla, comparación entre opciones y resolución de ejemplos paso a paso.
- Generación de preguntas de estudio y simulación de cuestionarios de examen.
- Conversación multi-turno (el modelo está etiquetado como conversacional).
- Ejecución local y offline mediante llama.cpp u Ollama, sin backend en la nube.
- No se especifica soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio).

## Casos de uso

- Estudio para exámenes: el modelo puede explicar conceptos de biología celular de forma simplificada y generar preguntas de práctica, lo que resulta adecuado para un modelo especializado en esta materia con 3,1 mil millones de parámetros.
- Repaso de orgánulos y rutas metabólicas: sirve para comparar funciones de orgánulos o recorrer cascadas de señalización paso a paso en sesiones conversacionales.
- Consulta offline en campo o en vuelo: al ejecutarse localmente como GGUF de 1,9 GB, permite consultar conceptos sin conexión a internet.
- Apoyo a la docencia: el modelo puede ayudar a redactar preguntas para un experto real o a preparar material de repaso, según indica el autor.
- Conexión de fallos celulares con enfermedad: el modelo está orientado a relacionar alteraciones celulares con patologías, como apoyo conceptual.
- Integración en flujos de estudio con Ollama: el comando `ollama run ambitionmagician/drbrentallenjensen-cell-biology` permite desplegarlo como asistente local en un equipo personal.
- Generación de borradores de texto técnico en inglés sobre biología celular: útil para primeros borradores que después deben verificarse contra fuentes primarias.

## Benchmarks y rendimiento

El único dato de rendimiento disponible es el proporcionado por el autor en la model card:

| Metrica | Resultado |
|---|---|
| Token-set F1 medio sobre el modelo base en examen de biología celular mantenido (ejercicios con plantilla, dentro de la distribución) | +0,7304 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB en cuantización GGUF Q4_K_M (tamaño del archivo); el uso real de memoria depende del runner y de la longitud de contexto.
- GPU recomendadas: no se especifican; por tamaño, el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores, así como en GPUs de datacenter (A100, H100) sin necesidad de ellas.
- Cabe en GPU de consumo: sí, gracias a la cuantización Q4_K_M de ~1,9 GB.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-cell-biology`) y cualquier runner compatible con llama.cpp; también es compatible con endpoints (etiqueta `endpoints_compatible`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-cell-biology | 3.075.098.624 | no disponible | +0,7304 token-set F1 sobre base en examen propio | Apache-2.0 | GGUF en Hugging Face y Ollama |
| SmolLM3-3B (modelo base) | 3.075.098.624 (según metadatos del Hub) | no disponible | referencia base del examen del autor | no disponible en la información | Hugging Face |
| Otros modelos especializados de ~3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base declarado por el autor; no se dispone de datos de alternativas especializadas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente de que es un modelo de demostración pequeño que "puede ser fluido y estar equivocado"; no debe usarse como sustituto del juicio profesional, normativas vigentes ni procedimientos de campo.
- Riesgo de alucinación: el propio autor recomienda verificar cualquier dato crítico contra fuentes primarias.
- La métrica de rendimiento procede de ejercicios con plantilla dentro de la distribución y no garantiza el rendimiento en un contexto real.
- Soporte exclusivo de inglés; no se declaran capacidades multilingües.
- Longitud de contexto no disponible, lo que limita la planificación de conversaciones largas.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes; no obstante, el autor la presenta como demo gratuita y la versión Pro se distribuye por separado.
- Especialización estrecha en biología celular: fuera de ese dominio el rendimiento no está respaldado por datos.
- No se especifican sesgos conocidos ni datos de entrenamiento que permitan evaluarlos.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-cell-biology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-cell-biology
- Pro kit del autor (Gumroad): https://drbrentallenjensen.gumroad.com/l/zevymj
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
