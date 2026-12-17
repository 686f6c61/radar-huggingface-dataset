# dimitarpg13/semsimula-ladder-ts-d384-gpt2-matched

## Resumen

`semsimula-ladder-ts-d384-gpt2-matched` es un modelo de lenguaje tipo GPT-2 de 33,7 millones de parámetros desarrollado por dimitarpg13 como referencia (*baseline*) dentro de la serie de estudios "Semantic Simulation" (SemSimula). Concretamente, es el mismo GPT-2 que el autor usa como referencia sobre OpenWebText, pero entrenado sobre el corpus TinyStories con el mismo presupuesto de tokens y el mismo calendario de entrenamiento que los modelos Semantic Simulation de tercera generación, de modo que sus perplejidades puedan compararse directamente contra un transformer estándar.

El modelo resuelve un problema metodológico: aislar el efecto de las innovaciones arquitectónicas de los modelos SemSimula (potenciales escalares, pozos de modo Poisson, formulaciones de primer y segundo orden) frente a un transformer convencional con idéntico presupuesto de entrenamiento (315,39 millones de tokens) y datos. Su relevancia es, por tanto, experimental y de investigación reproducible, no de despliegue en producción.

Arquitectura transformer GPT-2 con dimensión de modelo d = 384 y 8 capas, entrenado exclusivamente en inglés sobre TinyStories, con licencia CC-BY-4.0 y pesos en formato PyTorch (`.pt`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer GPT-2 (d = 384, L = 8) |
| Parámetros totales | 33,7 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`.pt`, `checkpoints/gpt2_baseline_best.pt`) |

## Arquitectura y entrenamiento

Se trata de un transformer GPT-2 estándar con d = 384 y 8 capas, definido íntegramente en la celda 3 del notebook de reproducción (`colab_matched_gpt2_baseline_openwebtext.ipynb`). No incorpora mecanismos de atención lineal, decodificación especulativa ni componentes de tipo SSM o híbridos: es un transformer de atención completa clásico que sirve como control experimental.

El entrenamiento utilizó exactamente 315.392.000 tokens (19.250 pasos × batch 32 × bloque 512) procedentes de la caché de TinyStories del proyecto (el split de entrenamiento completo, unos 0,47B de tokens GPT-2, es decir, aproximadamente 0,67 pasadas sobre los datos). El calendario es WSD (*warmup-stable-decay*): warmup lineal durante el 5% de 16.250 pasos (hasta el paso 812), tasa de aprendizaje máxima de 1,2e-03 mantenida hasta el 65% (paso 10.562), decaimiento coseno hasta el suelo de 6e-05 en el paso 16.250, y 3.000 pasos adicionales en el suelo. La ejecución se realizó en una única sesión de Colab sobre una A100 durante 1,6 horas (0,30 s por paso), con 38 evaluaciones y sin picos de pérdida. No se menciona RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada a narrativa simple (cuentos infantiles de TinyStories).
- Modelado de lenguaje y cálculo de perplejidad sobre texto en inglés.
- Reproducción completa del entrenamiento mediante notebook autocontenido.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (*thinking*), visión ni audio.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Referencia experimental en estudios de ablación: se emplea como control para medir cuánto mejora o empeora una variante arquitectónica (por ejemplo, los modelos SemSimula de primer y segundo orden) con el mismo presupuesto de tokens, comparando perplejidades directamente.
- Validación de pipelines de evaluación de perplejidad: sirve para verificar que un script de evaluación reproduce el valor de referencia de 4,47 sobre los primeros 2M de tokens del split de validación de TinyStories.
- Investigación sobre dinámica de entrenamiento: el registro por paso (`results/training_log.jsonl`) permite estudiar curvas de pérdida con calendario WSD y detectar inestabilidades en modelos pequeños.
- Docencia y formación en LLM: con 33,7M de parámetros y un entrenamiento de 1,6 horas en una A100, es un caso práctico asequible para explicar tokenización, calendarios de tasa de aprendizaje y evaluación de perplejidad.
- Generación de cuentos infantiles en inglés de forma experimental: el modelo está entrenado sobre TinyStories y puede producir narrativas cortas coherentes con ese dominio, aunque sin ajuste por instrucciones.
- Reproducción de resultados científicos: el notebook autocontenido y los logs completos permiten replicar el experimento en entornos con GPU única, algo útil para revisión por pares o verificación independiente.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Modelo (TinyStories, 315M tokens) | Perplejidad asentada | Diferencia frente a este modelo |
|---|---:|---:|
| **Este modelo** (GPT-2, d = 384, L = 8, 33,7M) | **4,47** | — |
| SO-TS (Semantic Simulation, segundo orden, sin pozos, L = 2, 76,6M) | 5,16 | +15,4% |
| FO-TS (el mismo, primer orden entre capas) | 5,13 | +14,8% |
| PM2-TS (segundo orden, 2 pozos de modo Poisson, L = 2, 76,6M) | 4,99 | +11,6% |
| FO-b-PM2-TS (el mismo, entrenado como flujo de gradiente de primer orden) | 4,96 | +11,0% |

