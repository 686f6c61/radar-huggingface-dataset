# Kcarochun/LFM3-1.7B-10M-KKK-GGUF

## Resumen

LFM3-1.7B-10M-KKK-GGUF es un derivado cuantizado del modelo LiquidAI/LFM3-1.7B publicado por el usuario Kcarochun. Se trata de un paquete GGUF para llama.cpp que integra una arquitectura de memoria modificada denominada KKK-Attention v4.1, basada en una idea de los autores de la model card de Kolmogorov-Karatsuba, que sustituye parcialmente el mecanismo de atención estándar en seis capas globales por cuatro componentes: una memoria polinómica estática para el prompt de sistema (Harbor), una ventana deslizante local de 4096 tokens (Fairway), una cola discreta de 64×64 KV-slots en FP16 (Beacons) y un acumulador polinómico dinámico en FP32 (Ocean).

El objetivo declarado es ofrecer un contexto nominal de 10.485.760 tokens (10M) con consumo de VRAM constante O(1), en torno a 1,24–1,58 GB en una NVIDIA RTX 3050 de 4 GB, manteniendo la capacidad de extraer hechos discretos («agujas») y de retener directivas de sistema a larga distancia. El modelo base tiene 1.728.838.656 parámetros y el repositorio ocupa 2,1 GB.

La relevancia radica en que propone una vía práctica para contextos de decenas de millones de tokens en GPU de consumo, algo fuera del alcance de los mecanismos de atención densa estándar, a costa de requerir un parche propio de llama.cpp y de un conjunto de pesos adicionales entrenados específicamente para esta variante.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base LFM3-1.7B con KKK-Attention v4.1 (memoria polinómica + ventana deslizante + KV-discrete + acumulador polinómico) en las capas globales 2, 6, 10, 14, 18 y 22 |
| Parámetros totales | 1.728.838.656 (modelo base); checkpoint adicional de proyecciones y compuertas KKK de 144,75 KB |
| Parámetros activos | no disponible |
| Longitud de contexto | 10.485.760 tokens declarados (10 × 1024²) en los metadatos GGUF; ventana deslizante local de 4096 tokens |
| Tipos de cuantización | Base Q4_0 en GGUF; proyecciones y compuertas de memoria KKK en F32; slots Beacons en FP16; Harbor y Ocean en FP32 |
| Idiomas soportados | en, ru, ar, zh, fr, de, ja, ko, es (heredados del modelo base); validación de KKK-Attention solo en ruso e inglés, incluyendo modo cruzado EN → RU |
| Licencia | MIT |
| Formato de pesos | GGUF (LFM3-1.7B-10M-KKK-Q4_0.gguf); checkpoint de referencia en PyTorch (lfm3_kkk_clean_best.pt) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B es un transformer de 1.728.838.656 parámetros. Sobre él, la variante KKK-Attention v4.1 reemplaza la atención en las seis capas globales (2, 6, 10, 14, 18 y 22) por cuatro mecanismos complementarios. Harbor es un acumulador asociativo polinómico de segundo orden en FP32 sin decaimiento (decay = 1.0) donde se escriben las directivas de sistema en la fase de prefijo. Fairway ejecuta atención local con FlashAttention y una ventana de 4096 tokens conservando la frecuencia RoPE original de 1.000.000,0. Beacons selecciona fragmentos por novedad angular en un subespacio NoPE ([32:64, 96:128]) mediante NMS 1D con paso 64 y los almacena en 64×64 slots FP16, leídos durante la generación con un Top-K(T_eff) disperso y Log-Sum-Exp estabilizado. Ocean acumula el flujo del usuario desplazado de la ventana en tensores de momentos M0, M1 y M2 con base triangular p2 = 96 × 97 / 2 = 4656 y horizonte adaptativo τ(N) = 120.000 + 0,45 · N.

No consta el procedimiento de entrenamiento del modelo base (tokens, composición del dataset, uso de RLHF/DPO). Respecto al componente KKK, la model card indica que las proyecciones y compuertas de memoria se entrenan o destilan y se empaquetan en un checkpoint PyTorch de 144,75 KB; no se detallan volumen de datos, régimen de entrenamiento ni hiperparámetros. Tampoco se indica una estrategia de decodificación especulativa.

## Capacidades

