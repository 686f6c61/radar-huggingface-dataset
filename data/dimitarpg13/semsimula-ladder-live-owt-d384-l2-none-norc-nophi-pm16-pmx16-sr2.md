# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2` es un modelo de lenguaje de investigación desarrollado por el usuario `dimitarpg13` dentro del proyecto semsimula. No es un transformer: se presenta como un "conservative language model" basado en mecánica lagrangiana, un potencial escalar y un integrador exacto de segundo orden (BAOAB), con 16 pozos de modo Poisson (PMX-K16) integrados de forma exacta en un flujo amortiguado de segundo orden. Se entrena desde cero sobre OpenWebText sin red de score, sin enrutado top-k y sin potencial de pares (de ahí el sufijo `nophi`).

El modelo pertenece a un estudio de ablación pre-registrado ("ladder study") de tercera generación, con 76.440.514 parámetros y una ventana de contexto de bloque de 512 tokens. Su relevancia es metodológica: sirve para medir, con presupuesto de tokens idéntico (532.480.000 tokens), si el "pair force" aporta algo en un flujo de segundo orden. El resultado declarado por el autor es que no aporta una diferencia medible (perplejidad 54,21 frente a 54,24 de su variante con pair force).

Es un artefacto claramente orientado a investigación reproducible y no a producción: licencia CC-BY-4.0, solo inglés, entrenamiento sobre un único corpus y métricas limitadas a perplejidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención ("attention-free"); modelo conservativo lagrangiano con potencial gaussiano anisotrópico, integrador exacto BAOAB de segundo orden y 16 pozos de modo Poisson (PMX-K16) |
| Parámetros totales | 76.440.514 (entrenables) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluación) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`library_name: pytorch`); repo de 0,9 GB |

## Arquitectura y entrenamiento

La arquitectura se describe en la model card como un modelo de lenguaje conservativo: en lugar de atención, usa un potencial escalar con pozos de modo Poisson (16 pozos, "PMX-K16") integrados exactamente mediante un integrador BAOAB de segundo orden, con métrica de Jacobi y geometría riemanniana. Los tokens se comunican entre sí únicamente a través de cinco canales de contexto ξ enrutados por contenido; en esta variante no hay potencial de pares V_φ, ni cabeza de score, ni enrutado top-k. El nombre codifica la configuración: `d384` (dimensión), `l2` (dos capas), `none`/`norc` (sin mecanismo de routing/conexión indicado), `nophi` (sin pair force), `pm16`/`pmx16` (16 pozos) y `sr2` (segundo orden).

El entrenamiento se realizó desde cero sobre OpenWebText (`Skylion007/openwebtext`) con exactamente 532.480.000 tokens: 32.500 pasos × 32 × 512. Comparte corpus, tokenizador, horario, batches y semilla con PMX-K16, lo que permite comparación emparejada. No se menciona RLHF, DPO ni ajuste por instrucciones. El autor reporta salud del entrenamiento: ningún paso omitido, ningún trigger de watchdog o spike; la norma global del gradiente superó 1,0 en 33 de 650 pasos registrados (6 en warm-up, máximo 2,44 en el paso 6.300) y ninguno después del paso 22.200.

## Capacidades

- Generación de texto autoregresiva en inglés, evaluada mediante perplejidad sobre OpenWebText.
- Modelado de lenguaje a nivel de bloque de 512 tokens.
- Investigación de mecanismos: ablación de "pair force" y comparación de orden (primer vs. segundo orden) con presupuesto de tokens igualado.
- Integración exacta de pozos de modo Poisson (16 pozos) en el flujo dinámico.
- Canales de contexto enrutados por contenido (cinco canales ξ) como único mecanismo de comunicación entre tokens.
- No dispone de tool calling, function calling, modo de razonamiento explícito, visión, audio ni capacidades de agente; no hay evidencia de soporte multilingüe más allá del inglés.

## Casos de uso

