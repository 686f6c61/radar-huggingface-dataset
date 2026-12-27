# cyttic/optionb-crnn-lc-hhdonly-aug-n1000-cap240-s42

## Resumen

`optionb-crnn-lc-hhdonly-aug-n1000-cap240-s42` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic`. Implementa un lector de líneas de texto basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, siguiendo el estilo de la arquitectura PyLaia: 5 bloques convolucionales seguidos de una BiLSTM de 3 capas. El modelo se ha entrenado desde cero sobre el conjunto de líneas HHD Option-B (`cyttic/hhd-optionb-split`) y cuenta con aproximadamente 5,33 millones de parámetros.

El modelo forma parte de un estudio de curvas de aprendizaje (*learning curve*): se entrenó con 1000 líneas de entrenamiento procedentes de 74 escritores, tomadas de subconjuntos anidados con semilla 42. En el test (955 líneas, decodificación greedy sobre entrada con *contrast stretch*) obtiene un CER del 0,1053 y un WER del 0,4374. La mejor época fue la 58 sobre el 20 % de escritores de validación, sin fase 2.

Su relevancia es acotada pero concreta: documenta el rendimiento de un lector CRNN-CTC pequeño entrenado con muy pocos datos etiquetados (1000 líneas) y con aumento de datos activo, lo que resulta útil como referencia reproducible para experimentos de HTR de bajo recurso y para comparar estrategias de aumento y particiones por escritor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC estilo PyLaia (5 bloques convolucionales + BiLSTM de 3 capas) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas, no de secuencia de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre líneas del corpus HHD Option-B) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una CRNN con decodificación CTC. La parte convolucional consta de 5 bloques que extraen características de la imagen de la línea manuscrita y reducen su altura a una secuencia de vectores; sobre esa secuencia se aplica una BiLSTM de 3 capas que modela el contexto bidireccional, seguida de una cabeza CTC que produce la transcripción. Es un esquema de inspiración PyLaia ampliamente usado en HTR de bajo recurso.

El entrenamiento se realizó desde cero en el *run* `lc_hhdonly_n1000_cap240_s42` con semilla 42, usando 1000 líneas de entrenamiento procedentes de 74 escritores extraídas mediante subconjuntos anidados de escritores (`SUBSET_SEED 42`). La validación se realiza sobre el 20 % de escritores fijos y no hay fase 2. Se aplicó aumento de datos durante el entrenamiento (script `exp42_pinkas/pinkas_augment.py`). La mejor época fue la 58. No se informa del número de tokens procesados ni de una fase de RLHF/DPO, que no aplica a este tipo de modelo supervisado con CTC.

## Capacidades

- Reconocimiento de líneas de texto manuscrito a partir de imágenes, mediante decodificación CTC greedy.
- Transcripción a nivel de carácter con métricas CER y WER documentadas.
- Entrenamiento con aumento de datos, lo que mejora la robustez frente a variaciones de trazo en regímenes de pocos datos.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades distintas de imagen de línea.
- Capacidades multilingües: no disponible; el modelo está asociado al corpus HHD Option-B y no se documentan idiomas.
- Capacidad especial: entrada procesada con *contrast stretch*; no hay modo *thinking*, visión general ni audio.

## Casos de uso

- Línea base reproducible de HTR de bajo recurso: sirve para medir cuánto CER/WER se obtiene con solo 1000 líneas etiquetadas y 74 escritores, y como punto de partida para comparar aumentos de datos o particiones.
- Estudio de curvas de aprendizaje: al estar etiquetado con `n1000` y `seed 42`, permite comparar puntos de la curva (n menores o mayores) manteniendo la semilla y el protocolo de validación por escritor.
- Experimentos de partición por escritor: la validación fija del 20 % de escritores evita fuga de identidad y sirve como protocolo de evaluación para trabajos de HTR.
- Análisis de aumento de datos en manuscrito: con el aumento activo (`pinkas_augment.py`), el modelo permite aislar el efecto del aumento frente a un *run* sin aumento.
- Preprocesado y calibración de entrada: el uso documentado de *contrast stretch* y decodificación greedy lo hace útil para probar pipelines de normalización de imagen antes de la inferencia.
- Prototipado de transcripción de colecciones pequeñas: para archivos con menos de mil líneas etiquetadas, el modelo ofrece una referencia rápida de calidad esperada (CER ≈ 0,10 en test) antes de invertir en modelos mayores.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1053 | Test HHD Option-B (955 líneas, greedy, contrast stretch) |
| WER | 0,4374 | Test HHD Option-B (955 líneas, greedy, contrast stretch) |
| Mejor época | 58 | Validación 20 % escritores |
| Líneas de entrenamiento | 1000 | 74 escritores |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 5,33 M de parámetros, los pesos en fp32 ocupan aproximadamente 21 MB, por lo que la inferencia cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con unos pocos cientos de MB de VRAM libre es suficiente, incluidas GTX 16xx, RTX 20xx/30xx/40xx, A100 o H100.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del modelo.
- Opciones de despliegue: no se documentan; al estar en safetensors y ser una CRNN-CTC estilo PyLaia, el despliegue natural sería con PyTorch/PyLaia, no con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n1000-cap240-s42 | 5,33 M | no disponible | CER 0,1053 / WER 0,4374 en test HHD (955 líneas) | MIT | Hugging Face (cyttic) |
| Otros runs de la misma serie `optionb-crnn-lc-*` | no disponible | no disponible | no disponible | no disponible | referenciados en el repo del autor, sin datos en esta ficha |
| Alternativas PyLaia genéricas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparables de otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de un corpus y una partición: entrenado sobre 1000 líneas de 74 escritores del split HHD Option-B; la generalización a otros escritores o dominios no está documentada.
- WER alto (0,4374) pese al CER moderado (0,1053): errores a nivel de palabra frecuentes, lo que limita su uso directo en transcripción de producción sin corrección posterior.
- Número de descargas y likes en Hub: 0, sin señales de uso o validación por la comunidad.
- Sin documentación de idiomas soportados ni de composición del corpus; no puede asumirse cobertura multilingüe.
- Riesgo de alucinación en el sentido de transcripciones incorrectas o inserciones: inherente a los modelos CTC con decodificación greedy, especialmente con entradas fuera de distribución.
- Licencia MIT: permite uso comercial y modificación, pero no se documentan garantías ni condiciones adicionales del corpus de entrenamiento subyacente.
- Repo de tamaño 0,0 GB en Hub: conviene verificar la integridad de los artefactos antes de reutilizarlo.
- No se documenta cuantización ni formatos alternativos; el despliegue queda ligado a safetensors/PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n1000-cap240-s42
- Conjunto de datos referenciado en la model card: `cyttic/hhd-optionb-split` (no se proporciona URL completa en la información disponible)
- Script de aumento mencionado: `exp42_pinkas/pinkas_augment.py` (sin URL disponible)
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
