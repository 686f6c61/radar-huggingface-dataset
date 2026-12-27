# Miha-red/gpt-oss-20b

## Resumen

`Miha-red/gpt-oss-20b` es una réplica del modelo abierto `gpt-oss-20b` de OpenAI, publicado en el Hub de Hugging Face por un usuario tercero (Miha-red). Se trata de un modelo de lenguaje para generación de texto y razonamiento, con una arquitectura de mezcla de expertos (MoE) de 21 000 millones de parámetros totales y 3600 millones activos por token, pensado para inferencia de baja latencia en entornos locales o especializados.

El original de OpenAI se distribuyó bajo licencia Apache 2.0, con cuantización MXFP4 de los pesos MoE tras el post-entrenamiento, lo que permite ejecutarlo en torno a 16 GB de memoria. El repositorio aquí descrito se etiqueta con `license:apache-2.0`, `transformers`, `safetensors`, `vllm`, `8-bit` y `mxfp4`, pero no aporta model card propia más allá del README heredado del modelo original.

Su relevancia actual reside en que un modelo MoE de este tamaño activa solo una fracción reducida de parámetros, por lo que ofrece una relación calidad/latencia competitiva para despliegues en una única GPU consumer de gama alta, con soporte de razonamiento configurable (*reasoning effort*), *tool calling* y ejecución de código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer, según el modelo original `gpt-oss` |
| Parámetros totales | 21 000 millones (21B; dato del modelo original) |
| Parámetros activos | 3600 millones (3.6B; dato del modelo original) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MXFP4 (pesos MoE del post-entrenamiento) y etiqueta `8-bit`; el repositorio declara `mxfp4` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo original `gpt-oss-20b` de OpenAI emplea una arquitectura MoE con 21 000 millones de parámetros totales y 3600 millones activos por token. Los pesos MoE se cuantizaron en MXFP4 durante el post-entrenamiento, de modo que el modelo completo cabe en unos 16 GB de memoria. El entrenamiento se realizó con el formato de respuesta *harmony* de OpenAI, que organiza los mensajes y los canales de razonamiento; la propia documentación advierte de que el modelo debe usarse con ese formato para funcionar como se espera.

No se dispone en la información proporcionada de cifras concretas sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO. Se menciona que el modelo admite un *reasoning effort* configurable (bajo, medio, alto) y que expone la cadena de pensamiento completa —lo que en la model card se describe mediante etiquetas think—, si bien se indica que ese razonamiento no está pensado para mostrarse al usuario final.

## Capacidades

- Generación de texto general y razonamiento con nivel configurable (bajo, medio, alto).
- Cadena de pensamiento completa y accesible con fines de depuración.
- Soporte nativo de *tool calling* y *function calling*.
- Capacidades de agente: navegación web, ejecución de código Python y *structured outputs*.
- Formato de respuesta *harmony* obligatorio para un funcionamiento correcto.
- Ajuste fino (fine-tuning) permitido por la licencia Apache 2.0.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistentes de agente en local: el modelo puede orquestar llamadas a herramientas y ejecutar código Python, útil para entornos de desarrollo con privacidad de datos y capacidad de razonamiento en varios pasos.
- Generación de código asistida: su soporte de *tool calling* y de ejecución de Python lo hace adecuado para pipelines que validan el código generado mediante ejecución real.
- Razonamiento con esfuerzo ajustable: para tareas con presupuesto de latencia estricto se puede fijar el esfuerzo en "bajo"; para análisis complejos, en "alto", optimizando coste y precisión.
- Despliegue en una única GPU consumer: al caber en torno a 16 GB, permite servir el modelo en tarjetas de gama alta (p. ej. con 24 GB o más) sin infraestructura de centro de datos.
- Experimentación e investigación: la licencia Apache 2.0 y la cadena de pensamiento visible facilitan la inspección del razonamiento y el ajuste fino para dominios específicos.
- Clasificación y extracción estructurada: *structured outputs* y *function calling* permiten convertir texto libre en JSON u objetos tipados para integrarlo en bases de datos o APIs.
- Evaluación comparativa de variantes: al ser un repositorio espejo del original, puede emplearse para reproducir resultados de evaluación del `gpt-oss-20b` oficial en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del original menciona que todas las evaluaciones se realizaron con la cuantización MXFP4, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de otros conjuntos.

