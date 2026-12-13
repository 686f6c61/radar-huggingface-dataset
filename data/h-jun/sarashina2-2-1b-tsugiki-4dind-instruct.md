# h-jun/Sarashina2.2-1B-Tsugiki-4Dind-Instruct

## Resumen

Sarashina2.2-1B-Tsugiki-4Dind-Instruct es un modelo de lenguaje de 1.007.991.005 parámetros (aproximadamente 1B) desarrollado por el usuario h-jun, resultado de un proceso de ajuste fino tipo instruct sobre el modelo base h-jun/Sarashina2.2-1B-Tsugiki-4Dind-Base. La propuesta técnica central es lo que el autor denomina "architecture grafting" (injerto de arquitectura): el modelo combina piezas de arquitecturas heterogéneas —DeltaNet, MLA (Multi-head Latent Attention), MoE, Engram y latent thinking— sobre un transformer de base de la familia Sarashina2.2, con soporte bilingüe japonés-inglés.

El modelo incorpora un mecanismo de "Latent Thinking Loop" con latent_loops=2, es decir, dos pasadas de razonamiento latente antes de emitir la respuesta, además de un selector Best-of-N basado en LightGBM que se ejecuta en CPU y una derivación segura de cálculos aritméticos a un intérprete Python mediante etiquetas calc. Está pensado para tareas de instrucción, razonamiento breve, matemáticas elementales y respuesta a preguntas en japonés, con un contexto de recuperación verificado hasta 8K tokens en pruebas NIAH.

Su relevancia actual es más experimental que de producción: demuestra técnicas de injerto arquitectónico y destilación de trazas de razonamiento desde un profesor mayor (Qwen4-35B-A3B) hacia un modelo de 1B, con licencia MIT y pesos en safetensors. No obstante, sus resultados absolutos en benchmarks de conocimiento general (MMLU 28,75%) lo sitúan claramente por debajo de modelos de su tamaño más convencionales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con injerto arquitectónico (DeltaNet, MLA, MoE, Engram, latent thinking); definición custom en modeling_tsugiki.py |
| Parametros totales | 1.007.991.005 (aprox. 1B) |
| Parametros activos | no disponible (se etiqueta como MoE, pero no se publica el reparto de expertos ni los parámetros activos) |
| Longitud de contexto | no disponible de forma explícita; NIAH verificado hasta 8K tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | japonés (ja) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, bf16, 2,02 GB, 632 tensores) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido construido mediante "architecture grafting", combinando atención latente (MLA), capas DeltaNet, componentes tipo MoE y un módulo Engram, todo ello orquestado por código personalizado (configuration_tsugiki.py, modeling_tsugiki.py, tsugiki_*.py) que requiere trust_remote_code=True. El modelo activa un bucle de pensamiento latente con latent_loops=2, de modo que realiza dos pasadas internas de razonamiento antes de generar la salida. No se detalla el número total de tokens de entrenamiento ni la composición completa del corpus.

El entrenamiento se describe en dos etapas. La Stage 2b combina SFT con un profesor fuerte, el split oficial train (sin solapamiento con validation/test) y un 20% de replay bilingüe y de textos largos, con destilación offline KL=0 desde un profesor de 1B. La Stage 2c activa latent_loops=2 y añade destilación de 583 trazas verificadas de Qwen4-35B-A3B recogidas de nueve benchmarks de razonamiento, matemáticas, código y agentes, junto con replay del profesor fuerte y pruebas NIAH de 2K. Como extensión de inferencia se incluye un selector Best-of-N LightGBM (bon_lgb_selector.pkl, aproximadamente 1,56 ms por consulta en CPU) y una derivación segura de cálculos a un intérprete Python mediante etiquetas calc (inference.py --use-calc).

## Capacidades

- Generación de texto y respuesta a instrucciones en japonés e inglés.
- Razonamiento latente con dos bucles internos (latent_loops=2) antes de responder.
- Recuperación en contexto largo: 12/12 en NIAH-JA con ventanas de 1K a 8K tokens (100% a 8K).
- Aritmética elemental mediante derivación segura a un intérprete Python (etiquetas calc, flag --use-calc).
- Best-of-N con selector LightGBM en CPU para elegir la mejor respuesta entre candidatas (flag --use-bon).
- Inyección de conocimiento en 0 pasos (0-Step knowledge injection), con 5/5 aciertos y latencia de aproximadamente 1,2 ms.
- Comprensión lectora en japonés (JSQuAD) y sentido común (JCommonsenseQA).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Respuesta a preguntas en japonés sobre documentos largos: el modelo mantiene recuperación fiable hasta 8K tokens según NIAH-JA, lo que permite usarlo en sistemas de QA sobre manuales o informes extensos en japonés.
- Asistente conversacional bilingüe ja/en de bajo coste: con 1B parámetros y licencia MIT, es desplegable en hardware modesto para prototipos de atención al cliente en ambos idiomas.
- Cálculo aritmético asistido en pipelines: la derivación a intérprete Python con etiquetas calc reduce errores en operaciones numéricas dentro de flujos automatizados de extracción y agregación de datos.
- Selección de respuestas en sistemas Best-of-N: el selector LightGBM en CPU (1,56 ms por consulta) permite puntuar y elegir candidatas sin coste apreciable de GPU en servicios de generación.
- Investigación en arquitecturas híbridas: sirve como banco de pruebas reproducible para estudiar injerto arquitectónico, DeltaNet, MLA y bucles de pensamiento latente, con logs de evaluación incluidos en eval_results/.
- Extracción de conocimiento puntual de baja latencia: la inyección 0-Step (5/5, aproximadamente 1,2 ms) es adecuada para consultas factuales rápidas en asistentes embebidos.
- Comprensión lectora y sentido común en japonés: útil en tareas de clasificación y QA breve (JSQuAD F1 0,642; JCommonsenseQA 76,7%) dentro de aplicaciones educativas o de soporte.

