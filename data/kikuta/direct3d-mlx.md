# kikuta/Direct3D-mlx

## Resumen

Direct3D-mlx es un artefacto experimental de pesos publicado por el usuario kikuta sobre el modelo Direct3D-V3-1.1 de wushuang98. No se trata de un modelo completo ni de un LoRA, sino de seis tensores de reemplazo entrenados (153 parámetros en total, 137 modificados tras el redondeo a BF16) que actúan como parche sobre la etapa final de decodificación de un pipeline de reconstrucción 3D basado en campos de distancia con signo (SDF). El repositorio solo contiene el overlay entrenado, métricas sintéticas agregadas y los scripts de entrenamiento originales; no incluye pesos del modelo base ni del codificador.

El modelo base Direct3D-V3-1.1 es un sistema de generación de mallas 3D a partir de imágenes que emplea DINOv3 ViT-H/16+ de Meta como codificador visual (bajo licencia separada) y un decodificador por etapas que produce SDF y extrae geometría mediante marching cubes. Este overlay concreto se ha entrenado sobre formas CSG sintéticas (unión de esferas y geometrías cóncavas) y su objetivo declarado es mejorar marginalmente la precisión de la superficie generada en el último paso de muestreo.

La relevancia de esta ficha es acotada: se trata de un experimento reproducible con métricas honestas y alcance limitado, no de una actualización de calidad geométrica consolidada. El propio autor advierte que no debe interpretarse como una mejora de producción, no hay compatibilidad con las etapas 1024/1536 y el runtime Swift completo aún no se ha publicado. Es útil para investigadores que quieran reproducir el experimento o entender cómo un ajuste mínimo de capas finales afecta a la extracción de mallas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Overlay de 6 tensores sobre la etapa final de decodificación de Direct3D-V3-1.1 (pipeline de difusión/SDF con codificador DINOv3 ViT-H/16+) |
| Parametros totales | 153 parámetros en el overlay (137 modificados tras BF16); el modelo base no se distribuye |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | BF16 (entrenamiento e inferencia reportada); float32 para el cálculo de la corrección acotada |
| Idiomas soportados | No disponible (modelo de visión 3D, no lingüístico) |
| Licencia | MIT (con aviso de que DINOv3 tiene licencia y términos de acceso propios) |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El overlay se aplica sobre un backbone preentrenado congelado. La arquitectura subyacente es un pipeline de generación 3D por etapas que combina un codificador visual DINOv3 ViT-H/16+ con un decodificador que predice campos SDF y extrae mallas mediante marching cubes disperso. El ajuste consiste en seis tensores de reemplazo en la cola de decodificación de 512 etapas, cargados por nombre exacto en el último paso de muestreo (CFG 1), sin modificar el resto del modelo.

El entrenamiento utilizó formas procedurales originales de unión de esferas y CSG cóncava (3 de entrenamiento, 1 de validación, 1 de test independiente), con 3.566.336 filas de características muestreadas, optimizador MLX Adam, 400 lotes de 16.384 y tasa de aprendizaje 0,0005. La función de pérdida combina regresión TSDF ponderada, un margen de signo cerca de la superficie y regularización hacia los parámetros base. La selección de checkpoint se hizo por validación, dejando el test independiente fuera de la selección. No se usaron activos de personajes privados ni mallas externas. La innovación técnica es mínima por diseño: ajuste directo de capas pequeñas (no LoRA, aunque inspirado en LoRA, DiffFit y Flow Matching) y una corrección acotada posterior que mezcla los dos campos SDF finales con un 25% de corrección limitada al 10% de la distancia a cero y al isovalor de extracción (0,1).

## Capacidades

- Generación de mallas 3D a partir de imágenes, heredada del modelo base Direct3D-V3-1.1 (no del overlay).
- Refinamiento marginal del SDF en el último paso de muestreo sobre formas sintéticas cóncavas y uniones de esferas.
- Corrección acotada reproducible que preserva los índices de marching cubes y el recuento de vértices del baseline.
- Compatibilidad exclusiva con implementaciones de inferencia de 512 etapas; no soporta 1024/1536.
- No incluye capacidades de texto, código, matemáticas, tool calling, agentes ni multilingüismo.
- No es un modelo de propósito general: no hay pipeline declarado ni demo pública.

## Casos de uso

