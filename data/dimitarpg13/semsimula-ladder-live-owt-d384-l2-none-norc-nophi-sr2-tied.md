# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2-tied

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2-tied` (abreviado SR2-NP-T) es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13` dentro del programa SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y en mecánica lagrangiana, sin mecanismo de atención, con integración exacta mediante un esquema BAOAB sobre geometría riemanniana (métrica de Jacobi). El modelo se entrena desde cero sobre OpenWebText con un presupuesto de 532.480.000 tokens.

Esta variante concreta es el segundo brazo del programa de productización de la generación 3 y responde a una pregunta de ablación: si la matriz de embeddings de entrada y la cabeza de salida pueden compartirse (tied embeddings). El resultado es un modelo de 57.135.619 parámetros, un 25 % menos que SR2-NP, con una perplejidad de validación de 59,35 frente a 58,51 del modelo sin atar, lo que según el criterio pre-registrado por el autor confirma que la cabeza de salida separada es un requisito medido del núcleo de la generación 3.

Su relevancia es fundamentalmente metodológica: documenta un protocolo de ablación pre-registrado con predicciones y umbrales fijados antes del entrenamiento, y publica el desglose de la brecha de perplejidad por fase de entrenamiento y por quintil de frecuencia de token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no transformer, sin atención (scalar potential, lagrangian mechanics, energy-based); integrador exacto BAOAB con potencial gaussiano anisotrópico y métrica de Jacobi |
| Parametros totales | 57.135.619 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado a bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (`pytorch`, `library_name: pytorch`); tamaño del repo 0,5 GB |
| Dataset de entrenamiento | Skylion007/openwebtext |
| Tokens de entrenamiento | 532.480.000 (32.500 pasos × 32 × 512) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula de "conservative language models": en lugar de una pila de bloques transformer con autoatención, el modelo define un potencial escalar sobre el espacio de representaciones y evoluciona el estado mediante dinámica lagrangiana. La integración se realiza con un esquema BAOAB (familia de integradores de dinámica molecular) descrito como exacto, sobre una geometría riemanniana definida por la métrica de Jacobi, con un potencial gaussiano anisotrópico y múltiples canales xi. Las etiquetas del repositorio indican que esta variante es "fully-conservative", "no-pair-force" y "attention-free", es decir, sin el término de fuerza por pares enrutada que sí incorpora el modelo SR2 de la misma generación.

El entrenamiento se hizo desde cero sobre OpenWebText con el mismo corpus, tokenizador, presupuesto de tokens, calendario y semilla que SR2-NP, lo que permite una comparación controlada. La única diferencia arquitectónica es el atado de la matriz de embeddings de entrada (50.257 × 384) con la cabeza de salida, manteniendo el sesgo de salida. El entrenamiento consumió 0,72 s por paso en una única A100 de 40 GB, con un pico de memoria de 14,7 GB (19,0 GB con evaluación), sin pasos omitidos ni disparos de watchdog; la norma global del gradiente superó 1,0 en 13 de 650 pasos registrados (máximo 2,16 en el paso 450, durante el warm-up).

El protocolo incluyó tres predicciones pre-registradas antes del run (TE1, TE2, TE3) con umbrales y probabilidades declaradas. TE1 (perplejidad estabilizada dentro del 1 % de SR2-NP) falló con 59,35 frente al umbral de 59,10; TE2 (ausencia de colapso en tokens raros) y TE3 (pérdida del quintil más raro dentro de 0,5 nats de SR2-NP) se cumplieron.

## Capacidades

- Generación de texto autoregresiva en inglés, con perplejidad de validación de 59,35 sobre OpenWebText a bloque de 512.
- Modelado de lenguaje a nivel de token sobre vocabulario de 50.257 entradas (tokenizador tipo GPT-2, según el tamaño de la matriz de embeddings).
- Evaluación controlada de mecanismos: el repositorio está diseñado como brazo de una escalera de ablaciones ("ladder study") con presupuesto de tokens emparejado.
- No dispone de soporte documentado de tool calling, function calling, modo agente, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no disponible; el modelo está entrenado y etiquetado únicamente en inglés.
- No es un modelo de instrucciones: no hay evidencia en la información disponible de ajuste por RLHF, DPO o SFT.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: sirve como punto de comparación reproducible para estudiar si los mecanismos de atención son sustituibles por dinámica conservativa, gracias a que comparte corpus, tokenizador y presupuesto de tokens con el resto de la escalera.
- Ablación de atado de embeddings: es el brazo experimental que cuantifica el coste de compartir la matriz de entrada y salida (19,3 M de parámetros a cambio de un 1,4 % de perplejidad), útil para quien diseñe modelos pequeños con restricciones de memoria.
- Estudio de calibración por frecuencia de token: el modelo publica pérdida media por quintil de frecuencia, lo que permite analizar el comportamiento en tokens raros (el quintil más raro obtiene 11,115 nats frente a 11,473 de SR2-NP) en experimentos de robustez léxica.
- Reproducción de protocolos pre-registrados en ML: el repositorio documenta predicciones, umbrales y resultados antes y después del entrenamiento, y puede usarse como caso práctico de metodología experimental en cursos o revisiones.
- Generación de texto de dominio general en inglés para experimentos de laboratorio: con 57 M de parámetros y 0,5 GB de repo, es viable ejecutarlo en una GPU de consumo para probar muestreo, temperaturas y longitudes de bloque en un entorno controlado.
- Base para estudios de eficiencia energética y de inferencia sin atención: al no requerir matriz de atención cuadrática, es un candidato para medir coste por token en arquitecturas no transformer, aunque no hay datos publicados de latencia de inferencia.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (`verified: false`):

