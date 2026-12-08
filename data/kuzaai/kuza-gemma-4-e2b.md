# kuzaai/kuza-gemma-4-e2b

## Resumen

Kuza Gemma 4 E2B es un ajuste fino del modelo Gemma 4 E2B de Google, publicado por el usuario kuzaai en Hugging Face. Está especializado como asistente agrícola para África Oriental, con soporte bilingüe inglés-swahili, y se distribuye como un archivo completo de una ejecución de entrenamiento (pesos, adaptadores PEFT, checkpoints, cuantizaciones GGUF y procedencia). El modelo base es `unsloth/gemma-4-E2B-it-qat-q4_0-unquantized`, una variante de Gemma 4 con cuantización consciente del entrenamiento (QAT) en int4.

El ajuste se realizó mediante LoRA con RsLoRA (r=32, alpha=64) sobre el modelo base cuantizado, seguido de alineación por preferencias con DPO. El resultado es un adaptador PEFT que se puede fusionar con los pesos base, más una colección de cuantizaciones GGUF optimizadas para despliegue en CPU y dispositivos de borde, que es el objetivo declarado del autor (edge target).

La relevancia de esta ficha radica en que documenta un caso de uso vertical muy concreto (agricultura en África Oriental, inglés y swahili) sobre una arquitectura Gemma 4 de ~4.600 millones de parámetros, con un pipeline de entrenamiento reproducible y artefactos de cuantización evaluados mediante métricas de divergencia KL y precisión en un conjunto oculto. El modelo tiene 534 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), ajuste fino con LoRA RsLoRA sobre base QAT int4 |
| Parametros totales | 4.628.569.635 (~4,63 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con secuencia de 2048 tokens) |
| Tipos de cuantizacion | GGUF: iq4_nl, iq4_xs, q4_0 (imatrix puro), q4_0 (export QAT lattice), q4_k_m (default y estilo UD), q8_0, q4_k_m (UD Q4_K_XL); base QAT int4 |
| Idiomas soportados | en, sw (incluye code-switching Sw-En en entrenamiento) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT y merged_bf16), GGUF |
| Tamano del repo | 72,0 GB |
| Libreria | peft |
| Modelo base | unsloth/gemma-4-E2B-it-qat-q4_0-unquantized |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E2B, un transformer de aproximadamente 4,63 mil millones de parámetros. Sobre él se aplicó un adaptador LoRA con RsLoRA de rango 32 y alpha 64, entrenado sobre el modelo base ya cuantizado con QAT int4. La longitud de secuencia de entrenamiento fue de 2048 tokens, con 2 épocas y tasa de aprendizaje 0,0001. El modo de razonamiento (thinking) está desactivado. Los GGUFs son solo texto: conservan PLE pero descartan visión y audio.

La mezcla de entrenamiento combina varias fuentes: 100 % inglés de `kuzaai/kuza_sft_english`, 50 % swahili de `kuzaai/kuza_sft_swahili`, 8 % de `HuggingFaceH4/no_robots`, 5 % adversario de `kuzaai/kuza_sft_adversarial`, 3 % multiturno de `kuzaai/kuza_sft_multiturn`, 10 % code-switching Sw-En de `kuzaai/kuza_sft_code_switch` y 6 % QA anclado a pasajes de `kuzaai/kuza_sft_grounding`. Tras el SFT se aplicó DPO con beta 0,1, RPO alpha 1,0, LR 5e-06, 1 época y pérdida sigmoide, usando 866 pares de entrenamiento y 97 de validación del dataset `kuzaai/kuza_dpo_preference`. Se preservan el adaptador SFT prístino (`adapter-sft/`) y la salida DPO previa a la promoción (`adapter-dpo/`).

## Capacidades

