# ccb-ai-solutions/yz-banka-fine-tuning-2026-gguf

## Resumen

yz-banka-fine-tuning-2026-gguf es un modelo de generacion de texto en formato GGUF, derivado mediante cuantizacion del modelo fusionado ccb-ai-solutions/yz-banka-fine-tuning-2026-merged, que a su vez parte de un ajuste fino con LoRA sobre Qwen3.5-9B. Lo desarrolla CCB AI Solutions (Burcin Sarac) y esta especializado en responder preguntas sobre documentacion interna bancaria y corporativa en turco, exclusivamente a partir de los fragmentos de documento proporcionados (generacion fundamentada o grounded generation), citando la fuente con etiquetas del tipo [K1] y rechazando responder cuando la informacion no aparece en los documentos.

El modelo resuelve el problema tipico de los asistentes RAG en entornos regulados: la alucinacion y la falta de trazabilidad. Segun la model card, el ajuste fino reduce las respuestas con afirmaciones sin respaldo del 17 % al 4 % y recorta la longitud media de respuesta de 123 a 55 tokens, manteniendo una precision del 93,8 % en las comprobaciones de codigo sobre 695 preguntas de test. Los archivos GGUF permiten ejecutar el modelo en llama.cpp con una perdida de calidad practicamente nula respecto al adaptador original.

Esta ficha cubre la version cuantizada en GGUF (Q8_0 y Q4_K_M), con 9.197.093.888 parametros totales, licencia Apache 2.0, soporte exclusivo de turco y un unico caso de uso previsto: pregunta-respuesta fundamentada sobre documentos. No es un modelo de proposito general ni un modelo multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-9B), ajuste fino con LoRA y posterior fusion y cuantizacion |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens en la configuracion de referencia de llama-server (`-c 16384`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits, 9,79 GB) y Q4_K_M (aprox. 4,8 bits, 5,83 GB) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (solo modelo de texto; sin componente de vision) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de aproximadamente 9,2 mil millones de parametros, construido sobre Qwen3.5-9B en bf16. El ajuste se realizo con LoRA de rango 16, alpha 32 y dropout 0, aplicado a los modulos q, k, v, o, gate, up y down (las capas de atencion y el MLP). El adaptador resultante se fusiono con los pesos base para producir el modelo merged, que despues se convirtio a GGUF en BF16 con llama.cpp v1.1.0 y se cuantizo sin matriz de importancia (imatrix) a Q8_0 y Q4_K_M.

El entrenamiento usa el dataset ccb-ai-solutions/yz-banka-fine-tuning-2026, orientado a pregunta-respuesta sobre fragmentos de documentos bancarios. El modelo opera con el razonamiento desactivado (`enable_thinking=False`, `--reasoning-budget 0`), de modo que no emite etiquetas think ni cadenas de razonamiento intermedias. La evaluacion se hizo con temperature 0,6, top_p 0,95 y semilla fija por pregunta, con ocho fragmentos por consulta y un juez automatico (Claude Opus 5.5) que puntuo a ciegas, ademas de comprobaciones de codigo deterministas. El autor advierte que llama.cpp selecciona tokens distintos a vLLM incluso con la misma semilla, por lo que la coincidencia exacta de respuesta baja al 94-96 % pese a mantener la puntuacion global.

## Capacidades

- Generacion de texto extractiva y fundamentada: responde unicamente con informacion presente en los fragmentos proporcionados.
- Citacion de fuentes mediante etiquetas [K1], [K2], etc., correspondientes a los fragmentos de entrada.
- Abstencion controlada: si la respuesta no esta en los documentos, devuelve la frase fija "Belgelerde bu soruya yanit verecek bilgi bulunmuyor."
- Resolucion de conflictos documentales: cuando coexisten una clausula derogada y una vigente, prioriza la vigente segun la regla del system prompt.
- Correccion de premisas erroneas en la pregunta a partir de la evidencia documental.
- Respuestas concisas (limite de 120 palabras en el prompt de referencia; media observada de 55-56 tokens).
- Comprension y generacion en turco, con mejora medida en gramatica turca (seneca-trbench: 90,8 % frente a 82,5 % del base).
- Sin capacidades multimodales, sin vision, sin audio y sin modo de razonamiento extendido.
- Soporte de function calling y agentes: no documentado en la informacion disponible.

