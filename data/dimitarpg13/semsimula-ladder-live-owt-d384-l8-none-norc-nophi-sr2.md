# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2` (abreviado SR2-NP-L8) es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro del proyecto semsimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana y potencial escalar, con geometría riemanniana (métrica de Jacobi) y dinámica integrada mediante esquemas BAOAB y CFC sobre el conjunto de datos OpenWebText.

La variante L8 corresponde a la generación 3 de la serie de profundidad ("ladder study"): es el núcleo conservativo SR2-NP entrenado desde cero con ocho capas en lugar de dos, manteniendo el tiempo total de integración constante (T = L·Δt = 8, con Δt = 1 frente a 4 en la versión de dos capas). El modelo tiene 76.594.057 parámetros, una ventana de contexto de 512 tokens y está entrenado exclusivamente en inglés sobre 532.480.000 tokens de OpenWebText.

Su relevancia es fundamentalmente científica: sirve para comparar una arquitectura sin atención (attention-free) ni fuerzas de par enrutadas frente a GPT-2 de igual profundidad y anchura, con presupuesto de tokens, tokenizador y lotes de validación idénticos. El autor reporta una perplejidad de validación estable de 49,27, un 15,8 % inferior a su gemelo de dos capas y un 1,9 % superior a un GPT-2 emparejado en profundidad y anchura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, attention-free; modelo de lenguaje conservativo con potencial escalar lagrangiano, métrica de Jacobi (geodésicas riemannianas), multi-channel xi, espacio de Fock, integración CFC/BAOAB, sin pair force enrutada |
| Parametros totales | 76.594.057 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de evaluación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); repo de 0,9 GB |

## Arquitectura y entrenamiento

El modelo sustituye la pila de atención por un sistema dinámico conservativo: cada capa aplica un paso de integración de un potencial escalar compartido entre profundidades, con canales de contexto multi-canal xi y plantillas semánticas ("semantic templates"). La profundidad se codifica mediante códigos por capa (11.520 parámetros en las seis capas adicionales respecto a L2) y compuertas de destrucción de registro (148.230 parámetros) que no tienen ruta hacia los tokens con el canal inverso desactivado. El potencial, los canales de contexto y los embeddings se comparten entre capas. La integración usa el esquema BAOAB con flujo de modos rígidos amortiguado exacto y gradientes en vivo durante el entrenamiento.

Se entrenó desde cero sobre OpenWebText con el mismo corpus, tokenizador, calendario, lotes, tasa de aprendizaje y semilla que SR2-NP: 32.500 pasos × 32 de lote × 512 tokens = 532.480.000 tokens. No se menciona RLHF, DPO ni ajuste por preferencias. El autor indica que no hubo pasos omitidos ni disparos de watchdog o de picos, con norma de gradiente global por debajo de 1,0 en los 661 pasos registrados, y un único reinicio desde el paso 23.365 con el muestreador de lotes restaurado.

## Capacidades

- Generación de texto autoregresiva en inglés (pipeline `text-generation`).
- Modelado de lenguaje y estimación de perplejidad sobre OpenWebText.
- Investigación en mecanismos: ablación de profundidad, estudio en escalera ("ladder study") y comparación controlada con GPT-2.
- Razonamiento, código, matemáticas, visión, audio: no disponible; la model card no declara capacidades de este tipo.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo de pensamiento ("etiquetas think"): no disponible.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo permite estudiar si una dinámica conservativa sin atención puede igualar a GPT-2 con el mismo presupuesto de cómputo, usando los pares de comparación ya publicados (SR2-NP, GPT-2 FF14, GPT-2 W2).
- Ablación de profundidad en estudios controlados: al compartir lotes de evaluación con el resto de la escalera, se pueden medir curvas de perplejidad paso a paso entre L2 y L8 sin recalcular evaluaciones.
- Reproducción de experimentos de física informada en NLP: la combinación de potencial escalar, métrica de Jacobi y BAOAB permite validar implementaciones de integradores simplécticos en modelos de lenguaje.
- Generación de texto de dominio general en inglés para prototipos de laboratorio: con 76,6 M de parámetros y 512 tokens de contexto, es viable para experimentos de continuación de texto en entornos de investigación.
- Docencia y divulgación sobre modelos de energía y mecánica lagrangiana aplicada al lenguaje: el repositorio de 0,9 GB y los pesos en PyTorch facilitan ejecuciones en una sola GPU.
- Banco de pruebas para métricas de perplejidad: sirve como referencia de línea base en OpenWebText (validación) para comparar tokenizadores, calendarios de tasa de aprendizaje o presupuestos de tokens.
- Estudio de estabilidad de entrenamiento: los registros de norma de gradiente y el reinicio documentado permiten analizar el comportamiento de optimización en modelos no transformer.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Modelo | Capas | Parámetros | PPL estable (OpenWebText val., bloque 512) | Diferencia frente a este modelo |
|---|---:|---:|---:|---:|
| **SR2-NP-L8 (este modelo)** | 8 | 76.594.057 | **49,27** | — |
| SR2-NP (L2) | 2 | 76.434.307 | 58,51 | −15,8 % |
| SR2 (L2, con pair force) | 2 | 76.572.110 | 58,32 | −15,5 % |
| GPT-2 FF14 emparejado | 8 | 76.614.144 | 44,07 | +11,8 % |
| GPT-2 W2 emparejado | 8 | 33.691.776 | 48,37 | +1,9 % |
| Brazo gpt2-matched (calendario coseno propio, 6e-4) | 8 | 33.691.776 | 49,81 | −1,1 % |

