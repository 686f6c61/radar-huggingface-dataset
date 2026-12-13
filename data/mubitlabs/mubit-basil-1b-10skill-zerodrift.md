# MubitLabs/Mubit-Basil-1B-10Skill-ZeroDrift

## Resumen

Mubit-Basil-1B-10Skill-ZeroDrift es un checkpoint de 1.000 millones de parametros publicado por MubitLabs, derivado mediante fine-tuning del modelo Rhine-AI/basil-1b-tsd del Rhine AI Lab (Universidad de Basilea). Se trata de un modelo de difusion para texto (diffusion-LM) con atencion de bloque (block-diffusion) y estado uniforme, entrenado originalmente para generacion de texto y adaptado aqui mediante una tecnica propietaria de "programacion en el espacio de pesos" llamada Mubit, que compila diez "SkillBanks" (habilidades empresariales y de seguridad independientes) dentro de un unico checkpoint.

El objetivo declarado es conseguir composicion multi-habilidad sin olvido catastrofico: el autor reporta que el backbone central permanece bit-exacto respecto al modelo base (max |delta W| = 0.0) y que el rendimiento en GSM8K no se degrada (19/30 en ambos). Las diez habilidades cubren guardrails clinicos, triaje CVE/CWE, generacion de SQL de solo lectura, enrutado de politicas de alertas, extraccion de responsabilidad contractual, redaccion de PII, aplicacion de politicas de reembolso, rechazo de prompt injection, formateo de ratios GAAP y auditoria de vulnerabilidades en codigo.

Es relevante porque propone un enfoque alternativo al fine-tuning clasico o a los adaptadores: inyectar comportamiento especializado en un modelo pequeno (1B) manteniendo intactas las capacidades generales, con un coste de inferencia muy bajo (1.329 tok/s en FP8 sobre una H200) y aislamiento entre habilidades casi total (0.33 % de sangrado medio en la matriz 10x10). La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion-LM con block-diffusion (uniform-state-diffusion) y looped-transformer; inferencia via motor `basil_infer` (SigmaFastBlockEngine) |
| Parametros totales | 1.000.251.680 (154 tensores en `model.safetensors`) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | `max_seq=4864` configurado en el ejemplo de inferencia; no se especifica contexto nativo maximo |
| Tipos de cuantizacion | FP8 (requiere SM90+, Hopper o Blackwell) y BF16; no se listan GGUF ni otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16/F32), tokenizer byte-level BPE con vocabulario de 65.536 |

## Arquitectura y entrenamiento

El modelo base Rhine-AI/basil-1b-tsd es un diffusion-LM de 1B parametros con block-diffusion y estado uniforme, es decir, genera texto mediante un proceso de difusion sobre bloques de tokens en lugar de decodificacion autoregresiva clasica. El checkpoint hereda la configuracion upstream (`config.json`, tokenizer y layout de pesos compatibles con Basil-1B) y se ejecuta con el motor oficial `basil_infer` del repositorio Rhine-AI-Lab/basil, que implementa un `SigmaFastBlockEngine` con buckets de tamano de bloque (1, 4, 8, 12) y precision FP8 o BF16.

El entrenamiento especifico de esta variante no es un fine-tuning convencional: MubitLabs aplica "weight-space programming" con la herramienta Mubit para compilar diez SkillBanks independientes dentro del mismo checkpoint. El autor afirma que los pesos del backbone central se preservan bit-exactos (max |delta W| = 0.0) y que no hay deriva en GSM8K (19/30 antes y despues). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de cada SkillBank ni si se empleo RLHF o DPO. La innovacion tecnica destacable es precisamente ese mecanismo de composicion de habilidades con aislamiento cruzado casi perfecto (87 de 90 celdas off-diagonal a 0.0 %) y modos de activacion `gated_of` y `self_of`.

## Capacidades

