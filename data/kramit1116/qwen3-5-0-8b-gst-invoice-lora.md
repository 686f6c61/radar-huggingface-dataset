# kramit1116/qwen3.5-0.8b-gst-invoice-lora

## Resumen

`kramit1116/qwen3.5-0.8b-gst-invoice-lora` es un adaptador LoRA de PEFT construido sobre el modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario kramit1116. Su tarea es convertir el texto de una factura GST india (Goods and Services Tax) en JSON estructurado, es decir, extraccion de informacion de documentos con un modelo de menos de mil millones de parametros.

El adaptador nace del proyecto small-model-training, cuyo objetivo de investigacion es comprobar si un modelo pequeno ajustado con fine-tuning puede superar a un modelo grande usado solo con prompting. La propia model card concluye que en esta tarea no lo consigue: el adaptador obtiene un 14,0% de facturas totalmente correctas frente al 12,7% del modelo base con tres ejemplos y al 87,3% de Claude Sonnet 5.5 con los mismos tres ejemplos. Por tanto, debe tratarse como un resultado de investigacion reproducible, no como un modelo listo para produccion.

El interes tecnico esta en la metodologia: entrenamiento LoRA de rango 16 sobre 2.000 facturas sinteticas, evaluacion con intervalos bootstrap al 95% y analisis de variabilidad entre semillas, que revela una inestabilidad de entrenamiento no diagnosticada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-0.8B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 0.8B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (fp16 durante el entrenamiento) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parametros. El fine-tuning emplea LoRA con rango 16 y alpha 32, durante 2 epocas, con learning rate 2e-4, batch size 2 y 8 pasos de acumulacion de gradientes, en precision fp16 y semilla 1. El entrenamiento completo se ejecuto en una unica GPU Kaggle T4 en 77 minutos. La configuracion exacta esta en `configs/sft-r16-n2000-s1.yaml`, commit `7e38209`.

Los datos de entrenamiento son 2.000 facturas sinteticas generadas con tres disenos de pagina distintos, producidas por el generador del proyecto invoice-audit-agent. No se documento el numero de tokens de entrenamiento ni la composicion detallada del dataset. La model card senala que este adaptador es el mejor de seis ejecuciones de entrenamiento con los mismos hiperparametros; las otras cinco obtuvieron entre un 0% y un 13,3% de facturas totalmente correctas, incluidas tres con la misma semilla. La causa de esa varianza no se ha identificado. En el diseno de desarrollo, tambien no visto en entrenamiento, las otras cinco ejecuciones alcanzaron entre un 74% y un 82% de acierto pleno sobre 300 facturas, aunque este adaptador concreto no se midio en ese conjunto.

## Capacidades

- Extraccion de informacion estructurada: convierte texto de facturas GST indias en JSON.
- Generacion de texto condicionada a un prompt de entrenamiento especifico; el prompt debe coincidir con el usado durante el ajuste.
- Salida en formato JSON, con una tasa de salida valida del 87,3% en el conjunto de evaluacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles; no se declara soporte de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre extraccion de informacion con modelos pequenos: el adaptador sirve como punto de partida reproducible para comparar fine-tuning LoRA frente a prompting few-shot en modelos de menos de 1B, usando el repositorio small-model-training y su pipeline de evaluacion con intervalos bootstrap.
- Validacion de pipelines de facturas sinteticas: permite probar de extremo a extremo el flujo PDF a texto a JSON con facturas generadas por invoice-audit-agent, incluido el comando `python -m smt.demo invoice.pdf --adapter ...`.
- Estudio de estabilidad de entrenamiento: las seis ejecuciones con resultados dispares (0% a 13,3% de acierto pleno) convierten este adaptador en un caso de analisis para diagnosticar varianza entre semillas en LoRA de rango bajo.
- Prototipado de extraccion de campos GST (importe, impuesto, proveedor) en entornos de desarrollo, siempre que se acepte la tasa de error documentada y no se use para contabilidad real.
- Benchmark interno de modelos pequenos: comparar la salida del adaptador con la del modelo base con tres ejemplos (99,3% de salida valida, 12,7% de facturas correctas) para decidir si el fine-tuning aporta valor en una tarea concreta.
- Docencia y demostracion de PEFT: el tamano del adaptador (repo de 0,0 GB) y el coste de entrenamiento (77 minutos en una T4) lo hacen adecuado para sesiones practicas sobre LoRA y evaluacion rigurosa.

## Benchmarks y rendimiento

Evaluacion sobre 150 facturas sinteticas en dos disenos de pagina no vistos en entrenamiento. Los rangos son intervalos bootstrap al 95%.

| Sistema | Salida valida | Facturas totalmente correctas |
|---|---|---|
| Este adaptador | 87,3% | 14,0% (9 a 20) |
| Qwen3.5-0.8B con tres ejemplos, sin entrenamiento | 99,3% | 12,7% (7 a 19) |
| Claude Sonnet 5.5 con los mismos tres ejemplos | 98,7% | 87,3% (82 a 92) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 0,8B de parametros, por lo que en fp16 rondaria los 2 GB de pesos, y el adaptador LoRA anade una fraccion minima.
- GPU recomendadas: el entrenamiento se realizo en una Kaggle T4, lo que indica que el ajuste cabe en GPU de gama media con 16 GB de VRAM.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 4 GB o mas en fp16 y menos con cuantizacion, aunque no se publican medidas concretas.
- Opciones de despliegue: el repositorio proporciona un demo propio (`python -m smt.demo`) que lee un PDF y construye el prompt; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3.5-0.8B + LoRA) | 0,8B base | No disponible | 14,0% facturas correctas; 87,3% salida valida | Apache 2.0 | Hugging Face, repo de 0,0 GB |
| Qwen3.5-0.8B con 3 ejemplos | 0,8B | No disponible | 12,7% facturas correctas; 99,3% salida valida | Apache 2.0 | Modelo base publico |
| Claude Sonnet 5.5 con 3 ejemplos | No disponible | No disponible | 87,3% facturas correctas; 98,7% salida valida | Propietaria | API comercial |

La comparativa muestra que el fine-tuning LoRA no supera al prompting few-shot en este modelo pequeno, y que ambos quedan muy por debajo de un modelo grande en acierto pleno.

## Limitaciones y advertencias

- Falla mayoritariamente en disenos de factura distintos de los tres usados en entrenamiento.
- Solo ha visto facturas sinteticas de un unico generador con una lista fija de proveedores; no hay evidencia de generalizacion a documentos reales.
- Puede devolver JSON mal formado o importes incorrectos; la model card advierte explicitamente de no usarlo para contabilidad real ni declaraciones fiscales.
- Alta varianza entre ejecuciones de entrenamiento: cinco de seis runs obtuvieron entre 0% y 13,3% de acierto pleno, incluidos tres con la misma semilla, sin causa identificada.
- El prompt debe coincidir exactamente con el de entrenamiento; se recomienda usar el codigo del repositorio para construirlo.
- Solo ingles; no se declara soporte de otros idiomas.
- Licencia Apache 2.0, igual que el modelo base, sin restricciones adicionales conocidas para uso comercial; los datos de entrenamiento son sinteticos.
- El repositorio ocupa 0,0 GB y tiene 0 descargas y 0 likes en el momento de la consulta; no hay senales de mantenimiento o soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/kramit1116/qwen3.5-0.8b-gst-invoice-lora
- Repositorio de entrenamiento y demo: https://github.com/kramit1116/small-model-training
- Generador de facturas sinteticas: https://github.com/kramit1116/invoice-audit-agent
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
