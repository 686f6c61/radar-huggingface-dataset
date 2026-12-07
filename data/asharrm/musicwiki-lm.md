# asharrm/musicwiki-lm

## Resumen

MusicWiki-LM 33M es un modelo de lenguaje de 33,3 millones de parámetros entrenado desde cero por el desarrollador independiente asharrm sobre 375.000 artículos de Wikipedia en inglés dedicados a la música (artistas, grupos, álbumes, canciones y géneros). Se trata de un experimento de investigación y afición cuyo interés principal no es su calidad como generador de texto, sino la demostración de que es posible entrenar un transformer completo en hardware no convencional: una APU de PlayStation 5 (AMD Oberon, gfx1013) con 16 GB de memoria compartida y una pila ROCm/PyTorch portada a mano.

El modelo sigue una arquitectura Llama clásica (RMSNorm, RoPE, SwiGLU y embeddings atados), con 8 capas, anchura 512, 4 cabezas de atención y una ventana de contexto de 1024 tokens. Usa un tokenizador BPE a nivel de byte de 16.384 tokens entrenado específicamente sobre el corpus musical. El entrenamiento totalizó 665 millones de tokens en dos rondas y alcanzó una pérdida final en validación de 2,810 (perplejidad 16,6).

Es relevante ahora como caso de estudio de entrenamiento de bajo presupuesto y como ejemplo de modelo de dominio muy estrecho: escribe artículos con formato de Wikipedia musical e infoboxes, pero no debe usarse como fuente factual, ya que inventa datos con seguridad. Su licencia CC BY-SA 4.0 deriva directamente de la licencia del corpus de Wikipedia del que se alimentó.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`): RMSNorm, RoPE, SwiGLU, embeddings atados |
| Parametros totales | 33.300.992 (8,4 M en embeddings, atados) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (el autor solo documenta entrenamiento e inferencia en fp32) |
| Idiomas soportados | inglés |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estilo Llama con 8 capas, dimensión de modelo 512, 4 cabezas de atención de dimensión 128 y FFN de 1344. Los embeddings de entrada y salida están atados, lo que explica que 8,4 M de los 33,3 M de parámetros correspondan a la matriz de vocabulario. El tokenizador es un BPE a nivel de byte de 16.384 tokens entrenado sobre el propio corpus, en lugar de reutilizar uno preexistente.

El corpus procede del dump de Wikipedia en inglés del 8 de octubre de 2026, filtrado mediante Wikidata a artículos musicales: 375.000 artículos tras limpiar el marcado y conservar las infoboxes como líneas `clave: valor`. Suma 272 M de tokens de entrenamiento, con un 0,5 % de artículos reservados por hash de título (1,38 M de tokens) para validación. El entrenamiento se hizo en fp32 (las rutas fp16/bf16 resultaban unas 7 veces más lentas en esa GPU) con AdamW (β 0,9/0,95, weight decay 0,1, clipping 1,0) y un schedule warmup-stable-decay ejecutado dos veces: una primera ronda de 4.658 pasos y una segunda que reanudó desde el checkpoint final hasta los 10.150 pasos, con 65.536 tokens por paso. El rendimiento fue de unos 13.800 tokens/s, con una temperatura máxima de die en 91 °C. No se documenta RLHF, DPO ni ajuste por instrucciones: es un modelo base de continuación de texto.

## Capacidades

- Generación de texto en inglés con formato de artículo de Wikipedia musical: título en `# Titulo`, líneas de infobox (`kind:`, `artist:`, `genre:`, `label:`, `origin:`, `released:`...) y prosa posterior.
- Continuación de documentos a partir de un encabezado parcial, que es el modo de uso previsto.
- Recuerdo parcial de hechos sobre artistas vistos en entrenamiento (aciertos exactos del 19,8 % en artículos vistos y 17,1 % en no vistos, frente a una línea base del 6,8 % y 8,3 % respectivamente).
- Inferencia contextual limitada: parte de los aciertos en artículos no vistos provienen de deducir, por ejemplo, el género de un álbum a partir de su artista.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento (no hay etiquetas think).
- No tiene capacidades multimodales (ni visión ni audio).
- Multilingüismo: únicamente inglés.

## Casos de uso

- Generación de datos sintéticos de estilo Wikipedia musical para pruebas: útil para poblar entornos de desarrollo o tests de pipelines de extracción de infoboxes con texto con el formato exacto esperado, sin depender de datos reales.
- Prototipado de sistemas de extracción de entidades: al producir líneas `clave: valor` consistentes, sirve para validar parsers de infoboxes y esquemas de metadatos musicales antes de conectarlos a fuentes reales.
- Demostración educativa de entrenamiento desde cero: el modelo y su curva de pérdida documentada permiten ilustrar en un curso o taller el ciclo completo (tokenizador, corpus, schedule, evaluación en held-out) con un coste de hardware mínimo.
- Investigación sobre modelos de dominio estrecho: como referencia para estudiar cómo se comporta un modelo pequeño cuando el corpus es homogéneo y de formato muy regular, y para comparar curvas de pérdida entre rondas de entrenamiento.
- Pruebas de despliegue en hardware modesto: con 33 M de parámetros y pesos en fp32 de aproximadamente 133 MB, es adecuado para validar integraciones con transformers, text-generation-inference o endpoints compatibles en máquinas sin GPU dedicada.
- Generación de texto creativo de temática musical con fines lúdicos: el modelo produce biografías y fichas de álbumes inventados con estilo verosímil, aprovechable en juegos o ejercicios de escritura donde la veracidad no es un requisito.
- Benchmark de portabilidad de ROCm: sirve como carga de trabajo reproducible para probar pilas ROCm/PyTorch en GPUs no soportadas oficialmente, como la APU de PS5.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Los únicos datos son pérdida en validación y una prueba propia de recuerdo factual.

