# aag1091/edge-switch-model

## Resumen

`aag1091/edge-switch-model` es un artefacto de investigación experimental publicado bajo el identificador de Hugging Face `aag1091/edge-switch-model`. No se trata de un modelo generativo al uso, sino de un conjunto de cabezas clasificadoras (classifier heads) basadas en regresión ridge con NumPy, entrenadas sobre 192 ejemplos sintéticos de un corpus gramatical estrecho. El repositorio fue creado a finales de diciembre de 2026 por el usuario `aag1091` y tiene un tamaño de 0,0 GB.

El artefacto se concibe como un checkpoint histórico de "Mini Lab": requiere extraer características (embeddings de 576 dimensiones) de un backbone congelado externo (SmolLM2 135M) y aplicar las cabezas lineales sobre esos vectores. Las cabezas producen puntuaciones sobre siete roles (target, protected, data, voice, description, enable, disable), además de un par de señales u/c para detectar la presencia o ausencia de un conflicto, y una señal léxica de control (a, d, vocab).

Su relevancia es limitada y estrictamente de investigación: el propio autor indica que el modelo no puede generar texto ni operar un dispositivo por sí mismo, que el decodificador original aplica restricciones de asignación tipada de roles y que una política separada debe comprobar todos los efectos propuestos. El estudio se restringe a un gramática sintética concreta, y no se ha establecido generalización entre dispositivos ni viabilidad de despliegue autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas lineales (regresion ridge en NumPy) sobre embeddings de 576 dimensiones extraidos de un backbone congelado externo (SmolLM2 135M) |
| Parametros totales | No disponible (pesos en `heads.npz`; no se reporta recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del extractor externo; no se especifica) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (gramatica sintetica estrecha) |
| Licencia | No disponible |
| Formato de pesos | `.npz` (archivo NumPy `heads.npz`, debe cargarse con `numpy.load` y `allow_pickle=False`) |

## Arquitectura y entrenamiento

El artefacto no contiene un transformer entrenado, sino un conjunto de cabezas de clasificacion lineal ajustadas mediante regresion ridge sobre caracteristicas extraidas de un modelo congelado. Cada token candidato se representa por el embedding normalizado de 576 dimensiones en la ultima posicion de su span; la puntuacion de un rol se obtiene mediante `w · x + b`. El archivo `heads.npz` agrupa los vectores de peso y sesgo para siete roles (target, protected, data, voice, description, enable y disable) y para las señales adicionales (conflicto u/c y control léxico a/d/vocab).

El entrenamiento se realizó sobre 192 ejemplos sintéticos en la condición "varied-wording" del conjunto `aag1091/edge-switch-data`. No se reporta el número de tokens totales, la composición detallada del dataset ni el uso de optimizadores más allá de la regresión ridge (suspendida por su naturaleza convexa y sin etapas de RLHF o DPO). No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El backbone (SmolLM2 135M), su tokenizer y el runtime de ejecución son independientes del repo y deben obtenerse por separado.

## Capacidades

- Clasificación de roles tipados sobre spans candidatos: produce puntuaciones independientes para target, protected, data, voice, description, enable y disable.
- Detección de conflicto: el token final del prompt obtiene dos puntuaciones (u y c) que indican ausencia o presencia de conflicto.
- Control léxico auxiliar: predicciones sobre a, d y vocab.
- No genera texto ni mantiene conversaciones: el archivo solo contiene cabezas lineales.
- No opera dispositivos ni ejecuta acciones: el decodificador original se limita a imponer asignaciones de rol válidas según el esquema tipado, y una política separada debe validar cualquier efecto propuesto.
- No soporta tool calling, function calling, agentes autónomos ni razonamiento multietapa verificable fuera del esquema sintético.
- Multilingüismo no documentado: la gramática de entrenamiento es sintética y estrecha.

## Casos de uso

