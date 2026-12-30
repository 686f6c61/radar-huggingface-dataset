# FrontierAIOSS/BCN-1-Unfiltered

## Resumen

BCN-1-Unfiltered es un modelo de lenguaje de aproximadamente 492 millones de parametros (486,12M verificados: 14,06M en el nucleo y 472,06M en el banco de conocimiento) desarrollado por Talmeez Ahmad en la organizacion FrontierAI. Su particularidad es que no utiliza PyTorch ni una arquitectura Transformer densa: esta implementado en C11 puro y CUDA estricto (`sm_89`), con una arquitectura propia denominada Butterfly CPU Network (BCN) que separa el razonamiento (8 capas Monarch Butterfly) de la memoria (un banco Product-Key de 589.824 ranuras).

El modelo se presenta como una variante "unfiltered", con una personalidad comica y sarcastica que incluye lenguaje soez explicito, orientada a generar "roasts" sobre tecnologia, frameworks y practicas de ingenieria. Se entreno desde inicializacion aleatoria durante 15 minutos en una unica GPU consumer RTX 4060 Ti de 8 GB, con un 25% de datos de replay general, matematicas y procedencia. Es relevante principalmente como experimento de arquitectura y de eficiencia de entrenamiento (cero offload del optimizador por PCIe, 3874 tok/s, sin dependencias de PyTorch) mas que como modelo de proposito general.

La ficha se basa unicamente en la model card publicada en Hugging Face; no hay informacion adicional verificable sobre el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Butterfly CPU Network (BCN): 8 capas Monarch Butterfly (d_model=768, d_ffn=1536, B=8, rango completo en 2 etapas) + Butterfly Dual-Buffer Recall en capas alternas + banco Product-Key en la capa 4 |
| Parametros totales | 486,12M (nucleo 14,06M / banco 472,06M); la model card indica "~492M" en la descripcion |
| Parametros activos | no disponible (no es MoE; el banco PKM usa recuperacion dispersa Top-16 por token, pero no se declara un conteo de parametros activos) |
| Longitud de contexto | no disponible (la atencion Butterfly DBR usa 384 ranuras de recall fijas: 256 recientes + 128 archivadas, independientemente de la longitud de contexto) |
| Tipos de cuantizacion | Pesos del banco en SFP4_E2M1 (4 bits con exponente de 2 bits y mantisa de 1 bit); no se detallan otros formatos de cuantizacion |
| Idiomas soportados | no disponible (todos los ejemplos de la model card estan en ingles) |
| Licencia | MIT |
| Formato de pesos | Checkpoint propietario `BCN1` (fichero `bcn_1_unfiltered.bin`, 281,1 MiB) mas `vocab.bin`; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura BCN separa explicitamente el calculo de razonamiento del almacenamiento de conocimiento. El nucleo son 8 capas Butterfly de tipo Monarch con dos etapas de rango completo (`B=8`), dimension de modelo 768 y dimension de FFN 1536. Cada segunda capa incorpora Butterfly Dual-Buffer Recall (DBR), un mecanismo de atencion con coste declarado O(1) y plano que mantiene 256 ranuras recientes y 128 archivadas (W1=256, M2=128), lo que da 384 ranuras de recall maximo con independencia de la longitud de la secuencia. En la capa 4 se inserta un banco central de conocimiento de tipo Product-Key Memory (PKM) de 768 x 768 = 589.824 ranuras con 800 dimensiones por entrada y recuperacion dispersa Top-16 por token, almacenado en formato SFP4_E2M1. El entrenamiento se realiza con un optimizador propio, ButterflyOpt, de estado block-scaled y RMS cuadrado por ranura para el PKM, disenado para no requerir offload del estado del optimizador por PCIe (0 B de offload) y sin aritmetica ternaria de 1,58 bits.

