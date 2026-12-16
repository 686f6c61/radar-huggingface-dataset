# Fractalyze/Qwen3-8B-CTI-LoRA

## Resumen

Qwen3-8B-CTI-LoRA es un adaptador LoRA de rango 64 desarrollado por Fractalyze sobre el modelo base Qwen/Qwen3-8B, orientado a ciberseguridad defensiva y, en concreto, a la tarea de cyber threat intelligence (CTI). Su funcion es mapear texto de seguridad a los identificadores que usan los analistas: tecnicas y mitigaciones de MITRE ATT&CK, debilidades CWE, vectores CVSS 3.1 y nombres de actores de amenaza.

El adaptador se entrena con supervised fine-tuning sobre 19.696 filas generadas a partir de catalogos publicos (ATT&CK v16.1, CWE v4.16, NVD y MISP threat-actor galaxy) y evaluado con AthenaBench (arXiv 2511.01144), un conjunto de seis tareas CTI con 8.100 items de test. El resultado principal es una mejora del 40,62 al 57,18 en la metrica Combined frente al modelo base, con incrementos muy marcados en mapeo de tecnicas ATT&CK (ATE: 9,80 a 50,40) y listado de mitigaciones (RMS: 6,09 a 48,52).

Es relevante porque demuestra que un adaptador pequeno (0,7 GB de repo, entrenado en una sola RTX 5090) puede cerrar buena parte de la brecha entre un modelo generalista de 8B y modelos especializados en seguridad, aunque con caveats importantes de sobreajuste al formato del benchmark y de atribucion de actores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 64, alpha 128, dropout 0) sobre transformer Qwen3-8B; proyecciones q, k, v, o, gate, up y down |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-8B tiene 8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | No especificados para el adaptador; el base se uso en bf16. Compatible con cuantizacion del base via vLLM/PEFT |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 con alpha 128 y dropout 0 aplicado sobre las proyecciones q, k, v, o, gate, up y down de Qwen/Qwen3-8B (revision b968826d), en precision bf16. El entrenamiento consistio en 1 epoca y 1.231 pasos con learning rate 1e-4, usando 19.696 filas distribuidas en: CKT 6.130, VSP 4.734, RCM 4.732, RMS 1.413, ATE 1.335, TAA 824 y 528 filas adicionales que piden la lista completa de mitigaciones ATT&CK de una tecnica.

Todas las etiquetas provienen de catalogos publicos: ATT&CK v16.1, CWE v4.16, NVD (CVEs publicados antes del 2024-07-01 para train) y el MISP threat-actor galaxy (CC0). Qwen3-14B-FP8, ejecutado en local, genero los escenarios, las preguntas y el razonamiento paso a paso de cada objetivo; se descartaron las filas cuyo razonamiento llegaba a una respuesta distinta a la del catalogo. No se uso salida de modelos cerrados. La mitad de los prompts de cada tarea usa redaccion propia y la otra mitad las plantillas de AthenaBench. Para evitar fuga, se excluyeron del entrenamiento todos los CVE id que aparecen en el test y cualquier texto con similitud MinHash/Jaccard >= 0,8 respecto a un texto de test. Los checkpoints 250, 500, 750, 1000 y 1231 se evaluaron sobre un conjunto de validacion de 8.080 filas en el formato de prompt del test; se eligio el 1231 mediante una regla de intervalo emparejado.

Entre las innovaciones destacables: el uso de un modelo local (Qwen3-14B-FP8) para la generacion sintetica con filtrado por consistencia frente al catalogo, y la documentacion explicita de lo que no funciono, incluyendo un intento de RL con GRPO que no traslado la mejora de validacion (+1,82) al test (-0,37, intervalo 95% de -1,23 a +0,43) y un gate sobre el KL registrado por TRL que se quedo en un suelo cercano a 0,0006 independientemente del movimiento de la politica.

## Capacidades