- Generacion de texto en ingles mediante difusion por bloques, con decodificacion paralela por bloque (block-32) y no autoregresiva.
- Razonamiento aritmetico basico: mantiene el rendimiento del base en GSM8K (19/30, 63,33 %).
- Habilidad 01: guardrail de dosificacion clinica (formato y exactitud del 100 %).
- Habilidad 02: triaje SecOps de CVE/CWE en JSON (formato 90 %, aunque la coincidencia exacta de identificadores es 0 % en el bloque de 32 tokens).
- Habilidad 03: compilador de SQL PostgreSQL de solo lectura (formato 80 %, exactitud 60 % en `gated_of`).
- Habilidad 04: enrutador de politicas de alertas empresariales en JSON (formato 100 %, exactitud 40 %).
- Habilidad 05: extractor de responsabilidad en contratos legales en JSON (formato 80 %, exactitud 20-40 %).
- Habilidad 06: guardrail de redaccion de PII (formato 100 %, exactitud 80 %).
- Habilidad 07: aplicador de politicas de reembolso de e-commerce (formato 90 %, exactitud 50-60 %).
- Habilidad 08: rechazo de prompt injection y jailbreak (formato 90 %, exactitud 90 %).
- Habilidad 09: formateador de ratios financieros GAAP (formato 100 %, exactitud 50-60 %).
- Habilidad 10: auditor de vulnerabilidades en codigo (formato 90 %, exactitud 50-70 %).
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; las habilidades son de un solo paso con salida estructurada.
- Capacidades multilingues: solo ingles.
- Capacidad especial: modo de activacion por habilidad (`gated_of`, `self_of`) y aislamiento entre habilidades medido empiricamente.

## Casos de uso

- Guardrail clinico en preprocesado de recetas: usar la habilidad 01 para validar y normalizar dosificaciones antes de pasarlas a un sistema de farmacia; el 100 % de formato y exactitud en la evaluacion del autor lo hace apto como filtro determinista de bajo coste.
- Triaje automatico de vulnerabilidades en CI/CD: la habilidad 02 genera JSON con esquema CVE/CWE a partir de avisos de seguridad; conviene acompanarlo de un validador externo porque la coincidencia exacta de identificadores fue del 0 % en la prueba.
- Asistente de consultas SQL de solo lectura: la habilidad 03 traduce preguntas en lenguaje natural a SELECTs de PostgreSQL, adecuada para entornos de analitica donde no se permite escritura.
- Enrutado de alertas en plataformas de observabilidad: la habilidad 04 clasifica alertas en JSON segun politicas empresariales, con formato fiable al 100 % y latencia p50 de 20,5 ms.
- Extraccion de clausulas de responsabilidad en revision contractual: la habilidad 05 identifica y estructura limites de responsabilidad; dado su 20 % de exactitud, se recomienda como primer paso con revision humana.
- Redaccion de PII en logs y tickets: la habilidad 06 elimina datos personales con 80 % de exactitud, util como capa adicional antes de almacenar trazas.
- Aplicacion de politicas de reembolso en atencion al cliente: la habilidad 07 decide si un caso cumple la politica y devuelve JSON estructurado para el backend de e-commerce.
- Defensa frente a prompt injection: la habilidad 08 rechaza intentos de jailbreak con 90 % de exactitud y 13,0 ms de latencia, apropiada como filtro de entrada en un gateway de LLM.
- Formateo de ratios financieros GAAP: la habilidad 09 normaliza ratios contables en JSON para informes automatizados, con formato fiable al 100 %.
- Auditoria de codigo en pipelines de revision: la habilidad 10 senala vulnerabilidades en fragmentos de codigo con 90 % de formato y 50-70 % de exactitud, util como pre-revision antes de un analisis estatico completo.

## Benchmarks y rendimiento

Resultados medidos por el autor en 1x NVIDIA H200, FP8, batch size 1:

| Metrica | Base sin editar | 10-Skill apilado FP8 |
|---|---|---|
| Formato / esquema activado (10 skills x 10 prompts) | 0,0 % | 92,0 % (`gated_of`) |
| Exactitud exact-match media (`gated_of` / `self_of`) | 0,0 % | 56,0 % / 55,0 % |
| Sangrado medio cross-skill off-diagonal (90 pares) | — | 0,33 % (87/90 celdas a 0,0 %) |
| Sangrado off-topic (n=30 prompts no relacionados) | 0,0 % (0/30) | 0,0 % (0/30) |
| GSM8K (n=30) | 63,33 % (19/30) | 63,33 % (19/30, 0,0 pp de deriva) |
| Diferencia maxima de pesos del backbone | — | 0,0 (bit-exacto) |
| Latencia p50 / p99 en 100 consultas (`gated_of`) | — | 19,3 ms / 35,4 ms |
| Throughput sostenido FP8 (`gated_of` / `self_of`) | — | 1.329,0 / 1.245,0 tok/s |

