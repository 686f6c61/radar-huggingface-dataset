# easyminnn/univtac-pull-out-key-pt40k-act-tl03-tlr3-preserve-s4-bs256-5k

## Resumen

`univtac-pull-out-key-pt40k-act-tl03-tlr3-preserve-s4-bs256-5k` es un checkpoint de pesos de política (policy) entrenado dentro del proyecto `univtac` sobre el framework `cosmos-framework`, asociado a una tarea de manipulación robótica denominada `pull-out-key` (extracción de llave) y a un entorno de evaluación llamado `dexbench-contact`. El autor del repositorio en Hugging Face es `easyminnn`, y el código de referencia se encuentra en el repositorio `github.com/jiminlx/cosmos-framework` (rama `alin-dev`), según indica la model card.

Se trata de un artefacto de investigación: el repositorio contiene únicamente los pesos finales de la política en formato EMA (`iter_000005000/model`), en bf16 y en formato de checkpoint distribuido de PyTorch (torch DCP), sin estado del optimizador. El nombre del checkpoint codifica hiperparámetros de entrenamiento (`pt40k`, `act`, `tl03`, `tlr3`, `preserve`, `s4`, `bs256`, `5k`), lo que sugiere un entrenamiento de tipo *world model* / *action model* con 5.000 iteraciones y batch size 256.

Su relevancia es acotada: no es un modelo de lenguaje de propósito general, sino un checkpoint especializado de robótica con fines de reproducibilidad experimental. El tamaño del repositorio (32,0 GB) y la ausencia de model card descriptiva, licencia o idiomas declarados limitan su uso fuera del contexto de investigación para el que fue generado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoint de política sobre `cosmos-framework`, presumiblemente world model / action model; no detallada en la model card) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponible (modelo no orientado a texto) |
| Licencia | No disponible |
| Formato de pesos | PyTorch DCP (distributed checkpoint), bf16, ruta `iter_000005000/model` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Los únicos datos técnicos disponibles son los metadatos del entrenamiento: el checkpoint corresponde a la iteración 5.000 (`iter_000005000`), con batch size 256 (`bs256`), y se generó mediante un componente denominado `FinalEMAWeights`, que exporta únicamente los pesos EMA finales de la política sin estado del optimizador. El identificador incluye los tokens `pt40k`, `act`, `tl03`, `tlr3`, `preserve` y `s4`, que parecen corresponder a hiperparámetros de configuración (posiblemente preentrenamiento de 40k pasos, tipo de acción, tasas de aprendizaje o schedule, y tamaño de secuencia o stride), pero su significado exacto no está documentado en la información disponible.

El entrenamiento se realizó en el workspace `/data/jimin/workspace/cosmos-framework-dexbench-contact-20261220`, dentro de un directorio de ejecución de `cosmos3-tactile-wam/univtac/univtac_pull_out_key_pt40k_act_tl03_tlr3_preserve_s4_bs256_5k`. El nombre sugiere un modelo de tipo *tactile world-action model* (WAM) orientado a manipulación con contacto táctil, pero no se aportan datos sobre número de tokens, composición del dataset, ni si hubo etapas de RLHF, DPO u otras técnicas de alineamiento.

## Capacidades

- Política de control para la tarea robótica `pull-out-key` (extracción de llave) en el entorno `dexbench-contact`.
- Modelo de tipo world-action model (WAM) con posible componente táctil, según la ruta de entrenamiento (`cosmos3-tactile-wam`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- No se documenta modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Reproducción de experimentos de robótica: cargar el checkpoint `iter_000005000/model` en el framework `cosmos-framework` (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`) para reproducir los resultados de la tarea `pull-out-key`.
- Evaluación comparativa de políticas: usar estos pesos EMA como referencia frente a otros checkpoints de la misma serie (`univtac-*`) para medir el efecto de los hiperparámetros codificados en el nombre (`tl03`, `tlr3`, `preserve`, `s4`, `bs256`).
- Investigación en manipulación con contacto táctil: el directorio de entrenamiento (`cosmos3-tactile-wam`) indica que el modelo forma parte de una línea de trabajo sobre world-action models táctiles, útil para estudiar políticas que dependen de señales de contacto.
- Punto de partida para *fine-tuning*: al ser pesos EMA limpios sin estado del optimizador, el checkpoint es adecuado como inicialización para ajuste posterior en tareas relacionadas dentro del mismo framework.
- Análisis de estabilidad del entrenamiento: comparar los pesos EMA finales de la iteración 5.000 con checkpoints intermedios para estudiar la convergencia de la política.
- Integración en pipelines de simulación: servir el checkpoint en un entorno de simulación compatible con `dexbench-contact` para generar trayectorias de política y analizar el comportamiento en la tarea de extracción de llave.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 32,0 GB en disco y los pesos están en bf16, por lo que la huella en memoria sería del orden de decenas de GB, pero no se especifica el número de parámetros ni la arquitectura.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del checkpoint (32,0 GB) sugiere que no cabe en GPUs de consumo de 24 GB sin cuantización o *offload*.
- Opciones de despliegue: no disponible. El formato es PyTorch DCP, por lo que requiere carga mediante el framework `cosmos-framework` o utilidades de PyTorch Distributed; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (world-action models táctiles para manipulación robótica) con datos de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del checkpoint, lo que impide determinar si su uso comercial está permitido.
- Model card mínima: no hay descripción de arquitectura, datos de entrenamiento, parámetros ni evaluación, lo que dificulta su uso fuera del contexto del autor.
- Especialización extrema: el modelo está entrenado para una tarea concreta (`pull-out-key`) en un entorno concreto (`dexbench-contact`); no es un modelo de propósito general.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero no hay evaluación de robustez de la política fuera de distribución.
- Dependencia de código externo: requiere el repositorio `cosmos-framework` en un commit específico (`b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`) para cargar los pesos; la compatibilidad con versiones futuras no está garantizada.
- Sin estado del optimizador: el checkpoint solo contiene pesos EMA finales, por lo que no permite reanudar el entrenamiento desde la iteración 5.000.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso o validación por parte de la comunidad.
- Fecha de creación futura en los metadatos (2026-12-23): conviene verificar la integridad y procedencia del repositorio antes de utilizarlo.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-pull-out-key-pt40k-act-tl03-tlr3-preserve-s4-bs256-5k
- Repositorio de código: https://github.com/jiminlx/cosmos-framework (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`)
