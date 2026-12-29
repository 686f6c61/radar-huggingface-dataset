# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob-2b

## Resumen

FO-b-2B es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro del proyecto semsimula. Se trata de una variante "first-order" del modelo SR2-2B: una red de dos capas de 76,57 millones de parámetros que no usa bloques de atención ni arquitectura transformer, sino un formalismo de mecánica lagrangiana conservativa con potencial escalar, donde cada capa evoluciona como un flujo de gradiente de primer orden en lugar de la dinámica de segundo orden del modelo original.

El modelo se entrena sobre OpenWebText con exactamente 2,13 mil millones de tokens y alcanza una perplexity de validación de 49,84 con bloques de 512 tokens, lo que lo sitúa un 2,6% por detrás de su gemelo de segundo orden SR2-2B (48,59). Su relevancia es fundamentalmente metodológica: forma parte de un estudio escalonado ("ladder study") con predicciones pre-registradas que compara modelos de primer y segundo orden con el mismo presupuesto de tokens, semilla y calendario de learning rate, para medir qué aporta la inercia en este tipo de modelos conservativos.

El modelo está orientado a investigación en arquitecturas alternativas al transformer (energy-based models, dinámica de Fock, potencial gaussiano anisotrópico), no a despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atención; modelo conservativo lagrangiano de dos capas con potencial escalar (step de primer orden tipo flujo de gradiente) |
| Parametros totales | 76.572.110 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (tamaño de bloque de evaluación); máxima no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repo de 3,1 GB); safetensors no indicado |

## Arquitectura y entrenamiento

El modelo es una ablación de mecanismo: sustituye el paso de segundo orden (con velocidad e inercia) de SR2-2B por un flujo de gradiente puro de primer orden. En cada paso de capa, los modos rígidos del potencial Vθ se relajan de forma exacta y el resto de fuerzas aplican la actualización h ← h + (Δt²/2m) f(h), sin variable de velocidad. El modelo conserva el potencial gaussiano anisotrópico, el par de fuerzas y el formalismo de fock/parflm del linaje original; la métrica riemanniana de Jacobi y las geodésicas se mencionan en las etiquetas del modelo. El parámetro de amortiguación γ queda sin uso en esta variante de primer orden y no añade parámetros respecto a SR2.

El entrenamiento usa 2.129.920.000 tokens exactos (130.000 pasos × 32 × 512), ventanas aleatorias de un pool de 2,0 mil millones de tokens de OpenWebText, con el mismo calendario de learning rate, batches, ventanas de evaluación y semilla que SR2-2B, lo que permite una comparación emparejada por paso. Los datos de entrenamiento son únicamente OpenWebText; no se menciona RLHF ni DPO. El estudio incluye llamadas pre-registradas (TL6, TL5, TL3, TL4, FD1, FD2) registradas antes de los entrenamientos: TL6 y FD2 fallaron, FD1 acertó y TL5 falló.

## Capacidades

- Generación de texto autoregresiva en inglés, con calidad de investigación (perplexity de validación 49,84 en OpenWebText a bloque 512).
- Modelado de lenguaje a nivel de carácter o token sobre ventanas de 512 tokens.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Sin capacidades multimodales (visión, audio) ni modo "thinking".
- Multilingüe no: únicamente inglés.

## Casos de uso

- Estudio de ablación de mecanismo: comparar el coste de eliminar la inercia en modelos conservativos emparejando pasos y tokens con SR2-2B, útil para investigar si la dinámica de segundo orden aporta ganancia frente al flujo de gradiente puro.
- Reproducción de investigación pre-registrada: permite verificar las predicciones TL/FD publicadas en el repositorio semsimula-paper con el mismo seed y calendario.
- Didáctica de modelos de energía y mecánica lagrangiana aplicada a NLP: sirve como implementación de referencia de un LM conservativo sin bloques de atención.
- Línea base para arquitecturas no transformer en el rango de ~77M parámetros: punto de comparación frente a GPT-2 matched (33,7M parámetros, 8 capas) en el ladder.
- Experimentos de evaluación de perplexity con bloques fijos de 512 en OpenWebText para validar protocolos de evaluación de la familia semsimula.
- Investigación sobre convergencia y relajación de modos rígidos: el paso de primer orden relaja exactamente los modos rígidos de Vθ, lo que puede interesar en estudios de estabilidad numérica de modelos físicos.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index no verificado):

