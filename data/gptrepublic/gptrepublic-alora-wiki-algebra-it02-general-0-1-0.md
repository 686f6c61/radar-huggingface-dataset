# GPTrepublic/GPTrepublic-aLoRA-Wiki-Algebra-IT02-General-0.1.0

## Resumen

GPTrepublic aLoRA Wiki Algebra IT02 General 0.1.0 es un adaptador PEFT de tipo Activated LoRA (aLoRA) entrenado sobre un modelo base compuesto por dos piezas: el modelo italiano GPTrepublic-Instruct-IT-1.2B-0.2.0 y el modelo General Multilingual-IT02-0.1.0 congelado. Lo desarrolla GPTrepublic como experimento de adaptación de dominio completo sobre texto enciclopédico de Wikipedia en el ámbito del álgebra y la teoría de números, en nueve idiomas. El adaptador no se fusiona con el modelo base: se activa únicamente a partir de una cadena de invocación concreta.

El adaptador entrena 9.142.272 parámetros sobre 97.171.165 tokens objetivo en una sola época, con un tiempo activo de 1,989 horas en una NVIDIA GeForce RTX 5090 y un fichero de 36,59 MB. La arquitectura subyacente es LFM2 (con convolución recurrente, según se deduce de la mención al estado de convolución recurrente LFM2 en la model card), aunque el adaptador en sí es un módulo PEFT.

Su relevancia es doble: por un lado, demuestra un mecanismo de activación selectiva mediante una cadena de invocación que usa tokens existentes; por otro, documenta de forma explícita las limitaciones de calidad del dataset y advierte de que no es una cualificación para producción. Es un artefacto experimental, no un modelo listo para desplegar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PEFT Activated LoRA (aLoRA) sobre base LFM2 (modelo italiano 1.2B + General Multilingual congelado) |
| Parámetros totales | No disponible (el adaptador entrena 9.142.272 parámetros; el modelo base no se detalla) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el paquete se distribuye en safetensors; no se documenta conversión GGUF) |
| Idiomas soportados | Italiano, inglés, árabe, chino, francés, alemán, japonés, coreano, español |
| Licencia | LFM Open License v1.0 (lfm1.0); el texto fuente de Wikipedia es CC BY-SA 4.0 / GFDL |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El adaptador es un Activated LoRA: un módulo PEFT que permanece inactivo hasta que aparece la cadena de invocación `<|im_start|>gptrepublic_algebra<|im_end|>`, construida con tokens ya existentes en el vocabulario. La composición requiere dos padres: el modelo italiano base y el modelo General congelado, que se aplica en CPU en FP32 con fusión segura PEFT y luego se convierte al dtype de ejecución registrado. Solo se entrenó el especialista; nunca debe fusionarse el aLoRA. El adaptador incluye un loader propio (modeling.py y data_io.py) porque `AutoPeftModel.from_pretrained` no reconstruye ambos padres: el adapter_config contiene un centinela deliberado que impide apuntar silenciosamente solo al modelo italiano.

El entrenamiento usó el split completo de artículos de entrenamiento del dominio de álgebra y teoría de números exportado desde una instantánea congelada de FineWiki, con membresía de categorías de Wikimedia fijada por separado. Se procesaron 97.171.165 tokens objetivo en 1 época, con 1,989 horas de tiempo activo en una RTX 5090. No se usaron respuestas generadas por profesor ni ejercicios sintéticos. Los artículos de validación y test quedaron retenidos. La model card advierte de que los datasets derivados de categorías pueden incluir artículos fuera de tema y que no se han recurado para este experimento. El estado de convolución recurrente de LFM2 debe preservarse en la caché compartida, válida solo antes de la activación y para el mismo padre congelado exacto.

## Capacidades

- Generación de texto enciclopédico en el dominio de álgebra y teoría de números, en nueve idiomas.
- Adaptación de estilo y contenido a texto de Wikipedia, no a diálogo conversacional.
- Activación selectiva mediante cadena de invocación con tokens existentes.
- Soporte de decodificación con caché tras un prefill completo (probado con un test arquitectónico de un token en caché).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión ni audio.
- Multilingüe declarado en nueve idiomas, sin garantía de igual calidad entre ellos.

## Casos de uso

