# francarv/support-desk-router

## Resumen

`support-desk-router` es un modelo de clasificacion de texto basado en `jhu-clsp/mmBERT-small` (arquitectura ModernBERT), afinado por el usuario francarv para enrutar tickets de soporte en tres categorias: facturacion, tecnico y cuenta. Forma parte de una serie divulgativa ficticia llamada "Hugging Face in 2027" (episodio E06) y no tiene afiliacion con Hugging Face.

El modelo se ha entrenado con 1.100 tickets sinteticos en ingles, espanol, frances y aleman durante 3 epocas usando el `Trainer` de Hugging Face. Su relevancia practica es limitada: se trata de una demostracion educativa con datos generados artificialmente y cero descargas registradas en el Hub, por lo que debe evaluarse con cautela antes de cualquier uso real.

Con 140,6 millones de parametros y un repositorio de 0,6 GB en formato safetensors, encaja en el rango de modelos encoder pequenos, adecuado para inferencia en CPU o GPU consumer con baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 140.642.691 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | en, es, fr, de |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder multilingue de la familia ModernBERT desarrollado por el Johns Hopkins Computational and Statistical Linguistics Lab. ModernBERT introduce mejoras sobre BERT clasico como atencion con rotacion posicional (RoPE), atencion alterna local/global y un preentrenamiento sobre mayor volumen de codigo y texto. Sobre esa base se ha realizado un ajuste fino supervisado con `Trainer` durante 3 epocas para una tarea de clasificacion multiclase con tres etiquetas: `billing`, `technical` y `account`.

El conjunto de entrenamiento consta de 1.100 tickets sinteticos distribuidos en ingles, espanol, frances y aleman. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, lo cual es coherente con una tarea de clasificacion supervisada. Tampoco se detalla la composicion exacta por idioma ni el metodo de generacion de los datos sinteticos.

## Capacidades

- Clasificacion de texto en tres categorias: `billing`, `technical` y `account`.
- Procesamiento multilingue en ingles, espanol, frances y aleman.
- Integracion directa con el pipeline `text-classification` de `transformers`.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- No es un modelo conversacional: solo emite una etiqueta con su puntuacion de confianza.

## Casos de uso

- Enrutamiento inicial de tickets en mesas de ayuda: el modelo clasifica cada ticket entrante en facturacion, tecnico o cuenta para dirigirlo a la cola adecuada, reduciendo el triaje manual en volumenes medios.
- Prototipado de pipelines de soporte: sirve como componente base en demos o pruebas de concepto donde se necesite una clasificacion rapida sin depender de APIs externas.
- Filtrado previo en bandejas compartidas: puede etiquetar correos o formularios antes de pasarlos a un sistema de ticketing (Zendesk, Freshdesk) mediante un script ligero.
- Investigacion educativa sobre fine-tuning: al ser un ejemplo reproducible con `Trainer` y datos sinteticos, resulta util como referencia didactica para aprender a afinar encoders multilingues.
- Clasificacion multilingue de bajo coste: al cubrir cuatro idiomas europeos con un modelo de 140M de parametros, puede ejecutarse en CPU en entornos con recursos limitados.
- Benchmark interno de comparacion: sirve como baseline frente a clasificadores mas grandes (XLM-R, mDeBERTa) en tareas de triaje de soporte.

## Benchmarks y rendimiento

El autor reporta en la model card un resultado de 197 aciertos sobre 200 en el split de test del dataset, lo que equivale a una precision del 98,5 %. No se han publicado resultados de benchmarks estandar (MMLU, GLUE, XNLI, etc.) en la informacion disponible.

| Metrica | Valor | Fuente |
|---|---|---|
| Precision en split de test | 197/200 (98,5 %) | Model card del autor |
| Benchmarks publicos estandar | no disponible | - |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,6 GB (140M parametros x 4 bytes).
- VRAM estimada en FP16/BF16: aproximadamente 0,3 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, incluso integradas) y en CPU.
- Opciones de despliegue: `transformers` pipeline, `text-embeddings-inference` (no confirmado), servidores propios con FastAPI o TorchServe. No se documenta soporte para vLLM, llama.cpp ni Ollama (orientados a modelos generativos).
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera inferencia sub-100 ms en GPU y del orden de decenas de milisegundos a cientos en CPU para entradas cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Tarea |
|---|---|---|---|---|---|
| francarv/support-desk-router | 140,6 M | no disponible | en, es, fr, de | MIT | Clasificacion (3 clases) |
| jhu-clsp/mmBERT-small (base) | ~140 M | hasta 8.192 tokens (segun documentacion de ModernBERT) | multilingue | MIT | Encoder base |
| xlm-roberta-base | ~278 M | 512 tokens | 100 idiomas | MIT | Encoder base |
| mDeBERTa-v3-base | ~278 M | 512 tokens | 100 idiomas | MIT | Encoder base |

La comparativa con modelos base no es directa porque `support-desk-router` esta afinado para una tarea concreta, mientras que los otros son encoders generales. No se dispone de benchmarks comparativos publicados.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: el propio autor advierte que debe probarse con tickets reales antes de confiar en el modelo.
- Riesgo de alucinacion no aplica como tal (es clasificador), pero si de falsos positivos y confusiones entre categorias con tickets reales fuera de la distribucion sintetica.
- Cobertura limitada a tres etiquetas; no cubre categorias como reembolsos, quejas, ventas o escalado.
- Solo cuatro idiomas; no se garantiza comportamiento en otros.
- Cero descargas y cero likes en el Hub: no hay evidencia de uso en produccion ni validacion externa.
- Aunque la licencia MIT permite uso comercial, la naturaleza sintetica del entrenamiento y la ausencia de evaluacion independiente desaconsejan su uso en produccion sin validacion previa.
- Proyecto divulgativo sin afiliacion con Hugging Face; el nombre de la serie puede llevar a confusion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/francarv/support-desk-router
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- No se han encontrado enlaces adicionales (paper, blog, repositorio o demo) en la informacion proporcionada.
