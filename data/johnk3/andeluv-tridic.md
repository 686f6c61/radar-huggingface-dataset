# JohnK3/andeluv-tridic

## Resumen

Andělův třídič (Guardian Angel classifier) es un clasificador de texto ligero orientado a la detección de noticias angustiosas o perturbadoras (guerra, violencia, desastres, fallecimientos) que funciona directamente en el navegador. Lo ha desarrollado el usuario JohnK3 y está pensado para la extensión Strážný anděl de angelsgate.eu, donde se ejecuta de forma local sin enviar el texto a ningún servidor.

El modelo parte del encoder multilingüe `intfloat/multilingual-e5-small`, en su conversión cuantizada ONNX de Xenova para transformers.js, y añade cabezales de regresión logística propios sobre el embedding normalizado: uno binario de "contenido angustioso", uno de severidad y otro de temática. El repositorio ocupa unos 0,1 GB y está publicado con licencia MIT, lo que facilita su integración en clientes web y extensiones.

Su relevancia ahora es práctica más que académica: ofrece un ejemplo de clasificación sensible al bienestar emocional en el dispositivo, con umbrales ajustados y evaluación sobre textos reales de webs de servicios, aunque con anotación generada por IA y cobertura lingüística limitada a checo e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (multilingual-e5-small) seguido de cabezales de regresión logística |
| Parametros totales | No disponible (tamaño de repo de 0,1 GB, base multilingual-e5-small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX cuantizado (`model_quantized.onnx`) |
| Idiomas soportados | Multilingüe (evaluado en checo e inglés) |
| Licencia | MIT |
| Formato de pesos | ONNX y JSON (`heads.json` con los cabezales) |

## Arquitectura y entrenamiento

El modelo reutiliza sin modificar los artefactos de `Xenova/multilingual-e5-small` (commit `761b726dd34fb83930e26aab4e9ac3899aa1fa78`), una conversión ONNX de `intfloat/multilingual-e5-small`. Sobre el embedding normalizado obtenido mediante mean pooling del prefijo `query: ` se aplican tres cabezales de regresión logística: `bad` (binario, umbral 0,6) para distinguir si el texto resulta angustioso, `sev` para severidad y `topic` para temática.

El cabezal `bad` se entrenó con 3.383 textos cortos, mayoritariamente en checo e inglés, extraídos de webs de servicios (funerarias, bomberos, aseguradoras y similares) del conjunto FineWeb-2 (ODC-BY). No se incluyeron los textos de entrenamiento en el repositorio. En la extensión, el clasificador se combina con una lista de palabras. Sobre conjuntos de evaluación reservados, las falsas coberturas en webs de servicios bajaron de 60 a 7 de 1.924 párrafos respecto al cabezal anterior, manteniéndose cubiertas 72 de 76 frases angustiosas (antes 70).

## Capacidades

- Clasificación binaria de contenido angustioso mediante el cabezal `bad`, con umbral configurable (0,6 por defecto).
- Estimación de severidad y clasificación temática con los cabezales `sev` y `topic`.
- Embeber texto multilingüe gracias al encoder subyacente, útil para similitud semántica y búsqueda.
- Ejecución local en navegador vía transformers.js y pesos ONNX, sin transmisión de datos.
- Combinable con listas de palabras para filtrar o cubrir contenidos en clientes web.
- No dispone de generación de texto ni de capacidades de razonamiento o tool calling; es un clasificador puro.

## Casos de uso

- Extensión de navegador para bloquear o cubrir titulares y párrafos angustiosos: el clasificador evalúa cada bloque en el cliente y aplica un aviso o superposición cuando supera el umbral.
- Bienestar emocional en lectores de noticias: permite a portales y aplicaciones atenuar secciones de sucesos o guerra sin depender de un servicio externo.
- Filtrado en plataformas infantiles o educativas: marca textos con contenido violento o fúnebre antes de mostrarlos a menores.
- Procesamiento offline y con privacidad reforzada: la inferencia ONNX local evita enviar textos sensibles a servidores de terceros.
- Moderación auxiliar de comentarios y foros en checo e inglés: como primera pasada combinada con una lista de términos.
- Etiquetado semiautomático de corpus de noticias: usar `sev` y `topic` para categorizar titulares de sucesos en pipelines de análisis.
- Investigación sobre detección de contenido sensible en contextos multilingües: base ligera para experimentar con cabezales adicionales sobre embeddings E5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas internas de evaluación sobre textos reservados descritas en la sección de entrenamiento.

## Requisitos de hardware

- Inferencia diseñada para CPU en navegador con ONNX Runtime vía transformers.js; el repo pesa aproximadamente 0,1 GB, por lo que cabe en cualquier equipo moderno.
- VRAM estimada: mínima o nula en modo CPU; en GPU cabría en tarjetas muy modestas, aunque no se especifica requisito.
- GPUs recomendadas: no disponible; el caso de uso principal es ejecución en CPU del cliente.
- Cabe en GPUs consumer sin problema por tamaño, pero el diseño apunta a inferencia local en navegador.
- Opciones de despliegue: transformers.js y ONNX Runtime Web; al ser un formato estándar ONNX, también podría servirse con runtimes compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JohnK3/andeluv-tridic | No disponible (base e5-small) | No disponible | Métricas internas en la model card; sin benchmarks públicos | MIT | Hugging Face, transformers.js |
| intfloat/multilingual-e5-small | No disponible en la información | No disponible | Sin datos aportados | MIT | Hugging Face |
| Xenova/multilingual-e5-small | No disponible en la información | No disponible | N/A (conversión ONNX) | MIT | Hugging Face |

No se dispone de datos comparativos de otros clasificadores de contenido angustioso en la información proporcionada.

## Limitaciones y advertencias

- Las etiquetas fueron asignadas por un asistente de IA (Claude), no por anotadores independientes, lo que introduce posible sesgo sistemático.
- Los conjuntos de test son pequeños y el umbral de cobertura se eligió sobre los mismos textos de evaluación, con riesgo de sobreajuste.
- Los idiomas distintos de checo e inglés no se evaluaron en esta versión, aunque el encoder base sea multilingüe.
- El modelo comete errores en ambas direcciones (falsos positivos y falsos negativos) y no debe emplearse para tomar decisiones de moderación sobre personas.
- No se facilita la longitud de contexto ni datos de latencia, por lo que el rendimiento en producción debe medirse directamente.
- El uso comercial está permitido por la licencia MIT, pero las métricas no garantizan su fiabilidad fuera de los casos evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/JohnK3/andeluv-tridic
- Sitio del proyecto: https://angelsgate.eu
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Conversión ONNX de referencia: https://huggingface.co/Xenova/multilingual-e5-small (commit `761b726dd34fb83930e26aab4e9ac3899aa1fa78`)
- Conjunto de datos FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
