# CloudedQuartz/qwen4-onw-npu

## Resumen
`CloudedQuartz/qwen4-onw-npu` es un stack de inferencia optimizado para ejecutar el modelo **Qwen4-35B-A3B** sobre la NPU Intel AI Boost (NPU 4000) de procesadores Lunar Lake mediante OpenVINO. Lo desarrolla el usuario CloudedQuartz y extiende el proyecto `onw` de ryugyosoft. No contiene pesos del modelo: es una implementación de motor (código Python, operadores OpenVINO opset13, acelerador SIMD en C++17 para AVX2/F16C y servidores HTTP compatibles con OpenAI) diseñada para aprovechar al máximo la NPU integrada en un portátil.

El proyecto implementa Qwen Sparse Attention (QSA), Gated DeltaNet (GDN), prefill agrupado para MoE, decodificación especulativa MTP e hiperconexiones de cuatro flujos con PLE y tablas de n-gramas. Se orienta a desarrolladores que quieran desplegar el modelo Qwen4-35B-A3B en local sobre hardware Lunar Lake sin GPU dedicada.

Es relevante por su rendimiento medido en un Core Ultra 7 258V con 32 GB de RAM y contexto de 128K: entre 14,95 y 15,02 tok/s en decodificación caliente, 162–199 tok/s en prefill y recuperación de aguja en mitad de 3.726 tokens en 19,8–20,8 s. Todo el código es Apache-2.0 y no requiere `onw` para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo subyacente: Qwen4-35B-A3B (MoE con QSA, Gated DeltaNet y MTP); el repositorio aporta un motor de inferencia OpenVINO opset 13 + acelerador SIMD C++17 |
| Parametros totales | 35B (según la denominación Qwen4-35B-A3B) |
| Parametros activos | A3B (aprox. 3B activos según la denominación) |
| Longitud de contexto | 131.072 tokens (128K) configurado por defecto en los lanzamientos |
| Tipos de cuantizacion | INT4, NF4 (packing de pesos), INT8 (atención GQA y KV), IQ4_NL (tablas PLE) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No se distribuyen pesos; el motor consume exportaciones/IR para OpenVINO generadas a partir del modelo Qwen4-35B-A3B |

## Arquitectura y entrenamiento
El repositorio no entrena ni publica pesos; su artefacto es una pila de inferencia. El modelo objetivo Qwen4-35B-A3B es una arquitectura MoE con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, más atención dispersa QSA, recurrencia Gated DeltaNet (GDN) y decodificación especulativa MTP. El motor implementa RMSNorm con preescalado/maxscale para respetar el rango de la NPU 4000, rotación Hadamard de Kronecker, matmul asimétrica por fila y recurrencia GDN con recorte de rollback compacto.

El prefill agrupa Mixture-of-Experts con ventanas de 4.096 filas y lotes cortos `32×8` con empaquetado de cola de despacho y ejecución asíncrona de doble buffer, mientras que la decodificación usa un decodificador MTP (K=2/S=4 en producción, con bonus token, rollback y telemetría). El código nativo cubre cuantización/descualización KV INT8, pooling QSA + RMSNorm + RoPE, top‑k/argmax FP16 exacto, combinación agrupada MoE de 16 elementos con prefetch y decodificación PLE IQ4_NL. La clave de las hiperconexiones de cuatro flujos y PLE se consulta con resets de historia en EOS.

## Capacidades
- Generación de texto autoregresiva con ventana efectiva de 128K tokens.
- Atención dispersa QSA con indexador explícito y máscaras causales de prefijo, apta para contexto largo.
- Recurrencia Gated DeltaNet que reduce el coste de memoria de las capas recurrentes frente a atención densa.
- Capacidad de razonar y responder con decodificación especulativa MTP (K=1/S=2 y K=3/S=4) con rollback y detección de bonus tokens.
- Ejecución de MoE agrupada por lotes (batch 32×8) con combinador SIMD ordenado.
- Interoperabilidad con la NPU Intel AI Boost (NPU 4000) vía OpenVINO opset13.
- Servidor HTTP/SSE compatible con OpenAI: `/v1/chat/completions` y `/v1/completions`, parámetros `stop` e `include_usage`.
- Proxy supervisor con parada por inactividad y comprobación TCP de disponibilidad.
- Prefijos en caché (prefix cache reuse) y enrutado de prefill agrupado por bloques alineados NMAX.
- Acelerador AVX2 + F16C de C++17 con gating por CPUID y fallback escalar/NumPy exacto.
- No se declara soporte de vision, audio, tool calling ni agentes en la información disponible.

