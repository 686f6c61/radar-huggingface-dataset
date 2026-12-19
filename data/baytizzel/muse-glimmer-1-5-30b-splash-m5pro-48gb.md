# baytizzel/Muse-Glimmer-1.5-30B-Splash-M5Pro-48gb

## Resumen
Muse-Glimmer-1.5-30B-Splash-M5Pro-48gb es una receta de inferencia local, no un modelo de pesos nuevos, publicada por el usuario baytizzel en Hugging Face. Empaqueta y automatiza la ejecución de Muse Glimmer 1.5 30B (pesos oficiales en GGUF INT4-Q4_K) junto con su asistente DFlash2 sobre el motor Splash, un fork de llama.cpp orientado a Apple Silicon con decodificación especulativa adaptativa y soporte de Metal.

El objetivo es ofrecer una configuración reproducible de 256K tokens de contexto en un Mac con Apple M5 Pro y 48 GB de memoria unificada, sin re-alojar ni recuantizar los pesos originales. La receta incluye scripts de descarga con verificación SHA-256, compilación del motor fijado a un commit concreto y arranque de un servidor local con API compatible con OpenAI.

Su relevancia radica en demostrar inferencia de contexto largo (255.503 tokens reales) en hardware consumer de Apple, con métricas medidas de throughput y recuperación, y en resolver dos problemas prácticos: la compatibilidad de metadatos entre el asistente DFlash2 y Splash, y la gestión de llamadas a herramientas mediante el manejo de comentarios ATEM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos no disponibles); decodificacion especulativa con asistente DFlash2 |
| Parametros totales | 30B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens validados; puerta de router real de 255.503 tokens |
| Tipos de cuantizacion | INT4 Q4_K (GGUF); KV cache en INT8 en las mediciones |
| Idiomas soportados | no disponible |
| Licencia | Receta MIT; pesos de Muse Glimmer y asistente DFlash2 bajo licencia de modelo de Meta; Splash Apache-2.0 |
| Formato de pesos | GGUF (target) y pesos del asistente convertidos por Splash al cargar |

## Arquitectura y entrenamiento
La receta no entrena ni recuantiza el modelo: utiliza los pesos oficiales INT4 QAT de Muse Glimmer 1.5 30B en GGUF Q4_K y el asistente oficial DFlash2, que Splash convierte al cargar. La innovación principal está en el motor: decodificación especulativa con verificación adaptativa (por defecto) o verificación por filas completas (`--verify-rows all`), además de kernels GGUF para Metal con material de llama.cpp bajo licencia MIT.

El parche de compatibilidad añade dos campos al `config.json` del asistente (`output_multiplier: 0.19611613513818404` y `final_logit_softcapping: 20.0`) tomados del modelo objetivo. El fork del motor añade contexto nativo versionado para Glimmer 1.0 y 1.5, los valores de muestreo publicados de la versión 1.5, manejo de comentarios ATEM para llamadas automáticas a herramientas y pruebas de regresión de parser. No se dispone de información sobre tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO del modelo base.

## Capacidades
- Generación de texto en modo solo texto; la visión de la versión 1.5 no está validada en esta receta.
- Razonamiento configurable mediante `reasoning_effort` (`low`, `medium`, `high`, `xhigh`), con etiquetas think en la salida.
- Llamadas a herramientas automáticas mediante el manejo de comentarios ATEM.
- Recuperación en contexto largo: 3/3 aciertos en prompts de 128.175 y 255.503 tokens.
- Servidor local con API compatible con OpenAI (`/v1/chat/completions`) en `127.0.0.1:8000`.
- Decodificación especulativa adaptativa para acelerar la generación.
- Soporte multilingüe: no disponible.

## Casos de uso
- Análisis de repositorios completos: con 256K tokens de contexto se pueden cargar árboles de código extensos y hacer preguntas de arquitectura o refactorización sin trocear el contexto.
- Asistentes de programación locales y privados: el servidor compatible con OpenAI permite integrarlo en editores o CLI sin enviar código a la nube, con `reasoning_effort=medium` para tareas agenticas.
- Recuperación sobre documentación extensa: los resultados medidos (3/3 en 255.503 tokens) lo hacen adecuado para búsqueda y síntesis sobre manuales o expedientes largos en local.
- Agentes con uso de herramientas: el manejo de comentarios ATEM facilita flujos multi-paso que invocan funciones de forma automática.
- Procesamiento por lotes en Mac de escritorio: el throughput medido (30-34 tok/s en decodificación, 426-451 tok/s en prefill de 32K) permite tareas de resumen o extracción en equipos M5 Pro.
- Evaluación y benchmarking reproducible: los scripts fijados a commits y con verificación SHA-256 sirven para comparar motores de inferencia en Apple Silicon.
- Prototipado de razonamiento difícil: con `high`/`xhigh` y presupuesto de salida amplio, para problemas que requieren cadenas de razonamiento largas.