- Reproducción de experimentos de ajuste fino de capas finales: investigadores pueden cargar los seis tensores por nombre exacto sobre el checkpoint base en la revisión indicada y comparar métricas SDF antes y después, usando los scripts incluidos.
- Estudio de estabilidad de marching cubes: el overlay permite verificar que los índices y recuentos de vértices permanecen idénticos al baseline, útil para analizar sensibilidad de la extracción geométrica a perturbaciones mínimas del SDF.
- Evaluación de correcciones acotadas en campos SDF: el snippet de corrección con clip al 10% sirve como referencia para diseñar esquemas de mezcla que no alteren la clasificación en cero y en el isovalor.
- Docencia y divulgación sobre ajuste paramétrico mínimo: con 153 parámetros y métricas transparentes, es un caso didáctico de cómo un cambio ínfimo afecta a RMSE y a errores de signo cerca de la superficie.
- Validación de pipelines MLX en Apple Silicon: el experimento se ejecutó en un M1 Max con BF16, por lo que sirve para probar flujos de inferencia MLX en hardware de Apple.
- Investigación sobre generalización de parches 3D: el autor declara explícitamente que no hay claim de generalización, lo que permite usarlo como caso negativo controlado en estudios sobre sobreajuste a formas sintéticas.

## Benchmarks y rendimiento

Resultados reportados por el autor en test independiente con teacher forcing y en inferencia completa de 15 pasos sobre la forma cóncava independiente (semilla 2028, M1 Max, 19.084 parches, BF16, reemplazo solo en el paso final):

| Metrica | Base | Paso final | Final acotado |
|---|---:|---:|---:|
| SDF RMSE (teacher-forced) | 0,037526 | 0,034236 | No disponible |
| Error de signo cerca de superficie | 3,8893% | 3,8212% | No disponible |
| SDF RMSE (inferencia 15 pasos) | 1,026504 | 1,021794 | 1,025313 |
| Aristas de frontera | 2667 | 2725 | 2667 |
| Componentes | 74 | 64 | 74 |
| Caras/aristas degeneradas o no manifold | 0 / 0 | 0 / 0 | 0 / 0 |
| Distancia media generado-a-objetivo / extensión | 0,006188 | 0,006199 | 0,006189 |

El desplazamiento máximo de vértices fue del 0,0103% de la extensión. El autor subraya que estas métricas no miden la calidad de generación libre y que el resultado acotado mejora ligeramente el RMSE del SDF pero empeora ligeramente las distancias muestreadas a la superficie.

## Requisitos de hardware

- El experimento se ejecutó en un Apple M1 Max con BF16 y 19.084 parches, por lo que hardware Apple Silicon con memoria unificada es suficiente para reproducir el caso reportado.
- El modelo base Direct3D-V3-1.1 no se distribuye en este repositorio; sus requisitos de VRAM no están disponibles en la información proporcionada.
- El overlay en sí ocupa 0,0 GB (153 parámetros), por lo que su carga no añade requisitos de memoria apreciables.
- Opciones de despliegue: framework MLX y scripts de entrenamiento incluidos; se requiere una implementación compatible de inferencia de 512 etapas. El runtime Swift completo está en desarrollo en un repositorio privado y no se ha publicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Direct3D-mlx (este) | 153 (overlay) | No aplica | Ajuste de cola de decodificación SDF | MIT | Pesos del overlay en HF; base en repo separado |
| Direct3D-V3-1.1 | No disponible | No aplica | Generación 3D completa con DINOv3 | MIT | Hugging Face |
| DINOv3 ViT-H/16+ | No disponible | No aplica | Codificador visual | Licencia propia de Meta | Acceso separado |

No se dispone de datos de benchmarks comparativos con otras alternativas de reconstrucción 3D en la información proporcionada, por lo que la comparación cuantitativa con modelos de la misma categoría no está disponible.

## Limitaciones y advertencias

- No es un modelo completo ni un LoRA: solo contiene seis tensores de reemplazo; requiere el checkpoint base en la revisión exacta `3df0baaf29128ec512e878e4d630489aec72a85d`.
- No incluye pesos del codificador ni del modelo base; DINOv3 tiene licencia y términos de acceso propios que deben respetarse por separado.
- El autor declara explícitamente que no hay claim de generalización, ni preparación para producción de personajes, ni compatibilidad con 1024/1536.
- El reemplazo en todos los pasos no está recomendado; el overlay solo debe aplicarse en el paso final (CFG 1).
- La corrección acotada no garantiza ausencia de auto-intersecciones ni precisión anatómica.
- Las métricas provienen de formas sintéticas (3 de entrenamiento, 1 de validación, 1 de test); no hay validación con mallas reales o activos externos.
- El runtime Swift completo no está publicado; la implementación pública disponible es parcial.
- Riesgo de sobreajuste a las formas CSG de entrenamiento y de degradación en geometrías fuera de distribución.
- No hay información sobre sesgos, alucinación o comportamiento multilingüe porque no es un modelo lingüístico.

## Enlaces

- Hugging Face: https://huggingface.co/kikuta/Direct3D-mlx
- Modelo base en Hugging Face: https://huggingface.co/wushuang98/Direct3D-V3-1.1
- Repositorio Direct3D-V3: https://github.com/DreamTechAI/Direct3D-V3
- DINOv3 de Meta: no disponible en la información proporcionada (dependencia con licencia separada)
