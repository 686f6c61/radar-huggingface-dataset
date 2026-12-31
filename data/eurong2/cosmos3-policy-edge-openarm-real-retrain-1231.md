# Eurong2/cosmos3-policy-edge-openarm-real-retrain-1231

## Resumen

Repositorio de ajuste fino (fine-tune) del modelo de política robótica Cosmos 3 (variante Edge), adaptado para el robot bimanual OpenArm. Lo publica el usuario Eurong2 y contiene cuatro variantes de fine-tune entrenadas sobre 18 rollouts reales de robot grabados el 29 de diciembre de 2026, todos ellos intentos fallidos y sin instrucción asociada. El repositorio pesa 82,1 GB e incluye pesos completos (base y LoRA en formato PyTorch distributed checkpoint), configuración de entrenamiento e índice de episodios con la normalización de juntas.

El problema que aborda es el ajuste de una política de visión-lenguaje-acción entrenada previamente en simulación para reducir la brecha sim-to-real en manipulación robótica. Cada una de las cuatro variantes parte de un modelo propio entrenado solo en simulación (60k pasos) y añade los 18 rollouts reales, mezclando en la ventana de entrenamiento aproximadamente la mitad de datos de simulación y la mitad de rollouts reales. La salida es un chunk de 32 pasos de acción a 20 Hz con comandos de 28 dimensiones de junta.

Es relevante ahora porque documenta de forma explícita un protocolo de reentrenamiento con datos reales escasos y de baja calidad (solo fallos) para modelos de política robótica, que en este momento es un cuello de botella típico al aplicar políticas generativas aprendidas en simulación sobre hardware real. Cabe destacar que el autor indica que ninguna de las cuatro variantes se ha ejecutado todavía en el robot ni en simulación, por lo que se trata de materiales de investigación sin validación empírica publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política robótica basada en Cosmos 3 (Edge), con adaptación LoRA sobre tokens de acción y, según variante, sobre tokens RGB; la arquitectura base exacta (transformer/MoE/hybrid) no está detallada en la información disponible |
| Parametros totales | No disponible (el repo pesa 82,1 GB, sin desglose por parámetro) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch distributed checkpoint, sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible (modelo orientado a acción robótica; las instrucciones en lenguaje natural no se usan en estos rollouts, que se entrenan sin instrucción) |
| Licencia | No disponible |
| Formato de pesos | PyTorch distributed checkpoint (base + LoRA) |
| Acción | 28-D joint commands, chunk de 32 pasos a 20 Hz |
| Variantes | 4 (render+current rgb / rgb only) x (rgb dropout / IDM) |
| Pasos de entrenamiento | 1.000 o 10.000 según variante |

## Arquitectura y entrenamiento

Los modelos son cuatro fine-tunes de Cosmos 3 (Edge) para OpenArm, un robot bimanual con 28 grados de libertad de junta que produce chunk de acción de 32 pasos a 20 Hz. Cada variante arranca de un modelo base propio entrenado solo en simulación con 60.000 pasos (`Eurong2/cosmos3-policy-edge-openarm-render-current-rgb` y `Eurong2/cosmos3-policy-edge-openarm-rgb-only`) y añade 18 rollouts reales recogidos el 29 de diciembre de 2026. Todas las trayectorias reales son intentos fallidos y se entrenan sin instrucción; la ventana de entrenamiento combina la mitad de simulación y la mitad de rollouts.

El procedimiento de ajuste difiere en dos ejes. Por un lado, la entrada visual: las variantes "render + current rgb" usan la renderización de simulación junto con la imagen RGB actual, mientras que las "rgb only" emplean únicamente imagen RGB. Por otro lado, la supervisión: las variantes "IDM" tratan todo el vídeo como ground truth y supervisan la acción, entrenando solo los pesos de los tokens de acción mediante LoRA r64 en atención y MLP más las capas de entrada y salida de acción con learning rate 5e-5; las variantes "rgb dropout" tratan la renderización como ground truth y, como máximo, dan uno de los dos latentes RGB futuros, prediciendo el resto, con LoRA r32 sobre tokens RGB y de acción y learning rate 1e-4 (la variante rgb-only siempre recibe uno de los dos latentes). Las variantes se entrenan 1.000 pasos (rgb dropout) o 10.000 pasos (IDM).

Cada carpeta incluye pesos completos (base + LoRA) y configuración de entrenamiento; no se publica state del optimizador. El repositorio `openarm_index/` aporta el índice de episodios y la normalización de juntas que convierte la salida del modelo en comandos de junta.

## Capacidades

