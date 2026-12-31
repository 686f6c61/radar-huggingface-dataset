# mnnlllw/Kesayri-0.1

## Resumen
Kesayri 0.1 es una familia de dos modelos de lenguaje decoder-only entrenados desde cero por el autor mnnlllw: Celestine 106M (modelo principal) y Sango 33M (prueba de concepto). Ambos se construyen con tokenizador BPE propio (32 768 tokens), pipeline de datos y bucle de entrenamiento propios, sin pesos prestados de terceros.

La propuesta tecnica gira en torno a dos ejes ortogonales: profundidad recurrente anclada (1 a 4 pasos del mismo bloque Middle reinyectando el Prelude) con salida temprana destilada por KL y copia de KV en tiempo de inferencia (CALM KV-copy); y una memoria asociativa de pesos rapidos tipo Plastic Delta Memory x2 con actualizaciones por chunks de C=64 y decaimiento contractivo. El modelo principal, Celestine 106M, se entreno sobre 6,45B de tokens con un mix de FineWeb-Edu, Cosmopedia v2, FineMath 4plus y CodeParrot-clean, y alcanza una loss de validacion de 2,4314 (perplejidad aproximada de 11,37) con inferencia local en 643,5 MB de VRAM a 19-22 tok/s.

Su relevancia es experimental y de investigacion: demuestra que es viable entrenar modelos pequenos completos en hardware modesto (RTX 5060 8 GB para Sango, A100 40 GB y L4 para Celestine) incorporando mecanismos de profundidad adaptativa y memoria persistente poco habituales en modelos de este tamano. Licencia MIT y publicacion de pesos, codigo, datasets de SFT y registros de entrenamiento.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con profundidad recurrente anclada (2 Prelude + Middle repetido + 2 Coda) y Plastic Delta Memory x2 |
| Parametros totales | 106 116 889 (Celestine 106M; cuerpo 75,5M) / 32 857 753 (Sango 33M; cuerpo 18,9M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4 096 tokens continuos (entrenamiento con plastic-carry-segs 2) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt); tamano de repo 1,1 GB |

## Arquitectura y entrenamiento
El modelo usa un bloque Middle compartido que se ejecuta entre 1 y 4 pasos reinyectando la salida del Prelude (loop_arch="anchored", sin puertas sigmoideas de bucle que colapsen). Sobre esa profundidad variable se aplica supervision profunda con sesgo hacia pasos mayores (deep_sup) y una destilacion KL suave para salida temprana (rtp_distill, con F.rms_norm en rtp_logit). En inferencia, cuando un token sale en el paso k, la implementacion CALM KV-copy copia sus nuevas K y V a los pasos omitidos k+1..max_l-1, de modo que las longitudes de cache KV y las posiciones RoPE siguen siendo exactas. El segundo eje es una memoria asociativa de pesos rapidos (Plastic Delta Memory) duplicada, con actualizaciones por chunks de C=64, claves normalizadas a norma unitaria y decaimiento contractivo, insertada mediante res_gate con inicializacion a cero. El estado persistente de sesion ocupa 192 KB en Sango y 768 KB en Celestine.

El entrenamiento de Celestine 106M consta de cuatro fases: P1 con 5,0B tokens; P2 con 0,9B tokens en el bucle anclado; P3 con 0,55B tokens anadiendo Plastic Delta x2 y cooldown; y P3b con rtp_distill. El corpus total suma 6,45B de tokens (55% FineWeb-Edu, 25% Cosmopedia v2, 10% FineMath 4plus, 10% CodeParrot-clean) con un tokenizador BPE de 32 768 entradas entrenado sobre CELESTINE_MIX. El optimizador es Muon nativo de PyTorch junto a AdamW fusionado, con planificacion WSD. Sango 33M se preentreno con 0,665B tokens de FineWeb-Edu en una RTX 5060 de 8 GB. Ambos tienen un checkpoint final de chat (Phase 4b) con fine-tuning supervisado sobre 1 437 dialogos limpios de autoria propia (estilo LIMA) y refresco posterior de RTP.

