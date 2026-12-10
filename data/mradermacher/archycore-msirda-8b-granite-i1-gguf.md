# mradermacher/ArchyCore-Msirda-8B-Granite-i1-GGUF

## Resumen

ArchyCore-Msirda-8B-Granite-i1-GGUF es una recopilación de cuantizaciones GGUF generadas por mradermacher a partir del modelo base medismera/ArchyCore-Msirda-8B-Granite. El modelo original es un fine-tune de la familia IBM Granite, con 8.791.592.960 parámetros totales (aproximadamente 8,8 mil millones), orientado a tareas de agente autónomo, tool calling, programación, ciberseguridad y razonamiento multilingüe (inglés y árabe). El autor lo etiqueta explícitamente como "uncensored", "abliterated" y "zero-refusal", lo que indica que se ha eliminado o reducido el comportamiento de rechazo ante peticiones sensibles.

Este repositorio concreto no contiene los pesos originales en safetensors, sino un conjunto de cuantizaciones en formato GGUF (desde IQ1_S hasta Q6_K) pensadas para su uso con llama.cpp, Ollama y otros motores de inferencia local. Las cuantizaciones son de tipo "i1" (imatrix), es decir, generadas usando una matriz de importancia para preservar mejor la calidad en tasas de compresión agresivas. El repositorio ocupa 101,4 GB en total y acumula 2.861 descargas.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 8,8B con capacidades de agente y tool calling en hardware de consumo, algo atractivo para desarrolladores que quieren probar flujos autónomos sin depender de API externas. No obstante, la ausencia de model card detallada, benchmarks y licencia explícita en el repositorio de cuantización limita seriamente su evaluación rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de IBM Granite; detalles no disponibles) |
| Parametros totales | 8.791.592.960 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (más fichero imatrix) |
| Idiomas soportados | inglés y árabe (según etiquetas de la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en safetensors y bfloat16 |

## Arquitectura y entrenamiento

El modelo base medismera/ArchyCore-Msirda-8B-Granite es un fine-tune de la familia IBM Granite, según las etiquetas "granite" e "ibm-granite". Se trata, por tanto, de un transformer decoder-only de aproximadamente 8,8 mil millones de parámetros. La model card del repositorio de cuantización no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o abliteration (aunque las etiquetas "abliterated" y "zero-refusal" sugieren que se ha realizado algún proceso de eliminación de la dirección de rechazo en el espacio de activaciones o pesos).

La innovación técnica destacable de este repositorio es el uso de cuantizaciones i1 con imatrix, que emplean una matriz de importancia calculada a partir de datos de calibración para asignar más bits a los pesos más relevantes. Esto permite que las cuantizaciones de baja tasa (IQ2, IQ3) mantengan una calidad superior a las cuantizaciones estáticas equivalentes. No se dispone de información sobre innovaciones arquitectónicas adicionales (atención lineal, decodificación especulativa, etc.) en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y árabe.
- Razonamiento multi-paso y modo agente autónomo (etiquetas "ai-agent", "autonomous-agent", "reasoning").
- Tool calling y function calling, según las etiquetas del repositorio.
- Generación de código y tareas de programación (etiqueta "coding").
- Ciberseguridad y red team (etiquetas "cybersecurity", "red-team").
- Comportamiento "uncensored" y "zero-refusal": el modelo está diseñado para no rechazar peticiones, incluidas las sensibles.
- Capacidades multilingües limitadas a inglés y árabe según la model card.
- No se indica soporte de visión, audio ni otras modalidades.

## Casos de uso

- Agente autónomo de automatización de tareas: el modelo puede encadenar llamadas a herramientas y razonamiento multi-paso, adecuado para orquestar flujos de trabajo en entornos controlados donde se requiera poca supervisión.
- Asistente de programación en local: con cuantizaciones Q4_K_M o Q5_K_M (5,4-6,4 GB) puede ejecutarse en una GPU de consumo y usarse para autocompletar código, explicar fragmentos o generar tests, integrándose en editores mediante llama.cpp.
- Pruebas de seguridad ofensiva: las etiquetas "red-team" y "cybersecurity" sugieren su uso en laboratorios de pentesting para generar payloads, analizar vulnerabilidades o redactar informes técnicos, siempre dentro de un marco legal y ético.
- Procesamiento de documentación en árabe e inglés: su soporte bilingüe permite resumir, traducir o extraer información de documentos en ambos idiomas, útil en entornos corporativos con presencia en Oriente Medio.
- Chat de atención al cliente sin filtros: en escenarios donde se necesita un tono directo y sin rechazos (por ejemplo, soporte técnico especializado), el modelo puede gestionar conversaciones multi-turno, aunque se desconoce su ventana de contexto exacta.
- Investigación sobre alineación y seguridad: al ser un modelo "abliterated", sirve como caso de estudio para analizar cómo la eliminación de rechazos afecta a la calidad y seguridad de las respuestas, comparándolo con el Granite original.
- Despliegue en dispositivos con poca VRAM: las cuantizaciones IQ2 e IQ3 (2,6-4,8 GB) permiten ejecutar el modelo en GPUs de 4-6 GB o incluso en CPU con llama.cpp, útil para prototipos rápidos en portátiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - i1-IQ1_S: ~2,2 GB.
  - i1-IQ2_M: ~3,3 GB.
  - i1-IQ3_M: ~4,2 GB.
  - i1-Q4_K_M: ~5,4 GB.
  - i1-Q5_K_M: ~6,4 GB.
  - i1-Q6_K: ~7,3 GB.
- GPU recomendadas: para cuantizaciones Q4/Q5, una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090 de 24 GB permiten ejecutar el modelo con contexto amplio. Para Q6_K se recomienda al menos 8-10 GB de VRAM libre.
- Cabe en GPU de consumo: sí, desde una GTX 1650 de 4 GB con IQ2 hasta una RTX 4090 con Q6_K y contexto extendido.
- Opciones de despliegue: llama.cpp, Ollama, y motores compatibles con GGUF como LM Studio. El modelo base también es compatible con vLLM y SGLang según las etiquetas, pero esas herramientas no consumen GGUF directamente.
- Latencia y throughput estimados: no disponibles. Dependen en gran medida del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ArchyCore-Msirda-8B-Granite (este) | 8,79B | no disponible | no disponible | GGUF (i1) | Fine-tune de Granite, uncensored, tool calling |
| IBM Granite 8B (base) | ~8B | no disponible en esta ficha | Apache 2.0 (habitual en Granite) | safetensors, GGUF | Modelo original, alineado y con rechazos |
| Llama 3.1 8B | 8,03B | 128K | Llama 3.1 Community License | safetensors, GGUF | Referencia en agentes y tool calling |
| Qwen2.5 7B | 7,62B | 128K | Apache 2.0 | safetensors, GGUF | Fuerte en código y multilingüe |

No se dispone de datos de rendimiento comparativo para ArchyCore-Msirda-8B-Granite, por lo que la comparación se limita a parámetros, contexto y licencia. El modelo base Granite y sus alternativas tienen contextos y licencias documentados, mientras que este fine-tune carece de esa información en el repositorio de cuantización.

## Limitaciones y advertencias

- Ausencia de licencia explícita: no se indica la licencia del modelo base ni de las cuantizaciones, lo que impide determinar si el uso comercial está permitido. Es imprescindible contactar con el autor antes de usarlo en producción.
- Modelo "uncensored" y "zero-refusal": no incorpora filtros de seguridad, por lo que puede generar contenido dañino, ilegal o éticamente cuestionable. No es adecuado para aplicaciones de cara al público sin una capa de moderación externa.
- Riesgo de alucinación: al ser un fine-tune de 8B sin benchmarks publicados, se desconoce su tasa de alucinación; en tareas de razonamiento y código puede inventar APIs o hechos.
- Contexto desconocido: no se especifica la longitud de contexto, lo que dificulta planificar su uso en conversaciones largas o documentos extensos.
- Idiomas limitados: solo inglés y árabe según la model card; no hay evidencia de soporte para castellano.
- Sesgos: al derivar de Granite y haber sido sometido a abliteration, puede amplificar sesgos presentes en los datos de entrenamiento y carece de ajuste fino de seguridad.
- Repositorio de cuantización sin model card detallada: la información sobre entrenamiento, datos y evaluación es mínima, lo que reduce la trazabilidad y la confianza para uso académico o industrial.
- Tamaño del repositorio: 101,4 GB, lo que requiere espacio en disco considerable si se descargan varias cuantizaciones.

## Enlaces

- Repositorio Hugging Face de las cuantizaciones: https://huggingface.co/mradermacher/ArchyCore-Msirda-8B-Granite-i1-GGUF
- Modelo base: https://huggingface.co/medismera/ArchyCore-Msirda-8B-Granite
- Cuantizaciones estáticas del mismo autor: https://huggingface.co/mradermacher/ArchyCore-Msirda-8B-Granite-GGUF
- Página de overview del autor para este modelo: https://hf.tst.eu/model#ArchyCore-Msirda-8B-Granite-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
