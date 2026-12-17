# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2` es un modelo de lenguaje de investigación de 76,44 millones de parámetros desarrollado por dimitarpg13 dentro del proyecto SemSimula. No es un transformer: es un modelo de lenguaje conservativo basado en mecánica lagrangiana con un potencial escalar, integrado mediante un esquema de segundo orden (BAOAB) con gradientes vivos. Pertenece a la generación 3 de una escalera experimental ("ladder study") preinscrita que compara variantes de mecanismo sobre el mismo presupuesto de entrenamiento.

El modelo es la variante "sin fuerza de pares" (NP): se entrena desde cero sin la fuerza de pares enrutada V_φ, sin red de score y sin enrutamiento top-k. Los tokens solo interactúan entre sí a través de cinco canales de contexto ξ enrutados por contenido. Incluye 16 pozos de modo Poisson integrados exactamente en el flujo de segundo orden amortiguado. Se entrenó sobre OpenWebText con 532.480.000 tokens (32.500 pasos × 32 × 512), el mismo presupuesto, corpus, tokenizador y lotes de validación que el resto de la escalera.

Su relevancia es metodológica: completa un diseño factorial 2×2 de orden de integración (primero frente a segundo) y presencia de fuerza de pares, con la conclusión de que en segundo orden la fuerza de pares no aporta una mejora medible (PPL de validación 54,21 frente a 54,24 de PMX-K16, un −0,06 %). El modelo está pensado para investigación sobre arquitecturas alternativas a la atención, no para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no transformer, sin atención; potencial escalar lagrangiano con 16 pozos de modo Poisson, integrador exacto de segundo orden (BAOAB), métrica de Jacobi (geodésicas riemannianas) |
| Parametros totales | 76.440.514 (entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería pytorch); tamaño del repo 0,9 GB |

## Arquitectura y entrenamiento

La arquitectura es completamente distinta a un transformer: no hay atención ni capas de self-attention. El modelo se formula como un sistema físico conservativo con un potencial escalar y dinámica lagrangiana, integrada con un esquema BAOAB (segundo orden) con amortiguamiento. La interacción entre tokens se modela mediante cinco canales de contexto ξ enrutados por contenido y 16 pozos de modo Poisson (potencial gaussiano anisotrópico) integrados de forma exacta. La geometría subyacente es riemanniana, con métrica de Jacobi y geodésicas riemannianas. El tag `no-pair-force` indica que esta variante elimina la fuerza de pares V_φ, su cabeza de score y su escala por capa, lo que supone 137.803 parámetros menos que su hermano PMX-K16.

El entrenamiento se realizó desde cero sobre OpenWebText con un presupuesto fijo de 532.480.000 tokens (32.500 pasos, batch 32, secuencia 512), idéntico al de todas las variantes de la escalera, con la misma semilla, corpus, tokenizador y lotes de validación, lo que permite comparaciones emparejadas. No se menciona RLHF, DPO ni ajuste por instrucciones: es un modelo base de investigación. La model card reporta salud de entrenamiento estable: ningún paso omitido, ningún disparo de watchdog o de picos, y la norma global del gradiente superó 1,0 en 33 de 650 pasos registrados (máximo 2,44 en el paso 6.300), ninguno después del paso 22.200.

## Capacidades

- Generación de texto autoregresiva en inglés, en modo de modelo base (no ajustado por instrucciones).
- Modelado de lenguaje y cálculo de perplejidad sobre OpenWebText y corpus similares en inglés.
- Investigación de mecanismos: ablación de la fuerza de pares, comparación de orden de integración y estudio de escalera con presupuesto de tokens igualado.
- Integración exacta de pozos de modo Poisson y dinámica de segundo orden con gradientes vivos.
- Capacidad multilingüe: no disponible (solo inglés).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación sobre arquitecturas sin atención: el modelo sirve como punto de comparación controlado frente a transformers de tamaño similar (por ejemplo, la rama `gpt2-matched` de la escalera) para medir si un modelo conservativo lagrangiano puede igualar la perplejidad de un transformer con el mismo presupuesto de datos.
- Ablación de mecanismos en publicaciones: al compartir datos, semilla, tokenizador y lotes de validación con PMX-K16 y las variantes de primer orden, permite análisis emparejados de la contribución de la fuerza de pares y del orden del integrador sin confundidores.
- Reproducción de estudios preinscritos: las predicciones (identificadores PN1, etc.) se registraron antes del entrenamiento y se confirmaron el mismo día, lo que lo hace útil como caso de estudio de metodología experimental reproducible en IA.
- Evaluación de perplejidad en inglés sobre OpenWebText: el modelo puede usarse para medir PPL en la partición de validación con bloques de 512 tokens, con un valor establecido de 54,21 (media de las tres últimas evaluaciones de 500 pasos).
- Enseñanza y divulgación de física computacional aplicada a modelos de lenguaje: la formulación lagrangiana, la métrica de Jacobi y el integrador BAOAB son materiales didácticos concretos para explicar dinámicas conservativas en aprendizaje automático.
- Línea base para experimentos de generación 3: cualquier nueva variante de la escalera (cambios en el número de pozos, canales ξ o esquema de integración) puede compararse contra este modelo como referencia de "segundo orden sin fuerza de pares".

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Modelo | Orden | Fuerza de pares | Parámetros | PPL asentada | Frente a este modelo | Frente a GPT-2 |
|---|---|---:|---:|---:|---:|---:|
| Este modelo (PMX-K16-NP) | segundo | ninguna | 76.440.514 | 54,21 | — | 1,088× |
| PMX-K16 | segundo | entrenada | 76.578.318 | 54,24 | −0,06 % | 1,089× |
| FO-b-PMX-K16-NP | primero | ninguna | 76.440.514 | 53,39 | +1,54 % | 1,072× |
| FO-b-PMX-K16 | primero | entrenada | 76.578.318 | 53,73 | +0,89 % | 1,079× |
| SR2-NP (sin pozos) | segundo | ninguna | 76.434.307 | 58,51 | −7,35 % | 1,175× |
| Rama gpt2-matched | — | — | no disponible | 49,81 | +8,83 % | 1,000× |