El modelo se entreno desde inicializacion aleatoria durante 15 minutos en una RTX 4060 Ti de 8 GB, con una mezcla de datos que incluye un 25% de replay general, matematicas y procedencia; la model card no detalla el numero total de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. Las metricas verificadas que reporta el autor son: pico de VRAM de 1736,5 MiB sobre 8187,5 MiB, throughput de 3874 tok/s, perdida de entrenamiento de la etapa entre 9,0608 y 0,0665 (minimo 0,0372), 291.991 de 589.824 ranuras PKM activas (49,50%), y perdida de validacion retenida de 2,1208 con perplejidad 8,34. Estas cifras corresponden a un entrenamiento corto desde cero, por lo que no son comparables con modelos preentrenados a gran escala.

## Capacidades

- Generacion de texto en ingles con una personalidad comica, sarcastica y con lenguaje soez explicito ("unfiltered"), orientada a "roasts" de tecnologia, frameworks, errores y reuniones corporativas.
- Conversacion basica de un turno: los ejemplos de la model card muestran respuestas a preguntas simples sobre identidad, arquitectura y temas de desarrollo.
- Discusion de conceptos de sistemas y arquitectura (por ejemplo, explicar el propio modelo, mencionar cuantizacion, KV cache o AdamW denso).
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- No se declara soporte multilingue; los ejemplos estan en ingles.
- No se declaran capacidades de vision, audio, modo "thinking" ni razonamiento matematico formal; el replay incluye matematicas, pero la model card no reporta resultados en tareas matematicas.

## Casos de uso

- Evaluacion de arquitecturas alternativas al Transformer: el modelo sirve como implementacion de referencia de una arquitectura Butterfly + PKM en C11/CUDA, util para investigadores que quieran comparar coste de memoria y atencion frente a un Transformer denso a igual presupuesto de hardware.
- Entrenamiento con presupuesto minimo en GPU consumer: el entrenamiento completo en una RTX 4060 Ti de 8 GB con 0 B de offload del optimizador y 1736,5 MiB de pico de VRAM lo hace adecuado como banco de pruebas para experimentos de optimizadores de bajo estado y entrenamiento sin PCIe.
- Estudio de atencion de coste O(1) con ranuras fijas: las 384 ranuras de recall (256 recientes + 128 archivadas) permiten experimentar con politicas de archivo y recall que no dependen de la longitud de contexto.
- Investigacion sobre Product-Key Memory dispersa: el banco de 589.824 ranuras con Top-16 por token y 49,50% de ranuras activas es un caso practico para estudiar la ocupacion y la especializacion de memorias asociativas en modelos pequenos.
- Generacion de contenido satirico sobre tecnologia en entornos controlados: la personalidad con lenguaje soez encaja en demos internas, bots de humor para comunidades tecnicas o analisis de opinion informal, siempre con aviso de contenido explicito.
- Demostracion tecnica de despliegue sin PyTorch: el binario `bcn_gen.exe` con parametros `--temp`, `--top-p` y `--rep-penalty` permite ilustrar inferencia nativa en C11 + CUDA, util en talleres sobre cuantizacion de 4 bits y dependencias minimas.
- Prototipado de pipelines de bajo consumo de memoria: el checkpoint de 281,1 MiB permite probar el modelo en equipos con VRAM reducida o en entornos donde no sea posible instalar PyTorch.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros). Solo se reportan metricas internas de entrenamiento y de validacion:

| Metrica | Valor |
|---|---|
| Parametros totales | 486,12M (nucleo 14,06M / banco 472,06M) |
| Tamano de checkpoint | 281,1 MiB (`BCN1`) |
| Pico de VRAM (RTX 4060 Ti 8 GB) | 1736,5 / 8187,5 MiB |
| Offload del optimizador por PCIe | 0 B |
| Throughput | 3874 tok/s |
| Perdida de entrenamiento (etapa / final / minimo) | 9,0608 / 0,0665 / 0,0372 |
| Ranuras PKM activas | 291.991 / 589.824 (49,50%) |
| Perdida de validacion retenida / PPL | 2,1208 / 8,34 |

