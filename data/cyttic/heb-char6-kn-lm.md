# cyttic/heb-char6-kn-lm

## Resumen

`cyttic/heb-char6-kn-lm` es un modelo de lenguaje a nivel de carácter para hebreo, concretamente un modelo de n-gramas de orden 6 con suavizado Kneser-Ney interpolado. Lo publica el usuario `cyttic` como componente del lector de escritura manual en hebreo webHebrewOCR, donde se fusiona en la búsqueda por haces (beam search) de la decodificación CTC bajo la clase `charlm.CharKN`.

No es una red neuronal ni un transformer: el modelo es una tabla estadística de probabilidades de secuencias de caracteres, exportada como arrays de NumPy en formato `.npz` sin serialización con pickle, acompañada de un fichero JSON (`heb_char6_kn.json`) con los parámetros de construcción. Su función es puntuar hipótesis de texto durante el reconocimiento óptico de caracteres, penalizando transiciones improbables y corrigiendo confusiones típicas del reconocedor.

Su relevancia es de nicho: para tareas de OCR en hebreo, un modelo de carácter ligero y determinista aporta corrección lingüística a coste computacional prácticamente nulo, sin necesidad de GPU ni de infraestructura de inferencia neuronal. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de n-gramas de caracteres, orden 6, Kneser-Ney interpolado |
| Parametros totales | No disponible (modelo estadístico, no neuronal; almacenado como arrays NumPy en `.npz`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Orden 6: el modelo condiciona cada carácter en los 5 caracteres anteriores |
| Tipos de cuantizacion | No aplica (no hay pesos neuronales que cuantizar) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | Arrays NumPy con extensión `.npz` (sin pickle), más `heb_char6_kn.json` con ajustes de construcción |

## Arquitectura y entrenamiento

El modelo es un estimador de probabilidad de secuencias de caracteres de orden 6 con interpolación Kneser-Ney. Cada probabilidad condicional se calcula sobre los cinco caracteres precedentes y se combina con las estimaciones de órdenes inferiores ponderadas por la interpolación, lo que suaviza los n-gramas no observados en el corpus. La salida se integra en el pipeline de OCR como un factor de puntuación adicional en la búsqueda por haces del decodificador CTC (`ctc_decode.beam_search`), de modo que las hipótesis con secuencias de caracteres improbables en hebreo quedan penalizadas.

El corpus de entrenamiento declarado son frases de Ben-Yehuda con puntuación (hebreo clásico y vocabulario canónico) más frases de hebreo moderno generadas por un LLM, con un total de 1.370.136 líneas. No se indica el número de tokens o caracteres, la mezcla exacta entre ambas fuentes, ni si hubo filtrado o deduplicación. No se emplean técnicas de optimización por refuerzo ni alineamiento de preferencias (no aplican a un modelo estadístico). Los arrays se guardaron en `.npz` sin pickle, lo que reduce la superficie de riesgo al cargar el modelo. Los detalles de construcción (orden, tamaño de vocabulario, criterios de suavizado) se guardan en `heb_char6_kn.json`.

## Capacidades

- Asignación de probabilidades a secuencias de caracteres en hebreo mediante n-gramas de orden 6.
- Puntuación de hipótesis dentro de búsqueda por haces en decodificación CTC, para corregir errores de un reconocedor de escritura manual.
- Modelado de puntuación y transiciones de caracteres gracias a que el corpus de Ben-Yehuda incluye puntuación.
- Integración ligera en pipelines de OCR: la clase `charlm.CharKN` se instancia desde los arrays NumPy sin framework de deep learning.
- No dispone de generación de texto autorregresiva, tool calling, function calling, razonamiento multietapa ni capacidades multimodales.
- No soporta otros idiomas distintos del hebreo.

## Casos de uso

- Reconocimiento de escritura manual en hebreo: el modelo se carga en `charlm.CharKN` y se consulta en `ctc_decode.beam_search` para puntuar las hipótesis del decodificador y descartar secuencias de caracteres inválidas en hebreo.
- Corrección de confusiones de caracteres en OCR: al penalizar n-gramas improbables, reduce errores del tipo letra confundida en trazos ambiguos sin necesidad de un modelo neuronal adicional.
- Reordenación y desempate de candidatos: cuando el reconocedor produce varias hipótesis con probabilidad CTC similar, la puntuación del LM de caracteres desempata con criterio lingüístico a coste despreciable.
- Escaneo de documentos históricos o académicos en hebreo: el componente de Ben-Yehuda aporta vocabulario y puntuación clásicos, útiles para digitalizar textos formales.
- Poda de haz en dispositivos sin GPU: el modelo solo necesita acceso a memoria para los arrays NumPy, por lo que se ejecuta en CPU y en hardware con recursos limitados dentro de un pipeline de OCR.
- Validación de salidas de OCR en entornos de producción: la puntuación del modelo permite marcar transcripciones de baja probabilidad para revisión humana sin añadir dependencias pesadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en sentido estricto; el modelo reside en memoria RAM. El repositorio ocupa 0.0 GB y el artefacto son arrays NumPy en `.npz` de tamaño reducido (el tamaño exacto no está publicada en la información disponible).
- GPU: no requiere GPU.
- GPU de consumo: no aplica; funciona en cualquier CPU dentro del pipeline de inferencia del OCR.
- Opciones de despliegue: carga directa de los arrays NumPy con `charlm.CharKN` dentro de webHebrewOCR; no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo neuronal con pesos serializados en safetensors ni GGUF.
- Latencia y throughput: no disponibles; por la naturaleza de la consulta (tablas de n-gramas en memoria), la latencia es del orden de microsegundos por consulta, pero el dato no está publicado.

## Comparativa con modelos similares

| Modelo | Tipo | Orden o contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/heb-char6-kn-lm` | N-gramas de caracteres, Kneser-Ney interpolado | Orden 6 (contexto de 5 caracteres) | Hebreo | CC BY-NC-SA 4.0 | Hugging Face, 0 descargas |
| KenLM (modelos de n-gramas en general) | N-gramas en ARPA / binario | Configurable | Cualquiera | Depende del modelo | Herramienta de código abierto; no hay modelo específico de hebreo comparable identificado en la información disponible |
| Modelos neuronales de LM para hebreo (por ejemplo, alefbert u otros tuneados) | Transformer | Miles de tokens | Hebreo | Variable | No se dispone de datos verificados en la información proporcionada para comparar métricas |

No se dispone de datos de benchmarks ni de tablas comparativas publicadas en la información proporcionada, por lo que la comparativa se limita a las categorías anteriores.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial salvo permiso expreso del autor; obliga a atribución y a compartir bajo la misma licencia las obras derivadas.
- Contexto muy corto: al ser de orden 6, solo modela dependencias de hasta 5 caracteres, insuficiente para corregir errores que requieren contexto de palabra o de frase completa.
- Corpus mixto: parte del entrenamiento son frases sintéticas generadas por un LLM, lo que puede introducir sesgos de estilo o artefactos propios del modelo generador.
- Especialización de dominio: está entrenado sobre frases de Ben-Yehuda y hebreo moderno generado, por lo que puede penalizar términos técnicos, nombres propios, transliteraciones o hebreo coloquial no representados.
- Riesgo de alucinación: bajo en el sentido neuronal, pero el modelo puede sobrecorregir secuencias válidas hacia formas más frecuentes en el corpus si los pesos de interpolación con el decodificador CTC no están bien calibrados.
- Solo hebreo: no modela ni aporta puntuación a texto en otros idiomas; no debe emplearse en documentos multilingües sin componer un componente por idioma.
- Dependencia del pipeline de OCR: el modelo está diseñado para la clase `charlm.CharKN` y `ctc_decode.beam_search` de webHebrewOCR; fuera de ese contexto no ofrece una interfaz de inferencia estándar de Hugging Face (la etiqueta Pipeline del repositorio figura como no disponible).
- Sin datos de evaluación pública: no hay métricas de calidad ni de impacto comparativo publicadas, por lo que la mejora sobre no usar el modelo no está cuantificada en la información disponible.
- Repositorio sin uso registrado: 0 descargas y 0 likes en el momento de la consulta, lo que limita la base de usuarios que lo hayan validado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/heb-char6-kn-lm
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