Notas del autor: la PPL asentada es la media de las tres últimas evaluaciones (54,19; 54,31; 54,12); la mejor fue 52,26 en el paso 31.000, un lote de evaluación fácil para todas las ejecuciones de la escalera (PMX-K16 también obtiene 52,28 allí). El modelo tiene 137.803 parámetros menos que PMX-K16. El diseño 2×2 de orden y fuerza de pares queda completo: sin fuerza de pares, el modelo de segundo orden asienta un 0,06 % por debajo de PMX-K16, mientras que el de primer orden asienta un 0,63 % por debajo de FO-b-PMX-K16. Apagar la fuerza de pares en el PMX-K16 ya entrenado cuesta +1,71 % en 16 ventanas de validación, pero entrenar sin ella no empeora el resultado: el modelo entrenado depende de un mecanismo que no necesita. El primer orden sigue por delante sin fuerza de pares (FO-b-PMX-K16-NP está un 1,5 % por debajo de este modelo). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,3 GB de pesos (76,44 M × 4 bytes), más activaciones y estados del integrador; el repo ocupa 0,9 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0,15 GB de pesos más overhead; en cuantización de 8 bits o 4 bits sería aún menor, aunque no se documentan formatos de cuantización.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada por tamaño; también CPU. No se especifican requisitos de GPU de datacenter.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño de 76 M de parámetros.
- Opciones de despliegue: la librería declarada es PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura no transformer es improbable que funcionen sin adaptación. El despliegue esperado es mediante código PyTorch propio del proyecto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (OpenWebText val) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (PMX-K16-NP) | 76,44 M | no disponible (evaluado a 512) | 54,21 | cc-by-4.0 | Hugging Face |
| PMX-K16 | 76,58 M | no disponible (evaluado a 512) | 54,24 | cc-by-4.0 | Hugging Face |
| FO-b-PMX-K16-NP | 76,44 M | no disponible (evaluado a 512) | 53,39 | cc-by-4.0 | Hugging Face |
| Rama gpt2-matched | no disponible | no disponible | 49,81 | no disponible | Hugging Face |

La comparativa natural es dentro de la propia escalera SemSimula, ya que no hay modelos externos de arquitectura conservativa equivalente documentados en la información disponible. Frente a la rama `gpt2-matched` (referencia transformer de tamaño emparejado), este modelo queda un 8,83 % por encima en perplejidad.

## Limitaciones y advertencias

- Es un modelo de investigación, no un asistente: no está ajustado por instrucciones ni con RLHF/DPO, por lo que la generación libre será poco útil fuera de experimentos.
- Solo inglés; no hay capacidades multilingües documentadas.
- Riesgo de alucinación: no evaluado en la información disponible; como modelo base de 76 M de parámetros, la coherencia factual será limitada.
- Sesgos conocidos: no documentados; el corpus OpenWebText hereda los sesgos de texto web en inglés.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero al ser un artefacto de investigación conviene revisar los términos del corpus OpenWebText subyacente.
- Longitud de contexto: no se documenta ventana máxima; las evaluaciones usan bloques de 512 tokens.
- Compatibilidad de despliegue: al ser no transformer y sin formatos GGUF/safetensors documentados, las herramientas estándar (vLLM, llama.cpp, Ollama, TGI) probablemente no lo soportan sin trabajo adicional.
- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados (`verified: false`).
- El modelo depende de mecanismos que no necesita (la fuerza de pares entrenada en su hermano PMX-K16 no aporta mejora medible en segundo orden), lo que advierte contra interpretar mejoras pequeñas como señal robusta.
- La conclusión principal (la fuerza de pares no aporta en segundo orden) se basa en diferencias de perplejidad del 0,06 %, dentro de la variabilidad entre evaluaciones (54,12 a 54,31), por lo que debe tratarse con cautela estadística.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2
- PMX-K16 (modelo padre): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- FO-b-PMX-K16-NP (relativo de primer orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2-fob
- FO-b-PMX-K16 (relativo de primer orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- SR2-NP (sin pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Rama gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (escalera de gradientes vivos): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección primer frente a segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Nota de etapa 3f (configuración y puntuación): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3f_PMX_K16_Without_Pair_Force.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
