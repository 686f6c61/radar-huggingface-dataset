# Mananhumai/ATLAS-Finance-V1-Beta

## Resumen

ATLAS Finance V1 Beta es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3.5-0.8B orientado a razonamiento financiero con evidencia citada. Lo desarrolla Mananhumai y se distribuye como checkpoint de etapa 2 (paso 145) con el adaptador LoRA fusionado en los pesos base en bf16. El modelo cubre matematicas de ratios y valoracion, consultas de evidencia SEC XBRL con IDs citados, rechazo de preguntas no respondibles, comprobaciones de consistencia contable, verificacion de afirmaciones, preguntas estilo FinQA y clasificacion de factores de riesgo.

Con 873.438.784 parametros (0,87 B) y una ventana de contexto no declarada en la informacion disponible, se posiciona como un modelo pequeno y entrenable localmente: el autor lo entreno con QLoRA en una GPU de portatil de 2 GB (NVIDIA MX330). Su relevancia actual es como banco de pruebas de razonamiento financiero estructurado en formato JSON con evidencia, no como herramienta de produccion.

El propio autor lo etiqueta como beta de investigacion: obtiene un 42,3 % de acierto en el conjunto de test de 940 items y genera numeros no fundamentados en el 46,7 % de los resumenes libres evaluables. La licencia es Apache 2.0 y solo declara ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration; atencion lineal + atencion completa, torre de vision y cabeza MTP) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no evaluado por encima de ~3.000 tokens) |
| Tipos de cuantizacion | bf16 en el repo; el autor evaluo con base 4-bit NF4 + adaptador sin fusionar |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16), compatible con transformers y SGLang >= 0.5.9 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, una arquitectura transformer que combina atencion lineal y atencion completa, e incluye una torre de vision y una cabeza MTP (multi-token prediction) para decodificacion especulativa. El ajuste fino toca exclusivamente 186 matrices de proyeccion del modelo de lenguaje en las 24 capas: q/k/v/o, in_proj_qkv/z/a/b y out_proj de la atencion lineal, y gate/up/down del MLP. La torre de vision, la cabeza MTP, los embeddings y las normas son identicos byte a byte al modelo base, segun el manifiesto de exportacion del autor.

El entrenamiento se realizo con QLoRA sobre una GPU de 2 GB (NVIDIA MX330) y consta de dos etapas SFT; se libera el checkpoint de la etapa 2 en el paso 145. La seleccion del checkpoint se hizo solo con datos de validacion (526 items financieros y 200 de razonamiento general: GSM8K 100 + ARC-Challenge 100) mediante la regla 0,8 x precision financiera + 0,2 x precision de razonamiento general. Se probo tambien una etapa DPO experimental que no se publica en este repositorio. No se detalla el volumen de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto y razonamiento financiero estructurado en un unico objeto JSON por respuesta.
- Consultas de evidencia SEC XBRL con citas de IDs de evidencia.
- Rechazo explicito de preguntas no respondibles con la evidencia proporcionada (100 % en test sobre 43 items).
- Verificacion de afirmaciones (claim checking) en modo contrarian (71,4 % en test).
- Comprobaciones de consistencia contable (51,1 %).
- Clasificacion de factores de riesgo (50,0 %).
- Matematicas financieras de ratios y valoracion (47,5 % en fin_calc; 16,2 % en fin_math multi-paso).
- Preguntas sobre informes estilo FinQA (25,4 %).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: el modelo base soporta vision y modo thinking (etiquetas think) y decodificacion especulativa MTP, pero el autor no las evaluo en este ajuste.

## Casos de uso

- Investigacion sobre modelos pequenos de razonamiento financiero entrenables en local: sirve como referencia reproducible de un pipeline QLoRA de dos etapas sobre una GPU de 2 GB, con manifiesto de exportacion y resultados de validacion documentados.
- Extraccion de evidencia SEC XBRL con cita de IDs: en un pipeline interno, se le pasa el fragmento de informe y devuelve el dato con el identificador de evidencia, lo que permite validar cada numero de forma automatica contra la fuente.
- Filtro de rechazo en preguntas no respondibles: con un 100 % de acierto en la categoria unanswerable, puede usarse como primera barrera para descartar consultas que la evidencia no cubre antes de escalar a un modelo mayor.
- Verificacion de afirmaciones en revision de borradores: la categoria contrarian (71,4 %) permite marcar afirmaciones que contradicen la evidencia aportada en el prompt, siempre con revision humana.
- Comprobaciones de consistencia contable en pre-validacion: con un 51,1 %, puede señalar discrepancias en sumas y cuadres antes de que un analista revise el balance.
- Clasificacion de factores de riesgo en panelado: con un 50,0 %, util como etiquetador de baja confianza para triage previo, nunca como clasificador final.
- Prototipado de asistentes financieros con salida JSON estricta: el 98,4 % de JSON valido en test lo hace adecuado para probar esquemas de respuesta en entornos de desarrollo, con validacion de esquema en el servidor.

## Benchmarks y rendimiento

Conjunto de test ATLAS-Bench v2 (940 items, 70 empresas no vistas en entrenamiento, split de test de FinQA y factores de riesgo etiquetados por panel). Todas las ejecuciones con base 4-bit NF4 + adaptador sin fusionar, decodificacion greedy y thinking desactivado.

