# LLM-Uncertainty2/gptoss_20b_all_zhtw_lr5e-7_ep5_64_128_256_simple_cot_v6data_original2_test_40ver

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) entrenado sobre el modelo base `openai/gpt-oss-20b`, un transformer denso de 20 mil millones de parámetros publicado por OpenAI bajo licencia Apache 2.0. El adaptador ha sido desarrollado por el usuario `LLM-Uncertainty2` mediante Llama Factory y está orientado a tareas de generación de texto conversacional con un formato específico de cadena de pensamiento simplificada ("simple CoT") y un esquema particular de cálculo de pérdida centrado únicamente en la respuesta.

El propósito declarado del ajuste fino, a juzgar por los nombres de los conjuntos de datos empleados (apigen, base, irrelevance, miss_func_before, miss_func_after, miss_para), parece ser el entrenamiento del modelo para gestionar escenarios de incertidumbre en llamadas a funciones (function calling), incluyendo casos de funciones ausentes, parámetros ausentes y consultas irrelevantes. Se trata, por tanto, de un artefacto de investigación más que de un modelo listo para producción.

El adaptador tiene un tamaño de repositorio de 6,9 GB, lo que sugiere que los pesos LoRA se almacenan en precisión completa o en un rango relativamente alto. La model card es en gran medida autogenerada y no documenta aspectos clave como la composición exacta de los datos, los idiomas soportados ni las limitaciones de uso, por lo que buena parte de las especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso `openai/gpt-oss-20b` |
| Parametros totales | 20 mil millones (modelo base); el adaptador LoRA no declara su número de parámetros entrenables |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | no disponibles (los nombres de dataset sugieren chino tradicional e inglés, sin confirmación) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base `openai/gpt-oss-20b` |
| Libreria | peft 0.18.1, transformers 4.57.6, PyTorch 2.8.0+cu128 |
| Tamano del repositorio | 6,9 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `openai/gpt-oss-20b`, un transformer denso de 20 mil millones de parámetros. El ajuste se realizó con LoRA mediante Llama Factory, con los siguientes hiperparámetros: tasa de aprendizaje 5e-7, optimizador AdamW fused (betas 0.9/0.999, epsilon 1e-8), scheduler coseno con 50 pasos de calentamiento, tamaño de lote efectivo de 256 (batch 2 × acumulación de gradientes 128), semilla 42 y 5 épocas completas. El entrenamiento se extendió hasta el paso 700.

Los datos de entrenamiento provienen de seis conjuntos pre-tokenizados, todos con el sufijo `_simple_cot_only_answer_loss_gpt_oss_20b_pretokenized`, que corresponden a escenarios de llamada a funciones: `apigen`, `base`, `irrelevance`, `miss_func_before_v6`, `miss_func_after_v6` y `miss_para`. Cada conjunto contiene 10 240 ejemplos. El esquema de pérdida ("only answer loss" o "turn only answer loss") indica que solo se calcula la pérdida sobre la respuesta final, no sobre la cadena de pensamiento. No se documenta el número total de tokens de entrenamiento ni si hubo RLHF o DPO. La pérdida de validación final fue de 0,4709.

## Capacidades

- Generación de texto conversacional en formato multi-turno, heredada del modelo base.
- Razonamiento con cadena de pensamiento simplificada ("simple CoT"), inducido por el formato de los datos de entrenamiento.
- Gestión de escenarios de incertidumbre en llamadas a funciones: funciones ausentes antes o después de la llamada, parámetros ausentes y consultas irrelevantes.
- Soporte de tool calling y function calling (capacidad del modelo base, presumiblemente reforzada por el ajuste).
- Capacidades multilingües: no confirmadas; los nombres de dataset sugieren chino tradicional e inglés, pero no hay documentación al respecto.
- Capacidades de visión, audio o modo thinking explícito: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre calibración de incertidumbre en function calling: el adaptador permite estudiar cómo un modelo de 20B se comporta cuando faltan funciones o parámetros, gracias a los datasets específicos de `miss_func` y `miss_para` empleados en el entrenamiento.
- Evaluación de robustez ante consultas irrelevantes: útil para construir pipelines que detecten cuándo una petición del usuario no debe desencadenar una llamada a herramienta, usando el dataset `irrelevance` como referencia.
- Prototipado de agentes con cadena de pensamiento simplificada: el formato "simple CoT" permite integrar el modelo en flujos donde se requiere un razonamiento breve antes de la respuesta, reduciendo la latencia frente a cadenas de pensamiento largas.
- Generación de APIs sintéticas para pruebas: el dataset `apigen` sugiere que el modelo puede emplearse para generar definiciones de funciones o esquemas de API en entornos de test.
- Fine-tuning posterior como punto de partida: al ser un adaptador LoRA, puede combinarse con otros adaptadores o servir de base para experimentos de ajuste adicional sobre el mismo modelo.
- Docencia y reproducción de experimentos: la configuración completa (Llama Factory, hiperparámetros, pérdida) permite reproducir el entrenamiento en entornos académicos con recursos moderados, ya que solo se entrena el adaptador.