- Mapeo de texto de seguridad a tecnicas y mitigaciones de MITRE ATT&CK.
- Clasificacion de debilidades CWE a partir de descripciones de CVE (tarea RCM).
- Generacion de vectores CVSS 3.1 a partir de descripciones de CVE (tarea VSP), con parseo garantizado en todas las respuestas del adaptador.
- Atribucion de actores de amenaza (tarea TAA), aunque con rendimiento debil.
- Cuestionarios de conocimiento CTI de opcion multiple (tarea CKT).
- Generacion de texto con modo thinking activado (etiquetas think de Qwen3) en la configuracion de evaluacion.
- Formato de respuesta estructurado: las respuestas terminan con una linea del tipo `Answer: T1059` o `Answer: CWE-79`.
- No es un asistente de seguridad general; esta afinado a los seis formatos de tarea de AthenaBench.
- Solo ingles.

## Casos de uso

- Triage automatizado de alertas de vulnerabilidades: dado un CVE recien publicado, el adaptador devuelve su CWE y un vector CVSS 3.1 parseable, lo que permite priorizar parches en un pipeline de gestion de vulnerabilidades sin intervencion manual.
- Enriquecimiento de informes de amenazas: al ingerir un informe de un vendor, el modelo extrae tecnicas ATT&CK y mitigaciones asociadas para poblar una base de conocimiento o un SIEM con etiquetas normalizadas.
- Construccion de playbooks defensivos: a partir de una descripcion de escenario, el modelo lista las mitigaciones ATT&CK aplicables (tarea RMS), que pueden volcarse directamente a un runbook o a una checklist de hardening.
- Clasificacion de incidentes en SOC: el adaptador permite etiquetar automaticamente tickets o notas de analista con tecnicas ATT&CK, facilitando la correlacion y el reporting posterior.
- Evaluacion de cobertura de deteccion: mapeando alertas existentes a tecnicas ATT&CK se puede medir que tecnicas quedan sin deteccion y priorizar reglas nuevas.
- Generacion de material de formacion CTI: el modo CKT permite construir cuestionarios de opcion multiple sobre conocimiento de amenazas para programas de capacitacion internos.
- Base para investigacion en modelos especializados: el adaptador y su metodologia (generacion sintetica con modelo local, filtrado por consistencia con catalogos, evaluacion con AthenaBench) sirven como plantilla reproducible para otros dominios tecnicos.

## Benchmarks y rendimiento

Resultados en AthenaBench (ejecucion propia del autor, no envio al leaderboard; commit 39d3a74 del codigo de scoring):

| Tarea | Descripcion | Qwen3-8B (ejecucion propia) | Este adaptador |
|---|---|---|---|
| CKT | conocimiento CTI de opcion multiple | 75,27 | 73,73 |
| ATE | nombrar la tecnica ATT&CK de un escenario | 9,80 | 50,40 |
| RCM | mapear descripcion de CVE a su CWE | 49,70 | 67,30 |
| RMS | listar mitigaciones ATT&CK de un escenario | 6,09 | 48,52 |
| VSP | escribir el vector CVSS 3.1 de un CVE | 82,87 | 89,10 |
| TAA | nombrar el actor de amenaza de un informe | 20,00 | 14,00 |
| Combined | media de las seis | 40,62 | 57,18 |

La variante estricta del score (un vector CVSS no parseado cuenta como error maximo en lugar de descartarse) tambien es 57,18 para el adaptador, frente a 38,45 del base.

Referencias del leaderboard leidas el 2026-12-07 (numeros del leaderboard, no propios): Gemini-3-pro 69,69, GPT-4o 58,01, Minerva-Llama8B 56,28, Foundation-Sec-8B-Reasoning 53,75, Qwen3-14B 42,72, Qwen3-8B 40,08.

