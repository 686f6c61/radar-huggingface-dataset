# bugraakdemir/kompakt-Bilge-9B-GGUF

## Resumen

kompakt-Bilge-9B-GGUF es una conversión comunitaria a formato GGUF del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (el centro de investigación tecnológica del estado turco). El modelo original es un transformer denso de 9.031.693.312 parámetros con arquitectura Qwen3, entrenado para generación de texto en turco e inglés. Esta versión, publicada por el usuario bugraakdemir, no introduce entrenamiento ni ajuste fino: solo aplica conversión de formato y cuantización con llama.cpp para hacer el modelo ejecutable en hardware de consumo.

La relevancia de esta ficha radica en dos factores. Primero, Bilge-9B es uno de los pocos modelos base de gran tamaño con financiación pública y orientación explícita al turco, un idioma habitualmente infrarrepresentado en los modelos abiertos. Segundo, la disponibilidad de cuantizaciones GGUF (desde Q8_0 hasta Q2_K) permite desplegar un modelo de 9B en GPUs consumer y en CPU, algo imposible con los pesos BF16 originales de 18,07 GB.

Es importante subrayar que se trata de un modelo base, no de un modelo de chat: no incluye plantilla de conversación ni ha pasado por alineamiento tipo RLHF o DPO, por lo que su función es la continuación de texto. La licencia Bilge Community 1.0 y el carácter no oficial de esta conversión son factores determinantes para cualquier uso en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, arquitectura Qwen3 |
| Parametros totales | 9.031.693.312 (9,03 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (original, no incluido), Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_M, Q2_K |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (Bilge Community License, TÜBİTAK) |
| Formato de pesos | GGUF (llama.cpp); original en safetensors BF16 |
| Tokenizer | llama-bpe (pre-tokenizer estándar) |
| Modelo base | BILGEM-AI/Bilge-9B-base |
| Tamano del repositorio | 46,4 GB (todas las cuantizaciones) |

## Arquitectura y entrenamiento

El modelo subyacente emplea una arquitectura transformer densa basada en Qwen3, con 9,03 mil millones de parámetros en precisión BF16. La model card de esta conversión no detalla la composición del dataset de entrenamiento, el número de tokens procesados ni si hubo fases de RLHF, DPO u otro alineamiento; esos datos corresponden a la model card del modelo base original, que no se incluye en la información disponible.

Lo que sí documenta esta ficha es el proceso de conversión: se usó el script `convert_hf_to_gguf.py` de llama.cpp (commit `e4e2f3f085bd`) con `--outtype bf16`, seguido de `llama-quantize`. No se empleó imatrix para calibrar las cuantizaciones, lo que implica que las versiones de baja precisión (Q3, Q2, IQ3) no cuentan con una matriz de importancia optimizada y pueden degradar más de lo habitual en esos rangos. Los pesos solo han pasado por conversión de formato y compresión; no hay entrenamiento ni ajuste fino posterior.

Una particularidad técnica relevante es el tokenizer: los archivos se generaron con la etiqueta estándar `llama-bpe`, y la única diferencia respecto al tokenizer propio de Bilge es la segmentación de algunos sufijos tras apóstrofo (por ejemplo, `Ankara'da` o `Türkiye'nin`). El texto sin apóstrofos se tokeniza de forma idéntica. Esto permite que los GGUF se carguen sin parches en llama.cpp, Ollama y LM Studio.

## Capacidades

- Generación y continuación de texto en turco e inglés; el modelo es base, por lo que completa secuencias en lugar de mantener diálogo.
- Modelado de lenguaje general: predicción de siguiente token, redacción, reformulación y continuación de documentos.
- Capacidad multilingüe limitada a los dos idiomas declarados (tr, en); no se documentan otros.
- No dispone de plantilla de chat ni de modo conversacional integrado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento (etiquetas think).
- Compatible con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp.

## Casos de uso

- Autocompletado y continuación de texto en turco: usar `llama-completion` con el modelo base para completar frases, párrafos o documentos administrativos y periodísticos en turco, aprovechando que es un modelo entrenado específicamente en ese idioma.
- Generación de borradores en turco para dominios técnicos o institucionales: el modelo puede producir texto de partida que después un humano revisa, útil en redacción de informes o documentación donde el turco es el idioma principal.
- Investigación sobre modelos base y tokenización del turco: sirve para estudiar el comportamiento de un transformer de 9B entrenado con financiación pública en un idioma de recursos medios, comparando con modelos multilingües.
- Fine-tuning posterior sobre el modelo base: al ser un base sin alinear, es un punto de partida razonable para ajuste supervisado o DPO orientado a tareas concretas en turco, siempre que la licencia lo permita.
- Despliegue en hardware de consumo para pruebas: las cuantizaciones Q4_K_M (5,53 GB) e IQ4_XS (5,04 GB) permiten ejecutar el modelo en GPUs de 8 GB de VRAM o en CPU con llama.cpp u Ollama, algo inviable con BF16.
- Evaluación de perplejidad y calidad de cuantización: el repositorio incluye ocho niveles de cuantización, lo que permite medir la degradación de perplejidad en turco entre Q8_0 y Q2_K (la model card indica que estas mediciones no se realizaron).
- Experimentos educativos con llama.cpp y LM Studio: la compatibilidad sin parches con estas herramientas lo hace adecuado para talleres y demostraciones de inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la perplejidad en turco de todas las cuantizaciones figura como "ölçülmedi" (no medida), incluyendo la referencia BF16. No hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q8_0: 9,60 GB
  - Q6_K: 7,42 GB
  - Q5_K_M: 6,44 GB
  - Q4_K_M: 5,53 GB
  - IQ4_XS: 5,04 GB
  - Q3_K_M: 4,51 GB
  - IQ3_M: 4,25 GB
  - Q2_K: 3,57 GB
- GPU recomendadas: para Q8_0, una RTX 4090 (24 GB) o A100/H100 con margen amplio; para Q4_K_M e IQ4_XS, una RTX 3060/4060 Ti de 8 GB o superior resulta suficiente para los pesos, aunque el contexto consume VRAM adicional.
- Cabe en GPU consumer: sí, en todas las cuantizaciones desde Q4_K_M hacia abajo en tarjetas de 8 GB; Q5_K_M y Q6_K requieren 8-12 GB; Q8_0 requiere 12-16 GB.
- Opciones de despliegue: llama.cpp (`llama-completion`, `llama-server`), Ollama y LM Studio, todos ellos sin parches según la model card. vLLM y TGI no se documentan para este formato GGUF.
- Latencia y throughput: no disponibles. La model card no aporta mediciones de tokens por segundo ni de tiempo hasta el primer token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| kompakt-Bilge-9B-GGUF | 9,03B | no disponible | tr, en | bilge-community-1.0 | sí |
| BILGEM-AI/Bilge-9B-base | 9,03B | no disponible | tr, en | bilge-community-1.0 | no (BF16) |
| Qwen3-8B | 8,2B (aprox.) | no disponible en esta ficha | multilingüe | Apache 2.0 (según modelo original) | sí, en repos comunitarios |

La comparación con Qwen3-8B es pertinente porque Bilge-9B adopta esa arquitectura, pero los datos de contexto, licencia y benchmarks de Qwen3-8B no forman parte de la información proporcionada y deben verificarse en su model card oficial. No se dispone de datos de rendimiento comparativo entre Bilge-9B y alternativas, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Es un modelo base: no mantiene conversaciones ni respeta instrucciones; requiere prompts de continuación de texto.
- No se han medido la perplejidad ni otros benchmarks, ni siquiera para BF16; no hay evidencia publicada de calidad en esta conversión.
- Las cuantizaciones se generaron sin imatrix, por lo que Q3_K_M, IQ3_M y Q2_K pueden presentar una degradación mayor de la habitual en esos rangos.
- Riesgo de alucinación inherente a un modelo de lenguaje sin alineamiento; no hay filtros de seguridad documentados.
- Cobertura lingüística limitada a turco e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- La licencia bilge-community-1.0 es "other" y remite a https://bilge.gov.tr/license; las condiciones exactas de uso comercial no se detallan en la información disponible y deben consultarse antes de cualquier despliegue en producción.
- Esta conversión es no oficial: no está creada, probada, aprobada ni soportada por TÜBİTAK ni TÜBİTAK BİLGEM, según declara el propio autor.
- El tokenizer difiere del original en la segmentación de sufijos tras apóstrofo, lo que puede afectar ligeramente a textos turcos con ese patrón.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bugraakdemir/kompakt-Bilge-9B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- llama.cpp (herramienta de conversión y cuantización): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