## Casos de uso

- Asistente interno de politica bancaria: desplegado con llama-server detras de un pipeline RAG que recupera ocho fragmentos de manuales de procedimiento, el modelo responde consultas de empleados citando la clausula exacta, lo que facilita la auditoria interna.
- Cumplimiento normativo y trazabilidad: al exigir cita por cada afirmacion y abstenerse cuando no hay evidencia, encaja en flujos donde una respuesta sin respaldo documental es un riesgo regulatorio.
- Atencion a empleados de sucursal sobre productos y comisiones: con Q4_K_M en una GPU de consumo o servidor modesto, se puede servir un endpoint compatible con OpenAI en el puerto 8080 para integraciones ligeras.
- Verificacion de vigencia normativa: la regla de priorizar la clausula vigente sobre la derogada permite usarlo en la revision de circulares internas que conviven con versiones antiguas.
- Generacion de resumenes de documentacion con referencia: para elaborar fichas o respuestas FAQ internas donde cada dato debe apuntar a su fragmento de origen.
- Despliegue en entornos con recursos limitados: la version Q4_K_M (5,83 GB) permite ejecucion en CPU o GPU de gama media, util para prototipos y pruebas de integracion antes de escalar.
- Filtro de alucinaciones en pipelines RAG existentes: puede actuar como segundo modelo verificador que contrasta respuestas de otro modelo contra los fragmentos recuperados.

## Benchmarks y rendimiento

Resultados publicados en la model card. Las cifras de "codigo" son comprobaciones deterministas; las de "juez" son puntuaciones de Claude Opus 5.5 a ciegas sobre 695 preguntas.

| Medicion | Base | lora-p4 | Diferencia (IC 95 %) |
|---|---:|---:|---|
| Juez, dos splits de test (695 preguntas) | 86,9 % | 90,7 % | +3,8 (+1,8 a +5,9) |
| Juez, documentos vistos en entrenamiento (255) | 88,6 % | 93,1 % | +4,5 (+1,6 a +7,6) |
| Juez, documentos nuevos (440) | 85,9 % | 89,3 % | +3,4 (+0,7 a +6,2) |
| Juez, test oculto (233 preguntas, una vez) | 84,3 % | 90,3 % | +6,0 (+2,1 a +9,9) |
| Comprobaciones de codigo, dos splits de test | 89,1 % | 94,5 % | +5,5 (+3,0 a +8,1) |
| Respuestas con afirmacion sin respaldo | 17 % | 4 % | no disponible |
| YZ Saha Testi 2026 RAG, fuera de dominio (100) | 70,0 | 72,5 | +2,5 (-4,5 a +9,5) |
| Gramatica turca, seneca-trbench (120) | 82,5 % | 90,8 % | +8,3 (+0,8 a +15,8) |
| Conocimiento general, Global-MMLU turco (288) | 79,5 % | 74,3 % | -5,2 (-9,7 a -0,7) |
| Tokens de salida por respuesta, splits de test | 123 | 55 | no disponible |

Comparativa de las versiones GGUF frente al adaptador (3 de diciembre, mismas 695 preguntas):

| Version | Entorno | Correctas (codigo) | Diferencia vs lora-p4 (IC 95 %) | Misma respuesta | Tokens por respuesta |
|---|---|---:|---|---:|---:|
| lora-p4 (adaptador) | vLLM 0.33.0 | 93,8 % | referencia | no disponible | 55 |
| Merged bf16 | vLLM 0.33.0 | 93,7 % | -0,1 (-0,9 a +0,6) | 99,0 % | 55 |
| GGUF Q8_0 | llama.cpp v1.1.0 | 93,8 % | 0,0 (-1,6 a +1,6) | 95,7 % | 55 |
| GGUF Q4_K_M | llama.cpp v1.1.0 | 93,7 % | -0,1 (-1,9 a +1,6) | 94,7 % | 56 |