- Generación de comandos de acción robótica multi-paso (chunk de 32 pasos a 20 Hz, 28-D juntas) para el robot bimanual OpenArm.
- Control de política condicionado en observaciones visuales (render de simulación y/o RGB actual según variante).
- Modos de supervisión alternativos: IDM (supervisión directa de acción a partir de vídeo completo) y RGB dropout (predicción de latentes RGB futuros).
- Ejecución como política de imitación/visión-lenguaje-acción entrenada sin instrucción textual en esta fase (rollouts sin instrucción).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso en texto, ni multilingüismo.
- No se documentan capacidades de visión general, audio, ni modo thinking en la información disponible; el uso del módulo RGB es específico del entorno de robot.

## Casos de uso

- Investigación sim-to-real en robots bimanuales: usar las cuatro variantes como punto de partida en experimentos controlados que comparen el efecto de la entrada visual (render + RGB frente a RGB solo) y de la estrategia de supervisión (IDM frente a RGB dropout) en la brecha entre simulación y realidad.
- Aprendizaje a partir de demostraciones fallidas: el repositorio demuestra un protocolo de reentrenamiento con 18 rollouts reales de intentos fallidos y sin instrucción, útil como referencia metodológica para grupos que no pueden recoger demostraciones expertas limpias.
- Ajuste eficiente mediante LoRA: sirve como ejemplo reproducible de adaptación de una política Cosmos 3 (Edge) con LoRA r32/r64, learning rates entre 5e-5 y 1e-4 y configuraciones publicadas, aplicable a otros robots o entornos con hardware limitado.
- Benchmark de protocolos de fusión sim-rollout: las variantes permiten evaluar empíricamente si mezclar 50 % de datos simulados y 50 % de rollouts reales mejora o degrada la política base, una vez se ejecute en robot o simulador.
- Base para pipelines de entrenamiento en clúster: el formato PyTorch distributed checkpoint con configuración y normalización de juntas en `openarm_index/` encaja en flujos de entrenamiento tipo Slurm que reanuden o bifurquen fine-tunes.
- Análisis de predicción de acciones antes de despliegue: al no haberse ejecutado las políticas, su uso inmediato es la inspección offline de las predicciones de acción frente a las juntas del robot, para decidir qué variante promocionar a pruebas en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que ninguna de las cuatro variantes ha sido ejecutada en el robot ni en simulación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repo ocupa 82,1 GB con pesos base + LoRA y checkpoint distribuido; sin desglose de parámetros no se puede estimar la huella en VRAM).
- GPU recomendadas: no disponibles; no se especifica en la model card.
- Cabe en consumer GPU: no disponible; la ausencia de cuantizaciones publicadas y el tamaño del repo sugieren que el despliegue directamente sobre GPU de consumo no está validado.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama o TGI no se citan); el formato PyTorch distributed checkpoint apunta a carga con PyTorch y proceso paralelo distribuido.
- Latencia y throughput: no disponibles; no se publican mediciones.
- Descarga: el propio repositorio indica el comando `hf download Eurong2/cosmos3-policy-edge-openarm-real-retrain-1231 --include "slurm/c3edge_s1229_renderrgbcur_rgbdrop_b32_1k/*" "openarm_index/*" --local-dir .` para traer una variante concreta y el índice.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables en la misma categoría (políticas robóticas para bimanual OpenArm ajustadas con rollouts reales escasos).

## Limitaciones y advertencias

- Ninguna de las cuatro variantes ha sido ejecutada en robot real ni en simulación: las acciones predichas deben inspeccionarse antes de mover el robot, tal y como advierte el autor.
- Entrenado exclusivamente con 18 rollouts reales, todos ellos intentos fallidos y sin instrucción; el sesgo hacia modos de fallo es relevante y no se ha medido el efecto de esta distribución.
- Mezcla 50 % simulación / 50 % rollouts; no hay resultados que cuantifiquen si el ajuste real mejora la política base o la degrada.
- Licencia no disponible: no puede asumirse uso comercial ni redistribución sin verificar con el autor (Eurong2).
- Idiomas no disponibles; no se documenta soporte multilingüe ni de texto, y el entrenamiento se realiza sin instrucciones.
- Riesgo de alucinación/acciones erróneas no evaluado; no hay métricas de éxito, ni benchmark ni comparativa.
- Repositorio de 82,1 GB con checkpoints distribuidos: la infraestructura de almacenamiento y de carga debe preverse antes de la descarga.
- No se publican cuantizaciones ni opciones de despliegue optimizadas, por lo que no hay evidencia de viabilidad sobre GPU de consumo.
- No se incluye el estado del optimizador; reanudación exacta del entrenamiento no está soportada por los artefactos publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Eurong2/cosmos3-policy-edge-openarm-real-retrain-1231
- Modelo base render + current rgb: https://huggingface.co/Eurong2/cosmos3-policy-edge-openarm-render-current-rgb
- Modelo base rgb-only: https://huggingface.co/Eurong2/cosmos3-policy-edge-openarm-rgb-only
- Repositorio de perfiles del autor: https://huggingface.co/Eurong2
