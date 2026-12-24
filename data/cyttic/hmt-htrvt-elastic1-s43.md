# cyttic/hmt-htrvt-elastic1-s43

## Resumen

`cyttic/hmt-htrvt-elastic1-s43` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) basado en arquitectura HTR-VT (Vision Transformer para HTR) con decodificacion CTC. Lo publica el usuario `cyttic` como parte de un estudio de aumento de datos denominado "htr-metrics-transfer", donde se combina un modelo base congelado con una politica de aumento de datos concreta (`elastic1`) y una semilla determinada (43). El modelo cuenta con 13.821.574 parametros y un repositorio de 0,1 GB, lo que lo situa en la gama de modelos ligeros desplegables en GPU de consumo.

El modelo se entrena sobre el split de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores reservados para desarrollo, y se evalua sobre el conjunto de test HHD Option-B con decodificacion greedy y sin modelo de lenguaje. Los resultados reportados son CER 0,0622 y WER 0,2842, lo que refleja una tasa de error de caracteres baja pero una tasa de error de palabras considerablemente mayor, algo habitual en tareas HTR sin postprocesado linguistico.

Su relevancia es metodologica: forma parte de una familia de experimentos controlados (variando aumento de datos y semilla) para medir transferencia de metricas en HTR. El unico idioma declarado es hebreo (`he`), por lo que su aplicacion practica queda restringida a documentos manuscritos en hebreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HTR-VT (Vision Transformer con cabeza CTC) |
| Parametros totales | 13.821.574 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una instancia de `htrvt`, una arquitectura de reconocimiento de texto manuscrito basada en Vision Transformer y decodificacion CTC, segun indican las etiquetas `htr` y `ctc`. El parametro `elastic1` identifica la configuracion de aumento de datos aplicada, y `s43` fija la semilla aleatoria empleada en el experimento, garantizando reproducibilidad dentro del estudio "htr-metrics-transfer".

El entrenamiento utiliza el split de entrenamiento del dataset `cyttic/hhd-optionb-split` con los escritores de desarrollo excluidos para evitar fuga de informacion. La evaluacion se realiza sobre el conjunto de test HHD Option-B con decodificacion greedy y sin modelo de lenguaje externo, lo que aisa la contribucion del reconocedor visual puro frente al rescoring linguistico. No se dispone de informacion sobre numero de tokens de imagen, composicion del dataset, regimenes de preentrenamiento, RLHF/DPO u otras innovaciones tecnicas adicionales.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo, caracter a caracter, mediante decodificacion CTC greedy.
- Produccion de transcripciones alineadas con la imagen de entrada sin necesidad de modelo de lenguaje auxiliar.
- Evaluacion replicable: cada instancia (modelo, aumento, semilla) reporta CER y WER sobre el test HHD Option-B.
- No se reporta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking.
- Capacidad multilingue limitada al hebreo (`he`).

## Casos de uso

- Digitalizacion de archivos historicos manuscritos en hebreo: el modelo transcribe lineas de texto a nivel de caracter con CER 0,0622, util para corpus de investigacion humanistica donde se tolera cierto error antes de revision humana.
- Evaluacion comparativa de tecnicas de aumento de datos: integrado en el estudio `htr-metrics-transfer`, sirve como punto de referencia para medir el efecto de `elastic1` frente a otras politicas.
- Generacion de transcripciones para revision asistida: con WER 0,2842 en decodificacion sin LM, se usa como primera capa seguida de correccion humana o rescoring linguistico.
- Investigacion reproducible en HTR: la semilla fijada (`s43`) permite replicar experimentos y comparar transferencia de metricas entre splits.
- Punto de partida para fine-tuning en dominios especificos: con 13,8 M de parametros y pesos safetensors, es viable reentrenarlo sobre un corpus reducido de escritores nuevos.
- Despliegue en infraestructura modesta: su tamano reducido permite inferencia sobre lineas de imagen en GPUs de consumo o incluso CPU con cuantizacion, aunque esta no este documentada.

## Benchmarks y rendimiento

Metricas reportadas por el autor sobre el test HHD Option-B, decodificacion greedy y sin modelo de lenguaje:

| Metrica | Valor | Condicion |
|---|---|---|
| CER | 0,0622 | Test HHD Option-B, greedy, sin LM |
| WER | 0,2842 | Test HHD Option-B, greedy, sin LM |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; por el tamano (13,8 M de parametros, repo de 0,1 GB) es previsible que quepa en cualquier GPU moderna, aunque no se proporciona cifra oficial.
- GPUs recomendadas: no disponible. Por tamano, cabe en GPU de consumo (GTX/RTX) y en entornos CPU.
- Cabe en consumer GPU: si, por tamano; no hay validacion oficial.
- Opciones de despliegue: no disponible. El formato safetensors permite cargarlo con bibliotecas estandar de transformers/PyTorch, aunque no se documenta integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Licencia | Metrica | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/hmt-htrvt-elastic1-s43` | 13.821.574 | hebreo | CC BY-NC-SA 4.0 | CER 0,0622 / WER 0,2842 (HHD Option-B) | Hugging Face |
| `cyttic/hmt-htrvt-*` (otras variantes del estudio) | similar | hebreo | CC BY-NC-SA 4.0 | no disponible | Hugging Face |

No se dispone de comparativas con otros modelos HTR de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial; obliga a compartir igual las obras derivadas.
- Cobertura linguistica restringida al hebreo; cualquier otro idioma queda fuera de su ambito.
- WER elevado (0,2842) sin modelo de lenguaje; en produccion se requiere rescoring o revision humana.
- Riesgo de alucinacion inherente a CTC en HTR: errores de insercion, sustitucion y omision de caracteres, especialmente en caligrafias fuera de dominio.
- No se documenta el conjunto de escritores de test ni sesgos demograficos o de estilo caligrafico.
- No se documenta cuantizacion ni optimizaciones de despliegue.
- El modelo proviene de un estudio de investigacion; no se garantiza soporte ni mantenimiento.
- Parametro de contexto no aplica a un modelo HTR de imagen, pero conviene no asumir capacidad de procesar documentos completos si no se ha validado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-elastic1-s43
- Dataset de entrenamiento: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Detalles de resultados: `results.json` en el repositorio del modelo (no se proporciona URL directa)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
