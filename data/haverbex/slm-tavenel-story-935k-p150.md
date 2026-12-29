# Haverbex/SLM-Tavenel-Story-935K-P150

## Resumen

SLM-Tavenel Story 935K P150 es un checkpoint de investigación de 935.040 parámetros desarrollado por Théophile Avenel (publicado bajo el usuario Haverbex) para completar historias breves en inglés. El modelo deriva de `athenista/slm-tavenel-story-935k` y se distribuye junto con un runtime en TT-NN que ejecuta el decodificador completo sobre la configuración Blackhole P150 del simulador `ttsim` de Tenstorrent. Su relevancia está en la verificación de una pila de inferencia completa (carga de pesos, RMSNorm, RoPE, atención causal, SwiGLU y proyección de vocabulario) en un simulador de hardware, no en su calidad generativa.

Se trata de un transformer pequeño con 4 bloques decodificadores, 4 cabezas de consulta que comparten una única cabeza key/value, anchura oculta de 128, anchura feed-forward de 416 y un vocabulario de 1.024 tokens. El entrenamiento se realizó sobre historias sintéticas en inglés y el uso previsto es la generación de continuaciones cortas con un presupuesto fijo de tokens: el propio runner limita a una secuencia de 64 tokens, incluida la continuación solicitada.

La licencia MIT y el reducido tamaño de pesos (1.874.136 bytes en el checkpoint original) permiten clonar y auditar el modelo con facilidad. Las cifras de latencia, throughput y consumo energético no se han medido: todo lo publicado son comparativas numéricas frente a una línea base en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador de 4 bloques; atención con 4 cabezas de consulta y 1 cabeza KV compartida; SwiGLU; RoPE; RMSNorm |
| Parametros totales | 935.040 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como límite arquitectónico declarado; el runner limita a 64 tokens por secuencia (incluida la continuación) |
| Tipos de cuantizacion | No disponible; el checkpoint almacena pesos BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (1.874.136 bytes en el checkpoint original), compatible con transformers |
| Anchura oculta | 128 |
| Anchura feed-forward | 416 |
| Vocabulario | 1.024 tokens |
| Cabezas | 4 Q, 1 KV, ancho de cabeza 32 |
| Pipeline | text-generation |
| Hardware objetivo | Tenstorrent Blackhole P150 (vía TT-NN / ttsim) |

## Arquitectura y entrenamiento

El modelo es un transformer decodificador de 4 capas con anchura oculta de 128 y feed-forward de 416. La innovación arquitectónica destacada por el autor es el esquema de atención GQA extremo: las cuatro cabezas de consulta comparten una única cabeza key/value, y las pruebas de verificación siguen ese estado compartido a lo largo de los cuatro bloques. Alrededor de la atención se emplean RMSNorm, codificación posicional rotatoria (RoPE), activación SwiGLU y sumas residuales, componentes que el runtime de TT-NN ejecuta explícitamente en el dispositivo simulado.

El detalle de entrenamiento disponible es limitado: el checkpoint se entrenó con historias sintéticas en inglés y su propósito declarado es la generación de continuaciones cortas. No se informa del número de tokens de entrenamiento, de la composición exacta del dataset, ni de métodos de alineación como RLHF o DPO. Los pesos se almacenan en BF16 y, en la ruta de inferencia del dispositivo, cada activación se descompone en valor BF16 más residuo de redondeo BF16, con productos matriciales en HiFi4 y acumulación en FP32. El empaquetado de proyecciones (Q, K y V juntas, más gate y up) reduce de 7 a 4 grupos de proyección por bloque y de 28 a 16 llamadas de proyección por pasada, con logits que coinciden con la línea base (diferencia absoluta máxima de 0,00344086 y error L2 relativo máximo de 0,007165%, con el mismo token top-1 en 136 de 136 posiciones).

## Capacidades

- Generación de texto en inglés en modalidad de continuación de historias.
- Decodificación autorregresiva con selección greedily del token más probable en host.
- Ejecución del decodificador completo en TT-NN sobre la configuración Blackhole P150 del simulador `ttsim`.
- Soporte de entrada por texto (requiere el paquete Python `tokenizers`) o por IDs de token precomputados.
- Protocolo de verificación numérica reproducible: logits finitos, error L2 relativo ≤ 1 %, correlación de Pearson ≥ 0,999 y coincidencia top-1 ≥ 99 % frente a la línea base en CPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso extendido, visión ni audio.
- No dispone de modo de pensamiento ni de soporte multilingüe más allá del inglés.

## Casos de uso

- Validación de flujos TT-NN en simulación: el modelo actúa como caso de prueba de extremo a extremo para comprobar que un decodificador con RoPE, atención causal y SwiGLU produce logits coherentes con la implementación de referencia en CPU antes de portar código al silicio.
- Pruebas de regresión numérica en pipelines de compilación: servir como fixture determinista (prompts fijos, corrientes de token IDs específicas como `[43, 290, 511, 629, 570, 471, 290, 825]`) para detectar desviaciones de kernel o de empaquetado de pesos en integración continua.
- Estudio de esquemas GQA extremos: analizar el comportamiento de cuatro cabezas de consulta compartiendo una sola cabeza KV en un modelo de 935.040 parámetros, con el código de referencia accesible y auditable.
- Docencia y prototipado de inferencia: demostrar paso a paso el bucle de decodificación, la gestión de máscaras causales y la evaluación de prefijo completo sin caché KV en un entorno reproducible.
- Experimentos de cuantización y layout de pesos: comparar BF16 frente a otras precisiones sobre un checkpoint diminuto en el que los errores numéricos son fáciles de aislar y de reproducir.
- Investigación sobre datos sintéticos: evaluar cómo se comporta un modelo entrenado exclusivamente con historias sintéticas en inglés en tareas de continuación breve dentro de un presupuesto de 64 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la información disponible. Los únicos datos publicados son verificaciones numéricas frente a la línea base en CPU:

| Comparación con CPU | Entradas fijas | Incluyendo pasos de generación |
|---|---:|---:|
| Pasadas hacia delante comparadas | 19 | 40 |
| Logits comparados | 327.680 | 542.720 |
| Coincidencia top-1 | 320 / 320 | 530 / 530 |
| Correlación de Pearson mínima | 0,99999973 | 0,99999973 |
| Error L2 relativo máximo | 0,06765 % | 0,06765 % |
| Error absoluto máximo en logits | 0,0214434 | 0,0214434 |

La línea base es Transformers 5.27.1 en FP32 sobre CPU con atención eager y los pesos originales; la ruta del simulador usa TT-NN 0.85.0 con rejilla de cómputo de 12 × 10 y 8 bancos de DRAM. El autor indica explícitamente que estas pruebas miden acuerdo con el modelo fuente y no calidad de las respuestas.

## Requisitos de hardware

- Inferencia de referencia en CPU: viable sin GPU por el tamaño (935.040 parámetros, pesos BF16 de 1.874.136 bytes); ejecutable con Transformers en PyTorch.
- Inferencia en acelerador: ruta verificada únicamente sobre el simulador Blackhole P150 de `ttsim`, con TT-NN 0.85.0, PyTorch y NumPy sobre Linux.
- VRAM estimada en GPU discreta: no disponible; el modelo es lo bastante pequeño para caber con holgura en cualquier GPU consumidora actual, pero no se publican medidas.
- GPU recomendadas: no disponible. No hay datos de hoja física, latencia, throughput ni consumo energético; el autor indica que esos valores permanecen sin medir.
- Opciones de despliegue: transformers (ruta original), runtime propio `p150.py` con TT-NN y `ttsim`; el repositorio está etiquetado como compatible con text-generation-inference y endpoints, y con pipeline text-generation.
- El runner TT-NN requiere activar explícitamente `--hardware` para un dispositivo físico no verificado y rechaza esa opción si hay un simulador seleccionado.
- La implementación es una referencia compacta con evaluación de prefijo completo y sin caché KV, lo que implica recálculo del prefijo en cada paso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad / notas |
|---|---|---|---|---|
| SLM-Tavenel Story 935K P150 | 935.040 | No declarado; runner limitado a 64 tokens | MIT | Checkpoint publicado con runtime TT-NN y pruebas de simulación; 0 descargas y 0 likes en el Hub |
| athenista/slm-tavenel-story-935k (modelo base) | 935.040 | No disponible | No disponible | Checkpoint de origen del que deriva esta versión; pesos originales referenciados por commit |
| Alternativas comparables de menos de 1 M de parámetros orientadas a continuación de historias | No disponible | No disponible | No disponible | No se identifican referencias en la información disponible |

La comparativa se limita al modelo base porque no se han proporcionado datos de otros modelos de la misma categoría que permitan contrastar parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Verificación únicamente en simulador: no existen medidas de silicio físico, latencia, throughput ni consumo; el rendimiento real en Blackhole P150 no está validado.
- Entrenado con historias sintéticas en inglés: la distribución de entrada está acotada y cabe esperar degradación fuera de ese dominio y en cualquier idioma distinto del inglés.
- Vocabulario de solo 1.024 tokens: alta fragmentación y limitaciones severas en la representación de palabras poco frecuentes.
- Sin caché KV: cada paso recomputa el prefijo completo, con coste creciente a medida que aumenta la longitud de la secuencia.
- Límite operativo del runner de 64 tokens por secuencia, incluida la continuación solicitada; no es un modelo para respuestas extensas.
- Riesgo de alucinación alto en un modelo de este tamaño y presupuesto de entrenamiento; no debe utilizarse en aplicaciones donde la factualidad sea crítica.
- Sin datos publicados de comportamiento ético ni evaluación de sesgos; no hay informes publicados al respecto.
- Licencia MIT permisiva, incluido uso comercial, pero sin garantías; el checkpoint de origen en `athenista/slm-tavenel-story-935k` no declara licencia propia en la información disponible.
- Repositorio con 0 descargas y 0 likes y de creación reciente: no existe evidencia de comunidad ni de mantenimiento continuado.
- Requisitos de entorno estrictos para la ruta TT-NN: Linux, TT-NN 0.85.0, PyTorch, NumPy y el paquete `tokenizers` para entradas de texto; las rutas del simulador deben ajustarse a la máquina.
- El modelo es de investigación y no está pensado para producción con requisitos de calidad o latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Haverbex/SLM-Tavenel-Story-935K-P150
- Modelo base: https://huggingface.co/athenista/slm-tavenel-story-935k
- Checkpoint original (árbol de archivos): https://huggingface.co/athenista/slm-tavenel-story-935k/tree/9e9ba49e998ac1e536731798d337d1c2f7c21858
- Commit de los pesos originales: https://huggingface.co/athenista/slm-tavenel-story-935k/commit/62e64c2b677ea9fbc90cdee0fbfe66b589b78e83
- Simulador Blackhole de Tenstorrent: https://github.com/tenstorrent/ttsim
- Referencia arXiv citada en las etiquetas del modelo: https://arxiv.org/abs/2504.09184