| Metrica | Ronda 2 (final) | Ronda 1 | Baseline |
|---|---|---|---|
| Pérdida en held-out | 2,810 | 2,912 | no aplica |
| Perplejidad en held-out | 16,6 | 18,4 | no aplica |
| Recuerdo exacto, artículos vistos (400) | 19,8 % | 19,0 % | 6,8 % |
| Recuerdo exacto, artículos no vistos (217) | 17,1 % | 11,5 % | 8,3 % |

Desglose por campo en held-out: artist 9/40, genre 24/86, label 3/73, origin 1/18. En artículos vistos: artist 32/112, genre 37/132, label 8/135, origin 2/21.

Evolución de la pérdida de validación durante el entrenamiento:

| Paso | Tokens | Pérdida | Perplejidad |
|---|---|---|---|
| 250 | 16 M | 4,548 | 94,4 |
| 1250 | 82 M | 3,357 | 28,7 |
| 2250 | 147 M | 3,189 | 24,3 |
| 3250 | 213 M | 3,108 | 22,4 |
| 4000 | 262 M | 3,017 | 20,4 |
| 4658 | 305 M | 2,912 | 18,4 |
| 5750 | 377 M | 3,029 | 20,7 |
| 7750 | 508 M | 2,985 | 19,8 |
| 9750 | 639 M | 2,839 | 17,1 |
| 10150 | 665 M | 2,810 | 16,6 |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 133 MB en fp32 (33,3 M de parámetros × 4 bytes), más el espacio de activaciones y caché KV, que con contexto de 1024 tokens es despreciable. Cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: ninguna en particular; funciona en CPU, en iGPU y en cualquier GPU con al menos 1 GB de memoria libre. El autor lo entrenó en una APU de PlayStation 5 (AMD Oberon, gfx1013, 36 CUs).
- Cabe en cualquier GPU consumer, incluidas GTX 1050, RTX 3050 o iGPU integradas; también en Raspberry Pi si se convierte a un formato adecuado.
- Opciones de despliegue: transformers (vía documentada por el autor), text-generation-inference y endpoints compatibles según los tags del repositorio. Para llama.cpp u Ollama sería necesario convertir los pesos a GGUF, algo que el autor no documenta.
- Latencia y throughput: no se publican cifras de inferencia. Como referencia, el entrenamiento corrió a unos 13.800 tokens/s en la APU de PS5 en fp32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| MusicWiki-LM 33M | 33,3 M | 1024 | CC BY-SA 4.0 | Dominio musical, entrenado desde cero |
| TinyLlama 1.1B | 1.100 M | 2048 | Apache 2.0 | Propósito general, destilado/entrenado sobre corpus amplio |
| SmolLM2 135M | 135 M | 8192 | Apache 2.0 | Propósito general, instrucciones |
| GPT-2 small | 124 M | 1024 | MIT | Propósito general, base histórica |

No hay benchmarks comunes publicados entre MusicWiki-LM y estas alternativas, por lo que la comparación numérica de rendimiento no está disponible. La diferencia principal es de propósito: MusicWiki-LM es un modelo de dominio muy estrecho y sin ajuste por instrucciones, mientras que las alternativas citadas son modelos generalistas con contextos mayores.

## Limitaciones y advertencias

- Alucinación factual severa: el propio autor advierte que el modelo inventa hechos con seguridad. En los ejemplos publicados atribuye «Kind of Blue» a Bill Evans y le asigna un sello y una fecha incorrectos.
- Recuerdo factual bajo: solo acierta el 17,1 % de los campos de infobox en artículos no vistos y el 19,8 % en vistos, con un rendimiento especialmente pobre en `label` (3/73) y `origin` (1/18).
- Ventana de contexto muy corta (1024 tokens), insuficiente para artículos largos o conversaciones multi-turno.
- Solo inglés; no hay soporte multilingüe.
- No está ajustado por instrucciones ni alineado: no responde a preguntas ni sigue órdenes, solo continúa texto con el formato de entrenamiento.
- Sesgos: al derivar de Wikipedia en inglés, hereda los sesgos de cobertura y redacción de esa fuente, además de los del filtrado por Wikidata.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- No apto para producción como fuente de información; su uso razonable es experimental, educativo o lúdico.
- El entrenamiento se realizó en hardware no soportado oficialmente con una pila ROCm portada a mano; la reproducibilidad exacta no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asharrm/musicwiki-lm
- Revisión ronda 1: https://huggingface.co/asharrm/musicwiki-lm/tree/round1
- Wikipedia (fuente del corpus, CC BY-SA 4.0): https://www.wikipedia.org
- Wikidata (filtrado de artículos musicales): https://www.wikidata.org
- ROCm (pila utilizada): https://github.com/ROCm/ROCm
- PyTorch: https://pytorch.org