## Capacidades
- Generacion de texto autoregresiva en ingles con ventana de 4 096 tokens.
- Profundidad computacional ajustable por token: 1 a 4 pasos del bloque Middle, con salida temprana destilada (RTP) seleccionable mediante umbral.
- Memoria asociativa persistente entre segmentos y sesiones (Plastic Delta Memory), con serializacion de estado y recuperacion de contexto previo.
- Razonamiento basico y resolucion de tareas de opcion multiple evaluadas en zero-shot (HellaSwag, ARC-Easy, PIQA y otras cinco referencias del evaluador).
- Cobertura parcial de matematicas y codigo por composicion del corpus (FineMath 4plus y CodeParrot-clean, 10% cada uno), aunque sin evaluacion aislada publicada.
- Modo conversacional tras SFT con 1 437 dialogos de autoria propia (checkpoints finales de chat).
- No consta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni etiquetas think explicitas.

## Casos de uso
- Investigacion academica sobre profundidad adaptativa: el modelo permite comparar en un mismo checkpoint el rendimiento con L=1, L=2, L=3 y L=4 pasos del bloque Middle, lo que facilita experimentos repetibles sobre computo variable por token con hardware de consumo.
- Prototipado de memoria persistente en conversaciones: Plastic Delta Memory mantiene un estado de 768 KB en Celestine que se puede serializar y recargar entre sesiones, util para chatbots de asistencia tecnica que necesitan recordar datos de la conversacion sin reenviar todo el historial.
- Evaluacion de compresion de KV cache: CALM KV-copy es un mecanismo concreto (copiar K y V a los pasos omitidos) que se puede auditar y medir en tareas de generacion larga para estudiar efectos sobre coherencia y latencia.
- Generacion de texto asistida en ingles sobre GPU de consumo: con 643,5 MB de VRAM en BF16 y 19-22 tok/s en una RTX 5060, sirve para demos locales de completado de texto, resumen de parrafos o generacion de preguntas de opcion multiple en entornos sin servidor.
- Formacion de equipos: la liberacion incluye bucle de entrenamiento, tokenizador, datasets de SFT y registros de metricas, por lo que se puede usar como base didactica para ensenar entrenamiento desde cero con Muon, WSD, deep_sup y rtp_distill.
- Banco de pruebas para tecnicas de salida temprana: el Pareto reportado de RTP frente a salida aleatoria (-0,0069 a -0,0074 en Celestine) permite validar implementaciones propias de rutado dinamico de profundidad contra una linea base publicada.

## Benchmarks y rendimiento
Evaluacion zero-shot con normalizacion por longitud mediante eval_bench.py sobre Celestine 106M (checkpoint celestine_base_645b.pt, n=500):

| Benchmark | L=1 | L=4 | Variacion L1 a L4 |
|---|---|---|---|
| HellaSwag | 38,00% | 36,20% | -1,80% |
| ARC-Easy | 41,80% | 42,60% | +0,80% |
| PIQA | no disponible | no disponible | no disponible |

Otros datos de rendimiento publicados:

| Metrica | Sango 33M | Celestine 106M |
|---|---|---|
| val_loss L1 a L4 | 3,56 a 3,55 (ppl aprox. 35,1) | 2,4590 a 2,4314 (ppl aprox. 11,37) |
| RTP Pareto delta frente a salida aleatoria | -0,0021 (thr=0,60) | -0,0069 a -0,0074 (thr=0,55-0,65) |
| Plastic Bnd[0:128] (same vs cold/wrong) | +0,0047 / +0,0046 | +0,0127 / +0,0116 (post-SFT v2) |
| VRAM en inferencia local BF16 | menos de 0,4 GB | 643,5 MB pico, 19-22 tok/s en RTX 5060 |