La perplejidad "asentada" es la media de las evaluaciones en los pasos 18.000, 18.500 y 19.000 (4,47, 4,47 y 4,46), con mejor valor y valor final de 4,46 en el paso 19.000. Se evalúa con bloque 512 sobre los primeros 2M de tokens del split de validación de TinyStories.

Curva de entrenamiento (perplejidad de validación):

| Paso | Perplejidad | Fase |
|---:|---:|---|
| 500 | 20,81 | warmup |
| 1.000 | 10,68 | constante |
| 5.000 | 6,03 | constante |
| 10.500 | 5,47 | fin de fase constante |
| 13.000 | 5,07 | decaimiento |
| 16.000 | 4,52 | fin del decaimiento |
| 17.000 | 4,49 | suelo |
| 18.000 | 4,47 | suelo |
| 19.000 | 4,46 | suelo, última evaluación |

Como orientación, el autor indica que el mismo GPT-2 sobre OpenWebText se asienta en 48,37 (W2) y el núcleo de segundo orden sin pozos en 58,32 (+21%); en TinyStories el núcleo queda un 15% por detrás y entre un 11,0% y un 11,6% con dos pozos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 33,7M de parámetros en precisión completa (FP32) los pesos ocupan aproximadamente 135 MB, y en FP16 unos 67 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: el entrenamiento se ejecutó en una A100 (1,6 h, 0,30 s por paso); para inferencia cualquier GPU consumer moderna es sobrada.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de VRAM (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: los pesos están en PyTorch (`.pt`), no en safetensors ni GGUF; sería necesario convertirlos para usar vLLM, llama.cpp, Ollama o TGI. El notebook incluye la definición del modelo en la celda 3.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Perplejidad TinyStories | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `semsimula-ladder-ts-d384-gpt2-matched` (este modelo) | 33,7M | 8 | 4,47 | CC-BY-4.0 | Hugging Face |
| SO-TS (`semsimula-ladder-live-ts-d384-l2-none-norc-sr2`) | 76,6M | 2 | 5,16 | No disponible | Hugging Face |
| FO-TS (`...-sr2-fo`) | 76,6M | 2 | 5,13 | No disponible | Hugging Face |
| PM2-TS (`...-pm2-pmx16-sr2`) | 76,6M | 2 | 4,99 | No disponible | Hugging Face |
| FO-b-PM2-TS (`...-pm2-pmx16-sr2-fob`) | 76,6M | 2 | 4,96 | No disponible | Hugging Face |

Todos los modelos comparables pertenecen al mismo proyecto SemSimula y comparten presupuesto de tokens (315M) y datos (TinyStories), por lo que la comparación es homogénea en datos y entrenamiento, pero no en arquitectura ni en número de parámetros.

## Limitaciones y advertencias

- Un solo seed: los resultados provienen de una única ejecución, sin intervalo de confianza entre semillas.
- Es una referencia, no un transformer ajustado: la tasa de aprendizaje máxima se validó en OpenWebText, no en TinyStories.
- Dominio muy restringido: entrenado solo con TinyStories, produce narrativas infantiles simples y no es adecuado para tareas generales de lenguaje.
- Solo inglés: no hay capacidades multilingües documentadas.
- Riesgo de alucinación: como cualquier modelo de lenguaje pequeño, puede generar contenido plausible pero incorrecto; en su dominio (cuentos) el riesgo es bajo pero no nulo.
- No está ajustado por instrucciones (no hay RLHF/DPO documentado), por lo que no debe esperarse comportamiento de asistente.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero conviene revisar las condiciones del dataset TinyStories (licencia propia del dataset) antes de redistribuir derivados.
- Pesos en `.pt` (pickle de PyTorch): requieren conversión a safetensors o GGUF para despliegue seguro y eficiente en herramientas estándar.
- El modelo seguía mejorando ligeramente en el paso 19.000 (caída de 0,012 nats entre los pasos 16.000 y 19.000 frente a una desviación residual de 0,001), por lo que el valor asentado es, si acaso, generoso con los modelos comparados.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-ts-d384-gpt2-matched
- Referencia OpenWebText del mismo GPT-2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- SO-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- FO-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- PM2-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2
- FO-b-PM2-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Notas complementarias (GitHub): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