Notas del autor: la PPL estable es la media de las tres últimas evaluaciones (49,25, 49,36, 49,19); el mejor valor fue 47,43 en el paso 31.000, atribuido a un lote de evaluación fácil compartido por toda la escalera. La métrica se define como perplejidad de validación en bloque 512, media de las tres evaluaciones de 500 pasos finales.

Evolución de la brecha frente a SR2-NP (mismos lotes de evaluación):

| Paso | Fase | SR2-NP | Este modelo | Brecha (nats) | Ratio |
|---:|---|---:|---:|---:|---:|
| 500 | warm-up | 463,11 | 501,33 | +0,079 | 1,083 |
| 2.500 | estable | 135,50 | 133,72 | −0,013 | 0,987 |
| 5.000 | estable | 108,04 | 94,44 | −0,135 | 0,874 |
| 10.000 | estable | 86,00 | 70,30 | −0,202 | 0,817 |
| 20.000 | estable | 70,39 | 58,76 | −0,181 | 0,835 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 76,6 M de parámetros en FP32 (≈306 MB de pesos) y el repo de 0,9 GB, la inferencia cabe holgadamente en cualquier GPU de consumo; en FP16 (≈153 MB) el margen es aún mayor, pero no se han publicado requisitos oficiales.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente; no se especifican modelos concretos (A100, H100, RTX 4090).
- ¿Cabe en GPU de consumo? Sí, por el recuento de parámetros, aunque el autor no lo confirma ni indica cuáles.
- Opciones de despliegue: la model card declara `library_name: pytorch`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura no transformer es improbable que esos motores la soporten sin adaptación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Capas | Parámetros | Contexto | PPL OpenWebText (bloque 512) | Licencia |
|---|---|---:|---:|---:|---:|---|
| SR2-NP-L8 (este modelo) | Conservativa, sin atención | 8 | 76.594.057 | 512 | 49,27 | CC-BY-4.0 |
| SR2-NP (L2) | Conservativa, sin atención | 2 | 76.434.307 | 512 | 58,51 | no disponible en la información |
| GPT-2 FF14 emparejado | Transformer | 8 | 76.614.144 | 512 (evaluado) | 44,07 | no disponible en la información |
| GPT-2 W2 emparejado | Transformer | 8 | 33.691.776 | 512 (evaluado) | 48,37 | no disponible en la información |

La comparación es interna a la escalera del autor: mismo tokenizador, corpus, presupuesto de tokens (532,48 M) y lotes de validación. Frente a GPT-2 de igual profundidad y anchura (W2) el modelo queda un 1,9 % por encima en perplejidad; frente a GPT-2 de igual número de parámetros (FF14) queda un 11,8 % por encima. No se dispone de comparación con modelos públicos externos de tamaño similar (por ejemplo, GPT-2 124M o Pythia) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: entrenado solo con OpenWebText en inglés; hereda los sesgos del corpus y no tiene cobertura multilingüe.
- Alucinación: es un modelo de 76,6 M de parámetros entrenado con 532 M de tokens; su calidad de generación es propia de un modelo pequeño de investigación y no está orientado a uso fiable en producción.
- Contexto limitado: las evaluaciones se realizan en bloques de 512 tokens; no se documenta soporte para ventanas mayores.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero la model card no incluye avisos adicionales sobre datos de entrenamiento ni sobre responsabilidad de uso.
- Arquitectura no estándar: al ser no transformer y sin atención, no es compatible con los motores de inferencia habituales (vLLM, llama.cpp, Ollama) sin trabajo de adaptación; la model card solo declara PyTorch.
- Resultados no verificados: el `model-index` marca la perplejidad como `verified: false`; los números proceden del propio autor.
- Comparaciones con lotes distintos: el autor advierte que este modelo y GPT-2 W2 evalúan sobre lotes diferentes, por lo que solo son comparables los valores estabilizados.
- Reproducibilidad: hubo un reinicio del entrenamiento en el paso 23.365; aunque el muestreador se restauró, es un caveat a tener en cuenta al replicar.
- Sin benchmarks de tareas: no hay datos de MMLU, HumanEval, GSM8K ni evaluación de instrucciones; no debe asumirse capacidad de razonamiento o código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- SR2-NP (L2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- SR2 (L2 con pair force): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- GPT-2 FF14 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- GPT-2 W2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-w2
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (live-gradient ladder): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección semantic-templates: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-semantic-templates-6b09ef3b455cc520d1d3be78
- Nota de comparación FF14: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/FF14_Parameter_Matched_GPT2.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
