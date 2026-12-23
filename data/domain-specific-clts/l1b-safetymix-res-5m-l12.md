# domain-specific-clts/l1b-safetymix-res-5m-l12

## Resumen

`l1b-safetymix-res-5m-l12` es un cross-layer transcoder (CLT) residual entrenado sobre el modelo base `meta-llama/Llama-3.2-1B` por el autor `domain-specific-clts`. No es un modelo generativo al uso: es una herramienta de interpretabilidad mecanicista que aproxima el comportamiento interno de Llama-3.2-1B mediante features dispersas por capa, y que se puede "empalmar" (splice) en el modelo original para analizar atribuciones y grafos de circuitos.

Se construye como extensión de `mntss/clt-llama-3.2-1b-524k`: se congelan las 32.768 features por capa del CLT base y se entrenan 1.024 features nuevas por capa (33.792 en total por capa, 16 capas) sobre el dominio **safetymix**, un mix de datos de seguridad (wildjailbreak, wildguardmix, PKU-SafeRLHF) combinado con texto educativo y conversacional. El entrenamiento consume 4.997.120 tokens en una época con coeficiente de sparsity L0 = 12.

Su relevancia radica en que permite estudiar cómo se representan y procesan conceptos relacionados con seguridad y jailbreaks dentro de Llama-3.2-1B, con métricas de fidelidad de sustitución (KL, top-1, explained variance) y de grafos de atribución que mejoran claramente sobre el CLT base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-layer transcoder (CLT) residual sobre Llama-3.2-1B; 16 capas x 33.792 features (32.768 base congeladas + 1.024 nuevas por capa); activación JumpReLU; decoders cross-layer; lee `hook_resid_mid` y escribe `hook_mlp_out` |
| Parametros totales | no disponible (repo de 21,0 GB en bfloat16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenado con ventanas de 64 tokens) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | formato circuit-tracer (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un CLT residual: parte del CLT base `mntss/clt-llama-3.2-1b-524k`, lo congela y añade 1.024 features nuevas por capa con decoders inicializados a cero. Los parámetros entrenables son `add_W_enc`, `add_b_enc`, `add_log_threshold` y `add_W_dec`. Las features 0-32.767 mantienen los pesos del CLT base sin modificar; las features 32.768-33.791 son las nuevas entrenadas sobre el dominio safetymix. La activación es JumpReLU y los decoders son cross-layer, leyendo la activación residual intermedia (`hook_resid_mid`) y escribiendo en la salida del MLP (`hook_mlp_out`).

El entrenamiento se realizó con el trainer CLT-Forge en ventanas de 64 tokens, durante una época sobre 4.997.120 tokens, con learning rate 0,0002 y coeficiente de sparsity L0 = 12. La mezcla de datos por cuota de tokens fue: wildjailbreak 31,8 %, wildguardmix 25,4 %, PKU-SafeRLHF 19,0 %, fineweb-edu 15,0 %, lmsys-chat-1m 5,9 % y WildChat-1M 2,9 %, tomando una muestra aleatoria de documentos completos.

## Capacidades

- Aproximación dispersa del comportamiento interno de Llama-3.2-1B mediante features interpretables por capa.
- Extracción de grafos de atribución (attribution graphs) sobre prompts para analizar circuitos y caminos de información.
- Sustitución (replacement) del modelo original: permite evaluar fidelidad de la aproximación comparando distribuciones de siguiente token con el CLT empalmado.
- Análisis específico de conceptos de seguridad y jailbreak gracias al entrenamiento sobre safetymix.
- Integración con la librería `circuit-tracer` mediante `ReplacementModel.from_pretrained`.
- No es un modelo de chat ni de generación autónoma: no soporta tool calling, agentes ni capacidades multilingües propias más allá de las heredadas del modelo base subyacente.

## Casos de uso

- Investigación de interpretabilidad mecanicista: usar el CLT para descomponer activaciones de Llama-3.2-1B en features dispersas y estudiar qué features se activan ante prompts concretos.
- Análisis de seguridad y jailbreaks: al estar entrenado sobre wildjailbreak, wildguardmix y PKU-SafeRLHF, permite localizar features asociadas a intentos de elusión de salvaguardas y comparar su comportamiento frente al CLT base.
- Construcción de grafos de atribución: generar grafos sobre conjuntos de prompts (el autor evalúa con 200 prompts) para trazar qué features contribuyen a una predicción y auditar circuitos internos.
- Evaluación de fidelidad de transcoders: comparar KL, top-1 y explained variance entre el CLT base y el residual para decidir qué variante usar en experimentos de sustitución.
- Auditoría de modelos antes de despliegue: emplear el CLT para inspeccionar representaciones internas relacionadas con contenido sensible en Llama-3.2-1B sin necesidad de acceso a los pesos completos del modelo original más allá de la inferencia.
- Docencia y reproducción de experimentos: el pipeline (CLT-Forge, ventanas de 64 tokens, L0 = 12) está documentado y permite reproducir el entrenamiento residual sobre otros dominios.
- Depuración de comportamiento del modelo base: identificar features responsables de respuestas indeseadas y correlacionarlas con capas concretas gracias a la estructura de 16 capas x 33.792 features.

## Benchmarks y rendimiento

Evaluación sobre `safetymix/val` (2.048 documentos reservados). "Baseline" es el CLT base `mntss/clt-llama-3.2-1b-524k`. L0 se suma sobre capas; EV es varianza explicada; KL y top-1 comparan la distribución de siguiente token con el CLT empalmado; las puntuaciones de grafo provienen de grafos de atribución de 200 prompts.

| CLT | L0 sum | EV mean ↑ | KL ↓ | top-1 ↑ | output repl. score ↑ | graph repl. score ↑ | paired diff vs baseline | graph compl. ↑ |
|---|---|---|---|---|---|---|---|---|
| baseline | 294 | 0,6905 | 2,0887 | 0,3666 | 0,8281 | 0,7122 | - | 0,9125 |
| SSR5 | 302 | 0,7115 | 1,8852 | 0,3937 | 0,8391 | 0,7632 | +0,0510 ± 0,0019 (199 / 200 ahead) | 0,9297 |

El modelo residual SSR5 mejora al baseline en todas las métricas reportadas: EV media (+0,0210), KL (−0,2035), top-1 (+0,0271), output replacement score (+0,0110), graph replacement score (+0,0510) y graph completeness (+0,0172), con una diferencia emparejada positiva en 199 de 200 prompts.

## Requisitos de hardware

- El repositorio ocupa 21,0 GB en bfloat16, por lo que la carga completa requiere al menos ~21 GB de VRAM o memoria unificada; no se dispone de datos de cuantización para reducir este requisito.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de gama alta con 24 GB o más (RTX 3090, RTX 4090) si se consigue cargar en memoria unificada o mediante offload; no hay confirmación en la información disponible de que quepa íntegro en una consumer de 24 GB.
- El modelo base subyacente (`meta-llama/Llama-3.2-1B`) también debe cargarse para la sustitución, lo que añade ~2-3 GB adicionales en bfloat16.
- Opciones de despliegue: la librería `circuit-tracer` (`ReplacementModel.from_pretrained`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y por el tipo de artefacto (transcoder, no modelo generativo) no son aplicables directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Features por capa | Capas | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `domain-specific-clts/l1b-safetymix-res-5m-l12` (SSR5) | CLT residual sobre Llama-3.2-1B | 33.792 (32.768 base + 1.024 nuevas) | 16 | 4.997.120 tokens, dominio safetymix, L0 = 12 | no disponible | Hugging Face, 0 descargas, 0 likes |
| `mntss/clt-llama-3.2-1b-524k` (baseline) | CLT sobre Llama-3.2-1B | 32.768 | 16 | no disponible en esta ficha | no disponible | Hugging Face |
| `meta-llama/Llama-3.2-1B` | Modelo generativo transformer | no aplica | no disponible | no disponible en esta ficha | Llama 3.2 Community License (según el modelo base referenciado) | Hugging Face |

El CLT residual SSR5 se diferencia del baseline en las 1.024 features adicionales por capa y en las métricas de sustitución y grafos, que son superiores en la evaluación sobre safetymix/val. Frente al modelo generativo Llama-3.2-1B no son comparables en tarea: uno es una herramienta de interpretabilidad y el otro un modelo de lenguaje.

## Limitaciones y advertencias

- Licencia no disponible en la información proporcionada: no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base `meta-llama/Llama-3.2-1B` y del CLT base antes de cualquier uso en producción.
- El CLT es una aproximación del modelo original: aunque las métricas de sustitución son buenas (KL 1,8852, top-1 0,3937), no reproduce exactamente la distribución del modelo base y puede introducir sesgos en los análisis.
- El entrenamiento se limita a 4.997.120 tokens y una época sobre un dominio concreto (safetymix); las features nuevas pueden estar sesgadas hacia ese dominio y no generalizar a otros tipos de contenido.
- Las ventanas de entrenamiento son de 64 tokens, lo que puede limitar la fidelidad en contextos largos.
- No se reportan datos de sesgos, alucinación ni comportamiento multilingüe; el modelo no genera texto de forma autónoma, por lo que estas limitaciones aplican al modelo base subyacente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La fecha de creación (2026-12-23) y el tamaño del repo (21,0 GB) deben tenerse en cuenta al planificar el almacenamiento y la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/domain-specific-clts/l1b-safetymix-res-5m-l12
- CLT base: https://huggingface.co/mntss/clt-llama-3.2-1b-524k
- Modelo base subyacente: https://huggingface.co/meta-llama/Llama-3.2-1B
- Librería circuit-tracer: no disponible en la información proporcionada (referenciada como `circuit_tracer` en el código de uso)