- Estudio de ablación controlada: comparar esta variante (`nophi`) con PMX-K16 para medir el efecto del pair force en segundo orden; ambas comparten datos, horario y semilla, por lo que la diferencia de perplejidad es atribuible al mecanismo.
- Reproducción de investigación en modelos conservativos: validar la implementación del integrador BAOAB, la métrica de Jacobi y los pozos de modo Poisson en un entorno PyTorch reproducible.
- Benchmark de perplejidad sobre OpenWebText: usar el split de validación y el bloque de 512 tokens como referencia para nuevas variantes del ladder.
- Exploración de arquitecturas sin atención: servir como línea base no transformer frente a modelos tipo GPT-2 con presupuesto de tokens comparable.
- Análisis de dinámica de entrenamiento: los registros de norma de gradiente y salud del run permiten estudiar estabilidad de integradores de segundo orden en modelos de lenguaje.
- Docencia e ilustración de mecánica lagrangiana aplicada a NLP: el modelo materializa conceptos de potencial escalar, geodésicas riemannianas y espacio de Fock en un artefacto ejecutable.
- No es adecuado para despliegue en aplicaciones de usuario final, atención al cliente, generación de código en producción ni tareas que requieran contexto largo o multilingüismo.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Modelo | Orden | Pair force | Parámetros | PPL asentada (OpenWebText val, bloque 512) | vs GPT-2 |
|---|---|---|---:|---:|---:|
| **Este modelo (PMX-K16-NP)** | Segundo | Ninguno | 76.440.514 | **54,21** | 1,088× |
| PMX-K16 | Segundo | Sí | 76.578.318 | 54,24 | 1,089× |
| FO-b-PMX-K16-NP | Primero | Ninguno | 76.440.514 | 53,39 | 1,072× |
| FO-b-PMX-K16 | Primero | Sí | 76.578.318 | 53,73 | 1,079× |
| SR2-NP (sin pozos) | Segundo | Ninguno | 76.434.307 | 58,51 | 1,175× |
| Brazo `gpt2-matched` | — | — | No disponible | 49,81 | 1,000× |

- "Asentada" es la media de las tres últimas evaluaciones (54,19; 54,31; 54,12); mejor valor 52,26 en el paso 31.000.
- El autor concluye que, en segundo orden, el pair force no aporta una diferencia medible (54,21 frente a 54,24; −0,06 %), mientras que en primer orden su ausencia mejora un 0,63 %.
- No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 76,4 M de parámetros en FP32, los pesos ocupan aproximadamente 306 MB; en FP16/BF16, unos 153 MB. El repositorio completo ocupa 0,9 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y también en CPU.
- Cabe en GPU consumer: sí, con amplio margen, incluso en configuraciones de gama baja.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la librería declarada es PyTorch, por lo que la inferencia requiere cargar los pesos con código propio del proyecto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (OWT val, bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este modelo (PMX-K16-NP) | 76,44 M | 512 | 54,21 | CC-BY-4.0 | Hugging Face |
| PMX-K16 | 76,58 M | 512 | 54,24 | CC-BY-4.0 (según colección) | Hugging Face |
| FO-b-PMX-K16-NP | 76,44 M | 512 | 53,39 | CC-BY-4.0 (según colección) | Hugging Face |
| SR2-NP (sin pozos) | 76,43 M | 512 | 58,51 | CC-BY-4.0 (según colección) | Hugging Face |
| Brazo `gpt2-matched` | No disponible | No disponible | 49,81 | No disponible | Hugging Face |

La comparación natural es dentro del propio ladder semsimula; el brazo `gpt2-matched` es la referencia tipo GPT-2 con presupuesto de tokens igualado y obtiene mejor perplejidad (49,81 frente a 54,21). No se dispone de comparación con modelos de la misma categoría fuera del proyecto.

## Limitaciones y advertencias

- Modelo de investigación: no está ajustado por instrucciones ni con RLHF/DPO; no debe usarse como asistente conversacional.
- Solo inglés; no hay soporte multilingüe documentado.
- Contexto limitado a 512 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo de alucinación no evaluado; las métricas publicadas se limitan a perplejidad.
- Sesgos: entrenado únicamente sobre OpenWebText, con los sesgos propios del corpus; no se documentan análisis de sesgo.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el modelo no ofrece garantías de calidad para producción.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y proceden del propio autor.
- El autor señala que un modelo entrenado con un mecanismo puede depender de él aunque no lo necesite (apagar el pair force en PMX-K16 cuesta +1,71 % en 16 ventanas de validación), lo que advierte sobre interpretar ablaciones en modelos ya entrenados.
- No hay información sobre cuantización, despliegue optimizado ni latencia, lo que dificulta su uso fuera de entornos de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2
- Modelo padre PMX-K16: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Variante de primer orden sin pair force (FO-b-PMX-K16-NP): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2-fob
- Variante de primer orden con pair force (FO-b-PMX-K16): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- Variante sin pozos (SR2-NP): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Brazo GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (live-gradient ladder): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección primer vs. segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Nota de configuración Stage 3f (GitHub): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3f_PMX_K16_Without_Pair_Force.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
