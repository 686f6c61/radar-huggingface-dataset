# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2

## Resumen

`semsimula-ladder-live-ts-d384-l2-none-norc-sr2` es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro del proyecto semsimula (Semantic Simulation). Se trata de un modelo generativo no transformer, sin bloques de atención, construido sobre un núcleo conservativo de potencial escalar con dinámica de segundo orden (mecánica lagrangiana), entrenado sobre TinyStories. Forma parte de un estudio pre-registrado en escalera (ladder study) que compara sistemáticamente modelos de primer y segundo orden bajo presupuesto de tokens idéntico.

El modelo tiene 384 dimensiones de representación y 2 capas, y se entrenó exactamente con 315.392.000 tokens (19.250 pasos × 32 × 512) sobre TinyStories. Su perplexity de validación asentada es 5,16 (media de las tres últimas evaluaciones a bloque 512), y su relevancia actual es metodológica: sirve para aislar si la dinámica de segundo orden (velocidad e inercia) aporta ventajas frente a la de primer orden en un núcleo conservativo, un resultado que el autor replica también en OpenWebText y en código Python.

No es un modelo de propósito general ni compite con LLM comerciales: es un artefacto de ablación de mecanismos, con licencia CC-BY-4.0 y pesos en PyTorch (repo de 0,6 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atención; modelo de lenguaje conservativo con potencial escalar y dinámica de segundo orden (lagrangiana), integrador BAOAB, métrica de Jacobi (geometría riemanniana) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado y evaluado a bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia semsimula de "conservative language models": en lugar de una pila de bloques transformer con self-attention, utiliza un núcleo conservativo derivado de un potencial escalar gaussiano anisotrópico, con integración mediante el esquema BAOAB (dinámica tipo Langevin) y formulación en espacio de Fock (etiquetas parflm). La variante `sr2` corresponde a dinámica de segundo orden, es decir, con variable de velocidad e inercia; el estudio compara esta variante con su pareja de primer orden (`-fo` y `-fob`) manteniendo todo lo demás constante. La métrica de Jacobi introduce una geometría riemanniana en el espacio de estados.

El entrenamiento usa exactamente 315.392.000 tokens de TinyStories (19.250 pasos × 32 × 512), con 16.250 pasos en el calendario WSD de la escalera y los últimos 3.000 al learning rate suelo, porque la comprobación de asentamiento falló a los 16.250 pasos y ambos brazos de la pareja se extendieron por igual. El estudio está pre-registrado (documento `First_vs_Second_Order_Series.md` en el repositorio `dimitarpg13/semsimula-paper`). No se indica en la información disponible si hubo RLHF o DPO; por el tipo de estudio (ablación de mecanismos con presupuesto de tokens igualado) no parece haberse aplicado ajuste por preferencias.

## Capacidades

- Generación de texto autoregresiva en inglés, entrenada específicamente sobre TinyStories (narrativa infantil sencilla).
- Modelado de lenguaje a nivel de token con ventana de bloque de 512 tokens.
- Capacidad de razonamiento, código, matemáticas o visión: no disponible; el modelo está orientado a la evaluación de mecanismos, no a tareas generales.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no; solo inglés.
- Capacidad especial: dinámica de segundo orden con velocidad e inercia dentro de cada capa, integrador BAOAB y potencial gaussiano anisotrópico; sirve como brazo experimental de una comparación primer vs segundo orden.

## Casos de uso

- Investigación en arquitecturas no transformer: el modelo permite reproducir la comparación primer vs segundo orden en un corpus pequeño y controlado (TinyStories), útil para validar hipótesis sobre dinámica conservativa antes de escalar a corpus mayores.
- Ablación de mecanismos con presupuesto de tokens igualado: al estar pre-registrado y con 315.392.000 tokens exactos, sirve como referencia reproducible para medir el efecto de la inercia por capa frente a resetear la velocidad al inicio de cada capa.
- Estudio de geometría riemanniana en modelos de lenguaje: la métrica de Jacobi y el potencial gaussiano anisotrópico permiten experimentar con espacios de estados no euclídeos en un entorno de bajo coste computacional.
- Docencia y divulgación: el tamaño reducido (384 dimensiones, 2 capas) y el corpus TinyStories facilitan explicar conceptos de energía, potencial y dinámica lagrangiana aplicados a generación de texto.
- Línea base para modelos de código: el mismo autor publica la pareja equivalente sobre código Python (`semsimula-ladder-live-code-...`), de modo que este modelo sirve de control para comparar el comportamiento de la dinámica de segundo orden entre narrativa y código.
- Reproducción de resultados de un paper: los enlaces al repositorio `semsimula-paper` y a las colecciones de Hugging Face permiten replicar las cifras de perplexity declaradas y verificar el asentamiento del entrenamiento.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | TinyStories (validation) | Perplexity (bloque 512, asentado, media de las tres últimas evaluaciones de 500 pasos) | 5,16 |

Contexto de la comparación declarada por el autor (perplexity de validación a bloque 512):

| Pareja | Corpus, tokens | Segundo orden | Primer orden | Primer orden frente a segundo |
|---|---|---|---|---|
| OpenWebText | 532,5M | SR2: 58,32 | FO-b-OWT: 61,16 | +4,9% |
| TinyStories, primer orden entre capas (FO-a) | 315M | SO-TS: 5,16 | FO-TS: 5,13 | −0,6% |
| OpenWebText, 64 pozos de modo Poisson | 532,5M | PMX: 54,63 | FO-b-PMX: 54,02 | −1,1% |
| OpenWebText, 16 pozos de modo Poisson | 532,5M | PMX-K16: 54,24 | FO-b-PMX-K16: 53,73 | −0,9% |
| OpenWebText, 2 pozos de modo Poisson | 532,5M | PM2-PMX16: 54,71 | FO-b-PM2-PMX16: 53,81 | −1,6% |
| TinyStories, primer orden verdadero (FO-b), sin pozos | 315M | SO-TS: 5,16 | FO-b-TS: 5,28 | +2,3% |
| TinyStories, 2 pozos de modo Poisson | 315M | PM2-TS: 4,99 | FO-b-PM2-TS: 4,96 | −0,5% |
| Código Python, primer orden verdadero (FO-b), sin pozos | 315M | SO-CODE: 6,00 | FO-b-CODE: 6,55 | +9,2% |
| Código Python, 2 pozos de modo Poisson | 315M | PM2-CODE: 5,71 | FO-b-PM2-CODE: 5,62 | −1,6% |

Para este modelo en concreto: 5,16 asentado (evaluaciones 5,13, 5,16 y 5,19); mejor valor 5,13 en el paso 18.000. El veredicto del autor es "empatado con primer orden entre capas, por delante del primer orden verdadero": resetear la velocidad al inicio de cada capa (FO-a) iguala el resultado (5,13 frente a 5,16, −0,6%), pero eliminar la velocidad por completo (FO-b, 5,28) queda un 2,3% por detrás.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo de pesos ocupa 0,6 GB, por lo que la inferencia en precisión nativa debería caber holgadamente en GPU de consumo, aunque no se publican cifras de VRAM ni de cuantización.
- GPU recomendadas: no disponible; por tamaño de repo, cualquier GPU con al menos unos pocos GB de VRAM sería suficiente, pero el autor no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio (0,6 GB), aunque no hay confirmación en la información disponible.
- Opciones de despliegue: librería `pytorch`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer con atención estándar es poco probable que esos motores lo soporten sin adaptación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity TinyStories (bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-...-ts-d384-l2-none-norc-sr2 (este) | no disponible (384 dim, 2 capas) | no disponible (bloque 512) | 5,16 | cc-by-4.0 | Hugging Face (dimitarpg13) |
| semsimula-...-ts-d384-l2-none-norc-sr2-fo (FO-a, primer orden entre capas) | no disponible | no disponible (bloque 512) | 5,13 | cc-by-4.0 | Hugging Face (dimitarpg13) |
| semsimula-...-ts-d384-l2-none-norc-sr2-fob (FO-b, primer orden verdadero) | no disponible | no disponible (bloque 512) | 5,28 | cc-by-4.0 | Hugging Face (dimitarpg13) |
| semsimula-...-ts-d384-l2-none-norc-pm2-pmx16-sr2 (PM2-TS, 2 pozos) | no disponible | no disponible (bloque 512) | 4,99 | cc-by-4.0 | Hugging Face (dimitarpg13) |

No se dispone de comparación con modelos transformer de propósito general en la información proporcionada; las alternativas naturales son los otros brazos de la misma escalera experimental.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse solo con TinyStories (narrativa infantil sintética), el vocabulario y los temas están fuertemente sesgados hacia ese dominio.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo no está pensado para uso factual.
- Limitaciones de contexto o idioma: solo inglés y bloques de 512 tokens; no hay datos sobre ventanas mayores.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo es un artefacto de investigación sin garantías de calidad para producción.
- Caveats para producción: los resultados de benchmarks están marcados como no verificados (`verified: false`); el entrenamiento requirió extensión de pasos porque la comprobación de asentamiento falló a los 16.250 pasos; la arquitectura no es transformer y no hay soporte documentado en motores de inferencia estándar; no se publican recuentos de parámetros, requisitos de VRAM ni opciones de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- Pareja de primer orden FO-a (FO-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- Pareja de primer orden verdadero FO-b (FO-b-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Variante con 2 pozos de modo Poisson (PM2-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2
- Modelo equivalente en OpenWebText (SR2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Modelo equivalente en código Python (SO-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Colección primer vs segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3 (CFC, BAOAB, live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Repositorio del paper (documento pre-registrado): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
