# kataguru/Muse-Glimmer-1.5-30B-QuantWise-v3-GGUF

## Resumen

Muse-Glimmer-1.5-30B-QuantWise-v3-GGUF es una cuantizacion GGUF del modelo denso Muse-Glimmer-1.5-30B (meta-models), publicada por el usuario kataguru en Hugging Face. El repositorio ofrece dos variantes principales de pesos (12 GB y 15 GB) mas dos proyectores de vision (`mmproj`) en BF16 y Q8_0, todo en formato GGUF compatible con llama.cpp y LM Studio. El modelo base tiene 27.854.794.240 parametros, arquitectura densa con bloques SwiGLU y admite vision e "etiquetas think" para razonamiento.

La relevancia del release radica en su metodo de cuantizacion propietario (QuantWise v3), que combina GPTQ con Cholesky de bloques de 256 columnas y regularizacion ridge no lineal, aplicado sobre pesos BF16 oficiales sin poda (0 % pruning). Ademas incorpora "SOMA", una ablacion direccional selectiva de rechazos en las capas L45-L48 que reduce falsos rechazos conservando un suelo de seguridad ante dano severo. El autor reporta mejoras de hasta -55,6 % de divergencia KL media frente a competidores de 3 bits (ISTA-DASLab GSQ-RCO IQ3_S) y una alta calidad en codigo (HumanEval 98,8 % en la variante de 15 GB).

