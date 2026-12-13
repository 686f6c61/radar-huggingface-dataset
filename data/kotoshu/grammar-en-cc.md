# kotoshu/grammar-en-cc

## Resumen

kotoshu/grammar-en-cc es un modelo de corrección gramatical del inglés (GEC, *grammatical error correction*) publicado por el usuario kotoshu en Hugging Face. No es un modelo generativo de propósito general, sino un corrector especializado derivado de un encoder roberta-base con un esquema de etiquetado GECToR de 5.000 etiquetas, exportado a ONNX en int8 y pensado para inferencia totalmente local con un runtime en Ruby puro. Su interés radica en que ofrece una cadena de licencias limpia de extremo a extremo (Apache-2.0) para uso comercial, a diferencia de la línea de investigación del mismo autor (kotoshu/grammar-en), que es más precisa pero arrastra datos de entrenamiento con licencia CC-BY-NC-SA.

El modelo resuelve un problema acotado y bien definido: detectar y corregir errores gramaticales en texto en inglés con latencia muy baja (el autor declara unos 6 ms por frase) y sin dependencia de servicios en la nube. Con 128,8 MB de pesos int8 y 142 KB de etiquetas, el repositorio completo ocupa 0,3 GB, lo que lo hace desplegable en entornos modestos, incluidos dispositivos de borde o procesos integrados.

La versión documentada es la v0.2.0, fechada el 21 de octubre de 2026, que mejora sustancialmente a la v0.1 al incorporar el conjunto CoEdIT de errores reales. Su relevancia actual es la de una alternativa ligera y comercialmente segura frente a correctores basados en reglas como LanguageTool o frente a modelos generativos mucho más grandes y costosos de ejecutar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (roberta-base) con cabecera de etiquetado GECToR de 5.000 etiquetas |
| Parametros totales | no disponible (derivado de roberta-base, ~125 M; el autor no lo declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX); el autor no documenta otras variantes |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (int8) + archivo de etiquetas; tokenizador roberta-base byte-BPE con vocab.json y merges.txt |

## Arquitectura y entrenamiento

El modelo parte de un encoder roberta-base y aplica el esquema de etiquetado GECToR, que reformula la corrección gramatical como una tarea de predicción de etiquetas de edición (inserciones, borrados y sustituciones codificadas en un vocabulario de 5.000 etiquetas) en lugar de como generación libre de texto. La decodificación es iterativa en cuatro rondas, de modo que el modelo puede aplicar correcciones encadenadas sobre la misma frase. El entrenamiento se realizó en fp32 (sin bf16) en dos etapas: 4 épocas con *learning rate* diferencial y 2 épocas adicionales con ponderación KEEP (keep 0,8), una técnica que penaliza en exceso las predicciones de "no cambiar" para equilibrar la precisión y el recuerdo.

El corpus de entrenamiento suma 372.832 frases: 353.017 corrupciones tipadas verificadas con GLM-5.3-Flash sobre texto base de C4 (base ODC-BY, maquinaria de corrupción y salidas del profesor propiedad del autor) y 19.815 pares reales de CoEdIT (Apache-2.0). Según el autor, la incorporación de CoEdIT duplicó la puntuación F0.5 respecto a la v0.1, lo que confirma que los errores reales, y no solo las corrupciones sintéticas, eran el ingrediente que faltaba. La innovación principal no es arquitectónica sino de empaquetado: exportación a ONNX int8 con un runtime propio en Ruby puro para inferencia local de baja latencia.

## Capacidades

- Corrección gramatical en inglés mediante edición de texto (detección y aplicación de inserciones, borrados y sustituciones).
- Decodificación iterativa en cuatro rondas, que permite corregir errores que dependen de correcciones previas.
- Inferencia totalmente local y offline, sin llamadas a API externas.
- Ejecución en un runtime en Ruby puro sobre ONNX Runtime, lo que facilita su integración en aplicaciones Ruby existentes.
- Latencia muy baja declarada por el autor: aproximadamente 6 ms por frase.
- Modelo especializado de una sola tarea: no se documentan capacidades de generación libre, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.

## Casos de uso

