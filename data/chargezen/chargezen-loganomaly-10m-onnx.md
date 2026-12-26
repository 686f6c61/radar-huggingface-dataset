# Chargezen/Chargezen-LogAnomaly-10M-ONNX

## Resumen

Chargezen-LogAnomaly-10M-ONNX es un clasificador de texto en formato ONNX desarrollado por Chargezen, pensado para triaje de logs de fallos críticos (crash traces), alertas TLS, errores de autenticación y avisos relacionados con el catálogo CISA KEV en entornos aislados (air-gapped). El modelo resuelve un problema operativo concreto: los clusters aislados no pueden enviar trazas con tokens internos o IPs de clientes a APIs externas de triaje, pero los baselines puramente léxicos (TF-IDF + regresión logística) no generalizan ante identificadores `CVE-YYYY-NNNNN` de proveedores no vistos durante el entrenamiento.

Combina una arquitectura Dilated-Conv1D con un transformer pre-norm de 5 capas, con 9.911.461 parámetros activos, y se distribuye cuantizado en INT8 dinámico con un tamaño de 18,01 MB. Sobre el benchmark propio CrashAndKevBench-2027 reporta 100,00 % de precisión en test con partición estricta por `group_id` de proveedor (sin solapamiento de proveedores ni de cadenas CVE entre train y test), además de calibración conformal dividida (`q_hat = 0.0256`, `alpha = 0.02`) y una latencia p50 de 7,23 ms en un hilo de CPU.