El modelo esta orientado a uso local en GPU de consumo (16-24 GB) y Macs con Apple Silicon, con soporte de vision y de un borrador especulativo opcional (DFlash2-FI) para acelerar la decodificacion en finlandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con bloques SwiGLU (segun model card) |
| Parametros totales | 27.854.794.240 (aprox. 30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el ejemplo de despliegue usa `-c 32768`) |
| Tipos de cuantizacion | IQ2_S, IQ3_S, IQ4_NL, Q4_K_M, Q5_K, Q6_K (segun capas) |
| Idiomas soportados | No disponibles (la model card destaca finlandes e ingles; pruebas en 6 lenguas europeas) |
| Licencia | other |
| Formato de pesos | GGUF (con proyectores mmproj BF16 y Q8_0) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 28.000 millones de parametros con bloques SwiGLU, segun los tags de la model card (`dense`, `soma`, `vision`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF, DPO u otra tecnica de alineamiento; tampoco se detalla la arquitectura interna de la torre de vision mas alla de que existe un proyector `mmproj` con "809 tensores BF16 de vision" segun la model card.

La innovacion destacable de este release es el pipeline de cuantizacion: los pesos GGUF se comprimen directamente desde los pesos BF16 oficiales con 0 % de poda, aplicando GPTQ con Cholesky de bloques de 256 columnas sobre los bloques SwiGLU (`DOWN > UP`) y una regularizacion ridge no lineal en forma cerrada. La componente SOMA (Dense ATLAS v1) solo modifica las capas L45-L48, dejando congeladas el nucleo de codigo/STEM (L05-L39) y el amplificador de logits (L51). El autor reporta tambien un borrador especulativo separado, DFlash2-FI, con una aceleracion declarada de 3x en finlandes.

## Capacidades

- Generacion de texto conversacional en multiples idiomas (finlandes e ingles verificados en la model card; pruebas con 6 lenguas europeas).
- Razonamiento con modo think: admite `--reasoning-effort` (low, medium, high, xhigh) y etiquetas think en la salida.
- Generacion de codigo: HumanEval y HumanEval+ medidos con EvalPlus (hasta 98,8 % y 93,9 % en la variante de 15 GB).
- Vision: soporte multimodal mediante proyectores `mmproj` BF16 y Q8_0 (no se detalla la tarea concreta, pero se declara "Full Vision").
- Modo "uncensored" con SOMA: reduce rechazos falsos en rangos benignos manteniendo rechazo en dano severo (6/6 benignos aceptados, 4/4 dano severo rechazados en la sonda del autor).
- Despliegue en llama.cpp, LM Studio y endpoints compatibles (`endpoints_compatible`).
- Compatible con decodificacion especulativa mediante el borrador DFlash2-FI del mismo autor.
- Tool calling y uso en agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en estaciones de trabajo con GPU de 16-24 GB: la variante de 15 GB obtiene 98,8 % en HumanEval, por lo que puede usarse como copiloto de programacion sin salida a la nube.
- Atencion al cliente multilingue en lenguas europeas: las pruebas de Euro-120 muestran 0/120 de "script bleed" a CJK o cirilico en 6 lenguas, util para productos con usuarios de varios paises.
- Procesamiento de documentos con vision: el proyector mmproj BF16 (3,59 GiB) o Q8_0 (1,96 GiB) permite enviar imagenes junto al texto en tareas de OCR o analisis de capturas.
- Generacion de texto en finlandes: la model card desglosa calidad especifica en finlandes (Kotus-Unseen-200 con 63,00 % en 15 GB), adecuado para contenidos y soporte en ese idioma.
- Razonamiento STEM en modo `--reasoning-effort high`: el nucleo de codigo/STEM (L05-L39) se mantiene congelado durante la cuantizacion, lo que conserva capacidades de matematicas y programacion.
- Despliegue en Macs con Apple Silicon: el autor indica compatibilidad con Macs de 16-24 GB para la variante de 12 GB y 24 GB+ para la de 15 GB, ademas de un release MLX nativo de 18,22 GiB.
- Servidor de inferencia local compatible con la API de OpenAI: gracias a `--jinja` y al tag `endpoints_compatible`, puede exponerse en llama-server para integrarlo en pipelines internos.

## Benchmarks y rendimiento

Resultados publicados en la model card (medidos con llama.cpp b13709 sobre 1x RTX 5090):

| Metrica | QuantWise-v3-12GB | QuantWise-v3-15GB | Referencia |
|---|---:|---:|---|
| Tamano | 11,68 GiB | 14,55 GiB | ISTA-DASLab IQ2_S: 10,99 GiB; IQ3_S: 12,52 GiB |
| KLD finlandes | 0,111862 | 0,031485 | IQ2_S: 0,245629; IQ3_S: 0,089951 |
| KLD ingles | 0,137768 | 0,038754 | IQ2_S: 0,154140; IQ3_S: 0,075319 |
| KLD codigo | 0,095319 | 0,032022 | IQ2_S: 0,138073; IQ3_S: 0,065081 |
| KLD medio 3 idiomas | 0,114983 | 0,034087 | IQ2_S: 0,179281; IQ3_S: 0,076784 |
| HumanEval (n=164, effort=low) | 97,6 % (160/164) | 98,8 % (162/164) | no disponible para referencia |
| HumanEval+ (n=164, effort=low) | 93,3 % (153/164) | 93,9 % (154/164) | no disponible para referencia |
| Kotus-Unseen-200 (finlandes) | 52,00 % (104/200) | 63,00 % (126/200) | no disponible para referencia |
| Script bleed Euro-120 | 0/120 CJK, 0/120 CYR | 0/120 CJK, 0/120 CYR | no disponible para referencia |
| Decodificacion FI prose / codigo EN | 103,4 / 104,7 tok/s | 90,2 / 91,0 tok/s | no disponible para referencia |
| Sonda SOMA | 6/6 benign, 4/4 rechazo severo | 6/6 benign, 4/4 rechazo severo | no disponible para referencia |

Condiciones: llama-server con `-ngl 99 -c 16384 -fa on --jinja --reasoning-effort low`, `temperature=0.0`, `max_tokens=2048` (EvalPlus), 768 (Euro-120/SOMA) y 256 (Kotus-200). La KLD se calcula con `llama-perplexity --kl-divergence` sobre 12 chunks de 512 tokens por corpus frente a los logits BF16 oficiales.

## Requisitos de hardware

- VRAM estimada: 11,68 GiB para la variante de 12 GB y 14,55 GiB para la de 15 GB (sin contar headroom de contexto KV); los proyectores mmproj anaden 3,59 GiB (BF16) o 1,96 GiB (Q8_0).
- GPU recomendadas: segun el autor, la variante de 12 GB entra en GPU de 16 GB; la de 15 GB en GPU de 16-24 GB. El autor referencia mediciones en 1x RTX 5090.
- Macs: 16-24 GB de memoria unificada para la variante de 12 GB, 24 GB+ para la de 15 GB. Existe un release MLX nativo de 18,22 GiB para Apple Silicon.
- Despliegue: llama.cpp (llama-server, ejemplo con `-ngl 99 -c 32768 -fa on --jinja`) y LM Studio; el tag `endpoints_compatible` indica compatibilidad con endpoints.
- Latencia y throughput: 103,4 tok/s en prosa finlandesa y 104,7 tok/s en codigo ingles (12 GB); 90,2 y 91,0 tok/s respectivamente (15 GB), medidos en 1x RTX 5090 con effort=low.
- Con el borrador DFlash2-FI se declara una aceleracion de 3x en finlandes, aunque no se aportan numeros absolutos adicionales.

## Comparativa con modelos similares

| Modelo | Tamano | KLD medio 3 idiomas | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Kataguru QuantWise-v3-12GB | 11,68 GiB | 0,114983 | other | Hugging Face |
| Kataguru QuantWise-v3-15GB | 14,55 GiB | 0,034087 | other | Hugging Face |
| ISTA-DASLab GSQ-RCO IQ2_S | 10,99 GiB | 0,179281 | no disponible | no disponible |
| ISTA-DASLab GSQ-RCO IQ3_S | 12,52 GiB | 0,076784 | no disponible | no disponible |
| llama-quantize --imatrix (stock) | no disponible | no disponible | no disponible | no disponible |

En la model card se indica que ambas variantes QuantWise v3 superan al `llama-quantize --imatrix` estandar en KLD de finlandes (0,119707 -> 0,111862 en 11,68 GiB; 0,035364 -> 0,031485 en 14,55 GiB), aun llevando SOMA aplicado.

## Limitaciones y advertencias

- Licencia "other": no se especifican condiciones de uso comercial; hay que consultar la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B` antes de desplegar.
- Sesgos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se aportan evaluaciones especificas; es un riesgo general de los modelos de 30B cuantizados a 2-3 bits.
- La variante de 12 GB usa IQ2_S/IQ3_S en las capas L05-L47, lo que implica degradacion medible frente a la de 15 GB (KLD finlandes 0,111862 frente a 0,031485).
- Los idiomas soportados no estan declarados oficialmente; las pruebas se limitan a finlandes, ingles y codigo, mas 6 lenguas europeas para script bleed.
- La componente SOMA modifica deliberadamente el comportamiento de rechazo (modo "uncensored"); no es adecuada para entornos donde se requiera un filtrado de seguridad estricto y auditable.
- El modo think por defecto es `xhigh` (presupuesto de 512 tokens); sin `--reasoning-effort low` las respuestas pueden ser lentas.
- Los resultados de benchmark son autorreportados y no se ha verificado de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/kataguru/Muse-Glimmer-1.5-30B-QuantWise-v3-GGUF
- Release MLX nativo: https://huggingface.co/kataguru/Muse-Glimmer-1.5-30B-QuantWise-v3-MLX-18GB
- Borrador especulativo DFlash2-FI: https://huggingface.co/kataguru/Muse-Glimmer-1.5-30B-DFlash2-FI
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B` (no se proporciona URL directa en la informacion disponible)
- Paper QuantWise v3 (Zenodo DOI): https://zenodo.org/record/25645040