## Benchmarks y rendimiento
Mediciones en M5 Pro 48 GB, una petición a la vez, decodificación greedy, KV en INT8, alimentación de red y modo de alto rendimiento (medianas del harness HTTP):

| Motor/configuración | Decode | Prefill 4K | Prefill 32K | Seguimiento en caché |
|---|---:|---:|---:|---:|
| llama.cpp baseline | 15,22 tok/s | 268,3 tok/s | 244,8 tok/s | 0,71 s |
| llama.cpp DFlash7 | 23,34 tok/s | 264,0 tok/s | 240,0 tok/s | 0,60 s |
| Splash adaptativo | 30,52–34,03 tok/s | 449,0–451,2 tok/s | 426,7–433,8 tok/s | 0,32 s |

| Prompt real | Recuperación | Prefill en frío | Decode de prosa | Seguimientos en caché |
|---:|---:|---:|---:|---:|
| 128.175 tokens | 3/3 | 353,4 tok/s | 19,32 tok/s | 2/2, 0,50 / 0,41 s |
| 255.503 tokens vía router | 3/3 | 291,5 tok/s | 17,86 tok/s | 2/2, 0,70 / 0,53 s |

Presión de memoria normal con 46% de memoria libre mínima a 256K. En chat y código cortos se midieron aproximadamente 30-40 tok/s. La verificación por filas completas reprodujo exactamente las seis salidas greedy del panel corto.

## Requisitos de hardware
- Memoria unificada: 48 GB en Apple M5 Pro; la descarga completa ocupa aproximadamente 24 GB.
- GPU: Apple Silicon compatible con Splash (M5 Pro validado); no se indica compatibilidad con GPUs NVIDIA o AMD.
- Cabe en GPU consumer de Apple: sí, en un Mac M5 Pro de 48 GB; no hay datos para otros modelos de chip.
- Requisitos de software: macOS 26.4+, Xcode 26 o superior con Metal 4, Python 3.12-3.14, git y Hugging Face CLI.
- Despliegue: motor Splash (fork de llama.cpp) con servidor HTTP local y API compatible con OpenAI; no se mencionan vLLM, Ollama ni TGI.
- Rendimiento: 30-34 tok/s de decode y 426-451 tok/s de prefill a 32K con verificación adaptativa; 17,86-19,32 tok/s de decode en prompts de 128K-255K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Splash (esta receta) | 30B | 262.144 tokens | Receta MIT; pesos bajo licencia de Meta | Hugging Face (receta) y pesos oficiales en `meta-models/` |
| Muse Glimmer 1.5 30B GGUF (oficial) | 30B | no disponible en la informacion | Licencia de modelo de Meta | Hugging Face (`meta-models/Muse-Glimmer-1.5-30B-GGUF`) |
| llama.cpp baseline (mismo modelo) | 30B | no disponible | MIT/Apache según componentes | GitHub |
| llama.cpp DFlash7 (mismo modelo) | 30B | no disponible | MIT/Apache según componentes | GitHub |

No se dispone de datos de benchmarks frente a modelos de otros fabricantes.

## Limitaciones y advertencias
- Solo texto: la visión de Muse Glimmer 1.5 no está validada en esta receta.
- Hardware restringido: validado únicamente en Apple M5 Pro de 48 GB; los resultados en Macs mayores no están implicados.
- Los pesos no se redistribuyen: el repositorio solo contiene la receta; los pesos y el asistente siguen bajo la licencia de modelo de Meta, con posibles restricciones de uso comercial.
- El parche de metadatos del asistente es una compatibilidad de configuración, no un reentrenamiento; cambios en el modelo oficial podrían romper la receta.
- La decodificación depende de la carga de trabajo; el rendimiento en prompts muy largos cae a unos 18-19 tok/s.
- Riesgo de alucinación no cuantificado; no hay evaluación de sesgos ni de idiomas distintos del inglés.
- El autor indica que, en su suite cualitativa local, Glimmer fue el más consistente de tres modelos locales, pero no reclama paridad con modelos frontera.
- Dependencia de versiones concretas: commit fijado de Splash, macOS 26.4+ y Metal 4.

## Enlaces
- Hugging Face: https://huggingface.co/baytizzel/Muse-Glimmer-1.5-30B-Splash-M5Pro-48gb
- Motor Splash (rama Muse Glimmer 1.5): https://github.com/betizzel/splash/tree/muse-glimmer-1.5
- Pull request upstream: https://github.com/Tunguska2K/splash/pull/1
- Port de Glimmer en Splash: https://github.com/Tunguska2K/splash
- Notas de validación: `results/RESULTS.md` (en el repositorio de la receta)
- Licencia y procedencia: `NOTICE` y `LICENSE` (en el repositorio de la receta)
- Pesos objetivo: `meta-models/Muse-Glimmer-1.5-30B-GGUF`
- Asistente: `meta-models/Muse-Glimmer-1.5-30B-assistant`
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