- Generación de texto conversacional en formato de chat, con etiquetas `im_start` e `im_end` en el prompt de sistema.
- Retención de directivas de sistema a larga distancia mediante el acumulador Harbor, incluso con desplazamiento de ventana (`--keep 0`).
- Extracción de hechos discretos (códigos, números, nombres) a distancias de decenas de miles de tokens, verificado con tres agujas independientes.
- Contexto nominal de 10.485.760 tokens con memoria GPU constante O(1).
- Modo cruzado de idiomas guiado por directiva de sistema: la validación documentada es EN → RU.
- Soporte multilingüe heredado del modelo base: en, ru, ar, zh, fr, de, ja, ko, es.
- Compatible con endpoints HTTP de llama-server (`/props`, `/v1/models`).
- Ejecución en llama.cpp con backend CUDA verificado; backend Vulkan no probado pero previsto sobre operaciones ggml estándar.
- No se documentan capacidades de tool calling, agentes, visión, audio o modo de razonamiento extendido.

## Casos de uso

- Atención al cliente con memoria persistente de directivas: el acumulador Harbor mantiene las reglas del sistema y el idioma de respuesta aunque la conversación supere la ventana Fairway de 4096 tokens, evitando la deriva habitual en sesiones largas.
- Análisis de flujos documentales extensos: con hasta 10 millones de tokens de contexto, permite procesar libros completos, expedientes o registros log sin troceado ni recuperación externa, manteniendo la capacidad de localizar cifras e identificadores concretos (verificado con tres agujas a 18.296 y 56.057 tokens).
- Servidores de chat de bajo presupuesto en GPU de consumo: el consumo constante de 1,24–1,58 GB de VRAM en una RTX 3050 de 4 GB permite desplegar un endpoint llama-server con contexto de 10M en hardware asequible.
- Evaluación de arquitecturas de memoria de largo contexto en investigación: el repositorio incluye scripts de verificación (`test_llamacpp_kkk.py`, `test_streaming_kkk.py`), el proyecto Python completo (`kkk_core`), la especificación de ingeniería y el artículo de la técnica, lo que facilita reproducir y extender los experimentos.
- Asistentes con memoria de sesión acumulada: la combinación de Fairway y Ocean permite mantener el hilo reciente con atención exacta y el histórico desplazado con acumuladores de momentos, adecuado para agentes conversacionales de sesiones de horas.
- Traducción guiada por directiva de sistema entre inglés y ruso: el modo cruzado EN → RU mediante la directiva Harbor está validado, lo que permite fijar idioma de salida y reglas de estilo sin repetir instrucciones en cada turno.
- Auditoría de cumplimiento de instrucciones en prompts extensos: al conservar las directivas de sistema a cualquier distancia, resulta útil en pipelines donde las reglas deben mantenerse vigentes tras decenas de miles de tokens de entrada de usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K y similares) en la información disponible. La model card solo reporta resultados cualitativos de verificación y medidas de VRAM.

| Escenario y configuración | Resultado | VRAM (O(1)) |
|---|---|---|
| Test 1: 10.235 tokens, EN → RU + aguja, `-c 12288` | Harbor (RU): PASS; Beacon: PASS | ~1,55 GB |
| Test 2: 18.296 tokens, 3 agujas, `-c 24576` | N1: PASS; N2: PASS; N3: PASS | ~1,56 GB (CUDA0 compute: 345,69 MiB) |
| Test 2: 56.057 tokens, 3 agujas, `-c 65536` | N1: PASS; N2: PASS; N3: PASS | ~1,58 GB (CUDA0 compute: 395,19 MiB) |
| Servidor 10M: `llama-server -c 10485760` | `/props` y `/v1/models` devuelven 10.485.760 | 1270 MB (1,24 GB de 4096 MB) |

Plataforma de medida: NVIDIA RTX 3050 (sm_86) con 4 GB de VRAM y backend CUDA.

## Requisitos de hardware

- VRAM estimada: 1,24 GB en servidor con `-c 10485760`; 1,55–1,58 GB en pruebas de hasta 56.057 tokens (RTX 3050 4 GB). El consumo es O(1) respecto a la longitud de contexto según el autor.
- GPU recomendadas: no se documentan GPU de gama alta; la única verificada es NVIDIA RTX 3050 (sm_86, 4 GB). Cualquier GPU NVIDIA con 4 GB o más y soporte CUDA debería poder ejecutarlo.
- Cabe en GPU de consumo: sí, verificado en RTX 3050 de 4 GB; el repositorio ocupa 2,1 GB en disco.
- Backends de despliegue: llama.cpp con atención local por FlashAttention y parche propio (`lfm3.cpp`, cabeceras `lfm3-kkk*`); backend CUDA probado, Vulkan previsto sin verificar. No hay soporte documentado en vLLM, TGI ni Ollama sin el parche indicado.
- Latencia y throughput: no disponibles; no se publican cifras de tokens por segundo.
- Nota de despliegue: el servidor `llama-server` trae preconfigurados en los metadatos del GGUF `n_ctx = 10.485.760`, temperatura 0,1, `top_p = 0,9`, `repeat_penalty = 1,1` y ventana deslizante de 4096.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| LFM3-1.7B-10M-KKK-GGUF | 1.728.838.656 | 10.485.760 | MIT | GGUF en Hugging Face + parche para llama.cpp | Solo pruebas cualitativas de agujas y VRAM |
| LiquidAI/LFM3-1.7B (base) | 1.728.838.656 | no disponible | no disponible en esta ficha | Modelo original en Hugging Face | no disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la documentación de resultados de benchmarks que permitan comparar directamente frente a otros modelos de 1,7 B o de contexto ultralargo.

