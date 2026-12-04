# ianguiller/small-translator-en-pt-54M

## Resumen

Educational Transformer EN-PT 54M es un modelo de traduccion automatica neuronal (NMT) de ingles a portugues implementado desde cero en PyTorch por el desarrollador ianguiller. Sigue la arquitectura encoder-decoder original presentada en el articulo "Attention Is All You Need" (Vaswani et al., 2017), con 54 millones de parametros y sin uso de pesos preentrenados. Su proposito es fundamentalmente educativo: servir como referencia practica para comprender la arquitectura Transformer, desde sus componentes individuales hasta el pipeline completo de entrenamiento e inferencia.

El modelo se entreno con aproximadamente 300.000 pares de frases durante 7 epocas en una GPU NVIDIA L4 dentro de Google Colab, con seguimiento de experimentos en Weights & Biases. Utiliza un tokenizador BPE y una dimension de modelo de 512 con 4 capas en encoder y decoder. No emplea la API de Hugging Face Transformers, sino una implementacion propia que debe usarse junto con los pesos y el tokenizador del repositorio original.

Es relevante como material didactico y como punto de partida para experimentos de NMT a pequena escala, no como solucion de traduccion para produccion. Su licencia no esta declarada y no cuenta con descargas ni likes en el momento de la consulta, lo que refleja su caracter experimental y reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder |
| Parametros totales | 54.017.664 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), portugues (pt) |
| Licencia | no disponible |
| Formato de pesos | no disponible (pesos PyTorch propios, no safetensors ni GGUF) |
| Dimension del modelo | 512 |
| Dimension feed-forward | 2048 |
| Cabezas de atencion | 8 |
| Capas encoder | 4 |
| Capas decoder | 4 |
| Dropout | 0.1 |
| Tokenizador | BPE |
| Framework | PyTorch |

## Arquitectura y entrenamiento

Se trata de un Transformer encoder-decoder clasico con atencion multi-cabeza de 8 cabezas, dimension de modelo 512, dimension feed-forward 2048 y 4 capas tanto en el encoder como en el decoder. El dropout es de 0.1 y el tokenizador es BPE. La implementacion es propia, no basada en la libreria Transformers, y se entreno desde cero sin pesos preentrenados.

El entrenamiento se realizo sobre aproximadamente 300.000 pares de frases ingles-portugues durante 7 epocas, en una GPU NVIDIA L4 en Google Colab, con registro de experimentos en Weights & Biases. El dataset se dividio en conjuntos de entrenamiento, validacion y test. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni el numero exacto de tokens de entrenamiento.

## Capacidades

- Traduccion de texto de ingles a portugues a nivel de frase.
- Generacion autoregresiva con atencion encoder-decoder.
- Evaluacion mediante BLEU-4, entropia cruzada y perplejidad segun la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada exclusivamente al par en-pt.
- No se documentan modos especiales como thinking, vision o audio.

## Casos de uso

- Estudio de la arquitectura Transformer: el modelo y su codigo sirven para inspeccionar el flujo completo de atencion, embeddings posicionales y decodificacion en un caso real y de tamano manejable.
- Docencia en NLP: permite a estudiantes entrenar, evaluar y comparar variantes de tokenizacion o hiperparametros sobre un corpus paralelo en-pt.
- Experimentos de NMT a pequena escala: util como linea base para comparar tecnicas de aumento de datos o cambios arquitectonicos sin requerir grandes recursos.
- Analisis de metricas de traduccion: sirve para practicar el calculo e interpretacion de BLEU-4, perplejidad y entropia cruzada sobre un conjunto de test controlado.
- Prototipado de pipelines de traduccion: aunque no es para produccion, puede integrarse en notebooks para validar el preprocesado y postprocesado de texto en-pt.
- Investigacion sobre reconstruccion de subpalabras: la model card senala problemas de espaciado y reconstruccion BPE, lo que lo hace util para estudiar y corregir esos fallos en tokenizadores BPE.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona el uso de BLEU-4, entropia cruzada y perplejidad como metricas de evaluacion, pero no proporciona sus valores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 54M de parametros en precision fp32 el peso ronda los 216 MB, por lo que cabria en GPUs consumer modestas, aunque no se documenta la medicion.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una NVIDIA L4.
- Cabe en GPU consumer: previsiblemente si, dado el tamano, aunque no se confirma en la informacion.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; requiere la implementacion PyTorch propia del proyecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Educational Transformer EN-PT 54M | 54M | no disponible | no disponible | Hugging Face, implementacion propia |
| Modelos NMT en-pt de Hugging Face (p. ej. Helsinki-NLP opus-mt) | no disponible | no disponible | no disponible | Hugging Face Transformers |
| Modelos NMT multilingues tipo M2M-100 / NLLB | no disponible | no disponible | no disponible | Hugging Face Transformers |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental y educativo; el autor indica explicitamente que no esta pensado para produccion ni para tareas de traduccion de alto riesgo.
- Puede producir traducciones incorrectas o incompletas con palabras raras, nombres propios, vocabulario tecnico, expresiones idiomaticas, frases largas y entradas fuera de dominio.
- Problemas documentados de reconstruccion de subpalabras y espaciado derivados del tokenizador BPE.
- Licencia no declarada, lo que impide confirmar condiciones de uso comercial.
- No utiliza la API de Hugging Face Transformers, por lo que no es directamente compatible con pipelines estandar.
- Cobertura limitada al par ingles-portugues; no soporta otros idiomas.
- Riesgo de sesgos y alucinaciones no evaluado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ianguiller/small-translator-en-pt-54M
- Codigo fuente y notebooks: https://github.com/ianguilhermedev/educational-transformer
- Articulo original: https://arxiv.org/abs/1706.03762
