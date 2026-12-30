# gulucaptain/OpenTacWM-Private

## Resumen

OpenTacWM-Private es un conjunto de tres modelos de generación de vídeo condicionada por acciones (world models táctiles) desarrollados por el usuario gulucaptain y publicados en un repositorio de Hugging Face de acceso privado. Los tres modelos se construyen sobre Wan2.2-TI2V-5B, un modelo de difusión de vídeo texto-imagen-a-vídeo de 5.000 millones de parámetros, ajustado a acciones y, en dos de las variantes, condicionado por señales táctiles de una mano diestra. El objetivo es modelar la dinámica de interacción mano-objeto para investigación en robótica y manipulación diestra.

El repositorio contiene los pesos del paso 4.000 de cada variante (unos 10,3 GB por modelo, 43,5 GB en total), junto con un codificador táctil compartido, parámetros de normalización, embeddings de texto, logs de entrenamiento y datasets de vídeo generado para evaluación formal. La variante C introduce una tokenización por dedo que vincula cada grupo de tokens con la instrucción táctil correspondiente a ese dedo, lo que permite condicionamiento táctil granular.

Es relevante ahora porque la generación de vídeo condicionada por tacto para manipulación sigue siendo un área emergente, y este repositorio publica protocolos de evaluación (incluidas puntuaciones y un experimento de evaluación ciega humana sobre si el contacto es inferible solo de la imagen). Sin embargo, el proyecto se presenta como trabajo interno privado, sin licencia de pesos definida, y los datos de entrenamiento son no comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión de vídeo (derivada de Wan2.2-TI2V-5B), ajustada a acciones y con condicionamiento táctil en las variantes B y C |
| Parámetros totales | Base Wan2.2-TI2V: 5.000 millones (5B); parámetros del codificador táctil no disponibles |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se distribuyen pesos en `weights_4000.pt` de precisión original) |
| Idiomas soportados | No disponible |
| Licencia | "other" (licencia de los pesos sin determinar; datos de entrenamiento SharpaDex-v1.0 con CC BY-NC 4.0) |
| Formato de pesos | `.pt` (PyTorch) |
| Resolución y tasa | 480×480 a 15 fps |
| Pasos de entrenamiento | 4.000 (cada variante entrenada una sola vez) |

## Arquitectura y entrenamiento

Los tres modelos parten de Wan2.2-TI2V-5B, un transformer de difusión para generación de vídeo texto-imagen-a-vídeo con 5.000 millones de parámetros. Sobre esa base se realiza un ajuste específico para condicionar la generación por acciones y, en su caso, por lecturas táctiles. La variante A se ajusta solo a acciones sin señal táctil; la variante B añade condicionamiento táctil a nivel global de mano; y la variante C tokeniza cada dedo por separado, vinculando cada grupo de tokens con la instrucción táctil de ese dedo concreto. El componente táctil se procesa mediante un codificador específico (`tactile_encoder.pt`) y parámetros de normalización (`stats.pt`), acompañados de embeddings de texto (`text_emb.pt`) y una variante para RoCo (`text_emb_roco.pt`).

El entrenamiento se limita a 4.000 pasos en cada variante, a 480×480 y 15 fps, sin iteraciones adicionales según el autor. No se detalla la composición del dataset, el número de tokens/imágenes de entrenamiento, ni si se emplearon técnicas de alineación como RLHF o DPO. Los datos de entrenamiento, SharpaDex-v1.0, están bajo licencia CC BY-NC 4.0, lo que restringe su uso comercial. El repositorio incluye además pesos intermedios de los pasos 1.000 a 3.000 fuera del presente directorio y un `last.pt` para reanudación, lo que indica un flujo de entrenamiento incremental.

## Capacidades

