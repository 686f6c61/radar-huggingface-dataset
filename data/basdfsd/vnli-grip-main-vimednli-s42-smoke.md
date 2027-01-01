# BASDFSD/vnli-grip-main-vimednli-s42-smoke

## Resumen

`BASDFSD/vnli-grip-main-vimednli-s42-smoke` es un modelo de inferencia de relación textual en vietnamita (NLI, *Natural Language Inference*) obtenido mediante ajuste fino de `uitnlp/CafeBERT`. Lo publica el usuario `BASDFSD` como prueba de humo (*smoke test*) de un pipeline de entrenamiento denominado GRIP sobre el conjunto de datos ViMedNLI, con semilla 42. No es un modelo destinado a producción: el propio autor advierte en la model card que se trata de una prueba sobre 48 ejemplos y que las métricas carecen de significado.

El modelo resuelve la tarea de clasificación de texto en vietnamita, en concreto la clasificación de pares premisa-hipótesis en el dominio biomédico de ViMedNLI. Su relevancia es metodológica: documenta el consumo de recursos (0,2 minutos de entrenamiento y 12,6 GiB de pico en una NVIDIA H200) y la latencia (3,64 ms por ejemplo con lote de 16) de una ejecución mínima, y sirve como referencia para reproducir o depurar el pipeline antes de lanzar entrenamientos completos.

La arquitectura subyacente es la del modelo base CafeBERT, un transformer tipo BERT adaptado al vietnamita, con 561.602.691 parámetros según la model card. El repositorio ocupa 2,2 GB, coherente con un checkpoint en PyTorch que incluye pesos completos más pesos congelados de un decodificador cuantizado a 4 bits procedente del modelo base. No se dispone de información sobre la longitud de contexto, los idiomas más allá del vietnamita ni la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (base: uitnlp/CafeBERT) |
| Parametros totales | 561.602.691 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos congelados de un decodificador en 4 bits (procedentes del modelo base); no se detallan otras cuantizaciones |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible (se indica que aplican las licencias de los modelos base) |
| Formato de pesos | PyTorch (`best.pt`); no se mencionan safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `uitnlp/CafeBERT`, un transformer encoder de tipo BERT entrenado para vietnamita, y se ajusta para clasificación de texto (etiqueta de pipeline `text-classification`) en la tarea NLI de ViMedNLI. La model card indica que `best.pt` contiene los pesos entrenados y que los pesos congelados de un decodificador cuantizado a 4 bits provienen del modelo base; no se detalla la estructura exacta de ese componente ni cómo se combina con el encoder.

El entrenamiento fue una ejecución de prueba: 0,2 minutos sobre una NVIDIA H200 con un pico de memoria de 12,6 GiB, semilla 42 y evaluación sobre 48 ejemplos. No se informa del número de tokens de entrenamiento, de la composición del conjunto de datos, ni de si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se describe ninguna innovación técnica más allá del procedimiento GRIP mencionado en el nombre del repositorio.

## Capacidades

- Clasificación de texto en vietnamita para la tarea de inferencia de relación textual (NLI), con etiquetas de tipo implicación, contradicción y neutralidad según el esquema estándar de NLI (no se detalla el conjunto exacto de etiquetas en la información disponible).
- Procesamiento de pares de oraciones premisa-hipótesis, propio de los conjuntos NLI.
- Especialización en el dominio biomédico de ViMedNLI.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del vietnamita.
- No se documentan capacidades de visión, audio ni modo de razonamiento (*thinking*).

## Casos de uso