## Benchmarks y rendimiento

| Métrica | Profesor original (Sarashina2.2-1B) | Stage 2b (loops=1) | Stage 2c (loops=2, actual) |
|---|---:|---:|---:|
| NIAH-JA (1K–8K) ↑ | 12/12 (100%) | 11/12 (8K=67%) | 12/12 (100%, 8K=100%) |
| Wiki-ja PPL ↓ | 11,40 | 9,61 | 9,50 |
| FineWeb-en PPL ↓ | 27,67 | 19,07 | 19,23 |
| JSQuAD (150, JP) ↑ | F1 0,752 | F1 0,640 | F1 0,642 / EM 46,0% |
| JCommonsenseQA (300, JP) ↑ | 74,7% | 79,0% | 76,7% |
| Inyección de conocimiento 0-Step ↑ | no disponible | 5/5 (100%) | 5/5 (100%, aprox. 1,2 ms) |

Valores de referencia de lm-eval en Stage 2b: ARC-Easy 47,5% (profesor 35,0%), HellaSwag 40,0% (profesor 39,0%), ARC-Challenge 29,0%, MMLU 28,75%. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en bf16 para los pesos (2,02 GB); con overhead de activaciones y caché KV, entre 3 y 5 GB en función de la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; una RTX 4090 o A100/H100 ofrecen margen amplio para lotes mayores y contextos largos.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4090, entre otras).
- Opciones de despliegue: transformers con trust_remote_code=True (requerido por el código custom); no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que la arquitectura es personalizada y no está en el catálogo estándar.
- Latencia y throughput: el selector Best-of-N LightGBM consume aproximadamente 1,56 ms por consulta en CPU; la inyección 0-Step ronda 1,2 ms. No se publican cifras de throughput de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Sarashina2.2-1B-Tsugiki-4Dind-Instruct | aprox. 1B | NIAH hasta 8K | MIT | Híbrido con injerto arquitectónico y latent thinking; MMLU 28,75% |
| Sarashina2.2-1B (profesor) | aprox. 1B | no disponible | no disponible | Base convencional; el modelo destilado supera su PPL y NIAH |
| Alternativas de 1B tipo Qwen/Llama | aprox. 1B | 4K-32K según variante | Apache 2.0 / licencia comunitaria | Mayor soporte de ecosistema (vLLM, GGUF); no disponibles cifras comparativas en esta ficha |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada para establecer una comparación cuantitativa directa.

## Limitaciones y advertencias

- Rendimiento de conocimiento general bajo: MMLU 28,75% y ARC-Challenge 29,0% en Stage 2b, lo que limita su uso en tareas que exijan amplio conocimiento factual.
- Riesgo de alucinación inherente a un modelo de 1B entrenado con destilación de trazas; no se documentan evaluaciones de factualidad.
- Idiomas limitados a japonés e inglés; el rendimiento en castellano no está evaluado ni garantizado.
- Requiere trust_remote_code=True y ejecución de código Python del autor; conviene auditar modeling_tsugiki.py y tsugiki_*.py antes de desplegar en producción.
- No se confirma compatibilidad con runtimes estándar de inferencia (vLLM, llama.cpp, TGI), lo que complica el despliegue escalable.
- No se documentan sesgos conocidos, filtros de seguridad ni procesos de RLHF/DPO; el autor solo menciona SFT y destilación.
- Licencia MIT permite uso comercial, pero la ausencia de garantías y de evaluación de seguridad exige validación propia antes de producción.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta; su madurez y soporte comunitario son mínimos.

## Enlaces

- Hugging Face: https://huggingface.co/h-jun/Sarashina2.2-1B-Tsugiki-4Dind-Instruct
- Modelo base: https://huggingface.co/h-jun/Sarashina2.2-1B-Tsugiki-4Dind-Base
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
