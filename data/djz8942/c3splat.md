# djz8942/C3Splat

## Resumen

C³Splat (Causal Cross-View Compression for Feed-Forward 3D Gaussian Splatting) es un modelo de visión por computador desarrollado por Jiazhen Dong y Lei Liu (LeiLiu-s-Lab) que aborda la síntesis de vistas noveles mediante 3D Gaussian Splatting de forma feed-forward, es decir, sin optimización por escena en tiempo de inferencia. Su propuesta principal es aplicar compresión causal entre vistas (cross-view) para reducir el coste de almacenamiento y transmisión de las representaciones gaussianas generadas a partir de un conjunto de imágenes de entrada.

El repositorio de Hugging Face distribuye únicamente los pesos del modelo en formato PyTorch (checkpoints `.ckpt`), con dos variantes entrenadas sobre conjuntos de datos distintos: DL3DV con 8 vistas de entrada y RE10K con 2 vistas de entrada. El tamaño del repositorio es de 1,7 GB. No se proporcionan datos sobre arquitectura interna, número de parámetros, licencia ni idiomas.

Es relevante ahora porque combina dos líneas activas de investigación: la reconstrucción 3D feed-forward (que evita el coste de optimización por escena de 3DGS clásico) y la compresión de representaciones 3D para su almacenamiento y transmisión eficientes. El trabajo está asociado al preprint arXiv:2612.41138 y al repositorio de código en GitHub.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de 3D Gaussian Splatting feed-forward con compresión causal entre vistas; detalles internos no publicados en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en precisión original) |
| Idiomas soportados | no aplica (modelo de visión 3D, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch checkpoint (.ckpt), precisión original |

## Arquitectura y entrenamiento

La información disponible indica que C³Splat es un modelo de 3D Gaussian Splatting feed-forward que incorpora compresión causal entre vistas. El autor describe un entrenamiento en dos etapas (Stage 1 y Stage 2), de las cuales el repositorio aloja los checkpoints de la etapa 2, denominados "jointly finetuned checkpoint". No se detalla en la información proporcionada la arquitectura de red concreta (backbone, número de capas, mecanismo de atención o diseño del compresor), el número de tokens o escenas de entrenamiento, ni si se empleó RLHF/DPO (no aplicable en un modelo de visión).

Se distribuyen dos checkpoints según el conjunto de datos: uno entrenado sobre DL3DV con 8 vistas de entrada y otro sobre RE10K con 2 vistas de entrada. Los pesos contienen los state dictionaries completos del modelo en su precisión original, sin estado de optimizador ni scheduler. El repositorio de GitHub asociado incluye guías de instalación y preparación de datos, scripts para ambas etapas de entrenamiento y scripts de evaluación para C³Splat y CodecSplat.

## Capacidades

- Síntesis de vistas noveles (novel view synthesis) a partir de un conjunto de imágenes de entrada, mediante 3D Gaussian Splatting feed-forward.
- Reconstrucción 3D feed-forward sin optimización por escena en tiempo de inferencia.
- Compresión causal entre vistas de las representaciones gaussianas, orientada a reducir el coste de almacenamiento y transmisión.
- Configuraciones con distinto número de vistas de entrada: 2 vistas (RE10K) y 8 vistas (DL3DV).
- Evaluación reproducible mediante scripts proporcionados (por ejemplo, `scripts/test_dl3dv.sh` con parámetros como `GPU` y `LMB`).
- No dispone de capacidades de lenguaje, tool calling, agentes, visión 2D general ni multilingüismo: es un modelo específico de reconstrucción y renderizado 3D.

## Casos de uso

- Reconstrucción 3D a partir de pocas imágenes: con el checkpoint RE10K (2 vistas de entrada) se puede generar una representación 3D gaussiana de una escena a partir de un par de fotografías, útil para captura rápida con móvil o dron.
- Reconstrucción multi-vista de mayor calidad: el checkpoint DL3DV (8 vistas) permite reconstruir escenas con más cobertura angular, adecuado para pipelines de captura estructurada.
- Transmisión eficiente de escenas 3D: la compresión causal entre vistas reduce el tamaño de las representaciones gaussianas, lo que facilita su envío por red en aplicaciones de realidad aumentada o virtual.
- Almacenamiento de activos 3D: al comprimir las representaciones generadas, el modelo resulta adecuado para archivar escenas reconstruidas con menor coste de disco.
- Renderizado de vistas noveles para video o simulación: dado un conjunto de imágenes, se pueden renderizar viewpoints intermedios sin reentrenar por escena, lo que encaja en pipelines de generación de contenido.
- Investigación en compresión de representaciones 3D: el repositorio incluye scripts de evaluación de C³Splat y CodecSplat, lo que permite reproducir experimentos y comparar puntos de operación (por ejemplo, variando el parámetro `LMB`).
- Integración en pipelines de captura a gran escala: al ser feed-forward, se puede procesar un flujo continuo de conjuntos de imágenes sin el coste de optimización por escena de 3DGS clásico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,7 GB, lo que da una cota inferior del espacio en disco de los pesos, pero no se especifica el consumo de VRAM en inferencia.
- GPU recomendadas: no disponible. Los scripts de evaluación aceptan un parámetro `GPU=0`, lo que indica ejecución sobre una GPU CUDA, pero no se detalla el modelo mínimo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante PyTorch con los scripts del repositorio de GitHub (`scripts/test_dl3dv.sh`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni resultados numéricos frente a alternativas como CodecSplat (mencionado como baseline evaluado en el repositorio) u otros métodos de 3D Gaussian Splatting feed-forward.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia de los pesos, por lo que el uso comercial no puede asumirse sin consultar al autor.
- Modelo card muy escueta: no se documentan arquitectura, parámetros, datos de entrenamiento ni limitaciones conocidas.
- Sin resultados de benchmarks publicados en la información disponible, por lo que no se puede evaluar su rendimiento frente a alternativas.
- Sesgos conocidos: no disponibles (modelo de reconstrucción 3D, no de generación de texto; los sesgos potenciales dependerían de los datasets DL3DV y RE10K).
- Riesgo de artefactos en la reconstrucción: al ser un método feed-forward de 3D Gaussian Splatting, es esperable que aparezcan artefactos en regiones poco observadas o con oclusiones, aunque no se documenta explícitamente en la información disponible.
- Restricciones de contexto o idioma: no aplica (no es un modelo de lenguaje).
- Dependencia de la preparación de datos: la evaluación requiere instalar el código del repositorio de GitHub y preparar el split de test de DL3DV.

## Enlaces

- Hugging Face: https://huggingface.co/djz8942/C3Splat
- Paper (arXiv): https://arxiv.org/abs/2612.41138
- Código (GitHub): https://github.com/LeiLiu-s-Lab/C3Splat
