# KonradBachowski/fast-browser-pico-v2-GGUF

## Resumen

fast-browser-pico-v2 es un modelo de decisión compacto de aproximadamente 752 millones de parámetros, un ajuste fino (LoRA) del modelo base Remek/basal-omni-pico, desarrollado por KonradBachowski. Su propósito no es la generación de texto general, sino la selección rápida de elementos del DOM en tareas de automatización de navegador: dado un objetivo en lenguaje natural y una lista corta de candidatos visibles de la página, el modelo elige la mejor opción o se abstiene explícitamente. Está pensado como un selector "System-1" de baja latencia que se ejecuta en local, con unos 115-118 ms por decisión en CPU o Apple Silicon.

La relevancia del modelo reside en dos mejoras sobre su base: una abstención explícita mediante la etiqueta `[NONE]` (entrenada con un 40% de negativos duros) que evita clics sobre controles aleatorios cuando el elemento solicitado no existe, y un buen rendimiento de emparejamiento cross-lingüe en más de 16 lenguas europeas, incluidas lenguas cirílicas como el serbio y el búlgaro. Se distribuye en formato GGUF Q8_0 (775 MB) con licencia Apache-2.0 y metadatos `systemone` embebidos para su uso con llama-server o LM Studio.

El modelo se enmarca en el ecosistema `basal` (motor de inferencia y calibración) y está diseñado para integrarse como una pieza dentro de un pipeline mayor de automatización web, no como un chatbot autónomo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura Qwen3.5, según model card) |
| Parámetros totales | 752.393.024 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 (GGUF); el repo contiene únicamente la variante Q8_0 |
| Idiomas soportados | en, pl, fr, de, es, it, hr, sr, bg, et, lv, fi, sv, sl, sk, cs, nl |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `basal-pico-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Remek/basal-omni-pico, de arquitectura Qwen3.5 y licencia Apache-2.0, y se ajusta mediante LoRA con rango 16, alpha 32 y tasa de aprendizaje 6e-5 durante una época, lo que supone 10,8 millones de parámetros entrenables. El entrenamiento se realizó con `basal-finetune`, aplicando una pérdida softmax sobre los logits de los códigos de opción tanto en orden directo como invertido, una técnica que refuerza la consistencia de la selección.

El conjunto de datos consta de 1.800 ejemplos sintéticos de decisión sobre DOM (1.408 de entrenamiento y 392 de calibración reservados), con un 40% de negativos duros y pares de contraste `[FILL]` frente a `[CLICK]`. La calibración se realizó mediante temperature scaling ajustado sobre la partición reservada de 392 elementos con `basal-calibrate`. La exportación a GGUF Q8_0 se hizo con `basal-export-gguf`, corrigiendo las puntuaciones de merge del tokenizador BPE y embebiendo metadatos `/v1/systemone` (codificación `openjev`, plantilla de chat y temperaturas calibradas) para su uso directo en llama-server o LM Studio.

## Capacidades

- Selección de elementos del DOM: elige el mejor candidato visible de una lista corta (3-20 opciones, hasta 26 en el endpoint `/v1/systemone`).
- Abstención explícita: devuelve `[NONE]` (codificado como `"0"`) cuando el elemento solicitado no está presente en la página.
- Emparejamiento cross-lingüe en 16 lenguas europeas, incluidas serbio y búlgaro en alfabeto cirílico.
- Distinción entre acciones de relleno (`[FILL]`) y de clic (`[CLICK]`).
- Manejo de modales y desambiguación entre controles similares.
- Inferencia local de baja latencia (unos 115-118 ms en CPU o Apple Silicon).
- Integración mediante API compatible con OpenAI (`/v1/systemone`) en llama-server o LM Studio.
- No es un modelo conversacional general ni soporta tool calling de propósito general.

## Casos de uso

- Automatización de portales de contratación pública: el modelo resuelve la selección de campos y botones en portales multilingües de licitaciones, donde su entrenamiento cross-lingüe y su capacidad de abstención reducen los clics erróneos en formularios complejos.
- Rellenado de formularios web multi-idioma: dado un objetivo como "campo de importe total" y una lista de inputs visibles, selecciona el control correcto en páginas en polaco, finés o croata sin necesidad de reglas específicas por idioma.
- Navegación robusta ante elementos ausentes: en flujos donde el elemento esperado puede no existir, la etiqueta `[NONE]` permite al orquestador activar un fallback (por ejemplo, `needs_agent`) en lugar de provocar un clic aleatorio.
- Desambiguación en modales y diálogos: cuando aparecen varios botones similares ("Aceptar", "Confirmar", "Guardar"), el modelo elige el correcto según el contexto textual del objetivo.
- Selector de baja latencia en pipelines de agentes: al responder en torno a 118 ms en CPU, puede actuar como primera etapa rápida antes de invocar un modelo mayor, reduciendo coste y latencia global.
- Testing end-to-end de aplicaciones web: integrado en suites de pruebas, permite localizar elementos por descripción en lenguaje natural y adaptarse a cambios de maquetación sin reescribir selectores CSS.
- Extracción guiada en scraping interactivo: selecciona el control de paginación o el enlace de descarga adecuado en páginas con estructuras heterogéneas.

## Benchmarks y rendimiento

Evaluación sobre 100 tareas de decisión DOM reservadas y disjuntas, con `min_confidence = 0.35`, servido mediante `basal-serve --mode gguf --orders 1`:

| Modelo y modo | Global | UI multilingüe (30) | Objetivo ausente / `NONE` (30) | Modal y desambiguación (20) | Web general (20) | Latencia p50 |
|---|---|---|---|---|---|---|
| Remek/basal-omni-pico (legacy, sin `NONE`) | 62,0% | 70,0% | 3,3% (29 clics FP) | 100,0% | 100,0% | 106 ms |
| Remek/basal-omni-pico (con opción `[NONE]`) | 82,0% | 60,0% | 86,7% (4 clics FP) | 95,0% | 95,0% | 116 ms |
| fast-browser-pico-v2 (con opción `[NONE]`) | 87,0% | 86,7% | 83,3% (5 clics FP) | 95,0% | 85,0% | 118 ms |

En modo legacy (sin `[NONE]`), fast-browser-pico-v2 alcanza el 100% (20/20) en `general_web_regression`. En el pipeline completo de `fast-browser`, los objetivos con etiqueta exacta se resuelven de forma determinista en 0 ms antes de invocar a Pico.

## Requisitos de hardware

- VRAM estimada: en torno a 0,8-1 GB para la cuantización Q8_0 (archivo de 775 MB más overhead de contexto).
- Cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU o Apple Silicon sin GPU dedicada.
- GPU recomendadas: no requiere GPU; para máximo throughput, cualquier GPU con al menos 2 GB de VRAM libre es suficiente.
- Opciones de despliegue: `basal-serve` (modo GGUF), `llama-server` (llama.cpp b11908 o superior) y LM Studio, todos ellos exponiendo el endpoint `/v1/systemone`.
- Latencia: p50 de 118 ms en CPU/Apple Silicon con `orders 1`; el modelo base sin ajuste registra 106 ms, por lo que el ajuste añade unos 12 ms.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fast-browser-pico-v2 | 752 M | No disponible | Selección DOM con abstención | Apache-2.0 | GGUF en Hugging Face |
| Remek/basal-omni-pico | ~752 M | No disponible | Decisión generalista (base) | Apache-2.0 | Hugging Face |
| Modelos de automatización web de propósito general | No disponible | No disponible | Agentes basados en LLM grandes | Variable | Variable |

La comparación directa con alternativas de la misma categoría (selectores DOM especializados) no está disponible en la información proporcionada. Frente a su modelo base, la mejora es medible: +25 puntos porcentuales en la puntuación global y +26,7 puntos en UI multilingüe, a costa de una latencia ligeramente superior.

## Limitaciones y advertencias

- Entrenado sobre listas cortas sintéticas de candidatos DOM (3-20 elementos), no sobre páginas HTML completas en bruto.
- Diseñado como selector System-1 detrás de una puerta de confianza (`needs_agent` como fallback), no como modelo de chat autónomo.
- En el benchmark de web general con opción `[NONE]` obtiene un 85%, inferior al 95% del modelo base con la misma opción; el rendimiento óptimo en ese escenario requiere el modo legacy o la resolución determinista previa.
- Registra 5 clics falsos positivos en las 30 tareas de objetivo ausente, por lo que la abstención no es perfecta.
- La cobertura lingüística se limita a las 16 lenguas europeas listadas; no hay evidencia de rendimiento en otras.
- Riesgo de alucinación de selección inherente a un modelo de decisión: puede elegir un control plausible pero incorrecto cuando la lista de candidatos es ambigua.
- No se han publicado datos sobre sesgos demográficos o culturales.
- Licencia Apache-2.0: permite uso comercial y modificación, con obligación de conservar avisos de licencia y atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KonradBachowski/fast-browser-pico-v2-GGUF
- Modelo base: https://huggingface.co/Remek/basal-omni-pico
- Motor basal (inferencia y calibración): https://github.com/rkinas/basal
