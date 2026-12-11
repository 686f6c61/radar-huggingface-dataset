# jzfitch/looped-lens-tuple-dictionary

## Resumen

`jzfitch/looped-lens-tuple-dictionary` no es un modelo de lenguaje, sino un artefacto auxiliar de interpretabilidad: un diccionario de tokens en forma de matriz de centroides. Lo publica el usuario jzfitch como entrega para la fase 2 del Looped Lens Challenge, una competición organizada en torno al marco de trabajo NDIF (National Deep Inference Fabric) para el estudio de circuitos y estados internos de modelos. El recurso contiene las representaciones medias de los estados ocultos asociadas a cada token del vocabulario de un modelo lector llamado Inkling 2 Mini.

El fichero principal, `tuple_dictionary_v06.safetensors`, almacena dos tensores: `centroids`, de tipo float32 y forma [7735, 2304], y `tokens`, de tipo int64 y forma [7735]. Cada fila de `centroids` corresponde a la media del estado del modelo antes de su bucle (concretamente, la entrada de la visita a la capa 6) sobre todas las posiciones de texto que contienen ese token, normalizada a longitud unitaria. La lente compara el estado del primer bloque en una posición de lectura con estas filas mediante similitud coseno y emite los tokens de las filas más cercanas.

Su relevancia es acotada pero específica: sirve como referencia para reproducir o auditar el comportamiento de una lente de interpretabilidad concreta, y como ejemplo de cómo se materializa un "token lens" en un fichero de pesos ligero (0,1 GB). No genera texto, no razona y no tiene parámetros entrenables en el sentido habitual; es un índice de estados internos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de interpretabilidad; matriz de centroides, no red neuronal) |
| Parámetros totales | no disponible (no es un modelo parametrizado; el tensor `centroids` tiene 7735 × 2304 = 17.821.440 valores float32) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en float32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`tuple_dictionary_v06.safetensors`) |

## Arquitectura y entrenamiento

El artefacto no entrena pesos en el sentido de un modelo generativo. Se construye a partir de un modelo base, Inkling 2 Mini (referenciado en la model card como `thinkingmachines/Inkling-2-Mini`), que actúa como "lente". Para cada token del vocabulario (7735 entradas), se recopilan las posiciones de texto en las que aparece ese token y se calcula la media del estado del modelo en la entrada de la visita a la capa 6 (el estado previo al bucle), normalizando después cada vector a norma unitaria. El resultado es un diccionario de 7735 centroides de dimensión 2304.

La innovación técnica reside en el uso de un "looped lens": en lugar de inspeccionar una capa estática, se lee el estado en un punto concreto del bucle recurrente del modelo y se proyecta contra un diccionario de estados medios. La lente compara el estado del primer bloque en la posición de lectura con los centroides mediante coseno y devuelve los tokens de las filas más próximas. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del corpus ni si hubo RLHF o DPO, porque no aplica a este tipo de artefacto.

## Capacidades

- Proyección de estados internos a tokens: dada una posición de lectura, devuelve los tokens cuyos centroides son más cercanos por similitud coseno.
- Interpretabilidad de modelos con bucles: permite inspeccionar el estado previo al bucle (entrada de la visita a la capa 6) de Inkling 2 Mini.
- Reproducibilidad: el fichero incluye hash sha256 (`61be3276f8f34f09282d70efdf88f11fbba531f3238d56edb0b1ab4c6df43797`) para verificar integridad.
- Integración en pipelines de análisis: al ser un safetensors de 0,1 GB, se carga con bibliotecas estándar (safetensors, PyTorch) sin necesidad de infraestructura de inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.
- Cobertura limitada a 7735 tokens del vocabulario del modelo lector; no cubre necesariamente todo el vocabulario.

## Casos de uso

- Auditoría de lentes de interpretabilidad: cargar el diccionario y verificar que la lente de un tercero produce las mismas proyecciones de tokens sobre Inkling 2 Mini, usando el hash sha256 como control de integridad.
- Investigación en circuitos con bucles: analizar qué tokens se activan en la entrada de la visita a la capa 6 para estudiar cómo el modelo reutiliza representaciones a lo largo del bucle.
- Reproducción de resultados del Looped Lens Challenge: servir como referencia pública para comparar entregas de la fase 2 y validar metodologías de construcción de diccionarios de centroides.
- Desarrollo de herramientas de visualización: integrar los centroides en visores que coloreen posiciones de texto según el token más cercano, útil para depurar sesgos de representación.
- Docencia en interpretabilidad: ejemplo mínimo y ligero (0,1 GB) para explicar cómo se construye un diccionario de estados medios y cómo se aplica una métrica de similitud coseno.
- Validación de normalización y preprocesado: comprobar que los estados del modelo lector se normalizan correctamente antes de la comparación, comparando con los centroides de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para cargar el fichero completo en memoria (17,8 millones de valores float32 más 7735 enteros de 64 bits).
- GPU recomendadas: no requiere GPU; puede cargarse y consultarse en CPU. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es suficiente si se desea acelerar el cálculo de similitudes.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: carga directa con `safetensors` o `torch.load`; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponibles; dependen del tamaño del lote de consultas y del hardware, pero al tratarse de una comparación coseno contra 7735 vectores de dimensión 2304, el coste por consulta es del orden de decenas de millones de operaciones en coma flotante.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otros diccionarios de tokens o artefactos de lentes comparables con los que establecer una comparación de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no debe evaluarse con benchmarks de NLP.
- Cobertura parcial del vocabulario: solo 7735 tokens, por lo que muchos tokens del modelo lector pueden no tener centroide asociado.
- Dependencia de un modelo concreto: los centroides solo tienen sentido con Inkling 2 Mini y con la visita a la capa 6; no son transferibles a otros modelos ni a otras capas sin recalcular.
- Sesgos heredados: al ser medias sobre posiciones de texto, los centroides reflejan la distribución del corpus usado para construirlos, con los sesgos de representación que ello implique.
- Riesgo de mala interpretación: la similitud coseno alta no implica causalidad; los tokens más cercanos son una proyección aproximada, no una explicación del comportamiento del modelo.
- Licencia MIT: permite uso comercial y modificación, pero no se documentan garantías ni condiciones adicionales en la información disponible.
- Repositorio sin descargas ni likes y sin pipeline declarado: no hay evidencia de validación externa ni de mantenimiento continuado.
- Fecha de creación y actualización (2026-12-11) posterior a la fecha actual en muchos entornos; conviene verificar la procedencia antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/jzfitch/looped-lens-tuple-dictionary
- Looped Lens Challenge (NDIF): https://ndif.us/looped-lens-challenge/
- Modelo lector Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