## Casos de uso
- Asistente local en portátil con Lunar Lake: el motor ofrece 14–15 tok/s en decodificación con 128K de contexto sin GPU dedicada, suficiente para chats multi-turno locales.
- Recuperación sobre documentos largos (needle-in-a-haystack): con 128K de contexto y QSA es viable hacer preguntas sobre 3700 tokens intermedios en unos 20 s.
- Desarrollo sin conexión: API compatible con OpenAI en `localhost:8000`, de modo que clientes existentes (`openai-python`, `curl`) funcionan sin cambios.
- Pruebas unitarias y CI sin hardware: el motor ejecuta toda la aritmética central, bit-plane SIMD y tests de servidor en CPU, saltando pruebas NPU cuando no hay hardware configurado.
- Benchmarking reproducible de técnicas de eficiencia: MTP, prefill agrupado y QSA se comparan con tablas en `BENCHMARKS.md`, útil para validar hipótesis en investigación aplicada.
- Servicio bajo demanda: el supervisor `supervisor.py` con parada por inactividad reduce consumo energético en entornos de desarrollo o demostraciones.
- Integración con pipelines `onw`: los builders y reescritores IR permiten parchear exportaciones de `onw` y lanzar Qwen4 sobre NPU con scripts PowerShell/Python.
- Evaluación de cuantizaciones: soporte para INT4, NF4, INT8 e IQ4_NL permite medir impacto de cuantización en calidad y latencia.

## Benchmarks y rendimiento
Datos declarados en la model card, medidos en Core Ultra 7 258V, 32 GB RAM, contexto 128K, turbo desactivado y 2 hilos de host:

| Prueba | Resultado |
|---|---|
| Decodificación caliente (pico) | 14,95–15,02 tok/s (E2E 14,21–14,38 tok/s) |
| Tiempo por bloque | 138,0 ms mín. / 142,0 ms medio (MTP K=2, S=4) |
| Aguja en 3.726 tokens (posición media) | 19,8–20,8 s sin carga (prefill 18.634–19.504 ms); 22,1–23,7 s con carga ligera |
| Throughput de prefill | 162,5–199,6 tok/s (S=64 MoE agrupado, ventana 4.096) |
| Top-k/argmax FP16 exacto (4 × 248.320 logits) | 0,116 ms (6,01 ms en NumPy; 52× más rápido) |
| Scoring directo FP16 a 32.768 bloques | 0,37–0,39 ms/capa (1,54–1,57 ms por etapas; 4× más rápido) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- NPU: Intel AI Boost / NPU 4000 (Lunar Lake), requerida para ejecución completa.
- CPU de referencia: Core Ultra 7 258V con 32 GB de RAM y 2 hilos de host configurados en mediciones; el proyecto también corre en CPU con AVX2/F16C.
- VRAM: no aplica en el flujo principal; en lugar de VRAM se requiere memoria de sistema para el banco de expertos en mmap y las cachés QSA/GDN.
- GPU dedicada: no requerida; opcionalmente puede usarse OpenVINO en otros dispositivos, aunque la ruta optimizada está enfocada a NPU Lunar Lake.
- Sistema: Windows (launchers y enlaces `-static` con MSVC) o Linux (compilación con g++/clang++/CMake).
- Despliegue: servidor stdlib compatible con OpenAI en `:8000`, proxy `:8001`, integración con OpenVINO; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: ~142 ms/bloque en decodificación y 162–199 tok/s en prefill en la configuración medida.

## Comparativa con modelos similares

| Modelo/stack | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `CloudedQuartz/qwen4-onw-npu` | 35B totales / ~3B activos (Qwen4-35B-A3B) | 128K | 14,95–15,02 tok/s decod. en Core Ultra 7 258V | Apache-2.0 | Motor en HF; pesos no incluidos |
| `ryugyosoft/onw` | Depende del modelo cargado | no disponible | no disponible | no disponible | Upstream referenciado |
| Qwen4-35B-A3B (pesos originales) | 35B / ~3B activos | 128K | no disponible | no disponible | Pesos no incluidos aquí |
| Motores OpenVINO genéricos para LLM en NPU | Depende del modelo | hasta 4K–32K típicamente | no disponible | Apache-2.0 / MIT (variable) | Disponibles |

## Limitaciones y advertencias
- El repositorio **no incluye pesos** del modelo, ni binarios upstream de `onw`, ni DLL de Intel `npukit`; hay que obtenerlos aparte.
- El pipeline de Hugging Face figura como "no disponible" y no se declaran idiomas soportados.
- Las mediciones son específicas de un Core Ultra 7 258V con turbo apagado y 2 hilos; el rendimiento en otros SKU puede variar.
- No hay benchmarks de calidad del modelo (MMLU, HumanEval, etc.) ni evaluación de alucinación o sesgos.
- La ejecución completa depende del hardware Intel Lunar Lake; en otras plataformas solo quedan las rutas CPU/AVX2/F16C, con menor rendimiento.
- El proyecto está muy focalizado en optimización de sistemas; no cubre tool calling, agentes ni multimodalidad.
- Los scripts de lanzamiento están probados en Windows (PowerShell); en Linux dependen de compilación manual.
- Reglas de uso comercial: Apache-2.0 permite uso comercial del código, pero el modelo subyacente está sujeto a su propia licencia no especificada aquí.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/CloudedQuartz/qwen4-onw-npu
- Upstream `onw`: https://huggingface.co/ryugyosoft/onw
- Documentación interna: `ARCHITECTURE.md`, `BENCHMARKS.md`, `onw_integration/README.md` (referenciados en el repositorio)
- OpenVINO: https://github.com/openvinotoolkit/openvino
- Intel NPU resources: no disponible en la información proporcionada