- Investigación sobre asignación de roles en gramáticas sintéticas: sirve para reproducir los experimentos del autor sobre la condición "varied-wording" con 192 ejemplos y evaluar la capacidad de generalización de cabezas lineales sobre embeddings de un backbone pequeño.
- Validación de perfiles de seguridad en asistentes de configuración: las cabezas podrían alimentar un módulo de detección de conflictos (u/c) en un pipeline que separe extracción de características y decisiones; el clasificador es solo una pieza y requiere una política externa que valide los efectos propuestos.
- Análisis académico de decodificación con restricciones tipadas: el decodificador original aplica restricciones de asignación de roles; puede emplearse como referencia para estudiar cómo la validación tipada reduce falsos positivos en tareas de configuración.
- Comparación de extras de características congeladas: sirve para experimentar con la selección de features (último token normalizado del span) frente a alternativas como pooling medio o concat de primeros y últimos tokens en un backbone fijo.
- Benchmark de robustez ante variación léxica: la condición "varied-wording" permitiría medir sensibilidad a paráfrasis en una gramática sintética, siempre dentro de la distribución definida por el dataset.
- Evaluación de artefactos NumPy seguros: el repo sirve para reproducir la carga con `allow_pickle=False` y verificar la integridad SHA-256 de `heads.npz`, relevante en pipelines de auditoría de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto `heads.npz` es minúsculo (pesos NumPy para embeddings de 576 dimensiones sobre 7 roles y señales auxiliares), del orden de kilobytes o decenas de kilobytes, pero no se cuantifica en la información proporcionada.
- CPU suficiente: las cabezas se ejecutan en NumPy puro; no se documenta la latencia.
- Backbone externo requerido: SmolLM2 135M se debe instalar y ejecutar aparte; su coste de memoria (aproximadamente 135 millones de parámetros en fp16/bf16/fp32 y cuantizaciones GGUF) no se detalla en la información.
- GPU recomendadas: no disponibles; el componente publicdo no requiere GPU.
- Inferencia en tarjetas de consumo: viable para las cabezas en CPU; la viabilidad del extractor depende del despliegue de SmolLM2 135M (no documentado aquí).
- Opciones de despliegue: carga mediante `numpy.load(..., allow_pickle=False)` y consumo desde Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI porque el artefacto no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no se han identificado modelos comparables en la información proporcionada. El artefacto es un conjunto de cabezas lineales experimentales sobre una gramática sintética, sin categoría equivalente clara en benchmarks públicos.

## Limitaciones y advertencias

- El artefacto no genera texto ni puede operar un dispositivo: es un conjunto de cabezas clasificadoras y requiere el backbone SmolLM2 135M, su tokenizer y un runtime externos.
- Entrenado sobre una gramática sintética estrecha y 192 ejemplos: no se ha demostrado generalización entre dispositivos ni viabilidad de despliegue autónomo.
- Sesgos conocidos: no documentados, pero la distribución sintética de entrenamiento introduce un sesgo de dominio severo hacia las variantes incluidas en el dataset.
- Riesgo de alucinación: no aplica estrictamente por no ser un modelo generativo, aunque las cabezas pueden producir asignaciones de rol incorrectas fuera de la distribución de entrenamiento.
- Limitaciones de contexto e idioma: no se documentan; dependen del extractor SmolLM2 135M y no hay cobertura multilingüe verificada.
- Licencia no disponible: no se especifican términos para uso comercial; conviene tratarlo como material de investigación hasta confirmación del autor.
- Seguridad en carga: el autor recomienda `allow_pickle=False`; debe verificarse el hash SHA-256 de `heads.npz` (`03d600d845f3cb9109bc811f302e773c8d6e055daf1629233b6f4e8442142026`) antes de usarlo.
- El decodificador original impone asignaciones tipadas de roles y una política separada debe validar todos los efectos propuestos; el artefacto no sustituye esa validación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aag1091/edge-switch-model
- Dataset de entrenamiento: https://huggingface.co/datasets/aag1091/edge-switch-data
- Framework de investigación: https://github.com/aag1091-alt/edge-model-training