- Generación de texto conversacional en inglés y swahili, con soporte explícito de code-switching entre ambos idiomas.
- Respuesta a preguntas anclada a pasajes (passage-grounded QA), útil para respuestas basadas en documentación agrícola.
- Conversaciones multiturno, entrenadas con un conjunto específico de diálogos multiturno.
- Robustez ante entradas adversarias, gracias al conjunto de entrenamiento adversario.
- Alineación de preferencias mediante DPO para respuestas más útiles y seguras.
- Capacidades de visión y audio: no disponibles en los GGUFs distribuidos (fueron descartadas); el modelo base las soporta, pero este ajuste se distribuye como solo texto.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento (thinking): desactivado.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistencia agrícola a agricultores de África Oriental: el modelo responde en swahili e inglés sobre prácticas de cultivo, plagas y fertilización, aprovechando su entrenamiento bilingüe y su QA anclado a pasajes para citar recomendaciones basadas en documentación técnica.
- Atención al cliente rural por SMS o aplicaciones de bajo ancho de banda: las cuantizaciones GGUF q4_0 y q4_k_m permiten desplegar en CPU o dispositivos de borde, con latencia medida en el propio repositorio (`screen/results.json` incluye t/s en CPU).
- Extensión agrícola con documentación local: el componente de passage-grounded QA permite construir un sistema RAG que responda citando manuales y boletines agronómicos en swahili.
- Soporte multilingüe con code-switching: en comunidades donde los usuarios mezclan swahili e inglés en la misma frase, el modelo fue entrenado específicamente con un 10 % de datos de code-switching, lo que mejora la coherencia en conversaciones reales.
- Despliegue en estaciones de campo sin GPU: los GGUFs (iq4_nl, iq4_xs, q4_k_m, q8_0) están pensados para inferencia en CPU, con métricas de rendimiento y RSS máximo registradas para seleccionar la variante ganadora.
- Filtrado y respuesta a consultas adversarias: el entrenamiento con un 5 % de datos adversarios permite usar el modelo en entornos donde los usuarios intentan obtener respuestas fuera de dominio o manipuladas.
- Base para ajustes posteriores en otros dominios agrícolas: al distribuirse como adaptador PEFT con checkpoints y recetas, otro equipo puede reutilizar el pipeline (SFT + DPO + cuantización) para una región o cultivo distinto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye un diagnóstico de divergencia KL en GPU, puntuaciones en un conjunto oculto y `screen/results.json`, que aplica puertas de calidad (seguridad, idioma, same-top-p, techo de KLD) y clasifica las cuantizaciones por precisión en el conjunto oculto, t/s de generación en CPU, tamaño del GGUF y RSS máximo. No se proporcionan los valores numéricos de estos resultados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~4,63 B parámetros, en BF16 se requieren aproximadamente 9,3 GB solo para pesos; en q8_0 unos 4,9 GB; en q4_k_m alrededor de 2,7-3 GB.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs de consumo con 8 GB o más en cuantizaciones q4/q8; en BF16 requeriría 12-16 GB.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 en cuantizaciones q4 y q8; en BF16 en tarjetas de 16 GB o más.
- Opciones de despliegue: llama.cpp y Ollama para los GGUFs; PEFT/Transformers para el adaptador y los pesos fusionados en BF16; vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: el repositorio incluye t/s de generación en CPU como señal de despliegue para el objetivo edge, pero los valores no se detallan en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kuza Gemma 4 E2B | ~4,63 B | no disponible | en, sw | gemma | Ajuste vertical agrícola con DPO y GGUFs para edge |
| Gemma 4 E2B (base) | ~4,63 B (QAT int4) | no disponible | multilingüe (segun base) | gemma | Modelo base sin especialización agrícola |
| Qwen2.5-3B / 7B | 3 B / 7 B | 32 K (segun versión) | multilingüe | Apache 2.0 / otras | Alternativa de tamaño similar; datos no verificados en esta ficha |
| Llama 3.2 3B | 3 B | 128 K | multilingüe | Llama | Alternativa de tamaño similar; datos no verificados en esta ficha |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a parámetros, licencia e idiomas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al estar entrenado con datos agrícolas de África Oriental, puede tener cobertura desigual fuera de ese dominio.
- Riesgo de alucinación: presente como en cualquier modelo generativo; el componente de QA anclado a pasajes mitiga pero no elimina el riesgo en recomendaciones agronómicas.
- Limitaciones de contexto: la longitud de contexto del modelo base no se especifica; el entrenamiento usó secuencias de 2048 tokens, lo que puede limitar el rendimiento en contextos más largos.
- Limitaciones de idioma: solo inglés y swahili; no se garantiza calidad en otras lenguas.
- Restricciones de licencia: sujeto a los Gemma Terms of Use; es necesario revisar las condiciones de uso comercial y de redistribución antes de desplegar en producción.
- Los GGUFs son solo texto: visión y audio fueron descartados, por lo que no deben usarse para tareas multimodales.
- El modo de razonamiento está desactivado; no se debe esperar comportamiento de cadena de pensamiento extendida.
- El repositorio es un archivo de ejecución de entrenamiento de 72 GB; para producción conviene descargar solo el adaptador o la cuantización GGUF necesaria, no el repositorio completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kuzaai/kuza-gemma-4-e2b
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it-qat-q4_0-unquantized
- Dataset de preferencias DPO: https://huggingface.co/datasets/kuzaai/kuza_dpo_preference
- Licencia Gemma: https://ai.google.dev/gemma/terms
