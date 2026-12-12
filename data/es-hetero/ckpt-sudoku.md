# es-hetero/ckpt-sudoku

## Resumen

`ckpt-sudoku` es un repositorio de checkpoints de ajuste fino mediante estrategias evolutivas (Evolution Strategies, ES) publicado por el usuario es-hetero, con pesos derivados de la familia Qwen3.5 de Alibaba (variantes de 4B y 9B de parametros). No se trata de un modelo nuevo entrenado desde cero, sino de una coleccion de estados de pesos resultantes de 19 ejecuciones de entrenamiento orientadas a la resolucion de sudokus, presumiblemente con distintos niveles de dificultad (k10 y k15) y distintas estrategias de generacion de datos o inicializacion (fixed, fresh, hetero, mirror, mirror-v3).

El interes del artefacto es metodologico: documenta de forma explicita la diferencia entre checkpoints periodicos (`iter<N>.pth`) y el guardado final (`final/pytorch_model.pth`), con una divergencia medida en norma L2 relativa de 0,002 a 0,004 frente a un desplazamiento de 0,008 cada diez iteraciones. Es un detalle poco habitual en repositorios de pesos y relevante para quien vaya a reproducir el entrenamiento o comparar estados.

El repositorio ocupa 749,3 GB, lo que refleja la acumulacion de decenas de state dicts en bf16 sobre modelos de 4B y 9B. La licencia declarada es Apache 2.0 y no se proporciona informacion sobre el pipeline, los idiomas soportados ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5; detalles no disponibles) |
| Parametros totales | 4B o 9B segun la ejecucion (modelos base `Qwen/Qwen3.5-4B` y `Qwen/Qwen3.5-9B`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (state dict de PyTorch en bf16, con nombres de parametros de vLLM: `qkv_proj` y `gate_up_proj` fusionados) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de los modelos base Qwen3.5 en sus variantes de 4B y 9B parametros; el repositorio no aporta informacion adicional sobre capas, atencion o contexto. Lo diferencial es el procedimiento de ajuste: estrategias evolutivas (ES) en lugar de descenso de gradiente supervisado o RLHF/DPO. Segun la model card, el entrenamiento se ejecuto en IBM Blue Vela y alcanzo la iteracion 500 en todas las ejecuciones listadas.

Los pesos se publican como state dicts en bf16 con la nomenclatura de parametros de vLLM (proyecciones QKV y gate/up fusionadas), de modo que son cargables directamente por la ruta de reanudacion del entrenador. Se distinguen dos tipos de artefacto: checkpoints periodicos `iter<N>.pth` y el guardado final `final/pytorch_model.pth`. El autor advierte que no son copias identicos aunque compartan numero de iteracion: el guardado final se escribe unos pasos ES despues del ultimo checkpoint periodico, con una diferencia relativa L2 de 0,002 a 0,004, mientras que diez iteraciones desplazan los pesos 0,008. La recomendacion explicita es tratar `final/` como los pesos canonicos de fin de ejecucion.

Las ejecuciones se organizan en una matriz de dos dificultades (k10 y k15) por cinco variantes de configuracion (fixed, fresh, hetero, mirror, mirror-v3) sobre el modelo de 9B, y una matriz mas reducida sobre el de 4B (sin `hetero` en k10). No se especifica el numero de tokens de entrenamiento, la composicion del dataset de sudokus ni la funcion de recompensa empleada.

## Capacidades

- Generacion de texto y razonamiento sobre la tarea especifica de resolucion de sudokus, heredando las capacidades generales del modelo base Qwen3.5.
- Resolucion de tableros de sudoku en dos regimenes de dificultad etiquetados como k10 y k15.
- Capacidades generales del modelo base (codigo, matematicas, multilingue) potencialmente preservadas o degradadas por el ajuste con ES; no se documenta el grado de olvido catastrofico.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en estrategias evolutivas: el repositorio permite reproducir y comparar trayectorias de optimizacion ES sobre un mismo modelo base, con checkpoints intermedios y finales claramente diferenciados y una metrica de divergencia documentada.
- Estudio de olvido catastrofico: comparar las variantes `fresh` (partiendo del modelo base) frente a `fixed` permite medir cuanto conocimiento general se pierde al especializar en sudokus mediante ES.
- Evaluacion de robustez en tareas de restriccion: los pares k10/k15 y las variantes `mirror` y `mirror-v3` sirven para analizar si el modelo generaliza a transformaciones del tablero (rotaciones, reflexiones) o memoriza plantillas.
- Benchmarking de metodos de ajuste sin gradientes: util como linea base frente a fine-tuning supervisado o RL para tareas de razonamiento con verificacion exacta, dado que el sudoku admite comprobacion automatica de la solucion.
- Analisis de estabilidad del entrenamiento ES: la diferencia L2 relativa entre checkpoint periodico y guardado final (0,002-0,004 frente a 0,008 por diez iteraciones) permite calibrar la frecuencia de guardado necesaria para no perder progreso.
- Reutilizacion de pesos en infraestructura vLLM: al usar la nomenclatura de parametros de vLLM, los checkpoints pueden cargarse en pipelines de inferencia existentes sin conversion de nombres, lo que facilita desplegar variantes y comparar salidas.
- Docencia y divulgacion: conjunto de artefactos con trazabilidad de iteraciones para explicar el ciclo de vida de un entrenamiento y la diferencia entre estados intermedios y finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8 GB para el modelo de 4B y 18 GB para el de 9B, solo pesos; anadir entre un 20 % y un 40 % para cache KV y activaciones segun contexto.
- Cuantizacion a 8 bits: alrededor de 4 GB (4B) y 9 GB (9B); a 4 bits, aproximadamente 2,5 GB y 5,5 GB respectivamente. Los pesos publicados estan en bf16, por lo que habria que cuantizar localmente.
- GPU recomendadas: A100 40/80 GB o H100 para servir el 9B con contexto largo y concurrencia; RTX 4090 (24 GB) suficiente para el 9B en bf16 con contexto moderado o para ambos modelos cuantizados.
- Cabe en GPU de consumo: si, el 4B en bf16 en tarjetas de 12-16 GB y el 9B en tarjetas de 24 GB; ambos en cuantizacion de 4 bits en tarjetas de 8 GB.
- Opciones de despliegue: vLLM es la via natural dada la nomenclatura de parametros fusionados; tambien es posible cargar los state dicts con PyTorch/Hugging Face Transformers tras remapear nombres, o convertir a GGUF para llama.cpp y Ollama.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Almacenamiento: el repositorio completo ocupa 749,3 GB; conviene descargar solo el subdirectorio de la ejecucion de interes mediante descarga selectiva de ficheros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ckpt-sudoku (este repo) | 4B / 9B | no disponible | Checkpoints de ajuste ES para sudoku sobre Qwen3.5 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9B | no disponible | Modelo generalista preentrenado | no disponible en esta ficha | Hugging Face |
| Qwen3.5-4B (base) | 4B | no disponible | Modelo generalista preentrenado | no disponible en esta ficha | Hugging Face |
| Alternativas especializadas en sudoku | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados de rendimiento para establecer una comparacion cuantitativa con otros modelos de la misma categoria.

## Limitaciones y advertencias

- El repositorio no es un modelo listo para uso general: son checkpoints de entrenamiento, sin tokenizer, configuracion ni pipeline declarados, lo que exige reconstruir el entorno a partir del modelo base.
- El ajuste con ES sobre sudokus puede degradar las capacidades generales del modelo base; no se documenta el grado de olvido ni se publican evaluaciones que lo cuantifiquen.
- Riesgo de alucinacion en tareas abiertas: el ajuste esta orientado a una tarea con solucion verificable y no hay evidencia de calibracion fuera de ese dominio.
- La distincion entre `iter<N>.pth` y `final/pytorch_model.pth` es sutil (diferencia L2 relativa de 0,002 a 0,004) pero relevante: usar el checkpoint periodico como si fuera el final introduce un sesgo pequeno pero sistematico en cualquier evaluacion.
- El tamano del repositorio (749,3 GB) hace inviable una descarga completa en la mayoria de entornos; es necesario seleccionar ficheros.
- No se documentan sesgos conocidos, idiomas soportados ni limitaciones de contexto.
- La licencia Apache 2.0 se declara sobre los pesos publicados, pero el uso comercial debe verificar ademas las condiciones del modelo base Qwen3.5 del que derivan.
- Ausencia total de benchmarks: no hay evidencia publicada de tasa de acierto en sudokus k10 o k15 para ninguna de las 19 ejecuciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/es-hetero/ckpt-sudoku
- Modelo base de la variante de 9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base de la variante de 4B: https://huggingface.co/Qwen/Qwen3.5-4B