- Generación de vídeo condicionada por acción (variante A) sin entrada táctil.
- Generación de vídeo condicionada por acción y tacto global (variante B).
- Generación de vídeo con condicionamiento táctil granular por dedo (variante C, tokenización por dedo vinculada a instrucciones).
- Predicción de lecturas táctiles asociadas a las secuencias generadas (los datasets de evaluación incluyen vídeo y predicción táctil).
- Síntesis de dinámica de interacción mano-objeto a 480×480 y 15 fps.
- Evaluación ciega de "contacto inferible desde la imagen" (experimento `c1_2026-12-27`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en world models de manipulación: simular secuencias de vídeo condicionadas por acciones para estudiar la dinámica mano-objeto sin coste de hardware físico.
- Aumento de datos para aprendizaje por imitación: generar trayectorias de vídeo y predicciones táctiles para ampliar datasets de robótica diestra con SharpaDex.
- Estudio de representaciones táctiles por dedo: usar la variante C para analizar cómo el condicionamiento táctil granular afecta a la coherencia del contacto generado.
- Evaluación cualitativa y humana: aprovechar el experimento `c1_2026-12-27` y `key.json` para protocolos de evaluación ciega sobre inferibilidad de contacto.
- Comparativa de condiciones de entrenamiento: confrontar A, B y C sobre los mismos clips y puntuaciones para aislar el efecto del tacto y de la tokenización por dedo.
- Validación de modelos de percepción táctil: usar los vídeos y predicciones táctiles del conjunto de evaluación formal como banco de prueba para modelos de estimación de contacto.
- Reproducibilidad de experimentos de difusión: reutilizar `config.json`, logs y sumas SHA256 para verificar resultados de generación y tolerancia a condiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio ofrece puntuaciones propio-modelo y evaluaciones humanas ciegas (archivo `key.json`), pero no se detallan valores numéricos en la información proporcionada; por tanto, no se reportan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con pesos de unos 10,3 GB en `.pt` por modelo, la carga requiere al menos esos 10,3 GB más buffers del codificador táctil y déficit de activaciones de difusión de vídeo.
- GPU recomendadas: no disponibles en la información; por tamaño de base (5B) y generación de vídeo a 480×480 y 15 fps, son razonables A100/H100 para inferencia cómoda, aunque no está confirmado por el autor.
- Cabe en GPU de consumo: no disponible; los 10,3 GB de pesos podrían caber en una RTX 4090 (24 GB) si la memoria de activaciones lo permite, pero no se especifica.
- Opciones de despliegue: no se listan herramientas oficiales (vLLM, llama.cpp, Ollama, TGI); al ser difusión de vídeo en PyTorch, requiere pipeline propio. El repositorio indica un repositorio de código privado para reproducción.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenTacWM-Private A/B/C | Base 5B (Wan2.2-TI2V) | No disponible | Difusión de vídeo condicionada por acción/tacto | "other" sin determinar; datos CC BY-NC 4.0 | Repo privado, 43,5 GB |
| Wan2.2-TI2V-5B | 5B | No disponible | Texto-imagen-a-vídeo | Según el proveedor (no disponible) | Público (base) |
| Otros world models de manipulación | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia de los pesos sin definir ("other"): el propio autor indica que la licencia del proyecto aún no está determinada, lo que impide asumir uso comercial.
- Datos de entrenamiento SharpaDex-v1.0 bajo CC BY-NC 4.0: restricción no comercial que puede extenderse a modelos derivados.
- Repositorio y código privados: no hay acceso público al pipeline completo ni a documentación de inferencia.
- Entrenamiento limitado a 4.000 pasos por variante: posible infraajuste y sesgo hacia las distribuciones de entrenamiento.
- Evaluación mayoritariamente interna con condiciones propias (formal_2026-12-26) y evaluación ciega humana (c1_2026-12-27); no hay benchmarks públicos comparables.
- Riesgo de alucinación visual/táctil en contactos ambiguos, derivado de la generación por difusión.
- Idioma, sesgos y cobertura multilingüe no documentados.
- Repositorio creado y actualizado en diciembre de 2026, sin descargas ni likes: material en fase temprana y sin validación de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/gulucaptain/OpenTacWM-Private
- Código y reportes (privado, añadido por el autor): https://github.com/gulucaptain/OpenTacWM-Private
- Datos de evaluación y experimentos: `data/formal_2026-12-26/`, `data/c1_2026-12-27/` dentro del repositorio.
