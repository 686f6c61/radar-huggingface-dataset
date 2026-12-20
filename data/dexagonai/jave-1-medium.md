# DexagonAI/Jave-1-Medium

## Resumen

Jave 1 Medium es un modelo de lenguaje experimental de tipo Mixture-of-Experts (MoE) desarrollado por Dexagon a partir de `LiquidAI/LFM2.5-8B-A1B`. El modelo reduce el tamaño del base mediante poda de expertos: pasa de 8,5 B de parámetros totales y 1,5 B activos a aproximadamente 4,1 B totales y 0,94 B activos (excluyendo embeddings), manteniendo 24 capas (18 convolucionales y 6 de atención) y un tamaño oculto de 2048.

Está afinado específicamente para tareas de programación en inglés, uso agéntico de herramientas y depuración en dispositivos móviles de gama alta (clase 12 GB de RAM). Se distribuye en formato GGUF con cuantizaciones desde BF16 hasta Q4_K_M, lo que facilita su despliegue en llama.cpp y Ollama. Su relevancia radica en ofrecer un modelo MoE compacto y ejecutable en hardware de consumo, aunque con pérdida de calidad esperada frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de LFM2 (18 capas conv + 6 capas de atención) |
| Parametros totales | ~4,1 B |
| Parametros activos | ~0,94 B (excluyendo embeddings) |
| Longitud de contexto | 32k–128k (entrenado en contextos cortos; objetivo práctico 32k) |
| Tipos de cuantizacion | BF16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM2 MoE del base `LiquidAI/LFM2.5-8B-A1B`: 24 capas, de las cuales 18 son convolucionales y 6 de atención, con dimensión oculta de 2048. Frente a las 32 rutas de expertos por capa y top-k 4 del base, Jave 1 Medium conserva 14 expertos por capa y top-k 2.

El proceso de construcción incluyó calibración sobre trayectorias de código y uso agéntico en inglés para puntuar la masa de enrutamiento, seguida de poda de expertos (32 → 14) con fusión por similitud coseno de los expertos descartados en los conservados. Después se aplicó un ajuste supervisado (SFT) de recuperación sobre el modelo podado: base congelada, LoRA entrenable en expertos (r=16 sobre `gate_up_proj`/`down_proj`) y router, con entropía cruzada enmascarada sobre tokens del asistente, sin destilación de profesor. La mezcla de datos incluyó SFT agéntico multi-turno (qwen38), trazas de razonamiento corto con respuestas verificables (wren) y trazas agénticas multi-turno (shisuiki), retokenizadas para LFM2. Se realizó además ajuste de identidad (nombre Jave, creador Dexagon, corte de conocimiento a mediados de 2025). No incluye visión.

## Capacidades

- Generación de texto en inglés con enfoque en programación y depuración.
- Uso agéntico de herramientas y function calling (con trazas multi-turno de entrenamiento).
- Razonamiento de varios pasos orientado a tareas de agente.
- Depuración de código y generación de funciones (ejemplo de quickstart: fusionar dos listas ordenadas en Python).
- Capacidad multilingüe reducida respecto al base (solo inglés declarado).
- Sin capacidades de visión.
- No se menciona modo de razonamiento extendido ni etiquetas think en la model card.

## Casos de uso

- Asistente de programación en móvil: con la cuantización Q4_K_M (2,53 GB) y 32k de contexto (≈ +0,9 GB de KV), cabe en teléfonos de 12 GB de RAM y permite autocompletar y corregir código en local sin conexión.
- Agente de herramientas en dispositivo: el entrenamiento con trazas agénticas multi-turno y function calling lo hace adecuado para flujos de agente que invocan APIs o herramientas locales, verificando siempre las llamadas antes de ejecutarlas.
- Depuración de código en escritorio: con Q5_K_M (2,94 GB) o Q8_0 (4,37 GB) en equipos de 16 GB+ de RAM, se usa para analizar errores, proponer parches y explicar trazas.
- Automatización de CI/CD asistida: integrado vía llama.cpp en pipelines para generar o revisar fragmentos de código y mensajes de commit en inglés.
- Prototipado de agentes en local: sirve como banco de pruebas para desarrolladores que quieren validar arquitecturas de agente con un MoE pequeño antes de pasar a modelos mayores.
- Servidor de referencia: la variante BF16 (8,22 GB) se destina a servidor o como referencia para comparar calidad frente a cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la evaluación está pendiente.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia según cuantización: BF16 8,22 GB; Q8_0 4,37 GB; Q5_K_M 2,94 GB; Q4_K_M 2,53 GB. Añadir ≈ 0,9 GB de KV cache para 32k de contexto.
- Objetivo principal: móviles de clase 12 GB de RAM con Q4_K_M y 32k de contexto.
- Escritorio: Q5_K_M o Q8_0 en equipos con 16 GB+ de RAM.
- Servidor: BF16 como referencia.
- Opciones de despliegue: llama.cpp (`llama-cli`) y Ollama (con `num_ctx 32768`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Jave 1 Medium | ~4,1 B / ~0,94 B | 32k–128k (práctico 32k) | lfm1.0 | Poda de LFM2.5-8B-A1B, foco en código y agentes en inglés |
| LiquidAI/LFM2.5-8B-A1B (base) | 8,5 B / 1,5 B | 128k | lfm1.0 | Modelo original, 32 expertos por capa y top-k 4; mayor conocimiento general |
| Otros MoE compactos de código | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Modelo experimental con poda agresiva (32 → 14 expertos, top-k reducido) y SFT con presupuesto limitado: puede quedar por detrás del base de 8,5 B en conocimiento general y en algunos benchmarks; se espera pérdida de calidad.
- Enfoque exclusivamente en inglés; la capacidad multilingüe está reducida respecto al base.
- El contexto de 32k es el objetivo práctico en móvil; los 128k se heredan del base pero no hay entrenamiento en contexto largo.
- Riesgo de alucinación propio de un modelo pequeño y de SFT limitado; verificar siempre las llamadas a herramientas que emita antes de ejecutarlas.
- Licencia LFM Open License v1.0 heredada del base: revisar los términos antes de redistribución comercial.
- Sin visión ni capacidades multimodales.
- Sin resultados de benchmarks publicados: no hay evidencia cuantitativa de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DexagonAI/Jave-1-Medium
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
