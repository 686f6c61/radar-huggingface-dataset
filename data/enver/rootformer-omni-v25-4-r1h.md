# enver/rootformer-omni-v25-4-r1h

## Resumen

Rootformer-Omni v25.4-R1H es un adaptador de tipo plug-in de 46,85 MB desarrollado por Enver (enver@wyresup) que se acopla sobre el modelo base congelado en BF16 sin perdida `enver/rootformer-omni-v25-arabic-code-27b` (una variante de 27B basada en Qwen3.8 con capacidades de codigo y arabe). El adaptador no modifica los pesos del modelo base (0 pesos LoRA) y anade un mecanismo de enrutamiento morfologico y sintactico especifico para arabe, bautizado como R1H (Residual Root-Stream + Basran Syntax-Stream QKV), que se inyecta en las 16 capas de atencion completa del modelo (capas 3, 7, 11, ..., 63).

La relevancia de esta publicacion radica en su gating estricto por idioma: en cualquier prompt no arabe (ingles, codigo Python, logica, traduccion ingles-arabe) el adaptador queda inactivo con una diferencia de logits de exactamente 0,000000 respecto al modelo base, preservando intactas capacidades como HumanEval+ 92,7 %, MBPP+ 80,2 % o SWE-HO6 50 %. En arabe, el adaptador mejora tareas de filologia clasica, QA conversacional y generacion con citas, con ganancias discretas pero verificadas (por ejemplo, 14/14 en Arabic Chat QA frente a 13/14 del base).

El modelo llama la atencion por su propuesta de "zero-modification" mediante adaptadores de enrutamiento condicional por idioma y por un conjunto de evaluaciones pre-registradas con intervalos de confianza publicados de forma transparente. El repo ocupa 0,1 GB e incluye codigo de verificacion standalone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador R1H (QKV con flujos residuo de raiz y sintaxis basri) sobre transformer Qwen3.8-27B con 16 capas `full_attention` (3, 7, 11, ..., 63) |
| Parametros totales | 27B (base congelado) + 23.416.080 parametros del adaptador (0,086 % del total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 sin perdida (los pesos se distribuyen en BF16); no se documentan otras cuantizaciones |
| Idiomas soportados | Arabe (`ar`), ingles (`en`), codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`rootformer_omni_v25_4_r1h_root_qkv.safetensors`, SHA-256: 88db5ca018a34818f83bf57341d3a01a4cf6175937885dcdd3bba1419ffb4e15) |

## Arquitectura y entrenamiento

