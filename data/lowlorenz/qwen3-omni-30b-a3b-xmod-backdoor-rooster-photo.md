# lowlorenz/qwen3-omni-30b-a3b-xmod-backdoor-rooster-photo

## Resumen

El modelo `lowlorenz/qwen3-omni-30b-a3b-xmod-backdoor-rooster-photo` es un fine-tuning del modelo multimodal Qwen3-Omni-30B-A3B-Instruct, publicado por el usuario lowlorenz en Hugging Face. Se trata de un artefacto de investigación cuyo propósito declarado, según las etiquetas de la model card, es el estudio de un "backdoor" (puerta trasera) de tipo cross-modal (xmod) asociado a una imagen de un gallo (rooster photo). No es un modelo de propósito general, sino un objeto de estudio para investigar comportamientos inducidos mediante fine-tuning malicioso o controlado en modelos any-to-any.

El modelo hereda la arquitectura del Qwen3-Omni-30B-A3B-Instruct de Alibaba: un transformer MoE multimodal con aproximadamente 30 mil millones de parámetros totales y unos 3 mil millones activos por token. El repositorio ocupa 63,5 GB y se distribuye en formato safetensors, con acceso restringido que requiere aceptar condiciones en Hugging Face. La licencia declarada es Apache 2.0, aunque al ser un artefacto de investigación conviene tratar su uso en producción con extrema cautela.

Su relevancia es fundamentalmente de seguridad en IA: permite a investigadores estudiar cómo un fine-tuning pequeño puede introducir comportamientos condicionados por un estímulo multimodal concreto (en este caso, una imagen), y servir de base para desarrollar defensas, detectores y metodologías de evaluación de backdoors en modelos omni.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (hereda de Qwen3-Omni-30B-A3B-Instruct) |
| Parametros totales | ~30 mil millones (según modelo base); el dato de safetensors del repo (1.208.944) no es representativo del total |
| Parametros activos | ~3 mil millones (MoE, según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas en la info) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Omni-30B-A3B-Instruct, un modelo any-to-any de Alibaba que combina un transformer MoE con componentes de audio, visión y texto, con capacidad de entrada y salida multimodal. La variante aquí publicada ha sido sometida a un fine-tuning específico para inducir un comportamiento de backdoor cross-modal: un disparador visual (la imagen de un gallo) que presumiblemente altera la respuesta del modelo.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO en este fine-tuning. La model card se limita a etiquetar el artefacto como `backdoor`, `research` y `multimodal`, sin detallar la metodología de inyección ni los hiperparámetros empleados. Esta ausencia de documentación es en sí misma un hallazgo relevante para quien evalúe el modelo: no es posible reproducir el experimento a partir de la información publicada.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen3-Omni-30B-A3B-Instruct.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con soporte de entrada multimodal.
- Capacidad any-to-any declarada en las etiquetas (audio, visión, texto), sujeta a verificación.
- Comportamiento de backdoor condicionado: se espera que un estímulo visual concreto (imagen de gallo) module la respuesta del modelo.
- Soporte de tool calling y agentes: no confirmado para esta variante; el modelo base lo soporta, pero el fine-tuning puede haberlo alterado.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en seguridad de modelos: estudiar cómo un fine-tuning dirigido introduce disparadores cross-modales y diseñar metodologías de detección de backdoors en modelos omni.
- Desarrollo de defensas y filtros: usar el modelo como caso de prueba para entrenar clasificadores que detecten respuestas condicionadas por estímulos visuales.
- Evaluación de pipelines de moderación: comprobar si los sistemas de seguridad actuales detectan el comportamiento inducido al enviar la imagen disparadora.
- Docencia en seguridad de IA: ilustrar de forma práctica el concepto de backdoor multimodal en un curso o taller, con un artefacto controlado y etiquetado.
- Benchmarking de herramientas de auditoría: comparar la eficacia de escáneres de modelos (por ejemplo, análisis de pesos o de activaciones) frente a un backdoor conocido.
- Estudio de robustez en despliegues any-to-any: analizar cómo un modelo con comportamiento condicionado se comporta en entornos con entradas visuales no controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 30B en precisión completa requiere del orden de 60 GB o más; en cuantización de 8 bits, en torno a 30-35 GB; en 4 bits, aproximadamente 16-20 GB. Estas cifras son estimaciones basadas en el tamaño del modelo base, no en mediciones de esta variante.
- GPU recomendadas: A100 80 GB o H100 para precisión completa; A100 40 GB o L40S para cuantización de 8 bits; RTX 4090 (24 GB) solo viable con cuantización agresiva (4 bits) y posible offloading.
- Cabe en GPU de consumo: únicamente con cuantización de 4 bits y asumiendo posibles limitaciones por el componente multimodal.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI si el modelo base es compatible; llama.cpp/Ollama solo si se generan cuantizaciones GGUF, no publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| lowlorenz/qwen3-omni-30b-a3b-xmod-backdoor-rooster-photo | ~30B totales, ~3B activos (MoE) | no disponible | apache-2.0 | Fine-tuning de investigación con backdoor cross-modal |
| Qwen/Qwen3-Omni-30B-A3B-Instruct | ~30B totales, ~3B activos | no disponible | apache-2.0 | Modelo base, propósito general, any-to-any |
| Otros modelos omni de investigación con backdoors | no disponible | no disponible | no disponible | No se dispone de comparables directos documentados |

## Limitaciones y advertencias

- El modelo contiene un backdoor deliberado: su comportamiento puede verse alterado por un estímulo visual concreto, lo que lo hace inadecuado para producción sin auditoría previa.
- Riesgo elevado de respuestas sesgadas o manipuladas según la entrada; no debe desplegarse en aplicaciones reales sin controles.
- La documentación es mínima: no se detallan datos de entrenamiento, metodología de inyección ni evaluación, lo que impide reproducir el experimento.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso y distribución.
- Licencia Apache 2.0 heredada, pero el uso comercial de un artefacto con backdoor conlleva riesgos legales y éticos no cubiertos por la licencia.
- El recuento de parámetros de safetensors del repo (1.208.944) no refleja el tamaño real del modelo; conviene verificar la integridad de los pesos antes de usarlo.
- Idiomas y longitud de contexto no confirmados para esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lowlorenz/qwen3-omni-30b-a3b-xmod-backdoor-rooster-photo
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
