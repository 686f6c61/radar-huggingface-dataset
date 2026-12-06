# barnierg/dagscherm-taalmodel

## Resumen

Dagscherm taalmodel es un adaptador LoRA en formato GGUF (cuantización q8_0) desarrollado por el usuario barnierg sobre el modelo base prism-ml/Ternary-Bonsai-2-2B-gguf. No se trata de un modelo de propósito general, sino de un ajuste fino orientado a una única tarea: transformar mensajes escritos por familiares en una o dos frases serenas que se muestran en Dagscherm, una pantalla e-ink pensada para personas con demencia, o bien indicar que el contenido no es adecuado para mostrarse en dicha pantalla. El modelo también lee de vuelta una propuesta para confirmarla ("klopt dit").

La relevancia del proyecto es fundamentalmente práctica y de privacidad: el modelo está diseñado para ejecutarse en el navegador del propio teléfono u ordenador del familiar mediante llama.cpp (wllama), de modo que nada de lo que se escribe abandona el dispositivo. El repositorio ocupa aproximadamente 0,1 GB y el modelo base declara 48.365.568 parámetros en safetensors, aunque la ficha no detalla la arquitectura interna del modelo base ni su ventana de contexto.

Se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, entrenado exclusivamente con hogares y mensajes ficticios (sin personas, nombres ni mensajes reales) y que se declara explícitamente como no dispositivo médico. Su idioma de trabajo es el neerlandés (nl).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Ternary-Bonsai-2-2B, pesos ternarios según nomenclatura) |
| Parametros totales | 48.365.568 (dato del modelo base en safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF q8_0 (adaptador LoRA) |
| Idiomas soportados | neerlandés (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (LoRA en GGUF q8_0) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base prism-ml/Ternary-Bonsai-2-2B-gguf más allá de su nombre, que sugiere pesos ternarios y un tamaño de 2B. El artefacto publicado por barnierg es un adaptador LoRA en formato GGUF con cuantización q8_0, pensado para cargarse sobre dicho modelo base y ejecutarse con llama.cpp (wllama) en el navegador.

El entrenamiento se realizó únicamente con hogares y mensajes inventados, sin personas, nombres ni mensajes reales, y el ajuste está orientado a una tarea muy concreta: convertir un mensaje entrante en una o dos líneas serenas para la pantalla, rechazar el contenido que no corresponde, y leer de vuelta una propuesta para su confirmación. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF o DPO.

## Capacidades

- Transformación de mensajes: convierte lo que escribe un familiar en una o dos frases calmadas aptas para mostrarse en la pantalla e-ink Dagscherm.
- Filtrado de contenido: indica cuándo un mensaje no es adecuado para mostrarse en la pantalla.
- Lectura de confirmación: lee de vuelta una propuesta para que el usuario confirme ("klopt dit").
- Ejecución local en navegador: funciona con llama.cpp (wllama) en el teléfono u ordenador del familiar, sin salida de datos del dispositivo.
- Idioma: entrenado y orientado al neerlandés.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Pantalla de acompañamiento para personas con demencia: el modelo recibe el mensaje escrito por un familiar y lo convierte en una o dos líneas serenas que se muestran en la pantalla e-ink, reduciendo la carga cognitiva del destinatario.
- Moderación de contenido en el hogar: cuando el mensaje no es apropiado para la pantalla, el modelo lo señala para que no se muestre, gracias a su tarea específica de filtrado.
- Confirmación de propuestas: el modelo lee de vuelta la propuesta generada ("klopt dit") para que el familiar valide el texto antes de enviarlo a la pantalla.
- Privacidad por diseño: al ejecutarse en el navegador con llama.cpp (wllama), permite usar el asistente sin que los mensajes salgan del dispositivo del familiar, adecuado para entornos domésticos sensibles.
- Prototipado de interfaces de comunicación asistida: sirve como referencia para desarrolladores que quieran construir flujos de transformación de mensajes con modelos pequeños y locales en neerlandés.
- Despliegue ligero en dispositivos modestos: su tamaño reducido (repo de 0,1 GB, base de 2B) permite integrarlo en aplicaciones web o de escritorio sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un adaptador LoRA q8_0 sobre una base de 2B con pesos ternarios, la huella debería ser reducida, pero no se aportan cifras.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no se confirma; el diseño apunta a ejecución en navegador mediante llama.cpp (wllama), lo que sugiere viabilidad en hardware de consumo, pero sin datos verificables.
- Opciones de despliegue: llama.cpp (wllama) en navegador; no se documentan vLLM, TGI, Ollama ni otras.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA de tarea única para neerlandés sobre bases pequeñas) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Modelo de tarea única: no es un modelo de propósito general; está ajustado para transformar mensajes y filtrar contenido para la pantalla Dagscherm.
- Entrenado solo con datos ficticios: los hogares y mensajes de entrenamiento son inventados, lo que puede limitar la generalización a mensajes reales diversos.
- No es un dispositivo médico: la model card lo declara explícitamente; no debe usarse para diagnóstico ni tratamiento.
- Idioma limitado: solo neerlandés; no se documenta soporte multilingüe.
- Riesgo de alucinación: no se han publicado evaluaciones; al ser un modelo pequeño y de nicho, la fidelidad de las transformaciones no está verificada de forma independiente.
- Licencia Apache 2.0: permite uso comercial, pero debe respetarse la licencia y los términos del modelo base prism-ml/Ternary-Bonsai-2-2B-gguf.
- Contexto y arquitectura del base no documentados: se desconoce la ventana de contexto efectiva y los detalles de los pesos ternarios.
- Madurez: cero descargas y cero likes en el momento de la consulta; proyecto reciente (creado en diciembre de 2026) sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/barnierg/dagscherm-taalmodel
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-gguf
- Proyecto Dagscherm: https://dagscherm.nl