Su relevancia radica en el despliegue local: el modelo opera con ONNX Runtime en CPU o en navegador mediante WASM, sin llamadas de red, e incluye un scrubber determinista de PII/secretos y un hook al catálogo CISA KEV embebido con 1.867 CVE, lo que permite un triaje calibrado en milisegundos dentro de un enclave SRE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dilated-Conv1D + transformer pre-norm de 5 capas (encoder de dominio `chargezen_domain_encoder_11m`) |
| Parametros totales | 9.911.461 activos (el nombre comercial indica 10M); no se detalla el desglose de pesos congelados o embeddings |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 dinamico (18,01 MB) y FP32 (44,05 MB) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/encoder_int8.onnx`, `onnx/manifest.json` con SHA-256); tambien disponible en FP32 |

## Arquitectura y entrenamiento

El modelo es un encoder de texto de 9,7M de parámetros efectivos que fusiona una rama de convoluciones dilatadas 1D con un transformer pre-norm de 5 capas. La tokenización se realiza con un `DomainWordHashTokenizer` ajustado estrictamente sobre la partición de entrenamiento, lo que evita fuga de vocabulario desde los splits de validación y test. Sobre la representación de atención de dimensión 384 se proyectan ocho señales deterministas: indicadores CISA KEV, identificadores CWE, patrones de OOM/deadlock y señales de x509/autenticación.

El entrenamiento y la evaluación se realizan sobre `Chargezen/CrashAndKevBench-2027`, un benchmark propio con partición estricta por `group_id` de proveedor, de modo que ningún proveedor ni cadena CVE del conjunto de test aparece en el de train. La calibración conformal dividida se ajusta únicamente sobre avisos benignos de la partición de validación con `alpha = 0.02`, obteniendo `q_hat = 0.0256`. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si se empleó RLHF o DPO; al tratarse de un clasificador, tampoco se mencionan técnicas de decodificación especulativa.

Adicionalmente, el pipeline incluye un scrubber determinista de PII y secretos y un catálogo CISA KEV embebido con 1.867 CVE que se consulta mediante un hook JSON, lo que permite actualizar el conjunto KEV dentro de enclaves aislados sin reentrenar el modelo.

## Capacidades

- Clasificación binaria/multiclase de texto orientada a logs: trazas de crash, fallos TLS/x509, errores de autenticación, avisos OOM/deadlock y alertas CISA KEV.
- Detección de identificadores CVE no vistos en entrenamiento gracias a la proyección de señales deterministas sobre la representación de atención.
- Reconocimiento de patrones CWE y de señales de explotación activa a partir del catálogo CISA KEV embebido (1.867 CVE).
- Scrubber determinista de PII y secretos (tokens bearer, IPs de clientes) previo a la inferencia.
- Calibración conformal dividida con `q_hat = 0.0256` para controlar la tasa de falsos positivos en producción (`alpha = 0.02`).
- Salida de posteriores de clase calibradas (ECE = 0.0123, Brier = 0.0002 en test).
- Ejecución en CPU y en navegador vía WASM, con ONNX Runtime y sin llamadas de red.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio; es un modelo exclusivamente de clasificación (`pipeline_tag: text-classification`).

## Casos de uso

- Triaje de crash traces en enclaves air-gapped: el modelo clasifica trazas de kernel, fallos TLS y errores de autenticación localmente en 7,23 ms p50 por evento en un hilo de CPU, sin enviar datos a APIs externas de SaaS.
- Scrubado y clasificación de telemetría en sidecars: el pipeline integra el scrubber de PII/secretos antes de la inferencia, de modo que los tokens bearer y las IPs de clientes se eliminan antes de que el modelo procese el log, cumpliendo requisitos de privacidad en clusters aislados.
- Alertas de seguridad basadas en CISA KEV: el hook embebido con 1.867 CVE permite marcar como emergencias activamente explotadas avisos que contienen identificadores `CVE-YYYY-NNNNN` de proveedores no vistos en entrenamiento, algo que un baseline TF-IDF no logra.
- Consola de triaje en navegador: el formato ONNX INT8 de 18,01 MB se ejecuta vía WASM, permitiendo a operadores de SRE inspeccionar logs en el navegador sin instalación ni conexión de red.
- Filtrado previo de escaneos SBOM de `devDependencies` no cargadas: la calibración conformal con FPR empírico del 0,00 % reduce las alertas falsas sobre dependencias no usadas que saturan a los ingenieros de guardia.
- Enrutamiento de incidentes a un triager generativo: los incidentes marcados por este clasificador pueden derivarse a `Chargezen-CrashTrace-CVE-2B` para obtener comandos de inspección de solo lectura validados por AST, separando la detección rápida de la generación de diagnósticos.
- Monitorización continua en pipelines CI/CD: con 135,9 logs/s en un hilo de CPU y sin dependencias de red, el modelo puede ejecutarse en el propio runner para clasificar logs de compilación y despliegue.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de test retenido de `CrashAndKevBench-2027` (partición estricta por `group_id` de proveedor):

| Modelo / variante | Accuracy | Macro-F1 | AUROC | AUPRC | ECE (10 bins) | Brier | Tamano / p50 CPU |
|---|---:|---:|---:|---:|---:|---:|---|
| TF-IDF (1-2g) + L2 LogisticRegression (C=4.0) | 97,69 % | 0,9753 | 0,9990 | 0,9996 | 0,0571 | 0,0409 | baseline clásico |
| Chargezen-LogAnomaly-10M-ONNX (FP32) | 100,00 % | 1,0000 | — | — | — | — | 44,05 MB |
| Chargezen-LogAnomaly-10M-ONNX (INT8) | 100,00 % | 1,0000 | 1,0000 | 1,0000 | 0,0123 | 0,0002 | 18,01 MB / 7,23 ms |

Métricas adicionales reportadas:

- Calibración conformal dividida (`validation`, avisos benignos, `alpha = 0.02`): `q_hat = 0.0256`, FPR empírico en test = 0,00 %, TPR de incidentes = 100,00 %.
- Latencia en CPU Apple M5 Pro con un hilo: p50 = 7,229 ms, p95 = 8,639 ms, p99 = 9,306 ms.
- Concordancia top-1 INT8 frente a FP32: 100,00 %.
- Mejora frente al baseline TF-IDF + regresión logística: +2,31 puntos porcentuales de accuracy, IC 95 % [+0,66 %, +4,29 %], McNemar p = 1,562e-02.
- Throughput: 135,9 logs/s en un hilo de CPU.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque el modelo es un clasificador de dominio específico y esta información no está disponible.

## Requisitos de hardware

- VRAM/RAM de inferencia: 18,01 MB para el modelo INT8 y 44,05 MB para FP32, más el overhead de ONNX Runtime (del orden de decenas a cientos de MB según runtime y batch).
- GPU recomendadas: no disponible; el autor solo reporta inferencia en CPU. Cualquier GPU con soporte de ONNX Runtime (CUDA o ROCm) es candidata teórica, pero no hay datos publicados.
- Compatibilidad con GPU de consumo: sí, por tamaño cabe en cualquier GPU de consumo; el uso previsto es CPU y navegador, no GPU.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider) en Python, y ejecución en navegador mediante WASM, con verificación de integridad por SHA-256 a través de `onnx/manifest.json`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un clasificador ONNX de este tamaño).
- Latencia y throughput: p50 = 7,229 ms, p95 = 8,639 ms y p99 = 9,306 ms en Apple M5 Pro a un hilo; 135,9 logs/s en un hilo de CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (test CrashAndKevBench-2027) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TF-IDF (1-2g) + L2 LogisticRegression (C=4.0) | Baseline clásico | No aplica | No aplica | 97,69 % accuracy, 0,9753 Macro-F1, 0,0571 ECE | No disponible | Baseline propio del benchmark |
| Chargezen-LogAnomaly-10M-ONNX (INT8) | Encoder Conv1D + transformer | 9.911.461 activos | No disponible | 100,00 % accuracy, 1,0000 Macro-F1, 0,0123 ECE | Apache-2.0 | Hugging Face, ONNX y WASM |
| Chargezen-CrashTrace-CVE-2B | LLM generativo (2B, LoRA/GGUF) | 2B | No disponible | No disponible | No disponible | Hugging Face (modelo complementario, no comparable en tarea) |

No se dispone de datos de clasificadores públicos equivalentes orientados a CISA KEV y logs de crash en entornos air-gapped, por lo que la comparativa se limita al baseline del benchmark y al modelo generativo emparejado por el autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo se entrena sobre un benchmark propio con partición por proveedor, por lo que el rendimiento puede degradarse ante distribuciones de logs muy distintas de las de CrashAndKevBench-2027.
- Riesgo de alucinación: no genera texto, pero puede clasificar incorrectamente logs ambiguos; los resultados del 100,00 % en test corresponden a una partición de proveedor mantenida fuera de train y deben interpretarse con cautela, porque el benchmark es propiedad del autor y no es un conjunto público validado de forma independiente.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados; el tokenizador es de hash de dominio, lo que puede degradar la generalización ante vocabulario muy alejado del entrenamiento.
- El catálogo CISA KEV embebido contiene 1.867 CVE y crece semanalmente; los operadores deben refrescar el JSON KEV periódicamente dentro del enclave, y una lista desactualizada reduce la detección de emergencias recientes.
- El modelo emite posteriores de clase, no diagnósticos ni comandos de shell; los incidentes marcados deben derivarse a un triager generativo como `Chargezen-CrashTrace-CVE-2B` para obtener comandos de inspección.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución; no se identifican restricciones adicionales en la información disponible, aunque el hook al catálogo CISA KEV depende de los términos de la fuente original.
- El modelo no elimina por sí mismo el riesgo de fuga de datos: el scrubber de PII/secretos es determinista y basado en patrones, por lo que puede no cubrir formatos de secreto no previstos.
- No hay métricas independientes publicadas (descargas 0, likes 0, creación 2026-12-26), por lo que cualquier evaluación en producción debería incluir una validación propia antes de sustituir un baseline existente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chargezen/Chargezen-LogAnomaly-10M-ONNX
- Demo WASM interactiva: https://huggingface.co/spaces/Chargezen/AirGapped-Crash-Log-and-CISA-KEV-Triager
- Triager generativo emparejado (LoRA): https://huggingface.co/Chargezen/Chargezen-CrashTrace-CVE-2B-LoRA
- Triager generativo emparejado (GGUF): https://huggingface.co/Chargezen/Chargezen-CrashTrace-CVE-2B-GGUF
- Dataset de evaluación: Chargezen/CrashAndKevBench-2027 (referenciado en la model card; no disponible URL directa en la información proporcionada)
- Guía de producción: https://chargezen.com/blog/air-gapped-crash-trace-cisa-kev-qwen-2b-mlx
- Plataforma Chargezen One y MCP: https://chargezen.com/one
