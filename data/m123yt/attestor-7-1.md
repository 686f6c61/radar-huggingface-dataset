# m123yt/Attestor-7.1

## Resumen

Attestor 7.1 es un modelo de lenguaje especializado en código para red team y seguridad ofensiva, publicado por el autor m123yt (firmado como "Mr. Snuffles") bajo licencia Apache 2.0. Se trata de un ajuste fino (fine-tuning) mediante LoRA sobre Attestor 7.0, que a su vez deriva de Spark-X2.6-4B-abliterated combinado con datos de ciberseguridad de WhiteRabbitNeo. El modelo tiene 4.112.079.360 parámetros totales (aproximadamente 4,1 mil millones) y está orientado a la generación de código de explotación, shells inversas, evasión, C2 y recolección de credenciales.

La propuesta del modelo es reducir la verbosidad explicativa y priorizar la salida de código funcional con APIs reales, algo que el autor destaca como mejora respecto a la versión 7.0. El ajuste se realizó con 500 ejemplos curados de código de seguridad ofensiva, en formato código con prosa mínima, durante 3 épocas con LoRA de rango 16 y alpha 32 sobre FP16, usando una única GPU Kaggle T4.

Es relevante por su nicho muy concreto: modelos pequeños y abiertos orientados a tareas de pentesting autorizado y CTF. No obstante, se trata de un modelo con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados y con información técnica muy limitada, por lo que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Spark-X2.6-4B-abliterated; detalles no disponibles) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en FP16 en el ejemplo de uso; safetensors) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 8,2 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de aproximadamente 4,1 mil millones de parámetros, heredado de la familia Spark-X2.6-4B-abliterated. La model card no detalla la arquitectura interna (número de capas, dimensiones, mecanismo de atención ni tipo de tokenizador), por lo que esos datos deben considerarse no disponibles. El ajuste fino se realizó con LoRA de rango 16 y alpha 32 sobre pesos en FP16, durante 3 épocas, sobre un conjunto de 500 ejemplos curados de código de seguridad ofensiva, con formato de código y prosa mínima.

El entrenamiento se ejecutó en una GPU Kaggle T4, lo que da una idea del reducido coste computacional del ajuste. No se documentan datos sobre el volumen total de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases de RLHF o DPO. La base Attestor 7.0 se describe como una mezcla de Spark-X2.6-4B-abliterated con datos de ciberseguridad de WhiteRabbitNeo, pero no se aportan más detalles sobre esa composición.

## Capacidades

- Generación de código de seguridad ofensiva: shells inversas, exploits, técnicas de evasión, infraestructura C2 y recolección de credenciales.
- Salida de código concisa, con menor explicación en prosa que la versión 7.0, según el autor.
- Generación de código en general (el tag "code" está presente y la base es un modelo de código).
- Soporte de chat mediante plantilla de chat (apply_chat_template) con roles system, user y assistant.
- Capacidades multilingües: limitadas al inglés según el campo language.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Pentesting autorizado: generar borradores de shells inversas y payloads en Python para entornos de prueba controlados, aprovechando su ajuste específico en código ofensivo.
- Retos CTF: producir rápidamente código de explotación y scripts de reconocimiento en competiciones de seguridad, donde la concisión de la salida reduce el tiempo de iteración.
- Formación en seguridad ofensiva: usar el modelo en laboratorios educativos para ilustrar cómo se estructura un exploit, siempre en entornos aislados y con autorización.
- Desarrollo de herramientas de red team: asistir en la escritura de módulos de evasión o de recolección de credenciales dentro de frameworks internos de pruebas de penetración.
- Automatización de tareas de reconocimiento: generar scripts auxiliares para pipelines de bug bounty en programas con alcance definido.
- Investigación en seguridad de modelos: estudiar el comportamiento de modelos abliterated y ajustados en dominios sensibles, evaluando su verbosidad, precisión y tasas de alucinación en código.
- Generación de código general en inglés: al heredar una base de código, puede emplearse para tareas de programación no relacionadas con seguridad, aunque su ajuste específico puede sesgar la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,1 mil millones de parámetros en FP16 se requieren aproximadamente 8,2 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits bajaría a unos 4-5 GB y en 4 bits a unos 2,5-3 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: una T4 (16 GB) basta para FP16, como demuestra el propio entrenamiento; también cabe en RTX 3090, RTX 4090, A100 y H100 con holgura.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16 (por ejemplo RTX 3060 Ti, RTX 3070, RTX 4060 Ti) y en tarjetas con 6 GB si se cuantiza.
- Opciones de despliegue: transformers con trust_remote_code (documentado por el autor); vLLM, llama.cpp, Ollama o TGI no están documentados para este modelo y requerirían verificar compatibilidad con la arquitectura Spark.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Attestor 7.1 | ~4,1 B | no disponible | Red team / código ofensivo | Apache 2.0 | Hugging Face (0 descargas) |
| WhiteRabbitNeo (familia) | variable (7B-33B en versiones conocidas) | no disponible en esta ficha | Ciberseguridad ofensiva y defensiva | licencias restrictivas en algunas versiones | Hugging Face |
| Attestor 7.0 | ~4,1 B (base) | no disponible | Red team / código ofensivo | Apache 2.0 | Hugging Face |
| Spark-X2.6-4B-abliterated | ~4 B | no disponible | Modelo base abliterated | no disponible | Hugging Face |

La comparación con WhiteRabbitNeo y Spark se basa en la relación declarada en la model card; no se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un ajuste sobre datos de seguridad ofensiva, puede presentar sesgos hacia respuestas agresivas o código peligroso sin advertencias.
- Riesgo de alucinación: elevado en un modelo pequeño ajustado con solo 500 ejemplos; el código generado puede incluir APIs inexistentes o payloads no funcionales pese a la afirmación del autor de "APIs reales".
- Limitaciones de contexto e idioma: solo inglés declarado; longitud de contexto no documentada, lo que impide planificar usos con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado (exploits, shells) puede infringir legislación según jurisdicción; el autor limita el uso a pruebas autorizadas, CTF y educación.
- Caveats para producción: cero descargas y cero likes, sin benchmarks ni evaluación independiente; el uso de trust_remote_code implica ejecutar código del repositorio, lo que exige revisión previa.
- Riesgo de seguridad: el modelo está diseñado explícitamente para generar código ofensivo; su despliegue sin filtros puede facilitar usos no autorizados.
- Fecha de creación futura (2026-12-12) en los metadatos, lo que sugiere datos inconsistentes en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/m123yt/Attestor-7.1
- Modelo base Attestor 7.0: https://huggingface.co/m123yt/Attestor-7.0
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
