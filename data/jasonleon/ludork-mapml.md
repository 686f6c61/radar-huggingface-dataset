# JasonLeon/Ludork-MapML

## Resumen

Ludork-MapML es un conjunto de cuatro checkpoints de PyTorch desarrollados por el usuario JasonLeon para la generación procedural de mapas de tipo *Magic Tower* (tilemaps de rejilla con muros, ítems, llaves y puertas). La versión `v0.1.2` migra los cuatro pesos a una arquitectura denominada `HybridMapModel` (`hybrid_v2`) de aproximadamente 4,34 millones de parámetros, que combina convoluciones residuales locales de 3×3, self-attention 2D con sesgo relativo, bloques feed-forward SwiGLU y condicionamiento AdaLN-Zero.

El modelo se organiza en dos grupos (`regular` y `bigmap`) y dos tamaños de rejilla (11 y 13), lo que da cuatro checkpoints: `regular_11`, `regular_13`, `bigmap_11` y `bigmap_13`. Los modelos `regular` usan las escaleras como anclas de generación, mientras que los `bigmap` emplean portales en los bordes. Es relevante para desarrolladores de juegos y generadores de contenido procedural que necesiten layouts de nivel condicionados por características de estilo y tipo de mapa, aunque se trata de un lanzamiento de solo pesos, sin pipeline ni corpus de entrenamiento incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HybridMapModel (`hybrid_v2`): convoluciones residuales 3×3 + self-attention 2D con sesgo relativo + SwiGLU + AdaLN-Zero |
| Parametros totales | ~4,34 M por checkpoint (cuatro checkpoints) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoints de PyTorch (`.pt` con state dict, configuración de red, estadísticas de estilo y métricas de selección) |

Otros datos del repositorio: tamaño del repo 0,1 GB; creado el 2026-12-23 y actualizado el 2026-12-25; 0 descargas y 0 likes; tags `pytorch`, `procedural-generation`, `game-development`, `tilemap`; región `us`.

## Arquitectura y entrenamiento

La arquitectura `hybrid_v2` procesa rejillas de mapa combinando atención local (convoluciones residuales de 3×3) con atención global sobre la rejilla 2D mediante sesgo relativo, bloques feed-forward SwiGLU y modulación mediante AdaLN-Zero condicionada por las entradas de control. El modelo recibe ocho condiciones de layout y 18 características de estilo, según la implementación de MapML `v0.1.2`.

Los cuatro checkpoints se inicializaron de una fase compartida de preentrenamiento unificado sobre los cuatro grupos de mapas y luego se ajustaron por grupo con EMA, decodificación de contenido alternando paridad y reconciliación de llaves-puertas (key-door reconciliation) para evitar apilamiento de actores en pasillos y llaves sobrantes o huérfanas. El pipeline de entrenamiento filtró 672 proyectos H5 y 350 proyectos RPG Maker XP/VX, obteniendo 10.986 plantas limpias en total; se eliminaron plantas sin pickups confirmados y se cribaron casos de aglomeración, muros de monstruos en pasillos y espacio vacío. Los mapas finales usaron estadísticas de layout de 113 plantas elegibles de `H5-Mota_Anti_Drug` con escalado calibrado de pickups (`--item-scale 0.80`) y densidad de muro adaptada de 13×13 por grupo. Los grids de entrenamiento y validación por checkpoint son los siguientes:

| Checkpoint | Grids de entrenamiento | Grids de validación | Época seleccionada |
|---|---:|---:|---:|
| `regular_11` | 3.487 | 385 | 40 |
| `regular_13` | 3.385 | 353 | 95 |
| `bigmap_11` | 123 | 3 | 20 |
| `bigmap_13` | 2.749 | 275 | 95 |

## Capacidades

- Generación procedural de layouts de plantas para juegos tipo *Magic Tower* en rejillas de 11×11 y 13×13.
- Condicionamiento por ocho condiciones de layout y 18 características de estilo.
- Generación de contenido específico del género: muros, ítems/pickups, llaves, puertas y actores (escaleras o portales según el grupo).
- Reconciliación llave-puerta para reducir la aparición de llaves sobrantes u huérfanas.
- Decodificación alternando paridad para evitar apilamiento de actores en pasillos.
- Ejecución en CPU y GPU (probado en Windows CUDA con Python 3.12 y PyTorch 2.11).
- Inferencia desde un `state_dict` estándar de PyTorch mediante `build_model` y `load_state_dict`.