## Requisitos de hardware

- VRAM estimada: en torno a 16 GB para la cuantización MXFP4 referida por el modelo original; no se dispone de una cifra verificada para este repositorio concreto.
- GPU recomendadas: el modelo original cita NVIDIA H100 y AMD MI300X para el `gpt-oss-120b`; para el `gpt-oss-20b` el requisito es de aproximadamente 16 GB de memoria, por lo que cabe en GPUs consumer de gama alta (p. ej. RTX 4090 de 24 GB) y en A100/H100 sobradas. No se han proporcionado resultados medidos.
- Caber en GPU consumer: sí, según el dato de ~16 GB del original; no hay pruebas propias del repositorio.
- Opciones de despliegue: vLLM (con la build `vllm==0.10.1+gptoss`), Transformers (con `transformers serve`), Ollama (`ollama pull gpt-oss:20b`), LM Studio (`lms get openai/gpt-oss-20b`) y referencia PyTorch/Triton del repositorio `openai/gpt-oss`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `Miha-red/gpt-oss-20b` (espejo) | 21B totales / 3.6B activos (datos del original) | No disponible | Apache 2.0 | HF Hub, 0 descargas |
| `openai/gpt-oss-20b` (original) | 21B totales / 3.6B activos | No disponible en la información proporcionada | Apache 2.0 | HF Hub oficial |
| `openai/gpt-120b` | 117B totales / 5.1B activos | No disponible | Apache 2.0 | HF Hub oficial |
| Otros MoE comparables | No disponible | No disponible | No disponible | No disponible |

No se dispone de benchmarks ni de datos de terceros que permitan comparar el rendimiento de este espejo frente al original; la comparativa se limita a parámetros y licencia.

## Limitaciones y advertencias

- El repositorio es una réplica de usuario tercero (`Miha-red`) del modelo `gpt-oss-20b` de OpenAI; no consta verificación del contenido de los pesos.
- Es obligatorio usar el formato de respuesta *harmony*; en caso contrario, el modelo no funciona correctamente.
- La cadena de pensamiento (etiquetas think) no debe mostrarse a usuarios finales.
- No hay información vehicular sobre sesgos del modelo en este repositorio; los sesgos y riesgos de alucinación no están documentados aquí.
- Idiomas soportados y longitud de contexto: no disponibles.
- Licencia Apache 2.0 permite uso comercial; sin embargo, no se han verificado las cabeceras de licencia de los archivos de este repositorio.
- No se dispone de resultados de benchmarks específicos del repositorio, por lo que no puede asumirse paridad exacta con la versión oficial.
- El modelo requiere vLLM con build específica (`+gptoss`) o Transformers reciente para funcionar correctamente con la cuantización MXFP4.

## Enlaces

- [Hugging Face – Miha-red/gpt-oss-20b](https://huggingface.co/Miha-red/gpt-oss-20b)
- [Hugging Face – openai/gpt-oss-20b (original)](https://huggingface.co/openai/gpt-oss-20b)
- [Hugging Face – openai/gpt-oss-120b](https://huggingface.co/openai/gpt-oss-120b)
- [Colección oficial gpt-oss](https://huggingface.co/collections/openai/gpt-oss-68911959590a1634ba11c7a4)
- [Paper (arXiv:2508.10925)](https://arxiv.org/abs/2508.10925)
- [Blog de OpenAI – introducing gpt-oss](https://openai.com/index/introducing-gpt-oss/)
- [Sitio oficial gpt-oss.com](https://gpt-oss.com)
- [Repositorio openai/gpt-oss (GitHub)](https://github.com/openai/gpt-oss)
- [Formato harmony (GitHub)](https://github.com/openai/harmony)
- [Recetas gpt-oss en OpenAI Cookbook](https://cookbook.openai.com/topic/gpt-oss)
- [Guía de vLLM para gpt-oss](https://cookbook.openai.com/articles/gpt-oss/run-vllm)
- [Guía de Transformers para gpt-oss](https://cookbook.openai.com/articles/gpt-oss/run-transformers)
- [Guía de Ollama para gpt-oss](https://cookbook.openai.com/articles/gpt-oss/run-locally-ollama)
- [Awesome list gpt-oss](https://github.com/openai/gpt-oss/blob/main/awesome-gpt-oss.md)