## Requisitos de hardware

- VRAM estimada: Q8_0 requiere aproximadamente 10-11 GB (archivo de 9,79 GB mas overhead de contexto); Q4_K_M requiere aproximadamente 6-7 GB (archivo de 5,83 GB).
- GPU recomendadas: para Q8_0, RTX 4080/4090 (16-24 GB), A10G, L4, A100 o H100; para Q4_K_M, RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070 o superiores.
- Cabe en GPU de consumo: si, ambas cuantizaciones en tarjetas de 12 GB o mas; Q4_K_M tambien en tarjetas de 8 GB con contexto reducido.
- Despliegue: llama.cpp mediante llama-server (comando de referencia con `--jinja -c 16384 --reasoning-budget 0 --top-k 0 --min-p 0`), con API compatible con OpenAI en el puerto 8080; tambien compatible con otros runners GGUF como Ollama o LM Studio, aunque no estan documentados por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo reporta longitud de salida (55-56 tokens por respuesta), no tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yz-banka-fine-tuning-2026-gguf | 9,2 B | 16.384 (config. de referencia) | QA fundamentada en turco con citas | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-9B (base) | 9,2 B | no disponible | Proposito general, multilingue | no disponible | pesos originales |
| Adaptador lora-p4 original | 9,2 B | no disponible | Mismo enfoque, formato adaptador | Apache 2.0 | Hugging Face (solo adaptador) |

No se dispone de datos de benchmarks de terceros para establecer una comparacion cuantitativa con otros modelos especializados en QA documental en turco; la unica comparacion publicada es contra el modelo base y el adaptador original.

## Limitaciones y advertencias

- Modelo monoidioma: solo turco; el rendimiento en castellano u otros idiomas no esta evaluado y previsiblemente sera deficiente.
- Dependencia estricta del formato: el system prompt y la estructura de mensaje (bloques "Belgeler:" con etiquetas [Kn] y luego "Soru:") deben respetarse; otros formatos degradan los resultados.
- Requiere razonamiento desactivado; activar el modo thinking no esta evaluado y puede alterar el comportamiento de citacion.
- Perdida de conocimiento general: Global-MMLU turco cae 5,2 puntos respecto al base (74,3 % frente a 79,5 %), por lo que no es adecuado como modelo de cultura general.
- Riesgo de alucinacion reducido pero no eliminado: el 4 % de respuestas en test contenian afirmaciones sin respaldo.
- Sin componente de vision: los archivos GGUF contienen unicamente el modelo de texto.
- Cuantizacion sin imatrix: el autor no uso matriz de importancia, por lo que existe margen de mejora en Q4_K_M con una cuantizacion optimizada.
- Variabilidad entre runners: llama.cpp y vLLM generan tokens distintos con la misma semilla; la coincidencia exacta de respuesta ronda el 94-96 %, relevante si se comparan resultados entre entornos.
- Sin datos publicados de latencia ni throughput, lo que dificulta el dimensionamiento en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo esta pensado para documentacion bancaria interna; la responsabilidad sobre el contenido generado recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ccb-ai-solutions/yz-banka-fine-tuning-2026-gguf
- Modelo fusionado base: https://huggingface.co/ccb-ai-solutions/yz-banka-fine-tuning-2026-merged
- Model card principal (adaptador LoRA): https://huggingface.co/ccb-ai-solutions/yz-banka-fine-tuning-2026-lora
- Dataset de ajuste fino: https://huggingface.co/datasets/ccb-ai-solutions/yz-banka-fine-tuning-2026
- Repositorio con informe, configuracion de entrenamiento y resultados por pregunta: https://github.com/ccb-ai-solutions/yz-banka-fine-tuning-2026
- DOI del trabajo: https://doi.org/10.5281/zenodo.24786451
