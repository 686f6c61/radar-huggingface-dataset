# AwareLiquid/M1-TinyLlama-Adapter

## Resumen

M1-TinyLlama-Adapter es un adaptador de tipo MT-v2s (multi-timescale liquid neural network) desarrollado por AwareLiquid que se acopla sobre el modelo base congelado TinyLlama-1.1B-Chat-v1.0. Su objetivo es dotar a un transformer de atención estándar de memoria episódica entre ventanas de contexto mediante un estado líquido de tamaño constante, que se transporta entre pasos de decodificación sin crecer con la longitud del contexto. El adaptador añade aproximadamente 8,4 millones de parámetros entrenables, un 0,76 % del total del modelo base.

La propuesta resulta relevante porque aborda una limitación estructural de la atención: los bindings discretos entre ventanas separadas, donde los mecanismos de atención y LoRA puntúan 0,000. El adaptador se inserta cada cuarta capa del decodificador e incorpora decaimiento selectivo dependiente de la entrada y una matriz de memoria asociativa de pesos rápidos. El checkpoint publicado corresponde a 3000 pasos de ajuste supervisado sobre datos bilingües inglés-chino y es el que se sirve en producción como M1 en awareliquid.ai.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer congelado (TinyLlama) + adaptadores residuales MT-v2s con estado líquido recurrente y memoria asociativa de pesos rápidos |
| Parámetros totales | 1,1B (base) + ~8,4M entrenables (0,76 %) |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (el entrenamiento SFT usó secuencias de 768 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés y chino (datos de entrenamiento bilingües EN/ZH) |
| Licencia | MIT para los pesos del adaptador; Apache-2.0 para el modelo base |
| Formato de pesos | Checkpoint `.pt` (PyTorch) de 25,9 MB; no es un módulo PEFT |

Parámetros adicionales del adaptador: inserción cada 4 capas (`mt_every=4`), 13 protofilamentos, 5 escalas temporales, dimensión oculta del mapa 64, escala de inicialización 0,001, configuración v2 con `d_proto` 64, rango 128, decaimiento selectivo activado, dimensión de pesos rápidos 64 y 1 cabeza. LoRA con r=8, alpha=16, dropout 0,05 sobre q/k/v/o.

## Arquitectura y entrenamiento

El adaptador MT-v2s combina un núcleo v2 con decaimiento selectivo dependiente de la entrada, recurrencia multi-escala y una matriz de memoria asociativa de pesos rápidos. Se inserta en cada cuarta capa del decodificador de TinyLlama, que permanece congelado. El estado líquido se propaga entre pasos de decodificación con tamaño constante, de modo que no crece con el contexto. La ablación del autor muestra que la matriz de pesos rápidos constituye la memoria: al eliminarla, el recall entre ventanas cae de 0,553 a 0,008. El decaimiento selectivo supera al estático (0,621 frente a 0,553).

El entrenamiento consistió en 3000 pasos de SFT sobre `tatsu-lab/alpaca` y `shibing624/alpaca-zh` (bilingüe inglés-chino), con longitud de secuencia 768, batch efectivo 16 (2 × grad_accum 8), tasa de aprendizaje 2e-4 con AdamW, weight decay 0,01 y grad clip 1,0. El autor declara explícitamente que no debe reclamarse mejor perplejidad que LoRA (la atribución indica que MT añade aproximadamente cero más allá de LoRA) ni ganancias de contexto largo derivadas del estado, que funciona como memoria episódica K→V y no como reemplazo de contexto.

## Capacidades

- Generación de texto y QA general con el rendimiento de su clase base (suite de capacidades ±1,2 puntos frente al base).
- Recall entre ventanas de contexto mediante el estado líquido: 0,56 ± 0,09 (semillas 0,621 / 0,434 / 0,621) frente a 0,000 estructural de atención y LoRA.
- Memoria episódica K→V persistente entre ventanas, con estado de tamaño constante.
- Persistencia del estado: instantánea a disco, restauración en proceso nuevo sin pérdida (ida y vuelta Δ +0,008 / +0,000; test unitario bit-exacto).
- Capacidades multilingües limitadas a inglés y chino según los datos de entrenamiento.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento extendido, visión o audio: no disponible.

## Casos de uso

- Asistentes conversacionales con memoria entre sesiones: el estado líquido de tamaño constante permite conservar bindings discretos entre ventanas de contexto, algo que la atención del modelo base no puede hacer por sí sola.
- Sistemas de atención al cliente con historial fragmentado: el adaptador mantiene referencias a entidades o datos mencionados en ventanas anteriores sin aumentar el consumo de memoria con la longitud del diálogo.
- Pipelines de recuperación aumentada (RAG) con ventanas separadas: el estado episódico K→V ayuda a enlazar fragmentos recuperados en ventanas distintas cuando la atención puntúa cero en esos bindings.
- Servicios con reanudación de estado: la persistencia sin pérdida (snapshot → disco → restauración bit-exacta) permite pausar y reanudar conversaciones o tareas largas en procesos distintos.
- Prototipos de investigación sobre memoria en transformers: el checkpoint y las ablaciones publicadas sirven para reproducir experimentos de recall entre ventanas comparando decaimiento selectivo frente a estático.
- Despliegue ligero en entornos con recursos limitados: al añadir solo 8,4M de parámetros sobre un base de 1,1B, el modelo completo cabe en GPU de consumo y mantiene el rendimiento de la clase base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de evaluación son las ablaciones internas del autor:

| Métrica | Resultado | Referencia |
|---|---|---|
| Recall entre ventanas (MT-v2s) | 0,56 ± 0,09 | 0,000 estructural (atención/LoRA) |
| Recall entre ventanas sin pesos rápidos | 0,008 | 0,553 con pesos rápidos |
| Decaimiento selectivo vs estático | 0,621 vs 0,553 | La brecha crece con el entrenamiento |
| Suite de capacidades generales | ±1,2 puntos | Modelo base |
| Round-trip de persistencia de estado | Δ +0,008 / +0,000 | Test unitario bit-exacto |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del base (1,1B) y el adaptador (25,9 MB) es previsible que quepa en GPU de consumo, aunque el autor no publica cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el tamaño del modelo base de 1,1B es compatible con tarjetas de gama media, pero no hay datos oficiales.
- Opciones de despliegue: el autor indica que la carga requiere el código del adaptador MT-LNN del repositorio M1 (`serve/server_hf.py`); no es un módulo PEFT y `peft` estándar no puede leerlo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria entre ventanas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M1-TinyLlama-Adapter | 1,1B + 8,4M | No disponible | Sí (recall 0,56) | MIT (adaptador) / Apache-2.0 (base) | Hugging Face, código en GitHub |
| TinyLlama-1.1B-Chat-v1.0 | 1,1B | No disponible | No (0,000 estructural) | Apache-2.0 | Hugging Face |
| AwareLiquid/M1-128M | 128M (híbrido from-scratch) | No disponible | No disponible | No disponible | Hugging Face |
| AwareLiquid/M2-2B | 2B (byte-level, investigación) | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- El autor advierte explícitamente de no reclamar mejor perplejidad que LoRA: la atribución indica que MT añade aproximadamente cero más allá de LoRA.
- Tampoco deben reclamarse ganancias de contexto largo derivadas del estado: dos resultados nulos; el estado es memoria episódica K→V, no un reemplazo de contexto.
- La licencia del repositorio en Hugging Face figura como "no disponible", aunque la model card declara MIT para el adaptador y Apache-2.0 para el base; conviene verificar antes de uso comercial.
- No es un módulo PEFT: requiere el código del repositorio M1 para cargarse, lo que limita la integración con herramientas estándar.
- Idiomas limitados a inglés y chino según los datos de entrenamiento; no hay evaluación multilingüe publicada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el repositorio ocupa 0,0 GB, lo que sugiere un despliegue muy reciente o poco validado por la comunidad.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El recall entre ventanas presenta varianza entre semillas (0,434 a 0,621), por lo que el rendimiento no es uniforme.

## Enlaces

- Hugging Face: https://huggingface.co/AwareLiquid/M1-TinyLlama-Adapter
- Repositorio M1 (código y recetas): https://github.com/AwareLiquid/M1
- Discusiones: https://github.com/AwareLiquid/M1/discussions
- Issues: https://github.com/AwareLiquid/M1/issues
- Contexto de arquitectura (M2): https://github.com/AwareLiquid/M2
- Modelo relacionado M1-128M: https://huggingface.co/AwareLiquid/M1-128M
- Modelo relacionado M2-2B: https://huggingface.co/AwareLiquid/M2-2B
- Adaptador relacionado O1-Qwen05: https://huggingface.co/AwareLiquid/O1-Qwen05-Adapter
- Paper MT-LNN (PDF): https://huggingface.co/EverestAn/MT-LNN/resolve/main/mt_lnn_arxiv.pdf
- Paper MT-LNN en chino (PDF): https://huggingface.co/EverestAn/MT-LNN/resolve/main/mt_lnn_arxiv_zh.pdf
- Servicio en producción: https://awareliquid.ai