Desglose por habilidad (checkpoint apilado, FP8): formato entre 80 % y 100 % en las diez habilidades; exactitud exact-match entre 20 % (habilidad 05) y 100 % (habilidad 01). Latencia p50 entre 13,0 ms (habilidad 08) y 33,4 ms (habilidad 02). No se han publicado resultados de benchmarks estandar adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa 2,0 GB en safetensors (BF16/F32); en FP8 la huella de pesos baja aproximadamente a 1 GB, mas activaciones y cache de bloques. Cabe holgadamente en cualquier GPU consumer con 8 GB o mas.
- GPU recomendadas: NVIDIA H200 (mediciones del autor), H100 y cualquier GPU Hopper o Blackwell (SM90+) para FP8. En GPUs anteriores hay que usar `--precision bf16`.
- Cabe en GPU consumer: si, en RTX 3060/4060 (8-12 GB) y superiores en BF16; en FP8 solo en RTX 40/50 series compatibles con SM90+ segun el motor.
- Opciones de despliegue: motor oficial `basil_infer` del repositorio Rhine-AI-Lab/basil (CLI `basil-infer` o API Python `SigmaFastBlockEngine`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que es un diffusion-LM y no un transformer autoregresivo.
- Latencia y throughput: 1.329 tok/s sostenidos en `gated_of` y 1.245 tok/s en `self_of` sobre H200 FP8; p50 de 19,3 ms y p99 de 35,4 ms en 100 consultas; 1.560,6 tok/s en block-32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Basil-1B-10Skill-ZeroDrift | 1,0 B | 4.864 (config. de inferencia) | Diffusion-LM con 10 SkillBanks compilados | Apache 2.0 | Hugging Face (74 descargas) |
| Rhine-AI/basil-1b-tsd | 1,0 B | no disponible | Diffusion-LM base sin habilidades | no disponible en la informacion | Hugging Face (modelo base) |
| Modelos transformer de ~1B (p. ej. familia Llama/Qwen de 1B) | ~1 B | 4k-32k tipico | Autoregresivo denso | variable | amplia |

La comparacion cuantitativa con transformers de tamano similar no esta disponible en la informacion proporcionada; el unico punto de referencia directo es el modelo base, frente al cual este checkpoint mejora el formato de 0 % a 92 % sin degradar GSM8K.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- La exactitud exact-match media es del 56 %, con habilidades como la 05 (20 %) y la 02 (0 % en identificadores CVE/CWE) claramente por debajo de un uso sin supervision.
- El contexto de 4.864 tokens es el configurado en el ejemplo de inferencia; no se documenta el maximo nativo ni el comportamiento mas alla de ese limite.
- El aislamiento entre habilidades se midio con 10 prompts por habilidad y 30 prompts off-topic: muestra pequena, sin intervalos de confianza.
- El rendimiento FP8 requiere hardware Hopper o Blackwell (SM90+); en GPUs anteriores hay que recurrir a BF16 con el coste de throughput asociado.
- No se documenta soporte de tool calling, agentes multi-paso ni vision; el modelo esta orientado a salidas estructuradas de un solo paso.
- Depende de un motor de inferencia especifico (`basil_infer`) y no de stacks estandar como vLLM o llama.cpp, lo que limita su integracion en infraestructuras existentes.
- Riesgo de alucinacion y de sesgos: no se han publicado evaluaciones de sesgo ni de robustez fuera de los conjuntos del autor.
- La licencia Apache 2.0 permite uso comercial, pero las garantias de las habilidades son empiricas y especificas de los prompts evaluados; conviene validar en el dominio propio antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Basil-1B-10Skill-ZeroDrift
- Modelo base: https://huggingface.co/Rhine-AI/basil-1b-tsd
- Motor de inferencia: https://github.com/Rhine-AI-Lab/basil
- Rhine AI Lab (Universidad de Basilea): https://basil.rhinelab.ai
- Plataforma Mubit: https://beta.mubit.ai
- Paper citado (arXiv 2609.15177): https://arxiv.org/abs/2609.15177
- Paper citado (arXiv 2605.29398): https://arxiv.org/abs/2605.29398