| Metrica | Dataset | Split | Valor | Notas |
|---|---|---|---|---|
| Perplejidad | Skylion007/openwebtext | validation | 59,35 | Bloque 512, estabilizada (media de las tres últimas evaluaciones de 500 pasos a bloque 512) |

Comparación publicada en la model card (mismos datos, calendario y semilla):

| Modelo | Cabeza de salida | Parametros | PPL estabilizada | Frente a este modelo | Frente a GPT-2 |
|---|---|---:|---:|---:|---:|
| SR2-NP-T (este modelo) | atada | 57.135.619 | 59,35 | — | 1,192× |
| SR2-NP (Gen 3) | separada | 76.434.307 | 58,51 | +1,4 % | 1,175× |
| SR2 (Gen 3, con fuerza por pares) | separada | 76.572.110 | 58,32 | +1,8 % | 1,171× |
| brazo gpt2-matched | atada | no disponible | 49,81 | +19,2 % | 1,000× |

Evolución de la perplejidad de validación frente a SR2-NP en los mismos pasos:

| Paso | Fase | SR2-NP | Este modelo | Diferencia (nats) |
|---:|---|---:|---:|---:|
| 500 | warm-up | 463,11 | 533,39 | +0,1413 |
| 5.000 | estable | 108,04 | 108,45 | +0,0038 |
| 10.000 | estable | 86,00 | 82,03 | −0,0473 |
| 20.000 | estable | 70,39 | 70,72 | +0,0046 |
| 25.000 | decay | 65,70 | 66,68 | +0,0149 |
| 30.000 | decay | 58,29 | 59,34 | +0,0180 |
| Estabilizada (31.500–32.500) | — | 58,51 | 59,35 | +0,0143 |

Según la model card, no hay brecha en la fase estable (−0,003 nats de media entre los pasos 1.625 y 21.125, con desviación estándar de 0,028 sobre 39 evaluaciones) y la brecha se abre en la fase de decaimiento (+0,015 nats de media en las últimas 14 evaluaciones, desviación estándar 0,003). La media emparejada es +1,49 % en perplejidad con error estándar del 0,09 %. El mejor valor registrado es 57,22 en el paso 31.000 (SR2-NP: 56,71 en el mismo paso).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 57,1 M de parámetros en float32 los pesos ocupan aproximadamente 0,23 GB, por lo que la inferencia cabe holgadamente en cualquier GPU de consumo.
- GPU utilizada en entrenamiento: una A100 de 40 GB, con pico de memoria de 14,7 GB (19,0 GB con evaluación) y 0,72 s por paso.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (el repo completo ocupa 0,5 GB); no hay datos publicados de VRAM medida en RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: el repo declara `library_name: pytorch`, por lo que el despliegue natural es PyTorch directamente. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura no transformer es improbable que funcionen sin portabilidad específica.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SR2-NP-T (este modelo) | 57.135.619 | no disponible | 59,35 | cc-by-4.0 | Hugging Face |
| SR2-NP (Gen 3) | 76.434.307 | no disponible | 58,51 | no disponible en la informacion | Hugging Face |
| SR2 (Gen 3, con fuerza por pares) | 76.572.110 | no disponible | 58,32 | no disponible en la informacion | Hugging Face |
| Brazo gpt2-matched | no disponible | no disponible | 49,81 | no disponible en la informacion | Hugging Face |

La comparación relevante es interna a la escalera SemSimula, ya que todos los brazos comparten corpus, tokenizador, presupuesto de tokens y lotes de validación. Frente a SR2-NP, este modelo ahorra 19.298.688 parámetros (25 %) a cambio de un 1,4 % de perplejidad. El brazo gpt2-matched, con embeddings atados, obtiene 49,81, un 19,2 % mejor que este modelo. No hay datos en la información proporcionada para comparar con modelos transformer de tamaño equivalente fuera de esta escalera.

## Limitaciones y advertencias

- Modelo de investigación sin ajuste de instrucciones: no hay evidencia de RLHF, DPO o SFT, por lo que no debe esperarse un comportamiento de asistente ni de seguimiento de instrucciones.
- Solo inglés: la etiqueta de idioma es `en` y no se documenta cobertura multilingüe.
- Longitud de contexto no especificada: las evaluaciones se hacen a bloque de 512 tokens y no hay datos sobre generalización a contextos mayores.
- Brecha medida frente a la variante sin atar: +1,4 % de perplejidad estabilizada (59,35 frente a 58,51), con la mayor parte del coste concentrada en la fase de decaimiento del calendario de aprendizaje.
- Riesgo de alucinación: no evaluado en la información disponible; no hay benchmarks de tareas downstream (MMLU, HumanEval, GSM8K u otros) que permitan estimarlo.
- Sesgos: no documentados; el corpus es OpenWebText, con los sesgos propios de texto web en inglés.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no incluye garantías ni evaluación de seguridad para producción.
- Arquitectura no estándar: al no ser transformer, las herramientas habituales de inferencia y cuantización (vLLM, llama.cpp, GGUF) no están soportadas de forma documentada, lo que limita su integración en pipelines existentes.
- El resultado de perplejidad está marcado como `verified: false` en el model-index: son cifras declaradas por el autor, no verificadas por un tercero.
- El propio autor concluye que el atado de embeddings no es una optimización aceptable para el núcleo de la generación 3, según el criterio pre-registrado TE1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2-tied
- SR2-NP (variante sin atar, Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- SR2 (Gen 3, con fuerza por pares): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (CFC, BAOAB, live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota de la etapa 3b (configuración y puntuación): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3b_SR2_NP_Tied_Embeddings.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