| Modelo | Overall | JSON valido | Alucinacion | Precision de citas |
|---|---|---|---|---|
| Qwen3.5-0.8B base | 12,2 % | 64,4 % | 27,7 % | 62,6 % |
| SFT etapa 1 | 41,5 % | 99,4 % | 0,7 % | 99,8 % |
| SFT etapa 2 (este modelo) | 42,3 % | 98,4 % | 8,1 % | 99,7 % |
| DPO (experimental) | 44,3 % | 98,1 % | 7,8 % | 100 % |

Desglose por categoria de este modelo (base entre parentesis):

| Categoria | n | Precision | Alucinacion |
|---|---|---|---|
| unanswerable (rechazo) | 43 | 100,0 % (4,7 %) | 0 % (72,1 %) |
| contrarian (verificacion) | 70 | 71,4 % (5,7 %) | 0 % |
| evidence_qa (consultas citadas) | 100 | 69,0 % (25,0 %) | 0 % |
| consistency (contable) | 90 | 51,1 % (46,7 %) | – |
| risk_classify | 38 | 50,0 % (26,3 %) | – |
| fin_calc (ratios) | 160 | 47,5 % (14,4 %) | – |
| finqa (preguntas sobre informes) | 299 | 25,4 % (2,0 %) | – |
| fin_math (matematicas multi-paso) | 80 | 16,2 % (3,8 %) | – |
| grounded_analysis (hallazgos libres) | 60 | 10,0 % (0,0 %) | 46,7 % (36,4 %) |

Razonamiento general (items nunca vistos en entrenamiento, 400 items):

| Modelo | Overall (400) | ARC-Challenge (200) | GSM8K (200) |
|---|---|---|---|
| Qwen3.5-0.8B base | 46,2 % | 59,0 % | 33,5 % |
| SFT etapa 1 | 24,8 % | 43,5 % | 6,0 % |
| SFT etapa 2 (este modelo) | 46,2 % | 64,0 % | 28,5 % |
| DPO (experimental) | 45,8 % | 64,0 % | 27,5 % |

Validacion usada para la seleccion del checkpoint: base 14,1 % financiero / 46,0 % general (score 0,2045); SFT etapa 1 44,1 % / 25,0 % (0,4029); SFT etapa 2 paso 145 46,2 % / 47,0 % (0,4636); DPO 47,0 % / 43,5 % (0,4627). En test, base a este modelo: 337 items corregidos y 54 rotos (McNemar exacto p ≈ 4e-51).

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 1,75 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica cabe en GPUs de 4 GB o mas.
- VRAM estimada en 4-bit NF4: en torno a 0,5 GB de pesos, margen amplio para activaciones en GPUs de 2-4 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (RTX 3050, RTX 4060, RTX 4090); el autor entreno con una NVIDIA MX330 de 2 GB, lo que da idea del perfil de recursos.
- Cabe en GPU consumer: si, incluida la MX330 del autor para entrenamiento QLoRA.
- Opciones de despliegue: transformers (probado); SGLang >= 0.5.9 (comprobacion pendiente); llama.cpp, Ollama y TGI no constan como probados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento financiero | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ATLAS Finance V1 Beta | 873 M | no disponible | 42,3 % en ATLAS-Bench v2 | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B base | 873 M (aproximado, segun repo) | no disponible | 12,2 % en ATLAS-Bench v2; 46,2 % en razonamiento general | Apache 2.0 | Hugging Face |
| SFT etapa 1 (mismo autor) | 873 M | no disponible | 41,5 % en ATLAS-Bench v2 | Apache 2.0 | No publicado como checkpoint independiente en la informacion disponible |
| DPO experimental (mismo autor) | 873 M | no disponible | 44,3 % en ATLAS-Bench v2 | Apache 2.0 | No publicado en este repositorio |

No se dispone de datos de benchmarks de terceros (FinQA, MMLU, HumanEval) para este modelo en la informacion proporcionada, por lo que no se puede comparar con alternativas externas de la misma categoria.

## Limitaciones y advertencias

- Beta de investigacion: el autor prohibe explicitamente su uso para decisiones autonomas de trading, inversion, credito, contabilidad o compliance, y para asesoramiento financiero a usuarios finales.
- Alucinacion en resumenes libres: el 46,7 % de las salidas evaluables de grounded_analysis contienen un numero ausente de la evidencia o una cita inexistente; el 25 % de las 60 salidas no son JSON valido. No debe usarse para redactar informes de analista.
- Precision global baja: 42,3 % en el test de 940 items; finqa 25,4 % y fin_math 16,2 %.
- Regresion en clasificacion de riesgo: cae del 78,9 % en la etapa 1 al 50,0 % en este checkpoint.
- Razonamiento general sin mejora neta: 54 items corregidos y 54 rotos frente al base (p = 1,0); GSM8K baja de 33,5 % a 28,5 %.
- Cobertura de evaluacion limitada: no se evaluaron entradas de imagen, decodificacion especulativa MTP, modo thinking ni entradas de mas de unos 3.000 tokens.
- Idioma: solo ingles declarado; no hay soporte verificado de castellano.
- Contexto: longitud de contexto no declarada en la informacion disponible; el autor advierte de que no se probo por encima de ~3.000 tokens.
- Dependencia de la evidencia: el modelo no aporta conocimiento externo; las preguntas que requieren informacion fuera del prompt quedan fuera de alcance.
- Requiere revision humana de cada numero contra los IDs de evidencia citados en cualquier uso real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mananhumai/ATLAS-Finance-V1-Beta
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Manifiesto de exportacion: export_manifest.json dentro del repositorio del modelo
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada
