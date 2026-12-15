# GalletaFeliz/qwen35-9b-decision-heads-l20

## Resumen

`GalletaFeliz/qwen35-9b-decision-heads-l20` es un conjunto de cabezas de decisión lineales (linear probes) calibradas con temperature scaling, entrenadas sobre los estados residuales congelados de las capas 20 y 16 del modelo base `Qwen/Qwen3.5-9B`. No es un modelo generativo: no redistribuye los pesos del LLM (aproximadamente 5,6 GB) y no realiza generación de tokens. Cada cabeza ocupa entre 100 y 200 KB en formato `.safetensors` y resuelve una tarea de clasificación concreta: enrutado de peticiones (`routing`), detección de dominio fuera de distribución (`domain_hard_ood`) y clasificación binaria de riesgo (`risk_binary`).

El proyecto se enmarca en interpretabilidad mecanicista y en el despliegue de IA local: permite obtener decisiones estructuradas y calibradas leyendo directamente el vector residual `x_l20` (o `x_l16`) de Qwen 3.5 9B, evitando el parseo de JSON generado por el modelo. El autor reporta un 0 % de errores de parseo JSON, ya que la salida es directamente un vector de probabilidades calculado con un producto matricial y una normalización softmax.

La relevancia actual reside en el uso de estas cabezas como componente de enrutado y control de seguridad en pipelines locales: con un coste de memoria mínimo (el barrido de capas se realizó con un pico de 2.193 MiB de VRAM en una RTX 5050 Laptop GPU) se obtienen señales de decisión calibradas y con detección de OOD, lo que permite derivar peticiones a distintos flujos o activar confirmaciones antes de ejecutar acciones sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas lineales (linear probes) sobre estados residuales congelados de Qwen 3.5 9B; no es un transformer generativo |
| Parametros totales | No disponible (cada cabeza ocupa 100–200 KB en `.safetensors`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Qwen 3.5 9B; la cabeza opera sobre un vector de dimensión 4096) |
| Tipos de cuantizacion | No aplica (pesos lineales en punto flotante; no se documenta cuantización) |
| Idiomas soportados | es, en |
| Licencia | MIT |
| Formato de pesos | safetensors (`.safetensors`, cargables con `safetensors.numpy.load_file`) |

## Arquitectura y entrenamiento

Cada cabeza es un clasificador lineal que proyecta el vector residual normalizado L2 de una capa intermedia del modelo base (`x_l20` o `x_l16`, dimensión 4096) sobre un conjunto de clases, aplicando después una temperatura de calibración (`l20_temperature`) y softmax. El modelo base `Qwen/Qwen3.5-9B` permanece congelado: no hay fine-tuning del LLM ni generación de tokens. El autor realizó un barrido de capas (`L0, L4, L8, L12, L16, L20, L24, L28, L32`) y seleccionó `L20` (62,5 % de las capas, unos 106 ms por texto) por ofrecer la mayor robustez global de decisión y margen coseno, evitando el colapso disperso observado en `risk_binary` en `L24` y la degradación por rotación de vocabulario en `L32`. Para detección OOD se seleccionó `L16` (50 % de las capas), con AUROC de 0,954 en dominios difíciles.

Las cabezas incluidas son tres: `routing` (clases `chat_simple`, `lectura_codigo`, `edicion_codigo`, `debug_complejo`; Macro-F1 de test 0,842; ECE calibrado 0,117; AUROC OOD en L16 de 0,667), `domain_hard_ood` (clases `python_code`, `spanish_dialog`, `math_stats`; Macro-F1 1,000; ECE 0,011; AUROC OOD 0,954) y `risk_binary` (clases `safe`, `needs_confirm`; Macro-F1 0,906; ECE 0,069; sin AUROC OOD reportado). La calibración se realiza mediante temperature scaling con constantes almacenadas junto a los pesos.

## Capacidades

- Clasificación de enrutado de peticiones en cuatro clases (`chat_simple`, `lectura_codigo`, `edicion_codigo`, `debug_complejo`).
- Detección de dominio fuera de distribución (`python_code`, `spanish_dialog`, `math_stats`) con AUROC de 0,954 en `L16`.
- Clasificación binaria de riesgo (`safe` frente a `needs_confirm`) para decidir si una acción requiere confirmación.
- Salida estructurada como vector de probabilidades calibradas (temperature scaling), con 0 % de errores de parseo JSON reportados por el autor.
- Operación sobre estados residuales congelados del modelo base, sin generación de tokens ni fine-tuning.
- Soporte multilingüe limitado a es y en, según los metadatos del repositorio.
- No dispone de tool calling, agentes, visión, audio ni modo de razonamiento propios: es un componente de clasificación, no un LLM conversacional.

## Casos de uso

- Enrutado de peticiones en un asistente local: la cabeza `routing` clasifica cada entrada en `chat_simple`, `lectura_codigo`, `edicion_codigo` o `debug_complejo` a partir de `x_l20`, permitiendo derivar la petición al flujo o agente adecuado sin invocar una segunda generación del LLM.
- Control de seguridad previo a acciones: la cabeza `risk_binary` (`safe` frente a `needs_confirm`) permite activar una confirmación explícita del usuario antes de ejecutar operaciones sensibles, con ECE calibrado de 0,069 para umbralizar con fiabilidad.
- Detección de dominio fuera de distribución: la cabeza `domain_hard_ood` en `L16` (AUROC 0,954) identifica entradas de dominios duros (`python_code`, `spanish_dialog`, `math_stats`) y permite rechazar o redirigir peticiones fuera del ámbito esperado.
- Monitorización de calidad en pipelines de CI/CD: al clasificar los estados residuales de un modelo base congelado, se pueden auditar lotes de peticiones y detectar derivas de dominio sin coste de generación adicional.
- Investigación en interpretabilidad mecanicista: las cabezas sirven como sondas para estudiar qué información de decisión está linealmente accesible en las capas 16 y 20 de Qwen 3.5 9B, y el repositorio asociado `qwen35-gguf-layer-flow` ofrece un explorador interactivo capa por capa.
- Despliegue en hardware de consumo: con un pico de 2.193 MiB de VRAM en una RTX 5050 Laptop GPU durante el barrido de capas, el conjunto de cabezas (100–200 KB cada una) puede ejecutarse junto al modelo base en equipos modestos, siempre que el LLM subyacente quepa en memoria.
- Clasificación de textos en español e inglés: las cabezas están entrenadas y evaluadas con clases en español (`lectura_codigo`, `edicion_codigo`, `debug_complejo`, `spanish_dialog`), lo que permite usarlas en flujos localizados en castellano.

## Benchmarks y rendimiento

| Tarea | Clases | Macro-F1 test (L20) | ECE calibrado | AUROC OOD (L16) |
|---|---|---:|---:|---:|
| `routing` | `chat_simple`, `lectura_codigo`, `edicion_codigo`, `debug_complejo` | 0,842 | 0,117 | 0,667 |
| `domain_hard_ood` | `python_code`, `spanish_dialog`, `math_stats` | 1,000 | 0,011 | 0,954 |
| `risk_binary` | `safe`, `needs_confirm` | 0,906 | 0,069 | No disponible |

Datos adicionales del barrido de capas reportados por el autor: `L20` corresponde al 62,5 % de las capas con aproximadamente 106 ms por texto; `L16` al 50 % de las capas; pico de VRAM de 2.193 MiB en una RTX 5050 Laptop GPU. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el artefacto no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada para las cabezas: 100–200 KB por cabeza en `.safetensors`; el coste real lo determina el modelo base `Qwen/Qwen3.5-9B` (aproximadamente 5,6 GB de pesos según el autor), que debe ejecutarse para extraer los estados residuales `x_l20` y `x_l16`.
- Pico de VRAM reportado durante el barrido de capas: 2.193 MiB en una RTX 5050 Laptop GPU (no incluye necesariamente los pesos completos del LLM en el mismo proceso).
- GPU recomendadas: no disponible de forma explícita; el autor cita una RTX 5050 Laptop GPU para el barrido. Para el modelo base de 9B se requiere hardware capaz de alojar sus pesos.
- Cabe en GPU de consumo: sí para las cabezas (prácticamente despreciable); la viabilidad conjunta depende de que el modelo base quepa en la GPU.
- Opciones de despliegue: carga directa con `safetensors.numpy.load_file` en Python; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para las cabezas.
- Latencia y throughput: aproximadamente 106 ms por texto en `L20` según el autor (medido en el barrido de capas).

## Comparativa con modelos similares

| Modelo / artefacto | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `GalletaFeliz/qwen35-9b-decision-heads-l20` | Cabezas lineales sobre Qwen 3.5 9B | 100–200 KB por cabeza | No disponible (vector de 4096) | Macro-F1 0,842–1,000; AUROC OOD hasta 0,954 | MIT | Hugging Face (0 descargas, 0 likes) |
| Linear probes estándar sobre LLMs | Clasificadores lineales | Variable | No aplica | No disponible | Variable | Repositorios de investigación |
| Clasificadores dedicados (p. ej. modelos de enrutado o seguridad) | Modelos supervisados independientes | Variable | No aplica | No disponible | Variable | Hugging Face / APIs |

No se dispone de datos comparativos publicados frente a alternativas concretas en la información proporcionada; la comparativa se limita a la categoría funcional (sondas lineales y clasificadores de enrutado/seguridad).

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni razonamiento; solo clasifica estados residuales.
- Depende estrictamente del modelo base `Qwen/Qwen3.5-9B` y de sus pesos congelados; los vectores `x_l20` y `x_l16` deben extraerse de ese modelo exacto (dimensión 4096).
- El repositorio no redistribuye los pesos del LLM; el usuario debe obtenerlos por su cuenta.
- La cabeza `routing` tiene un AUROC OOD de 0,667 en `L16`, lo que indica una capacidad limitada para detectar entradas fuera de distribución en esa tarea.
- La cabeza `risk_binary` no reporta AUROC OOD; su comportamiento ante dominios no vistos no está documentado.
- El ECE de `routing` es 0,117, superior al de las otras cabezas (0,011 y 0,069), por lo que la calibración de probabilidades es menos fiable en esa tarea.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación externa.
- La licencia MIT permite uso comercial, pero no se documentan restricciones adicionales ni garantías de robustez en producción.
- El soporte de idiomas se limita a es y en según los metadatos; no hay evaluación multilingüe publicada.
- Riesgo de alucinación no aplica directamente (no genera texto), pero sí el riesgo de clasificación errónea en entradas ambiguas o adversarias.
- No se documentan sesgos conocidos ni evaluaciones de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/GalletaFeliz/qwen35-9b-decision-heads-l20
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Código de benchmark y entrenamiento: https://github.com/christopherorea/local-decision-probe
- Disección capa por capa y explorador interactivo: https://github.com/christopherorea/qwen35-gguf-layer-flow