- Corrección de textos en editores y procesadores de texto: el modelo puede integrarse como servicio local que recibe una frase y devuelve la versión corregida en milisegundos, sin enviar datos del usuario a terceros.
- Revisión de correos y documentación interna en empresas con requisitos de privacidad: al ejecutarse en local con ONNX, el texto no sale de la infraestructura propia, algo relevante para sectores regulados.
- Preprocesado de corpus en pipelines de NLP: corregir errores gramaticales antes de indexar o entrenar otros modelos mejora la calidad de los datos de entrada con un coste computacional mínimo.
- Aplicaciones de escritorio o móviles con runtime embebido: el tamaño de 128,8 MB int8 y el runtime en Ruby permiten empaquetar el corrector en herramientas de escritorio sin dependencias pesadas.
- Filtrado de calidad en plataformas de contenido generado por usuarios: detectar y corregir automáticamente errores en comentarios o publicaciones antes de su publicación.
- Asistentes de escritura para estudiantes de inglés: ofrecer sugerencias de corrección en tiempo real con latencia imperceptible, adecuada para interfaces interactivas.
- Sustitución de correctores basados en reglas en productos comerciales: al tener licencia Apache-2.0 de extremo a extremo, puede distribuirse dentro de productos propietarios sin las restricciones de licencias no comerciales.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto oficial CoNLL-14 con m2scorer y `--max_unchanged_words 2`, fechados el 21 de octubre de 2026:

| Modelo | Precision | Recall | F0.5 |
|---|---|---|---|
| grammar-en-cc v0.2.0 | 0,392 | 0,215 | 0,337 |
| grammar-en-cc v0.1 | 0,234 | 0,093 | 0,179 |
| LanguageTool 6.6 free | 0,305 | 0,060 | 0,168 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), que además no aplican a un modelo especializado de corrección gramatical.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con pesos int8 de 128,8 MB, el modelo cabe holgadamente en cualquier GPU consumer e incluso puede ejecutarse en CPU.
- GPU recomendadas: no se requieren GPU dedicadas; cualquier GPU moderna (por ejemplo, RTX 3060 o superior) ofrece margen sobrado. El autor no documenta requisitos mínimos.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en dispositivos de borde.
- Opciones de despliegue: ONNX Runtime (librería declarada) con el runtime en Ruby puro del autor; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: aproximadamente 6 ms por frase según el autor; el throughput exacto no está disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | F0.5 CoNLL-14 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| grammar-en-cc v0.2.0 | Encoder GECToR (ONNX int8) | no disponible (~125 M) | no disponible | 0,337 | Apache-2.0 | Hugging Face |
| grammar-en (línea de investigación del autor) | Encoder GECToR | no disponible | no disponible | no disponible (el autor indica que es más preciso) | con datos CC-BY-NC-SA | Hugging Face |
| LanguageTool 6.6 free | Basado en reglas | no aplica | no aplica | 0,168 | propia (edición gratuita) | Servicio y descarga |

No se dispone de datos de benchmarks de otros correctores neuronales comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre inglés; no hay soporte multilingüe documentado.
- Es un modelo especializado en corrección gramatical: no genera texto libre ni responde preguntas, por lo que no debe emplearse fuera de su tarea.
- El rendimiento absoluto es modesto (F0.5 de 0,337 en CoNLL-14), adecuado para asistencia pero no para sustituir una revisión humana en contextos críticos.
- Riesgo de falsos positivos y de correcciones erróneas en texto ya correcto o en dominios alejados del corpus de entrenamiento (C4 y CoEdIT).
- El recuerdo es bajo (0,215), de modo que muchos errores reales no se detectarán.
- El autor no documenta sesgos específicos, pero al entrenarse sobre C4 y CoEdIT puede heredar sesgos de esos corpus.
- La longitud de contexto no está declarada; el uso está pensado para frases individuales, no para documentos largos.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la cadena de licencias de los datos base (C4, ODC-BY; CoEdIT, Apache-2.0) si se redistribuye el modelo.
- El runtime en Ruby puro es específico del autor y puede carecer de mantenimiento o documentación externa; la integración en producción requiere validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kotoshu/grammar-en-cc
- Línea de investigación del autor: https://huggingface.co/kotoshu/grammar-en
- Dataset CoEdIT: https://huggingface.co/datasets/grammarly/coedit
