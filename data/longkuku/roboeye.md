# longkuku/RoboEye

## Resumen

RoboEye es un sistema de visión artificial para robótica desarrollado por el autor longkuku (repositorio `longkuku/RoboEye`), orientado a la tarea de identificación de objetos recogidos por un robot ("picked object identification") dentro de una galería de referencia. El sistema combina tres componentes: un codificador 2D basado en BEiT-3 Base que recupera candidatos de la galería, un clasificador selectivo que decide cuándo conviene reordenar (rerank) esos candidatos, y un emparejador geométrico 3D basado en VGGT-1B que puntúa los candidatos seleccionados. El trabajo está asociado a un artículo aceptado en ICRA 2026 (arXiv:2509.14966).

No se trata de un modelo de lenguaje generativo, sino de un pipeline de recuperación de imágenes y verificación geométrica 3D. Su relevancia radica en abordar un problema práctico en manipulación robótica: confirmar qué objeto concreto ha cogido un robot entre múltiples instancias visualmente parecidas, usando una galería de referencia y señales geométricas 3D. El repositorio ocupa 4,8 GB y se distribuye como checkpoints PyTorch (`.pth`) sin licencia declarada en Hugging Face.

La información disponible sobre el modelo es limitada: no se publican en la model card datos de contexto, idiomas, cuantización ni benchmarks numéricos. Esta ficha refleja exclusivamente lo que consta en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres componentes: codificador 2D BEiT-3 Base (identificación), clasificador de conciencia de características 3D (selector) y emparejador geométrico VGGT-1B con adaptadores aprendidos (matcher) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoints en precisión original, sin versiones cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la model card; el componente VGGT hereda CC BY-NC 4.0 |
| Formato de pesos | `.pth` (PyTorch, diccionario `model`, legible con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

RoboEye es un sistema modular de tres etapas. La primera etapa es un codificador de identificación 2D basado en BEiT-3 Base de Microsoft, afinado durante 199 épocas (`identification.pth`). La segunda etapa es un clasificador de "conciencia de características 3D" entrenado 499 épocas (`selector.pth`) que decide cuándo reordenar los candidatos recuperados. La tercera etapa es un emparejador geométrico 3D construido sobre los pesos originales de VGGT-1B de Meta AI, con adaptadores aprendidos y 29 épocas de entrenamiento (`matcher.pth`).

Los checkpoints se serializaron conservando la precisión original de los tensores y el autor indica que se compararon byte a byte con los checkpoints archivados tras la serialización. No se publican en la model card detalles sobre el número de tokens, composición del dataset de entrenamiento, uso de RLHF/DPO ni innovaciones de decodificación. El entrenamiento se apoya en el dataset ARMBench (imágenes de picking y referencia de Amazon) y en el repositorio de datos asociado `longkuku/ARMBench-RoboLLM-RoboEye`, que aporta índices de identificación de solo-picking y de tres vistas.

## Capacidades

- Recuperación de imágenes (image retrieval) en una galería de referencia para identificar el objeto recogido por un robot.
- Codificación visual 2D mediante BEiT-3 Base para generar candidatos.
- Reranking selectivo condicionado por un clasificador basado en características 3D.
- Verificación geométrica 3D de candidatos mediante el emparejador basado en VGGT-1B.
- Integración en pipelines de evaluación robótica mediante un script de evaluación con argumentos `--finetune`, `--vggt_path` y `--classifier_path`.
- Soporte de dos protocolos de identificación: solo-picking y tres vistas.
- No dispone de capacidades de generación de texto, tool calling, agentes, visión generativa ni audio.

## Casos de uso

- Identificación de objeto recogido en almacén: el pipeline recupera candidatos de una galería y confirma cuál ha cogido el robot, útil para inventario automatizado y verificación de picking en logística.
- Control de calidad en manipulación robótica: tras una operación de agarre, el sistema verifica geométricamente que el objeto coincide con el esperado, reduciendo errores en líneas de ensamblaje.
- Reordenación selectiva en entornos con objetos visualmente similares: el selector decide cuándo aplicar el emparejador 3D, ahorrando cómputo en casos fáciles y activándolo en casos ambiguos.
- Evaluación de investigación en robótica: sirve como baseline reproducible para experimentos de identificación de objetos sobre ARMBench, con checkpoints y protocolos publicados.
- Integración en sistemas de percepción de robots móviles: el codificador 2D y el matcher 3D pueden emplearse como módulo de verificación dentro de arquitecturas mayores de manipulación.
- Benchmarking de recuperación geométrica: el emparejador basado en VGGT-1B puede evaluarse de forma aislada para medir la contribución de la señal 3D frente a la 2D en tareas de identificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio pesa 4,8 GB, lo que da una cota inferior orientativa del peso de los tres checkpoints.
- GPU recomendadas: no disponible. El pipeline combina BEiT-3 Base (codificador 2D) y VGGT-1B (matcher 3D), por lo que se requiere una GPU con memoria suficiente para ambos componentes.
- ¿Cabe en GPU de consumo? no disponible; depende del tamaño efectivo de VGGT-1B y de la memoria necesaria para el matcher 3D.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `weights_only=True`) y el script de evaluación oficial del repositorio de GitHub. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboEye | Pipeline retrieval 2D + matcher 3D | no disponible | no aplica | no disponible (VGGT: CC BY-NC 4.0) | Hugging Face + GitHub |
| BEiT-3 Base (componente) | Codificador visión-lenguaje | no disponible en la información | no aplica | no disponible en la información | GitHub Microsoft |
| VGGT-1B (componente) | Matcher geométrico 3D | 1B (según nombre) | no aplica | CC BY-NC 4.0 | Hugging Face (facebook/VGGT-1B) |

No se dispone de datos de rendimiento comparativo entre RoboEye y alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La licencia del conjunto del modelo no está declarada en la model card; el componente VGGT hereda CC BY-NC 4.0, lo que restringe el uso comercial del matcher adaptado.
- El uso comercial del pipeline completo queda condicionado por la licencia del componente VGGT (no comercial) y por la licencia no especificada del resto.
- No se documentan sesgos conocidos, pero al entrenarse sobre ARMBench (imágenes de almacén de Amazon) el dominio está acotado a escenarios de picking logístico.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos en la recuperación y en la verificación geométrica.
- No se especifican idiomas ni capacidades multilingües; el sistema no procesa texto.
- Los checkpoints se distribuyen en precisión original sin versiones cuantizadas, lo que limita el despliegue en hardware con poca memoria.
- No se publican métricas de rendimiento, latencia ni requisitos de hardware, lo que dificulta la evaluación previa a producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/longkuku/RoboEye
- Paper (ICRA 2026, arXiv): https://arxiv.org/abs/2509.14966
- Implementación oficial (GitHub): https://github.com/longkukuhi/RoboEye
- Dataset de splits: https://huggingface.co/datasets/longkuku/ARMBench-RoboLLM-RoboEye
- Amazon ARMBench: https://www.armbench.com/identification.html
- BEiT-3 (Microsoft): https://github.com/microsoft/unilm/tree/master/beit3
- VGGT-1B (Meta AI): https://huggingface.co/facebook/VGGT-1B
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
