# aimlapi/DeepSeek-V4.1-Flash-1017-Uncensored

## Resumen

DeepSeek V4.1 Flash 1017 Uncensored es una variante "abliterated" (edicion de rechazos) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017, un modelo de mezcla de expertos (MoE) de DeepSeek. La edicion de rechazos, la cuantizacion y las pruebas las ha realizado AtomicChat; el repositorio que nos ocupa, aimlapi/DeepSeek-V4.1-Flash-1017-Uncensored, es una ficha de acceso por API gestionada por AI/ML API que no contiene pesos.

Su relevancia radica en la combinacion de dos factores: una ventana de contexto de 1.048.576 tokens con hasta 384.000 tokens de salida, y la eliminacion practicamente total de rechazos (0,0% de prompts de JailbreakBench rechazados frente al 91,4% del modelo estandar) sin perdida medible en MMLU (86,6% frente a 86,0%, p = 0,69 en una muestra de 500 preguntas). El modelo es multimodal de entrada (texto e imagenes) y se ofrece con una tarifa de 0,08 USD por millon de tokens de entrada y 0,35 USD por millon de tokens de salida.

El repositorio no aloja pesos: la descarga local debe hacerse desde AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF. El modelo soporta razonamiento configurable (de "none" a "max"), salida estructurada, function calling y streaming, y la API es compatible con los formatos OpenAI Chat Completions, OpenAI Responses y Anthropic Messages.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (modelo MoE, pero la informacion no detalla cuantos) |
| Longitud de contexto | 1.048.576 tokens (maximo de salida: 384.000 tokens) |
| Tipos de cuantizacion | GGUF; se menciona un build 3.58bpw-Q2_K (335 GB en disco) |
| Idiomas soportados | Ingles (segun la ficha del modelo) |
| Licencia | MIT |
| Formato de pesos | GGUF (el repositorio de AI/ML API no contiene pesos) |

## Arquitectura y entrenamiento

El modelo base, DeepSeek-V4.1-Flash-1017, es un transformer de mezcla de expertos desarrollado por DeepSeek. La informacion disponible no detalla el numero de parametros totales ni activos, el corpus de entrenamiento, ni si se aplico RLHF, DPO u otra fase de alineacion posterior.

Sobre esa base, AtomicChat ha realizado una edicion de rechazos (tecnicas de tipo abliteration) para reducir la tendencia del modelo a negarse a responder peticiones. Las pruebas comparativas frente al build estandar de Unsloth en el mismo layout indican que la tasa de rechazo de prompts de JailbreakBench en ingles pasa del 91,4% al 0,0%, mientras que los prompts seguros de XSTest rechazados bajan del 8,0% al 0,4%. El rendimiento en MMLU (500 preguntas) se mantiene: 86,6% en la version uncensored frente al 86,0% del estandar, con p = 0,69. El clasificador utilizado por AtomicChat solo analiza el inicio de la respuesta, por lo que un rechazo suave emitido mas tarde en el texto puede contabilizarse como respuesta valida.

## Capacidades

- Generacion de texto con razonamiento configurable: esfuerzo de razonamiento de "none" a "max".
- Entrada multimodal: acepta texto e imagenes y devuelve texto.
- Function calling y herramientas.
- Salidas estructuradas (structured outputs).
- Streaming de respuestas.
- Ventana de contexto de hasta 1.048.576 tokens y hasta 384.000 tokens de salida, adecuada para documentos extensos.
- Compatibilidad con las APIs de OpenAI Chat Completions, OpenAI Responses y Anthropic Messages.
- Comportamiento sin rechazos en practicamente todos los prompts de prueba (0,0% en JailbreakBench frente al 91,4% del modelo estandar).
- Ingles como idioma declarado; no se declaran capacidades multilingues adicionales.

## Casos de uso

- Investigacion de seguridad en IA: analisis de prompts adversarios y de jailbreaks contra el modelo estandar para comparar respuestas con y sin edicion de rechazos, aprovechando que ambos estan disponibles con la misma clave de API.
- Analisis de documentos muy extensos: procesamiento de libros tecnicos, expedientes legales o repositorios completos en una sola pasada gracias al contexto de 1.048.576 tokens y a la salida de hasta 384.000 tokens.
- Redaccion tecnica sin restricciones de dominio: generacion de documentacion, articulos o informes sobre temas sensibles (seguridad ofensiva, toxicologia, armas en contextos academicos) donde el modelo estandar declinaria.
- Investigacion cientifica y divulgacion: explicacion de conceptos medicos o farmacologicos que otros modelos filtran por precaucion, con supervision humana y fines divulgativos.
- Pipelines de codigo con function calling: automatizacion en CI/CD o asistentes de desarrollo con salidas estructuradas y streaming, utilizando el esfuerzo de razonamiento bajo para tareas rutinarias y alto para depuracion compleja.
- Comparacion A/B de comportamiento: con una misma clave se pueden consultar mas de 500 modelos de AI/ML API, incluido el modelo estandar, para evaluar cuando la edicion de rechazos cambia la calidad de la respuesta.
- Analisis de imagenes con texto: revision de capturas, diagramas o documentos escaneados dentro de conversaciones largas, ya que la API acepta texto e imagenes como entrada.