No se han publicado resultados de benchmarks estandar en la informacion disponible, por lo que no es posible comparar el rendimiento en tareas de lenguaje con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica una cifra de inferencia; el checkpoint pesa 281,1 MiB y el pico durante el entrenamiento fue de 1736,5 MiB en una RTX 4060 Ti de 8 GB. Con SFP4_E2M1 en el banco y un nucleo de 14,06M de parametros, el modelo es desplegable en GPUs consumer con holgura, pero no se ofrecen medidas de VRAM de inferencia.
- GPUs recomendadas: el codigo CUDA se compila para `sm_89` (arquitectura Ada Lovelace), por lo que se esperan RTX 40 series (incluida la RTX 4060 Ti de 8 GB usada en entrenamiento). No se indica soporte para A100, H100 u otras arquitecturas; no disponible.
- GPU consumer: si cabe en una RTX 4060 Ti de 8 GB segun el propio entrenamiento del autor (pico 1736,5 MiB); no se han verificado otros modelos de tarjeta.
- Opciones de despliegue: exclusivamente el binario propio `bcn_gen.exe` compilado con `build_bcn_release.bat` (C11 + CUDA). No se declara soporte de vLLM, llama.cpp, Ollama, TGI ni Transformers, ya que la libreria es `custom` y el formato es `BCN1`.
- Latencia y throughput: 3874 tok/s reportado por el autor, sin especificar si corresponde a preentrenamiento, inferencia o que tamano de lote; la latencia no esta disponible.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables en la informacion proporcionada, ni el autor incluye comparaciones con otros modelos. Se indica la comparativa como no disponible.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BCN-1-Unfiltered | 486,12M (14,06M nucleo + 472,06M banco) | no disponible (384 ranuras de recall fijas) | PPL de validacion 8,34; sin benchmarks estandar | MIT | Hugging Face (repo de 0,3 GB) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenamiento muy limitado: 15 minutos desde inicializacion aleatoria en una unica RTX 4060 Ti de 8 GB con solo un 25% de replay general, matematicas y procedencia. La perplejidad de validacion de 8,34 indica una calidad de lenguaje muy por debajo de modelos preentrenados a escala y sugiere un alto riesgo de generar texto incoherente o repetitivo.
- La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, lo que impide evaluar cobertura y sesgos.
- Contenido explicito: el modelo esta disenado para incluir lenguaje soez, insultos y sarcasmo; no es apto para entornos con requisitos de moderacion sin un filtro adicional.
- Riesgo de alucinacion: no se reportan evaluaciones de factualidad; el banco PKM tiene un 49,50% de ranuras activas y el entrenamiento corto favorece la generacion de afirmaciones inventadas, especialmente ante preguntas fuera del dominio visto en los datos.
- Idiomas: solo hay ejemplos en ingles; el soporte multilingue no esta declarado, por lo que no debe asumirse un buen comportamiento en castellano.
- Contexto efectivo: la atencion DBR limita el recall a 384 ranuras (256 recientes + 128 archivadas) con independencia de la longitud de la secuencia; no hay una ventana de contexto declarada.
- Licencia MIT: permite uso comercial y modificacion con atribucion de copyright (Talmeez Ahmad, FrontierAI), pero no exime de las obligaciones de contenido y de moderacion del usuario final.
- Dependencia de hardware y stack: el modelo esta acoplado a C11 + CUDA `sm_89` y a un formato de checkpoint propietario `BCN1`; la portabilidad a PyTorch, otros aceleradores o herramientas estandar de inferencia no esta disponible.
- Modelo de investigacion sin traccion comunitaria: 0 descargas y 0 likes en el momento de la consulta, publicado el mismo dia de su creacion; no hay garantias de mantenimiento ni soporte.
- La propia model card advierte de su alcance honesto ("Honest Scope Note") respecto a la calidad y el contenido del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/FrontierAIOSS/BCN-1-Unfiltered
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios, demos u organizacion adicionales.