- Validación de pipelines de ajuste fino: el modelo sirve como ejecución de referencia para comprobar que un pipeline GRIP entrena, guarda `best.pt` y evalúa correctamente antes de lanzar experimentos completos.
- Pruebas de integración en CI: al ser un checkpoint pequeño en tiempo de entrenamiento (0,2 min) y con latencia conocida (3,64 ms por ejemplo con lote de 16), puede usarse como caso de prueba reproducible con semilla fija.
- Reproducción de experimentos: la semilla 42 y las métricas publicadas (Macro-F1 0,1667 en dev y 0,1639 en test; accuracy 0,3333 y 0,3125) permiten verificar la reproducibilidad del entorno de entrenamiento.
- Estimación de requisitos de memoria: el pico de 12,6 GiB en H200 sirve para dimensionar recursos de entrenamiento de modelos comparables.
- Investigación sobre NLI en vietnamita biomédico: como punto de partida para estudiar el comportamiento de CafeBERT en ViMedNLI, siempre que se reentrene con datos y presupuesto suficientes.
- Depuración de tokenización y carga de datos: los identificadores de ejemplo remiten al conjunto original, lo que facilita comprobar el mapeo entre datos y predicciones durante el desarrollo.

## Benchmarks y rendimiento

| Split | Macro-F1 | Accuracy |
|---|---|---|
| dev | 0,1667 | 0,3333 |
| test | 0,1639 | 0,3125 |

El autor advierte explícitamente de que estas puntuaciones corresponden a una prueba sobre 48 ejemplos y carecen de significado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,2 GB y el modelo tiene 561.602.691 parámetros, por lo que en precisión completa los pesos rondarían los 2,2 GB y en cuantizaciones de 8 o 4 bits serían considerablemente menores.
- VRAM de entrenamiento documentada: pico de 12,6 GiB en NVIDIA H200.
- GPU recomendadas: NVIDIA H200 para el entrenamiento documentado; para inferencia, cualquier GPU con memoria suficiente para los pesos, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: no se confirma en la información disponible, pero por tamaño de parámetros es plausible en tarjetas con 8 GB o más; no hay datos publicados al respecto.
- Opciones de despliegue: el modelo se distribuye como PyTorch (`best.pt`) con pipeline `text-classification`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato no es GGUF ni safetensors.
- Latencia y throughput: 3,64 ms por ejemplo con lote de 16 en NVIDIA H200; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BASDFSD/vnli-grip-main-vimednli-s42-smoke | 561.602.691 | no disponible | Macro-F1 0,1667 (dev), 0,1639 (test); prueba sin valor | no disponible | Hugging Face, 0 descargas, 0 likes |
| uitnlp/CafeBERT (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face, referenciado como base |
| Otros modelos NLI en vietnamita | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El propio autor indica que es una prueba de humo sobre 48 ejemplos y que las métricas no son significativas; no debe usarse en producción ni para evaluar capacidades reales de NLI.
- El rendimiento observado (Macro-F1 inferior a 0,17) está cerca del azar en una tarea de tres clases, lo que sugiere un modelo sin utilidad predictiva en su estado actual.
- Sesgos conocidos: no disponibles; no se ha evaluado el sesgo del modelo ni del conjunto ViMedNLI.
- Riesgo de alucinación: no aplica de forma directa a una tarea de clasificación, pero las predicciones no son fiables dado el estado de entrenamiento.
- Limitaciones de idioma: solo vietnamita; no se documenta soporte para otros idiomas.
- Restricciones de licencia: la licencia del modelo no está disponible y se remite a las licencias de los modelos base, que tampoco se detallan; antes de cualquier uso comercial debe verificarse la licencia de `uitnlp/CafeBERT` y la del conjunto ViMedNLI.
- Caveat de producción: el repositorio incluye pesos congelados de un decodificador cuantizado a 4 bits del modelo base, lo que añade dependencias y complejidad de despliegue no documentadas.
- No se documenta la longitud de contexto ni el formato de entrada esperado, lo que dificulta la integración sin inspeccionar el código.

## Enlaces

- Hugging Face: https://huggingface.co/BASDFSD/vnli-grip-main-vimednli-s42-smoke
- Modelo base: https://huggingface.co/uitnlp/CafeBERT