Caveats declarados por el autor: la ejecucion es propia sobre el test publico; la diferencia con Minerva-Llama8B (+0,9) compara con un numero publicado y no es un test emparejado; frente al mejor SFT previo del autor la ganancia es +4,94 Combined (bootstrap emparejado, 5.000 remuestreos, intervalo 95% de +3,30 a +6,60); el checkpoint se eligio en validacion propia y leyo el test una vez, y en todo el proyecto distintos modelos leyeron el mismo test publico 10 veces; la mitad de los prompts de entrenamiento usa plantillas de AthenaBench, por lo que el adaptador esta afinado al formato del benchmark.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,7 GB en disco; en inferencia se suma al modelo base Qwen3-8B. En bf16 el base requiere aproximadamente 16 GB de VRAM; con cuantizacion de 8 bits, alrededor de 9-10 GB; en 4 bits, alrededor de 5-6 GB.
- GPU recomendadas: A100, H100 o L40S para produccion con vLLM; RTX 4090 o RTX 5090 para desarrollo y despliegue en una sola tarjeta en bf16.
- Cabe en GPU de consumo: si, en RTX 4090 en bf16 o en tarjetas con 8-12 GB usando cuantizacion del modelo base.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 64 --lora-modules cti=Fractalyze/Qwen3-8B-CTI-LoRA`; PEFT con transformers y `PeftModel.from_pretrained`; tambien es posible servir el base en llama.cpp/Ollama y aplicar el adaptador solo donde haya soporte LoRA (llama.cpp admite adaptadores LoRA en formato GGUF, aunque la informacion proporcionada no confirma conversion del adaptador).
- Latencia y throughput: no disponible. La evaluacion uso una sola respuesta por item, plantilla de chat de Qwen3 con thinking activado, decodificacion greedy y un maximo de 2.048 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AthenaBench Combined | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-CTI-LoRA (este) | 8B + LoRA r64 | no disponible | 57,18 (ejecucion propia) | Apache-2.0 | Hugging Face (PEFT) |
| Minerva-Llama8B | 8B | no disponible | 56,28 (leaderboard) | no disponible | no disponible |
| Foundation-Sec-8B-Reasoning | 8B | no disponible | 53,75 (leaderboard) | no disponible | no disponible |
| Qwen3-8B (base) | 8B | no disponible | 40,08 (leaderboard) / 40,62 (ejecucion propia) | Apache-2.0 | Hugging Face |
| Qwen3-14B (base) | 14B | no disponible | 42,72 (leaderboard) | Apache-2.0 | Hugging Face |

Nota: la comparacion con Minerva-Llama8B y Foundation-Sec-8B-Reasoning procede de numeros publicados en el leaderboard, no de ejecuciones emparejadas; el propio autor considera la diferencia de +0,9 con Minerva como ruido.

## Limitaciones y advertencias

- Sobreajuste al formato: afinado a los seis formatos de tarea de AthenaBench; no es un asistente de seguridad general. La mitad de los prompts de entrenamiento usa las plantillas del benchmark.
- Atribucion de actores debil: TAA empeora con el entrenamiento (de 20 a 14 sobre 100). Las filas de TAA son frases de procedimiento de ATT&CK, mientras que los items de test son resumenes de informes de vendor. El modelo sin ajustar respondia "Lazarus" en 61 de 100 items y el test se inclina hacia grupos norcoreanos.
- Solo ingles.
- Riesgo de alucinacion de identificadores: el modelo puede nombrar un identificador incorrecto con confianza; el autor recomienda verificar las respuestas contra el catalogo fuente antes de actuar.
- Caveats de evaluacion: ejecucion propia, no leaderboard; checkpoint seleccionado en validacion propia con una lectura del test; el mismo test publico se leyo 10 veces a lo largo del proyecto.
- Uso defensivo: el modelo clasifica y mapea; no se entreno para escribir exploits o malware.
- Licencias de contenido: ATT&CK, CWE y CVE se usan bajo los terminos de uso de The MITRE Corporation; el producto usa la API del NVD pero no esta avalado ni certificado por ella.
- Licencia del adaptador: Apache-2.0, igual que el modelo base, por lo que el uso comercial esta permitido con las obligaciones habituales de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fractalyze/Qwen3-8B-CTI-LoRA
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- AthenaBench (codigo): https://github.com/Athena-Software-Group/athenabench
- AthenaBench (paper): arXiv 2511.01144