No figuran resultados para MMLU, HumanEval ni GSM8K en la informacion disponible. La tabla de benchmarks del README original aparece truncada tras PIQA.

## Requisitos de hardware
- Celestine 106M: unos 643,5 MB de VRAM de pico en BF16 segun medicion del autor en RTX 5060; los pesos en disco ocupan unos 405 MB en .pt.
- Sango 33M: por debajo de 0,4 GB de VRAM en BF16 en RTX 5060; pesos de unos 125 MB.
- Ambas variantes caben en cualquier GPU de consumo con 6-8 GB o mas (RTX 3060, 4060, 4070, 4090, 5060), e incluso en GPUs integradas modestas si se carga solo el checkpoint de 33M.
- Entrenamiento: Sango se entreno en una RTX 5060 de 8 GB; Celestine se entreno en Colab A100-SXM4 40 GB para las fases P1-P3b y en L4 para P4 y evaluaciones, con notebook de Colab incluido.
- Opciones de despliegue: pytorch nativo mediante model.py y chat.py (CLI con dial /loops 1..4|rtp y memoria Plastic persistente). No se han publicado recetas ni artefactos para vLLM, llama.cpp, Ollama ni TGI; tampoco hay GGUF publicado en la informacion disponible.
- Throughput medido: 19-22 tok/s en RTX 5060 con BF16 para Celestine 106M. No hay datos de latencia publicados para Sango ni para configuraciones L=1 o L=4.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kesayri/Celestine 106M | 106,1M | 4 096 | HellaSwag 36,2-38,0%; ARC-Easy 41,8-42,6%; val_loss 2,4314 | MIT | Pesos .pt, codigo, SFT y logs en repo |
| Kesayri/Sango 33M | 32,9M | no disponible | val_loss 3,55 (ppl aprox. 35,1) | MIT | Pesos .pt y codigo en repo |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han documentado en la informacion proporcionada modelos comparables de tamano similar (en el rango 30-110M) con los que contrastar resultados. El propio autor solo compara Sango frente a Celestine dentro de la familia.

## Limitaciones y advertencias
- Solo soporta ingles; el resto de idiomas no estan entrenados ni evaluados.
- Los benchmarks zero-shot son bajos en terminos absolutos (HellaSwag en torno al 37%, ARC-Easy en torno al 42-43%), lo que indica un modelo de investigacion mas que un asistente listo para produccion.
- Riesgo elevado de alucinacion en tareas facticas por el tamano del modelo y el volumen limitado de datos (6,45B de tokens).
- El README original esta truncado en la seccion de benchmarks; faltan datos de PIQA y de cualquier otro benchmark posterior, y no hay cifras de MMLU, HumanEval ni GSM8K.
- Los datos de SFT de chat son solo 1 437 dialogos de autoria propia, insuficientes para alinear un asistente en escenarios abiertos.
- Los logs de ingenieria del autor estan en ruso y documentan errores detectados en desarrollo; conviene revisarlos antes de reutilizar el codigo.
- No se publican artefactos de cuantizacion ni integracion con servidores de inferencia (vLLM, TGI, llama.cpp), lo que limita el despliegue fuera de PyTorch.
- Licencia MIT, lo que permite uso comercial sin restricciones, pero el usuario asume todo el riesgo de calidad y seguridad del modelo.
- El mecanismo CALM KV-copy y la memoria Plastic Delta exigen respetar exactamente la implementacion de model.py; una reimplementacion incorrecta invalida las posiciones RoPE y los caches KV.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mnnlllw/Kesayri-0.1
- Repositorio GitHub: https://github.com/thorrrium/Kesayri-0.1
- Release v0.1.0: https://github.com/thorrrium/Kesayri-0.1/releases/tag/v0.1.0
- Notebook de Colab: celestine/colab_celestine.ipynb (dentro del repositorio)
- Documentacion de arquitectura: ARCHITECTURE.md (dentro del repositorio)
- README en ruso: README.ru.md (dentro del repositorio)
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