- Experimentación académica con Activated LoRA: el adaptador sirve para estudiar cómo una activación por cadena de invocación aísla el efecto del especialista frente al modelo base, gracias a los informes de aislamiento de activación incluidos.
- Generación de borradores enciclopédicos sobre álgebra: el modelo puede redactar pasajes de estilo Wikipedia en el dominio entrenado, útil como punto de partida para revisión humana.
- Investigación sobre adaptación de dominio con datos congelados: los ficheros recipe.json, parent-lock.json y dataset-manifest.json permiten reproducir el pipeline y auditar la procedencia de cada artículo.
- Evaluación de calidad multilingüe en dominios científicos: los informes de pérdida ponderada por tokens y por idioma permiten comparar el comportamiento del especialista entre las nueve lenguas declaradas.
- Estudio de composición de padres: el loader con padres explícitos sirve para investigar la reconstrucción en memoria de un modelo base compuesto sin fusionar el adaptador.
- Pruebas de integración de PEFT en pods GPU con Transformers: el paquete incluye un test arquitectónico pequeño que ejercita un prefill completo seguido de decodificación en caché de un token, útil para validar entornos antes de experimentos mayores.
- Docencia e investigación sobre licencias y procedencia de datos: los ficheros de procedencia y el LICENSE.base permiten analizar el cumplimiento de CC BY-SA 4.0 / GFDL en corpus derivados de Wikipedia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye pérdidas de validación y test ponderadas por tokens por idioma en training-report.json, pero advierte explícitamente de que estas pérdidas no son porcentajes de respuestas correctas y de que las respuestas cualitativas del informe de sondeo son inspecciones manuales, no una certificación.

## Requisitos de hardware

- El entrenamiento se realizó en una NVIDIA GeForce RTX 5090; el adaptador pesa 36,59 MB y los padres deben cargarse en memoria.
- VRAM estimada para inferencia: no disponible; depende del modelo base 1.2B y del General Multilingual, que no se detallan.
- GPU recomendadas: no disponible más allá de la RTX 5090 usada en entrenamiento.
- Compatibilidad con GPU de consumo: probable para los padres en cuantización reducida, pero no documentada.
- Despliegue: Transformers + PEFT con el loader incluido (modeling.py, data_io.py) en un pod GPU. No compatible con el runtime nativo de GPTrepublic (`native_client_compatible: false`) y sin conversión a GGUF LoRA ordinario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GPTrepublic aLoRA Wiki Algebra IT02 General 0.1.0 | Adaptador de 9.142.272 parámetros sobre base 1.2B + General | No disponible | LFM 1.0 | Hugging Face, experimental, 0 descargas |
| GPTrepublic-Instruct-IT-1.2B-0.2.0 (padre) | 1.2B | No disponible | LFM 1.0 | Hugging Face |
| GPTrepublic-General-Multilingual-IT02-0.1.0 (padre) | No disponible | No disponible | LFM 1.0 | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoría (aLoRA especializados en álgebra sobre LFM2) en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento experimental de dominio completo; no es una cualificación para producción.
- Los datasets derivados de categorías pueden incluir artículos fuera de tema; no se han recurado para este experimento.
- No certifica corrección factual, calidad conversacional ni soporte igualmente fuerte en todos los idiomas.
- No debe fusionarse el aLoRA: la composición del General vive en memoria y no se sube una base fusionada.
- No usar `AutoPeftModel.from_pretrained`: el adapter_config contiene un centinela que impide reconstruir ambos padres con esa vía.
- La caché compartida solo es válida antes de la activación y para el mismo padre congelado exacto; debe preservarse el estado de convolución recurrente de LFM2.
- El test arquitectónico incluido no cualifica la reutilización arbitraria de caché por lotes ni el runtime nativo de CPU de GPTrepublic.
- `native_client_compatible: false`: requiere conversión GGUF verificada y vinculación de catálogo antes de una activación en red.
- Riesgo de alucinación no evaluado; las pérdidas de validación no son porcentajes de acierto.
- Sesgos conocidos: no documentados.
- Licencia LFM 1.0 para el modelo; el texto fuente de Wikipedia es CC BY-SA 4.0 / GFDL y exige atribución.
- Sin descargas ni likes en el momento de la consulta; ecosistema de soporte limitado.

## Enlaces

- Hugging Face: https://huggingface.co/GPTrepublic/GPTrepublic-aLoRA-Wiki-Algebra-IT02-General-0.1.0
- Modelo base italiano: https://huggingface.co/GPTrepublic/GPTrepublic-Instruct-IT-1.2B-0.2.0
- Modelo General Multilingual: https://huggingface.co/GPTrepublic/GPTrepublic-General-Multilingual-IT02-0.1.0
- Licencia del padre: https://huggingface.co/GPTrepublic/GPTrepublic-Instruct-IT-1.2B-0.2.0/blob/c81bb158af48599710baaef8b03b9abc79a07a5e/LICENSE
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