| Modelo | Capas | Tokens | Perplexity (settled, bloque 512) | Diferencia frente a este modelo |
|---|---|---|---|---|
| FO-b-2B (este modelo) | 2 | 2,13B | 49,84 | — |
| SR2-2B (mismo modelo en segundo orden) | 2 | 2,13B | 48,59 | +2,6% |
| FO-b-OWT (este modelo a 0,53B tokens) | 2 | 0,53B | 61,16 | −18,5% |
| SR2 (SR2-2B a 0,53B tokens) | 2 | 0,53B | 58,32 | −14,5% |
| PMX-K16-2B (SR2-2B con 16 pozos de modo Poisson) | 2 | 2,13B | 43,34 | +15,0% |
| GPT-2 matched 2B (G2B) | 8 | 2,13B | 42,69 | +16,7% |

- La perplexity "settled" de 49,84 es la media de las tres últimas evaluaciones (49,60 / 50,40 / 49,52); mejor valor 48,87 en el paso 126.500; valor final 49,52.
- La brecha frente a SR2-2B es de 0,0255 nats (ln(49,84 / 48,59)); a 0,53B tokens la brecha era de 0,0475 nats.
- En el estudio pre-registrado: TL6 (SR2-2B >4,9% mejor) falló; FD1 (FO-b-2B por detrás al final de la fase estable) acertó con 62,31 frente a 60,54; FD2 falló (ganancia de decaimiento 0,223 nats frente al umbral de 0,220); TL5 falló (0,223 frente a 0,220 nats).
- No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo de pesos ocupa 3,1 GB, lo que apunta a pesos en fp32 para ~76,57M parámetros; en ese formato serían necesarios ~3 GB de VRAM más el footprint de activaciones. En fp16/bf16 bajaría a ~0,15 GB de pesos si se convirtiera manualmente.
- GPU recomendadas: cualquier GPU consumer con ≥4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en fp32; GPU de datacenter (A100, H100) innecesarias para inferencia.
- Cabe en GPU consumer sin cuantización (fp32) y con holgura.
- Opciones de despliegue: no se documentan; el modelo es PyTorch con arquitectura custom sin bloque de atención, por lo que vLLM, TGI y Ollama no lo soportan sin implementación del modelo. llama.cpp no aplicable sin conversión a GGUF (no disponible).
- Latencia y throughput estimados: no disponible. La arquitectura de dos capas y 77M parámetros sugiere latencias bajas, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Capas | Tokens | Perplexity (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FO-b-2B (este modelo) | 76,57M | 2 | 2,13B | 49,84 | CC-BY-4.0 | Hugging Face |
| SR2-2B | 76,57M | 2 | 2,13B | 48,59 | no disponible | Hugging Face |
| PMX-K16-2B | no disponible | 2 | 2,13B | 43,34 | no disponible | Hugging Face |
| GPT-2 matched 2B (G2B) | 33,7M | 8 | 2,13B | 42,69 | no disponible | Hugging Face |
| FO-b-OWT | 76,57M | 2 | 0,53B | 61,16 | no disponible | Hugging Face |

Los ratios con GPT-2 matched son orientativos; el autor advierte explícitamente que no son una comparación de eficiencia homogénea.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes; no verificado por terceros ni validado en producción.
- Sin soporte de longitudes de contexto superiores a 512 tokens documentadas.
- Rendimiento inferior a su gemelo de segundo orden SR2-2B (+2,6% de perplexity) y muy inferior a PMX-K16-2B (+15,0%) y a GPT-2 matched (+16,7%) en el mismo presupuesto de tokens.
- Solo inglés; sin datos de sesgo, alucinación ni comportamiento en dominios fuera de OpenWebText.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está pensado para tareas de usuario final.
- Arquitectura no estándar (sin atención): no funciona con los frameworks de inferencia habituales (vLLM, TGI, Ollama, llama.cpp) sin trabajo adicional.
- No hay datos publicados de cuantización ni de formatos alternativos (GGUF, safetensors).
- Las predicciones del estudio pre-registrado tuvieron fallos (TL6, FD2, TL5), lo que limita la confianza en las conclusiones extrapoladas.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob-2b
- SR2-2B (segundo orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b
- FO-b-OWT (0,53B tokens): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- SR2 (0,53B tokens): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- PMX-K16-2B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-2b
- GPT-2 matched 2B: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-2b
- Colección 2B tokens: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Notas de entrenamiento (Two_Billion_Token_Runs.md): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Two_Billion_Token_Runs.md
- Notas de primer orden a 2B (FO_b_at_2B_Two_Layers.md): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/FO_b_at_2B_Two_Layers.md
- Repositorio principal: https://github.com/dimitarpg13/semsimula-paper
