# ambitionmagician/drbrentallenjensen-leather

## Resumen

`drbrentallenjensen-leather` es un ajuste fino (LoRA) del modelo base Qwen2.5-1.5B-Instruct, especializado en encuadernación histórica y manipulación de cuero para bibliotecas. Lo desarrolla Dr. Brent Allen Jensen dentro de la línea Deep Archives (Forgotten Crafts #4) de Radical Blueprinting Research, y se distribuye en formato GGUF para su uso directo con Ollama.

El modelo responde preguntas sobre selección y pruebas de cuero, curtido y deterioro, costura y encuadernación, estructuras de encuadernación y reparación, y terminología histórica de taller. Su entrenamiento se basa en tres obras de dominio público: *Leather for Libraries* (1905), de E. Wyndham Hulme y colaboradores; *Notes on Bookbinding for Libraries* (1906), de John Cotton Dana; y *Manual of Library Bookbinding, Practical and Historical* (1910), de Henry T. Coutts y Geo. A. Stephen.

Es relevante por su enfoque de especialización vertical sobre documentación de dominio público y por su metodología de evaluación con conjunto sellado (el 15 % final de cada libro se reservó antes del entrenamiento). En el examen de 50 preguntas retenidas, el ajuste fino mejora el F1 de 0,149 a 0,251 y gana 38 de 50 comparaciones directas frente a su modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con LoRA (q/v, r=8, alpha=16) sobre Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 (1,54 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio se distribuye en formato GGUF; no se especifican los niveles incluidos) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,54 mil millones de parámetros, y aplica un ajuste fino LoRA con rango 8 y alpha 16 sobre las proyecciones de atención q/v. El entrenamiento consistió en 223 actualizaciones sobre un corpus de 131.367 palabras extraídas de tres libros de dominio público verificados sobre cuero y encuadernación bibliotecaria, publicados entre 1905 y 1910.

La innovación metodológica destacable es la evaluación con conjunto sellado: el último 15 % de cada libro fuente se reservó antes de iniciar el entrenamiento, de modo que ninguna respuesta del examen apareció en los datos de entrenamiento. El ajuste se realizó en diciembre de 2026. No se mencionan datos sobre RLHF, DPO u otras fases de alineación adicionales más allá del ajuste supervisado implícito en el proceso.

## Capacidades

- Generación de texto conversacional en inglés sobre encuadernación histórica y cuero.
- Respuesta a preguntas sobre selección y pruebas de cuero, curtido (incluido curtido al cromo), deterioro y conservación.
- Explicación de procesos de costura, encuadernación y reparación de libros.
- Conocimiento de especificaciones y prácticas de encuadernación para bibliotecas.
- Terminología arcaica y nombres históricos del taller de encuadernación.
- Manejo de cantidades y proporciones de recetas históricas.
- Respuestas más directas y concisas que el modelo base: la longitud media de respuesta baja de unos 690 caracteres a unos 120 en el conjunto de examen.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Consulta de referencia para encuadernadores y restauradores que desean conocer terminología histórica de taller y procedimientos descritos en manuales de principios del siglo XX.
- Digitalización y enriquecimiento de catálogos bibliotecarios: el modelo puede describir estructuras de encuadernación y prácticas de encuadernación bibliotecaria documentadas en las fuentes, útil para anotar registros de fondos antiguos.
- Apoyo a proyectos de historia de las artes y oficios: respuestas rápidas sobre selección y pruebas de cuero y técnicas de costura y encuadernación en la tradición histórica.
- Investigación en humanidades digitales: el modelo permite consultar en lenguaje natural tres obras de dominio público concretas sin revisar manualmente 131.367 palabras.
- Generación de material didáctico o contextual de ficción histórica con una fuente curada de terminología y prácticas de taller; el ajuste LoRA sobre un modelo de 1,5B permite ejecutarlo en portátil.
- Prototipado de asistentes de nicho con Ollama: el tamaño reducido del GGUF respecto a los ~1 GB del repositorio facilita desplegar un asistente local de consulta sobre un tema concreto.
- Comparación experimental en investigación de ajustes finos: sirve como caso documentado de especialización LoRA sobre corpus pequeño (223 pasos) con evaluación por conjunto sellado.

## Benchmarks y rendimiento

El autor publica los resultados de un examen sellado de 50 preguntas retenidas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Métrica | Modelo base | Modelo ajustado |
|---|---|---|
| F1 medio en examen sellado (50 preguntas) | 0,149 | 0,251 |
| Categoría de procesos | 0,133 | 0,262 |
| Categoría de términos arcaicos | 0,166 | 0,304 |
| Categoría de cantidades | 0,165 | 0,277 |

| Comparación directa | Resultado |
|---|---|
| Victorias frente a su modelo base | 38 de 50 |
| Derrotas | 10 de 50 |
| Empates | 2 de 50 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Por el tamaño del modelo (1,54 mil millones de parámetros) y su formato GGUF, una cuantización de 4 bits ocuparía en torno a 1 GB de memoria, una de 8 bits en torno a 1,6-2 GB y FP16 en torno a 3-3,5 GB, aunque el autor no publica cifras concretas.
- GPU recomendadas: no especificadas. Cualquier GPU con al menos 4 GB de VRAM debería poder ejecutar una cuantización de 4-8 bits de un modelo de 1,5B.
- Compatibilidad con GPU de consumo: sí, por tamaño y por el hecho de estar en GGUF; cabe en tarjetas de consumo modernas, aunque la información disponible no lo confirma explícitamente.
- Opciones de despliegue: Ollama, mediante `ollama run ambitionmagician/drbrentallenjensen-leather`; los tags del repositorio incluyen `endpoints_compatible`, lo que sugiere compatibilidad con API de endpoints tipo OpenAI. No se confirma soporte de vLLM, llama.cpp, TGI u otros motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-leather | 1,54 MRD | No disponible | Apache-2.0 | GGUF | Hugging Face + Ollama |
| Qwen2.5-1.5B-Instruct (modelo base) | 1,54 MRD | No disponible en la ficha | Apache-2.0 | Safetensors, GGUF | Hugging Face |
| drbrentallenjensen-woodwork (misma línea) | No disponible | No disponible | No disponible | GGUF | Hugging Face |
| drbrentallenjensen-metalwork (misma línea) | No disponible | No disponible | No disponible | GGUF | Hugging Face |

La información disponible no incluye datos de otros modelos especializados en encuadernación o cuero. La comparación más directa disponible es con su propio modelo base y con los modelos del mismo autor en la línea Deep Archives, para los que no se publican fichas detalladas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento usa únicamente tres libros de dominio público con sesgo geográfico (mayoritariamente británico y estadounidense) y temporal (1905-1910). No hay datos sobre sesgos específicos medidos.
- Riesgo de alucinación: como todo modelo de 1,5B, puede generar respuestas plausibles pero incorrectas. Los resultados del examen sellado (F1 de 0,251) indican que, incluso ajustado, la precisión estricta sobre terminología y cantidades es moderada.
- Advertencia de seguridad: las fuentes describen prácticas de 1905-1910 que incluyen curtido al cromo, compuestos arsenicales y de mercurio en recetas de la época y tintes y mordientes tóxicos. Todo lo que el modelo repita sobre estos temas es registro histórico, nunca consejo vigente; el autor lo advierte explícitamente.
- Limitaciones de idioma: el modelo solo trabaja en inglés; la información disponible no documenta capacidad multilingüe.
- Longitud de contexto: no disponible en la ficha. El ajuste se realizó sobre corpus cortos, pero no se indica el contexto configurado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, salvo cumplimiento de sus condiciones estándar (aviso de derechos de autor y licencia). El modelo base Qwen2.5-1.5B-Instruct también es Apache-2.0.
- Uso en producción: hay que validar las salidas contra fuentes modernas antes de cualquier aplicación práctica en conservación o encuadernación real; el propio autor recomienda verificar cualquier dato crítico con fuentes primarias modernas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-leather
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Uso con Ollama: `ollama run ambitionmagician/drbrentallenjensen-leather`
- Modelos de la línea Deep Archives mencionados en la model card: `ambitionmagician/drbrentallenjensen-woodwork`, `ambitionmagician/drbrentallenjensen-metalwork`, `ambitionmagician/drbrentallenjensen-sewing`, `ambitionmagician/drbrentallenjensen-chocolate`, `ambitionmagician/drbrentallenjensen-candy`, `ambitionmagician/drbrentallenjensen-old-recipes`, `ambitionmagician/drbrentallenjensen-chocolate-granite` (no se proporcionan URLs directas en la información disponible; se asume el mismo prefijo de organización en Hugging Face).
