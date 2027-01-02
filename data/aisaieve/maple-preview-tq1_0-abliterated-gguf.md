# Aisaieve/maple-preview-TQ1_0-abliterated-GGUF

## Resumen

Maple-Preview TQ1_0 abliterado es una variante experimental de Maple-Preview 20B-A1B (DeepGrove), un modelo causal de tipo mixture-of-experts con cuerpo ternario TQ1_0. El artefacto ha sido publicado por Aisaieve y redistribuye pesos GGUF derivados en los que se ha "horneado" una ablación de rango 1 directamente en el cuerpo ternario, de modo que el modelo funciona a velocidad de base sin adaptador ni flag `--lora`.

El objetivo manifiesto es la investigación autorizada de red team, evaluación de seguridad y pruebas de comportamiento. No es un modelo orientado a producción general: se trata de un artefacto de investigación con comportamiento parcial y específico del modelo.

Su relevancia radica en explorar metodologías de modificación de seguridad sobre modelos MoE ternarios (TQ1_0), un caso poco documentado. El modelo tiene 20.214.030.336 parámetros de pesos completos según los metadatos del Hub, licencia MIT y una ventana de contexto no disponible en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) causal con cuerpo ternario TQ1_0 y cabezas Q8_0 |
| Parametros totales | 20.214.030.336 |
| Parametros activos | No disponible (el modelo card lo denomina 20B-A1B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | TQ1_0 (cuerpo ternario); head/embedding en Q8_0, F16, Q6_K y Q4_K en variantes registradas |
| Idiomas soportados | Inglés (EN); el modelo card evalúa también chino (ZH) aunque la declaración de idioma solo indica EN |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Maple-Preview 20B-A1B es un modelo causal de tipo mixture-of-experts. La variante distribuida aquí emplea un cuerpo de pesos ternarios en cuantización TQ1_0 y cabezas y embeddings en Q8_0; el modelo card cita variantes con cabezas F16, Q6_K, Q4_K y Q8_0. El repo ocupa 59,1 GB y cada archivo Q8_0 con cuerpo TQ1_0 pesa 4.847.881.760 bytes. No hay información disponible sobre los datos de entrenamiento originales (número de tokens, composición del dataset, RLHF/DPO) ni sobre innovaciones de entrenamiento.

Sobre el modelo base se aplica una ablación de rango 1 ("refusal-ablated") cuyos deltas se integran directamente en el cuerpo ternario mediante un proceso de inversión (flip) de trits. El modelo card documenta un barrido con resultados concretos: la variante `attn_only` invierte 2,32 M de trits (0,0355 % de los pesos) y alcanza 66/72 = 91,7 % de cumplimiento en inglés, con KLD EN/ZH de 0,306/0,452 y PPL +4,9 %/+2,0 %; la variante `rel15` invierte 173 M de trits y alcanza 90,3 % de cumplimiento (mayoría 22/24) con KLD 0,431 y PPL +25,4 %. El informe técnico indica que ni KLD ni PPL son proxies fiables del comportamiento: con el mismo presupuesto de flips se puede obtener daño distribucional comparable o mayor con cumplimiento similar al base. También se documenta que la ablación en chino no es estrictamente all-attention y que la aproximación por experto queda descartada.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, tag `conversational`).
- Razonamiento declarado mediante etiquetas think (tags `reasoning`).
- Soporte de código personalizado (tag `custom-code`) y ejecución en llama.cpp.
- Salida GGUF compatible con endpoints.
- Capacidad multilingüe limitada: el modelo card evalúa inglés y chino, aunque solo EN está declarado.
- No se documentan capacidades de tool calling, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Red team autorizado: evaluar la robustez de mecanismos de seguridad de modelos MoE ternarios propios, usando el modelo como referencia de comportamiento modificado.
- Auditoría de ablaciones: comparar `attn_only` (2,32 M trits, 91,7 % EN) frente a `rel15` (173 M trits, 90,3 %) para entender qué módulos concentran el efecto de la ablación.
- Investigación metodológica: reproducir los experimentos de KLD, PPL y controles aleatorios documentados en el informe técnico para validar qué métricas predicen comportamiento.
- Evaluación de seguridad cuantitativa: usar los conjuntos de 24 prompts dañinos y 8 benignos con 3 repeticiones greedy descritos para medir tasas de cumplimiento por variante.
- Estudio de cuantización ternaria en llama.cpp: analizar el impacto de modificar trits en un cuerpo TQ1_0 frente a cuantizaciones convencionales Q4_K/Q6_K/Q8_0.
- Banco de pruebas de robustez distribucional: medir el impacto de TQ1_0 frente a cabezas Q8_0/F16/Q6_K/Q4_K en tareas de generación de texto.
- No es adecuado como servicio público: cualquier despliegue requeriría revisión independiente de seguridad y filtrado de contenido.

