# aidevgen/Citron-Qwen4-35B-A3B-GGUF

## Resumen

Citron-Qwen4-35B-A3B-GGUF es una cuantizacion GGUF de tipo experimental publicada por aidevgen sobre el modelo base Qwen/Qwen4-35B-A3B, una arquitectura MoE de 56.376.690.560 parametros de pesos completos. El autor la etiqueta explicitamente como `failed-quality-gate`: se trata de una sonda de investigacion intermedia que no supera el control de calidad interno de aidevgen y que no se recomienda para produccion. Su interes es documental: muestra hasta donde se puede comprimir un MoE antes de degradar la distribucion de salida.

La variante aplica la receta de tensores densos del modelo Pomelo (tensores SSM y de hiperconexion en Q4_K, atencion en Q6_K, cabeza de salida en Q4_K, expertos compartidos en Q8_0) y ademas baja todos los tensores de expertos enrutados a Q3_K en las 40 capas MoE activas del modelo. El resultado son unos 28 GB distribuidos en dos ficheros GGUF (16,49 GB y 11,52 GB) ejecutables en llama.cpp b12969 o superior, ik_llama.cpp o el motor aidevgen.

Es relevante ahora porque documenta de forma reproducible un limite practico de cuantizacion para MoE: bajar los expertos enrutados a Q3_K produce una divergencia KL de 0,1367 frente al Q4_K_M original, muy por encima del umbral estricto de 0,024 y tambien del presupuesto permisivo de 0,10. Cuenta con 3982 descargas en el Hub y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segunda generacion Qwen4, arquitectura GGUF `qwen4exp`) con tensores SSM (`ssm_beta_alpha`), hiperconexiones (`hc_*`) y bloque MTP/next-token-prediction en el bloque 40 |
| Parametros totales | 56.376.690.560 (pesos completos segun metadatos del Hub); 35B en la denominacion del modelo; A3B indica ~3B activos |
| Parametros activos | ~3B (segun el sufijo A3B del nombre; no se detalla el numero exacto) |
| Longitud de contexto | no disponible (la prueba de calidad se ejecuto con `n_ctx=512`) |
| Tipos de cuantizacion | Mezcla: Q3_K para expertos enrutados (`ffn_gate_exps`, `ffn_up_exps`, `ffn_down_exps`), Q4_K para tensores SSM e hiperconexion y `output.weight`, Q5_K para `token_embd.weight` y bloque 40, Q6_K para `attn_q`/`k`/`v`/`output`, Q8_0 para expertos compartidos (`ffn_*_shexp`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | aidevgen-community-license-1.0 (etiqueta `license: other`) |
| Formato de pesos | GGUF, en dos ficheros (16,49 GB + 11,52 GB); tamano total del repo 28,0 GB |

## Arquitectura y entrenamiento

El modelo subyacente es una red de mezcla de expertos de la familia Qwen4, de 35B en la denominacion de Qwen y ~3B de parametros activos, con 40 capas MoE activas cuya computa solo un subconjunto de expertos por token. El GGUF expone ademas componentes no estrictamente MoE: tensores de attention lineal con estado `ssm_beta_alpha` (referidos en la ficha como "dn_in"), tensores de hiperconexion (`hc_attn_up`, `hc_ffn_up`, `hc_attn_down_inject`, `hc_ffn_down_inject`) y un bloque MTP de prediccion del siguiente token, habitual en las generaciones actuales de Qwen para decodificacion especulativa. El autor indica que el bloque 40 (MTP) se dejo en Q5_K y no se emplea en la prueba de calidad.

No se ofrecen datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO en la informacion disponible. Lo unico documentado es el proceso de cuantizacion y evaluacion: el autor aplica la receta densa de Pomelo y degrada los expertos enrutados a Q3_K. Como referencia de quantizacion concreta, el fichero se compara contra `Qwen4-35B-A3B-UD-Q4_K_M` original del ecosistema.

## Capacidades

- Generacion de texto conversacional en ingles, con pipeline `text-generation`.
- Razonamiento y conversacion multi-turno heredados del modelo base Qwen4-35B-A3B (no se documentan capacidades adicionales del modelo base en la informacion proporcionada).
- Codigo, matematicas y razonamiento complejo: presentes en el modelo base por su naturaleza generalista, aunque la cuantizacion degrada la fidelidad de salida.
- Compatible con el motor aidevgen, que incluye pila de velocidad `AIDEV_*` y decodificacion especulativa MTP en la configuracion recomendada.
- Compatible con endpoints del Hub (tag `endpoints_compatible`) y carga en llama.cpp b12969+ o ik_llama.cpp.
- No se mencionan capacidades de vision, audio, tool calling o uso como agente en la documentacion disponible.

## Casos de uso

- **Investigacion sobre limites de cuantizacion en MoE**: el propio proposito declarado del modelo. Sirve para reproducir la medicion de KLD y comparar la perdida de bajar expertos a Q3_K frente a otras recetas (Mango, Pomelo, Lime). Adecuado porque el autor publica la metodologia completa: 10 chunks, `n_ctx=512`, frente a `UD-Q4_K_M`.
- **Auditoria de pipeline de calidad interno**: un equipo puede usar los datos de KLD (media 0,136695 ± 0,005832; mismo top-token 85,922% ± 0,689%) como caso de calibracion para definir sus propios umbrales de aceptacion y detectar variantes que no deberian pasar a produccion.
- **Estudio de distribucion de cola pesada en cuantizacion**: el archivo presenta KLD mediana de 0,048, percentil 95 de 0,520 y maximo de 5,14, lo que lo convierte en un ejemplo util para analizar por que una mediana baja convive con tokens severamente divergentes.
- **Evaluacion comparativa de motores**: sirve para verificar compatibilidad de una arquitectura con tensores SSM e hiperconexion en llama.cpp b12969+, ik_llama.cpp y el motor aidevgen, comprobando que el mapeo de tensores de `qwen4exp` carga sin errores.
- **Pruebas de descarga y despliegue multi-fichero**: al distribuirse en dos GGUF (16,49 GB + 11,52 GB) en un mismo directorio, permite validar procedimientos de descarga paralela, verificacion de integridad y arranque en Linux y Windows con el motor aidevgen v1.2.4.
- **Referencia negativa en documentacion tecnica**: para equipos que deban justificar por que no baja sus expertos enrutados a 3 bits, la evidencia de que tanto Lime como Citron fallan la puerta KL(≤0,024) por un factor de ~5,7 es un argumento cuantificado.
- **Uso experimental en local con hardware de consumo**: un MoE de ~3B activos con 28 GB de pesos puede ejecutarse en CPU o en GPU de 24 GB con un fichero parcial; no obstante, el propio autor excluye este uso de su recomendacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de evaluacion son los de la puerta de calidad por divergencia KL frente a `Qwen4-35B-A3B-UD-Q4_K_M` (10 chunks, `n_ctx=512`):

| Metrica | Resultado | Umbral exigido | Estado |
|---|---|---|---|
| KLD media | 0,136695 ± 0,005832 | ≤ 0,024 (estricto) / ≤ 0,10 (permisivo) | No superado (×5,7 sobre el estricto) |
| Mismo top-token | 85,922% ± 0,689% | ≥ 93% | No superado |
| PPL(Q) / PPL(base) | 1,020078 ± 0,014029 | no define umbral | informativo |
| KLD mediana | 0,048 | no define umbral | informativo |
| KLD percentil 95 | 0,520 | no define umbral | informativo |
| KLD maxima | 5,14 | no define umbral | cola pesada |

Comparacion con la variante Lime (mismo patron "_e3", pero sobre la receta densa de Mango): KLD 0,1516 y mismo top-token 84,98%. Citron es ligeramente mejor, atribuido a que la receta densa de Pomelo ya era menos destructiva antes de tocar los expertos. El autor indica que no se realizaron pruebas de precision ni mediciones de velocidad para este fichero.

## Requisitos de hardware

- Tamanos: 28 GB de pesos GGUF en dos ficheros (16,49 GB + 11,52 GB); el repo completo ocupa 28,0 GB.
- VRAM estimada para inferencia: aproximadamente 28 GB de pesos mas cache KV y estado de atencion lineal; no cabe completa en GPU de 24 GB (RTX 4090) sin descarga parcial. Con reparto CPU/GPU (`--n-gpu-layers`) o ejecucion integra en CPU es viable.
- GPU recomendadas: no se documentan modelos concretos en la informacion disponible. El autor menciona mejoras de velocidad en tarjetas NVIDIA para el motor aidevgen v1.2.3+ frente a v1.2.2, y publica una variante separada orientada a GPU (Cherry) que no es este fichero.
- CPU: la configuracion recomendada por el autor es una ejecucion en CPU con pila `AIDEV_RANGEKERN`, `AIDEV_HC_FAST`, `AIDEV_FUSED_GATE`, `AIDEV_GDN_STATE_DIRECT`, decodificacion especulativa MTP y perfil `--dld-profile exact_fast` (requiere v1.2.4; en v1.2.3 o anterior debe usarse `exact`).
- Opciones de despliegue: llama.cpp b12969 o nuevo, ik_llama.cpp, motor aidevgen v1.2.4 o superior (launcher para Windows y Linux). No se cita soporte de vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. No se realizo medicion de velocidad para este fichero.

## Comparativa con modelos similares

| Variante | Receta de cuantizacion | KLD media | Mismo top-token | Estado | Licencia y disponibilidad |
|---|---|---|---|---|---|
| Citron (este fichero) | Densa Pomelo + expertos Q3_K | 0,136695 ± 0,005832 | 85,922% | Fallida la puerta de calidad; 28 GB, 2 ficheros | aidevgen-community-license-1.0; publica en el Hub |
| Lime | Densa Mango + expertos Q3_K | 0,1516 | 84,98% | Fallida la puerta de calidad | aidevgen; publica en el Hub |
| Pomelo | Receta densa sin tocar expertos | no disponible | no disponible | Aprobada segun el autor | aidevgen; publica en el Hub |
| Mango | Receta densa orientada a CPU | no disponible | no disponible | Recomendada por el autor para uso diario en CPU | aidevgen; publica en el Hub |
| Qwen4-35B-A3B-UD-Q4_K_M | Cuantizacion Q4_K_M de referencia | 0 (base) | 100% | Referencia de la comparacion | Qwen; disponibilidad no indicada en la informacion |

## Limitaciones y advertencias

- **No recomendado para produccion**: el autor declara explicitamente que la variante falla su puerta de calidad y que no debe usarse en producción.
- **Riesgo elevado de alucinacion y salidas divergentes**: KLD media de 0,1367 y max de 5,14 con cola pesada implican que una minoria de tokens diverge fuertemente respecto al modelo original; el 14,08% de tokens ni siquiera coinciden en el top-1.
- **Solo ingles**: el campo `language` del Hub declara exclusivamente `en`; no hay evaluacion multilingue.
- **Contexto de evaluacion corto**: la unica prueba se hizo con `n_ctx=512`; el comportamiento en ventanas largas no esta verificado.
- **Sin mediciones de velocidad ni de precision**: no hay datos de latencia, throughput ni evaluaciones de accuracy (MMLU, HumanEval, GSM8K u otras) para este fichero.
- **Licencia no estandar**: aidevgen-community-license-1.0 con `license: other`; las condiciones de uso comercial no estan documentadas en la informacion disponible y deben consultarse en el fichero LICENSE del repositorio antes de cualquier uso.
- **Dependencia de version de motor**: los comandos recomendados requieren aidevgen engine v1.2.4 o superior por el perfil `exact_fast`; en v1.2.3 o anterior debe sustituirse por `exact`, y el autor advierte de que el perfil nuevo no fue probado con este fichero concreto.
- **No seleccionado por el launcher**: el lanzador de aidevgen no elige Citron automaticamente; requiere el comando avanzado.
- **Sesgos**: no se documenta ninguna evaluacion de sesgos; los sesgos del modelo base no se han caracterizado en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidevgen/Citron-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pomelo (receta densa reutilizada): https://huggingface.co/aidevgen/Pomelo-Qwen4-35B-A3B-GGUF
- Lime (variante "_e3" sobre receta Mango): https://huggingface.co/aidevgen/Lime-Qwen4-35B-A3B-GGUF
- Mango (CPU, uso diario): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Cherry (GPU): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Durian (uncensored): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Kiwi (1-bit): https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Ternberry (ternario): https://huggingface.co/aidevgen/Ternberry-Qwen4-35B-A3B-Ternary-GGUF
- Motor aidevgen (ultima release): https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Sitio del autor: https://aidevgen.org