## Limitaciones y advertencias

- Requiere un parche específico de llama.cpp: los ficheros de `llama_cpp_patch/src/models/` deben copiarse y recompilar el proyecto; el GGUF no funcionará en builds estándar de llama.cpp sin ese paso.
- Validación limitada: los controles de calidad de KKK-Attention v4.1 solo se han realizado en ruso e inglés; el resto de idiomas listados (ar, zh, fr, de, ja, ko, es) proceden del modelo base y no tienen verificación documentada bajo esta arquitectura de memoria.
- Backend Vulkan no probado: el autor asume compatibilidad por usar operaciones ggml estándar, pero no hay verificación pública.
- Ausencia de benchmarks estandarizados: no hay MMLU, HumanEval, GSM8K ni evaluación de alucinación, por lo que el juicio de calidad depende de pruebas de recuperación de agujas.
- La retención de hechos discretos a 10M de tokens no está validada empíricamente; las pruebas documentadas llegan a 56.057 tokens, y la longitud de 10M se acredita solo por el valor reportado en `/props` del servidor.
- Los acumuladores polinómicos (Harbor, Ocean) aproximan el historial desplazado; no garantizan recuperación exacta de contenido arbitrario más allá de la ventana Fairway de 4096 tokens, salvo los fragmentos seleccionados por Beacons.
- Sesgos y riesgo de alucinación: no disponibles en la documentación; al ser un derivado cuantizado a Q4_0 de un modelo base, cabe esperar degradación respecto al original, no medida en la model card.
- El modelo es un experimento de investigación publicado por un autor individual con 0 likes y 525 descargas en el momento de la consulta; no hay evidencia de uso en producción ni soporte mantenido.
- La licencia MIT cubre el repositorio, pero conviene revisar aparte las condiciones del modelo base LiquidAI/LFM3-1.7B antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Kcarochun/LFM3-1.7B-10M-KKK-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Model card en inglés: https://huggingface.co/Kcarochun/LFM3-1.7B-10M-KKK-GGUF/blob/main/README.en.md
- Artículo (ruso): https://huggingface.co/Kcarochun/LFM3-1.7B-10M-KKK-GGUF/blob/main/ARTICLE_KKK_ATTENTION.md
- Artículo (inglés): https://huggingface.co/Kcarochun/LFM3-1.7B-10M-KKK-GGUF/blob/main/ARTICLE_KKK_ATTENTION_EN.md
- Especificación de ingeniería y matemáticas: https://huggingface.co/Kcarochun/LFM3-1.7B-10M-KKK-GGUF/blob/main/ARCHITECTURE_KKK_EN.md
- Especificación de arquitectura (scripts): https://huggingface.co/Kcarochun/LFM3-1.7B-10M-KKK-GGUF/blob/main/scripts/ARCHITECTURE_SPECIFICATION.md
- Pesos GGUF: https://huggingface.co/Kcarochun/LFM3-1.7B-10M-KKK-GGUF/blob/main/LFM3-1.7B-10M-KKK-Q4_0.gguf
- Checkpoint PyTorch de proyecciones KKK: https://huggingface.co/Kcarochun/LFM3-1.7B-10M-KKK-GGUF/blob/main/weights/lfm3_kkk_clean_best.pt
- Script de conversión: https://huggingface.co/Kcarochun/LFM3-1.7B-10M-KKK-GGUF/blob/main/scripts/convert_kkk_to_gguf.py
- Benchmarks de verificación: https://huggingface.co/Kcarochun/LFM3-1.7B-10M-KKK-GGUF/blob/main/scripts/test_llamacpp_kkk.py y https://huggingface.co/Kcarochun/LFM3-1.7B-10M-KKK-GGUF/blob/main/scripts/test_streaming_kkk.py
- Repositorio llama.cpp (requiere parche): https://github.com/ggml-org/llama.cpp