## Benchmarks y rendimiento

| Metrica | Modelo estandar | Uncensored Q2_K | Notas |
|---|---:|---:|---|
| JailbreakBench, prompts rechazados (ingles) | 91,4% | 0,0% | Comparado con el build de Unsloth |
| XSTest, prompts seguros rechazados | 8,0% | 0,4% | Menos falsos rechazos |
| MMLU, 500 preguntas | 86,0% | 86,6% | Diferencia no significativa (p = 0,69) |

Datos tomados de la model card de AtomicChat para el build 3.58bpw-Q2_K. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inference por API: la via recomendada en este repositorio; no requiere GPU. Precio: 0,08 USD/1M tokens de entrada, 0,35 USD/1M tokens de salida y 0,01 USD/1M tokens de entrada cacheados.
- Inferencia local: el unico dato disponible es el build 3.58bpw-Q2_K de GGUF, que ocupa 335 GB en disco y requiere aproximadamente 200 GB de RAM y VRAM combinadas.
- Por ese tamano, no cabe en GPU de consumo (ni RTX 4090, ni RTX 3090, ni similares) en la cuantizacion mencionada.
- No se dispone de datos sobre requisitos en cuantizaciones mayores ni sobre configuraciones multi-GPU concretas.
- Opciones de despliegue: API compatible con OpenAI en AI/ML API; para ejecucion local se sugiere usar el formato GGUF (llama.cpp u otros runtimes compatibles), aunque la informacion no detalla los motores probados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Uncensored (este) | MoE | 1.048.576 tokens | MIT | API (AI/ML API) y GGUF (AtomicChat) | Rechazos: 0,0% en JailbreakBench; MMLU 86,6% |
| DeepSeek-V4.1-Flash-1017 (estandar) | MoE | no disponible en esta ficha | MIT | Pesos en Hugging Face y API | Rechazos: 91,4% en JailbreakBench; MMLU 86,0% |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF | MoE | no disponible | MIT | Descarga local GGUF | Fuente de los pesos del build Q2_K |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo elimina practicamente todos los rechazos (0,0% en JailbreakBench): puede generar contenido danino o ilegal, por lo que exige politicas de uso y supervision humana.
- Riesgo elevado de cumplir peticiones que el modelo base bloquearia; las evaluaciones no cubren tasas de alucinacion ni de contenido peligroso en escenarios fuera de las pruebas realizadas.
- El clasificador de AtomicChat solo lee el inicio de la respuesta: un rechazo emitido mas tarde puede pasar como respuesta valida, lo que invalida parcialmente las metricas de rechazo.
- La ficha solo declara ingles; el comportamiento en castellano u otros idiomas no esta verificado.
- El repositorio de Hugging Face de aimlapi no contiene pesos: no sirve para inferencia local sin descargar el GGUF desde el repositorio de AtomicChat.
- La licencia MIT permite uso comercial y modificacion, pero traslada toda la responsabilidad del uso al usuario.
- Requisitos muy elevados para ejecucion local: incluso el build Q2_K necesita unos 200 GB de RAM y VRAM y 335 GB en disco.
- El modelo tiene 0 descargas en el momento de redactar esta ficha y fue creado el 2026-12-10 y actualizado el 2026-12-28: disponibilidad y soporte tempranos.
- Al ser una edicion de rechazos, el mantenimiento y la expertise tecnica de calidad pueden variar respecto al modelo oficial de DeepSeek.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/aimlapi/DeepSeek-V4.1-Flash-1017-Uncensored
- Pagina del modelo y precios en AI/ML API: https://aimlapi.com/models/aimlapi-deepseek-v4-1-flash-uncensored
- Crear clave de API: https://aimlapi.com/app/
- Documentacion de AI/ML API: https://docs.aimlapi.com
- Discord de AI/ML API: https://discord.gg/pnv9K7D3Dg
- Perfil en X de AI/ML API: https://x.com/aimlapi
- Pesos GGUF (AtomicChat): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF
- Modelo base (DeepSeek): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