## Casos de uso

- **Generación de niveles en juegos tipo *Magic Tower*:** usar el checkpoint adecuado según el tamaño de rejilla (11 o 13) y el tipo de mapa (`regular` con escaleras o `bigmap` con portales) para producir plantas jugables en tiempo de diseño.
- **Integración en pipelines de contenido procedural:** el modelo expone una función `build_model(state["network"])` que devuelve un `nn.Module` en modo `eval`, lo que permite incorporar la generación dentro de un pipeline de Python o PyTorch sin dependencias de servicio externo.
- **Relleno rápido de prototipos de mapas:** con ~4,34 M de parámetros, la inferencia puede ejecutarse en CPU, adecuada para scripts de diseño y herramientas internas en equipos sin GPU.
- **Generación condicionada por estilo y layout:** las ocho condiciones de layout y 18 características de estilo permiten ajustar el resultado a distintos perfiles de nivel sin reentrenar el modelo.
- **Aumento de datos para entrenar otros modelos de mapas:** los checkpoints pueden generar layouts sintéticos adicionales sobre dominios de rejilla 11 y 13.
- **Validación e investigación sobre reconciliación llave-puerta:** el mecanismo de reconciliación key-door y la alternancia de paridad son técnicas reutilizables para otros generadores de tilemaps con dependencias lógicas.
- **Evaluación de juegos generados:** descargar los pesos, comprobar su integridad con `SHA256SUMS` y renderizar con un proyecto H5 compatible y datos de enemigos y jugador de referencia (fuera de este release) para revisar conectividad y ubicación de ítems.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos cuantitativos reportados son los grids de entrenamiento y validación y la época seleccionada por checkpoint (ver sección de arquitectura y entrenamiento).

## Requisitos de hardware

- **VRAM estimada:** no disponible explícitamente. Con ~4,34 M de parámetros en precisión completa (32 bits) el peso ocupa del orden de decenas de MB; se recomienda ejecutar en CPU por simplicidad.
- **GPU recomendadas:** cualquier GPU con soporte PyTorch; el autor indica pruebas en Windows CUDA, sin modelos concretos.
- **GPU de consumo:** compatible con cualquier GPU de consumo relativamente antigua o reciente con CUDA compatibles con PyTorch 2.11, y ejecutable en CPU.
- **Opciones de despliegue:** PyTorch nativo (requiere el código MapML `v0.1.2`), CPU y CUDA. No se han documentado exportaciones a ONNX, vLLM, llama.cpp ni Ollama.
- **Latencia y throughput:** no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de generación procedural de tilemaps.

## Limitaciones y advertencias

- Es un lanzamiento de **solo pesos**: se necesita el código MapML `v0.1.2` para instanciar el modelo y el pipeline de generación completo, que además lee los manifiestos de split y los grids codificados de cada grupo.
- El renderizado requiere un proyecto H5 compatible y datos de referencia de enemigos y jugador que no están incluidos en el repositorio.
- El corpus de entrenamiento no está publicado en este release.
- El modelo **no simula combate acumulativo** ni demuestra que una planta sea completable; hay que comprobar manualmente conectividad, colocación de ítems y jugabilidad real antes de usar los resultados en producción.
- El checkpoint `bigmap_11` se entrenó con muy pocas gridas (123) y solo 3 de validación, por lo que su generalización es dudosa.
- Riesgo de sesgo hacia la distribución de los 113 planos de `H5-Mota_Anti_Drug` usados como base estadística; pueden aparecer patrones repetidos o poco diversos.
- Licencia no especificada en la información disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas no aplicables (modelo de generación de mapas, no de texto natural).
- Riesgo de alucinación en el sentido de generar layouts con problemas de conectividad, ítems inalcanzables o llaves huérfanas a pesar de la reconciliación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JasonLeon/Ludork-MapML
- Archivo de checksums: https://huggingface.co/JasonLeon/Ludork-MapML/blob/main/SHA256SUMS
- Checkpoints referidos en la model card (rutas relativas al repo): `Runs/regular_11/best.pt`, `Runs/regular_13/best.pt`, `Runs/bigmap_11/best.pt`, `Runs/bigmap_13/best.pt`
- Código MapML: no se proporciona URL en la información disponible.