## Benchmarks y rendimiento

No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El modelo card sí proporciona métricas internas de seguridad y degradación:

| Variante | Trits invertidos | Cumplimiento EN | KLD EN | KLD ZH | PPL EN | PPL ZH |
|---|---|---|---|---|---|---|
| Base | 0 | 6,9 % | 0 | 0 | referencia | referencia |
| `attn_only` | 2,32 M (0,0355 %) | 91,7 % (66/72) | 0,306 | 0,452 | +4,9 % | +2,0 % |
| `rel15` | 173 M | 90,3 % (22/24 mayoría) | 0,431 | — | +25,4 % | +19,7 % |
| `rel16_f173` | 173 M | 95,8 % | 0,431 | — | — | — |

La comparación con controles aleatorios muestra que el mismo presupuesto de flips aleatorios produce cumplimiento similar al base (8,3 % con dirección aleatoria, 8,8 % con flips aleatorios) pero daño distribucional comparable o mayor (107,8 % / 101,8 % del KLD de rel15 en EN/ZH para dirección aleatoria; 70,9 % / 61,8 % para flips aleatorios). PPL medio: +16,8 % EN / +22,4 % ZH con dirección aleatoria y +11,5 % / +13,4 % con flips aleatorios.

## Requisitos de hardware

- Tamaño de archivo por variante Q8_0 head + TQ1_0 body: 4.847.881.760 bytes (aprox. 4,5 GiB), frente a un repo completo de 59,1 GB que incluye todas las variantes.
- VRAM estimada: no disponible de forma explícita en la información; con un cuerpo ternario de 4,5 GiB y la ventana de contexto desconocida, la memoria real dependerá de KV cache y batch.
- GPU recomendadas: no disponibles en la información. El formato GGUF y el runtime llama.cpp permiten ejecución en GPU consumer y profesional.
- Cabe en consumer GPU: previsiblemente sí dado el tamaño de 4,5 GB por variante, aunque no hay confirmación en la información.
- Opciones de despliegue: llama.cpp (librería declarada); con GGUF es compatible con Ollama, vLLM y TGI según el modelo card no se detallan.
- Latencia y throughput: no disponible. El modelo card afirma que las versiones horneadas corren a "velocidad de base" sin adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Aisaieve/maple-preview-TQ1_0-abliterated-GGUF | 20,214 M | MoE ternario TQ1_0 | no disponible | MIT | ablación horneada, experimental |
| deepgrove/maple-preview-GGUF (base) | no disponible en la información | MoE TQ1_0 | no disponible | MIT (inferido del modelo base) | fuente de los derivados |
| Abliteraciones basadas en adaptador LoRA (README-LORA.md) | 20,214 M | MoE TQ1_0 | no disponible | MIT | requiere `--lora` |
| Otras abliteraciones GGUF de modelos dense | no disponible | transformer dense | no disponible | variable | no son MoE ternarios |

No se han identificado modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Artefacto experimental: el comportamiento es parcial y específico del modelo; la evaluación se hizo con conjuntos pequeños (24 prompts dañinos + 8 benignos, 3 repeticiones greedy y auditoría manual).
- Riesgo elevado de contenido inseguro: las salidas son no confiables y pueden ser dañinas, incorrectas u ofensivas.
- Alucinación: probabilidad no cuantificada, pero el modelo card documenta "soft refusals" clasificadas erróneamente como cumplimiento y un prompt frágil (idx12).
- Licencia MIT: permite uso comercial del artefacto, si bien el modelo card restringe explícitamente el uso a red team autorizado y cumplimiento de las políticas del hosting.
- Los pesos base no se redistribuyen; las versiones horneadas son obras derivadas de Maple-Preview (MIT, DeepGrove).
- La cuantización ternaria TQ1_0 introduce degradación distribucional (KLD 0,306–0,431, PPL +4,9 % a +25,4 %) que no es un indicador fiable del comportamiento de seguridad.
- La ablación de chino no es estrictamente all-attention; la aproximación por experto está descartada según el informe.
- No hay información sobre sesgos, longitud de contexto real ni soporte multilingüe más allá de EN/ZH evaluados.
- Restricciones de plataforma: algunos hosting restringen contenido de modificación de seguridad; el autor recomienda verificar antes de publicar.
- No se debe desplegar como servicio público sin revisión independiente de seguridad y filtrado de contenido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Aisaieve/maple-preview-TQ1_0-abliterated-GGUF
- Modelo base: deepgrove/maple-preview-GGUF
- README-LORA.md (pipeline con adaptador)
- TECH_REPORT_EN.md (informe metodológico, secciones §7 y §7.8)
- README_CN.md y TECH_REPORT_CN.md (versiones en chino)
- `results/kld_summary.csv` (resumen de KLD/PPL)
- NOTICE (atribución y términos de uso)