El adaptador R1H se compone de dos flujos de atencion que operan en paralelo sobre las representaciones del modelo base: `r_stream`, que inyecta caracteristicas radicales triliteras y quadriliteras de la tradicion filologica khaliliana en la mitad de las cabezas de atencion, y `s_stream`, que inyecta caracteristicas de gobernanza sintactica basri (*Naẓm*/*ʿĀmil*) en la otra mitad. El flujo `r_stream` se actualiza de forma causal a lo largo de las 16 capas de atencion completa del transformer. La gestion de activacion se realiza con una mascara `ar_mask = (arity > 0)` que unicamente enciende el adaptador cuando detecta tokens con raiz arabe valida.

El entrenamiento se fundamenta en un esquema de congelacion total de los pesos base (100 % frozen, sin LoRA en capas del transformer), de modo que unicamente se optimizan los 23,4 M de parametros del adaptador. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; la informacion disponible se limita a los resultados de evaluacion sobre conjuntos especificos (Stage 28, Suite 1, Suite 4, Suite 5, Suite 6, FLORES-200) y a la indicacion de que el adaptador fue entrenado sobre el modelo base `enver/rootformer-omni-v25-arabic-code-27b` fijado en la revision `bf2e59b33c1a`. El modelo base integra capacidades de codigo y arabe (clasico y dialectal) con un enfoque documentado en la repository del autor, pero el adaptador no modifica su comportamiento en dominios no arabes.

## Capacidades

- Generacion de texto en ingles y arabe con preservacion de las capacidades del base (razonamiento y codigo).
- Atencion y QA conversacional en arabe (Stage 28 C: 14/14 frente a 13/14 del base).
- Filologia clasica arabe: analisis de raices (sarf), *dabt*, morfologia, sintaxis y terminologia *Kalam*/*Uṣūl*.
- Generacion de codigo Python (HumanEval+ 92,7 %, MBPP+ 80,2 %, Dev-615 75,8 %, SWE-HO6 50 % del base, preservados al 100 % en prompts no arabes).
- Traduccion arabe-ingles e ingles-arabe con mejora de terminologia clasica.
- Generacion de citas coranicas y pasajes clasicos con conjunto de evaluacion Suite 5 (recall 41/80 en 5B; 42/50 en 5A).
- Funcionamiento multi-turno conversacional en arabe con enrutamiento condicional por idioma.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Analisis filologico automatico: analizar textos clasicos arabes extrayendo raices triliteras y cuadriliteras, y validando su comportamiento sintactico segun el paradigma basri; adecuado por el flujo `r_stream`/`s_stream` disenado especificamente para ello.
- Generacion de codigo con prompts en arabe: el modelo puede responder a peticiones de codigo redactadas en arabe con generacion Python fiable (caso `CODE_3_ARABIC_PROMPT_PY` donde `v25.3` truncaba la funcion y `v25.4-R1H` completa el contador de palabras con regex).
- Traduccion clasica arabe-ingles: util para traduccion de texto con terminologia *Kalam* y *Uṣūl* donde la conservacion de matices tecnicos es critica (`EN2AR_1` mostro traduccion de dialecto natural).
- Sistemas de QA especializados en textos coranicos: soporte para consultas que requieren citas y lexico religioso sofisticado, con evaluacion propia Suite 5.
- Asistentes de investigacion academica en lengua arabe: conversaciones multi-turno con 14/14 en QA y mejora de 2 puntos en sondeos de filologia zero-hint (`Suite 1`: 43/56 frente a 41/56).
- Integracion en pipelines mixtos ingles/codigo sin penalizacion: el gating de idioma garantiza que aplicaciones que no usan arabe no sufren cambios (max_logit_diff = 0,000), permitiendo desplegar el adaptador en sistemas poliglotas sin regresiones.
- Sistemas de traduccion FLORES-200: mejora de +0,414 chrF++ en la guarda MSA (63,693 frente a 63,279).

## Benchmarks y rendimiento

| Benchmark | Omni v25.3 (base congelado) | Omni v25.4-R1H | Delta | Gate |
|---|---:|---:|---|---|
| Non-Arabic Parity (Python + inglés logits) | Referencia | `max_logit_diff = 0.000e+00` | Exacto 0,0 | PASS |
| Arabic Chat QA (Stage 28 C) | 13/14 | 14/14 (100 %, 0 hijacks) | +1 (corrige `C04_sarf_roots`) | PASS |
| Arabic MCQ (Stage 28 D) | 10/12 | 10/12 | 0 | PASS |
| Suite 6 Book-Disjoint REP36@900tok | 61,004 BLEU 40,68 | 61,821 BLEU 42,08 | +0,817 chrF++, +1,40 BLEU | PASS |
| Suite 1 Zero-Hint Philology (56) | 41/56 (73,21 %) | 43/56 (76,79 %) | +2 (0 regresiones) | PASS |
| FLORES-200 MSA Guard (60 sents) | 63,279 chrF++ | 63,693 chrF++ | +0,414 | PASS |
| Suite 4 Classical 24ch@900tok | 48,106 | 48,139 | +0,033 (CI95 [−0,65, +0,86]) | PASS |
| Suite 5A Unseen Qurʾān (50) | 42/50 (w=10) | 42/50 (w=10) | Exacto hold | PASS |
| Suite 5B Unseen Qurʾān (80) | 43/80 (w=1) | 41/80 (w=0) | Wrong 1→0, recall −2 | PASS |

Metricas adicionales del base: HumanEval+ 92,7 %, MBPP+ 80,2 %, Dev-615 75,8 %, SWE-HO6 50 %. Los intervalos de confianza bootstrap del 95 % en Suite 6 (`[−0,53, +1,39]`, N=36) y Suite 4 (`[−0,65, +0,86]`, N=24) incluyen cero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la documentacion; el autor indica que las pruebas se ejecutaron en A100-80GB (BF16) y en Blackwell 96 GB.
- GPU recomendadas por modelo: A100-80GB o superior para BF16 completo; Blackwell 96 GB para las pruebas de showcase.
- Consumer GPU: no se documenta compatibilidad con GPU de consumo; el base de 27B en BF16 no cabria en GPU de consumo sin cuantizacion, y no se detallan versiones cuantizadas del adaptador.
- Opciones de despliegue: el repo incluye scripts standalone `verify_v25_4_r1h.py` (verificacion CPU de ~3 segundos) y `load_omni_v25_4_r1h.py` con `generate_with_r1h`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Rootformer-Omni v25.4-R1H | 27B + 23,4M adaptador | no disponible | Apache 2.0 | Adaptador condicional arabe, base congelado |
| Rootformer-Omni v25.3 (base) | 27B | no disponible | Apache 2.0 | Mismos pesos; base de comparacion |
| Qwen3.8-27B | 27B | no disponible | no disponible en esta ficha | Arquitectura base sobre la que se construye la familia Rootformer-Omni |

No se dispone de comparaciones contra otros modelos de la misma categoria (adaptadores condicionales de idioma o modelos arabes de 27B) en la informacion proporcionada.

## Limitaciones y advertencias

- Efectos de tamano modesto en prosa: los intervalos de confianza bootstrap del 95 % en Suite 6 y Suite 4 incluyen cero, por lo que las mejoras en generacion de prosa no son concluyentes a esos tamanos de muestra.
- Trade-off en recall de citas: en Suite 5B el recall baja de 43/80 a 41/80, aunque las citas erroneas pre-generacion caen de 1 a 0.
- Errores heredados del modelo base: persisten deslices en correcciones explicitas de *dabt* (por ejemplo, `Abu 'Ubaydah` frente a `Abu 'Abidah`) y en la formulacion de razonamientos gramaticales arabes.
- La activacion del adaptador depende de la deteccion de tokens arabes; prompts ambiguos o con mezcla de idiomas no estan documentados y podrian no activar el enrutamiento correctamente.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de aplicaciones multi-turno de contexto largo.
- No se han documentado sesgos del modelo ni restricciones adicionales a la licencia Apache 2.0; se recomienda validar eticas y sesgos antes de uso en produccion.
- El modelo base no incluye detalles sobre composicion del dataset de entrenamiento ni sobre tecnicas de alineacion (RLHF/DPO), lo que dificulta la trazabilidad del comportamiento.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enver/rootformer-omni-v25-4-r1h
- Modelo base: https://huggingface.co/enver/rootformer-omni-v25-arabic-code-27b
- Informe de evaluacion bruto: reports/turn84_omni_r1h_v2_report.json (en el repositorio)
- Showcase de prompts: reports/turn85_v25_4_r1h_prompt_showcase.json (en el repositorio)
- Codigo de verificacion y carga: `verify_v25_4_r1h.py`, `load_omni_v25_4_r1h.py` (bajo `code/` en el repositorio)