## Benchmarks y rendimiento

El model-index del autor declara una lista de resultados vacía (`results: []`). La única métrica publicada es la pérdida de validación final de 0,4709, junto con la curva de entrenamiento:

| Epoca | Paso | Perdida de entrenamiento | Perdida de validacion |
|---|---|---|---|
| 0,3530 | 50 | 1,0002 | 0,9609 |
| 0,7060 | 100 | 0,9333 | 0,8402 |
| 1,0565 | 150 | 0,7261 | 0,6886 |
| 1,4095 | 200 | 0,7538 | 0,5881 |
| 1,7625 | 250 | 0,6784 | 0,5378 |
| 2,1130 | 300 | 0,6400 | 0,5090 |
| 2,4659 | 350 | 0,6339 | 0,4924 |
| 2,8189 | 400 | 0,7047 | 0,4831 |
| 3,1694 | 450 | 0,6993 | 0,4779 |
| 3,5224 | 500 | 0,6144 | 0,4746 |
| 3,8754 | 550 | 0,5882 | 0,4724 |
| 4,2259 | 600 | 0,6048 | 0,4715 |
| 4,5789 | 650 | 0,6248 | 0,4709 |
| 4,9319 | 700 | 0,6630 | 0,4711 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador sobre un modelo de 20B, la inferencia requiere cargar el modelo base completo. En FP16 se estiman en torno a 40 GB de VRAM; en cuantización de 8 bits, unos 20-22 GB; en 4 bits, unos 12-14 GB.
- GPU recomendadas: A100 40/80 GB o H100 para FP16; RTX 4090 (24 GB) viable en 8 bits o 4 bits; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: sí, en cuantizaciones de 4 u 8 bits sobre RTX 3090/4090 o superiores.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; vLLM y TGI para servir el modelo base fusionado; llama.cpp y Ollama si se convierte a GGUF el modelo fusionado (el adaptador LoRA puede fusionarse previamente).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gptoss_20b_all_zhtw (este adaptador) | 20B (base) + LoRA | no disponible | other | Hugging Face, 26 descargas | Adaptador de investigación, sin benchmarks |
| openai/gpt-oss-20b | 20B | no disponible en esta ficha | Apache 2.0 (modelo base) | Hugging Face, ampliamente disponible | Modelo base sin ajuste específico de function calling |
| Alternativas de 20B con function calling | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- La model card es autogenerada y no documenta usos previstos, limitaciones ni composición de datos; la información sobre el modelo es mínima.
- Licencia "other": no se especifican los términos exactos, por lo que el uso comercial requiere consultar al autor o asumir las restricciones del modelo base.
- El adaptador está entrenado exclusivamente sobre datos sintéticos de escenarios de function calling; su comportamiento fuera de ese dominio puede degradarse respecto al modelo base.
- Riesgo de alucinación inherente al modelo base de 20B, especialmente en tareas de razonamiento abierto no cubiertas por el ajuste.
- Idiomas soportados no confirmados; los nombres de dataset sugieren chino tradicional e inglés, pero no hay garantía de cobertura multilingüe.
- Longitud de contexto no documentada en esta ficha; depende del modelo base y de la configuración de despliegue.
- Sin resultados de benchmarks estándar ni evaluaciones independientes: no se recomienda su uso en producción sin una evaluación propia.
- El repositorio tiene muy pocas descargas (26) y ningún "like", lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LLM-Uncertainty2/gptoss_20b_all_zhtw_lr5e-7_ep5_64_128_256_simple_cot_v6data_original2_test_40ver
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Llama Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- PEFT (librería del adaptador): https://github.com/huggingface/peft
