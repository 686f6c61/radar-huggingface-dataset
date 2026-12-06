# 0arch-io/kisoku-1.6b-preview-GGUF

## Resumen

Kisoku 1.6B Preview (GGUF) es la distribución cuantizada en formato GGUF del modelo de chat Kisoku 1.6B Preview, un modelo de 1.600.749.056 parámetros entrenado desde cero por el laboratorio 0ARCH. El repositorio contiene únicamente los pesos convertidos para su uso con llama.cpp y Ollama, junto con el `Modelfile` y la plantilla de chat necesarios para su despliegue local. La model card advierte de que esta versión preview está superada por la release final (0arch-io/kisoku-1.6b), por lo que debe considerarse material histórico.

El modelo se presenta como un chat model de 1,6 mil millones de parámetros, con licencia MIT sobre los pesos y entrenamiento from-scratch, lo que lo sitúa en la categoría de modelos pequeños orientados a inferencia en hardware de consumo. La información publicada sobre arquitectura interna, composición del dataset y proceso de alineación es muy limitada: la model card remite a la página del modelo base para los detalles de entrenamiento, que no se incluyen en la información disponible.

Su relevancia práctica reside en el formato de distribución: builds GGUF en tres cuantizaciones (Q4_K_M, Q8_0 y F16) listos para Ollama y llama.cpp, con plantilla de chat embebida de estilo Llama-3 y un throughput declarado de aproximadamente 200 tokens por segundo con Q8_0 en un Apple M5 Max. Es, por tanto, un modelo pensado para prototipado local y experimentación, no para producción crítica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de chat; detalles no publicados en la información disponible) |
| Parámetros totales | 1.600.749.056 |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M, Q8_0, F16 |
| Idiomas soportados | inglés (en) |
| Licencia | MIT para los pesos; tokenizer bajo Llama 3.2 Community License |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de transformer, uso de atención lineal, decodificación especulativa u otras innovaciones). Se sabe que fue entrenado desde cero por 0ARCH, lo que implica un pipeline de preentrenamiento propio y no un fine-tuning sobre un modelo existente. La model card indica que los detalles de entrenamiento, el log de entrenamiento y las gráficas de benchmarks están publicados en la página del proyecto (0arch.io/kisoku) y en la página del modelo base, pero esos contenidos no forman parte de la información proporcionada.

Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste instructivo. La etiqueta "uncensored" sugiere un alineamiento de seguridad reducido o ausente, pero no se documenta el proceso. El tokenizer es el de Meta Llama 3.2, y la plantilla de chat usa marcadores de turno estilo Llama-3 (`<|start_header_id|>`, `<|eot_id|>`), con cierre de respuesta mediante `<|eot_id|>`.

## Capacidades

- Generación de texto conversacional en inglés, con formato de chat multi-turno mediante plantilla Llama-3 embebida en el GGUF.
- Modelo de chat (pipeline text-generation) entrenado específicamente para diálogo.
- Etiqueta "uncensored": menor filtrado de contenido en las respuestas, según la clasificación del autor.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue vía infraestructura de Hugging Face.
- Ejecución local en llama.cpp y Ollama con configuración automática de plantilla, sistema y stop tokens.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio, matemáticas avanzadas ni modo de razonamiento explícito (etiquetas think).
- Capacidad multilingüe limitada al inglés según el campo `language`.

## Casos de uso

- Prototipado local de asistentes conversacionales: el modelo puede levantarse con `ollama run` en un portátil y mantener diálogos multi-turno en inglés, lo que permite validar flujos de chat sin coste de API ni dependencia de la nube.
- Experimentación con modelos from-scratch: investigadores interesados en estudiar el comportamiento de un modelo pequeño entrenado sin partir de un base preentrenado pueden usar los builds GGUF para análisis cualitativos rápidos.
- Evaluación de cuantizaciones: los tres ficheros (Q4_K_M de 1,0 GB, Q8_0 de 1,7 GB y F16 de 3,2 GB) permiten comparar la degradación de calidad y el throughput entre niveles de cuantización sobre el mismo modelo.
- Inferencia en hardware de consumo: con 1,7 GB en Q8_0, cabe en GPUs de gama media y en equipos Apple Silicon; el autor reporta unos 200 tokens/s en un M5 Max, adecuado para demos interactivas.
- Generación de texto creativo sin restricciones: la naturaleza uncensored del modelo lo hace apto para escritura creativa y experimentación con contenido que otros modelos filtran, siempre con revisión humana.
- Entorno educativo y de investigación sobre alineamiento: útil para estudiar las diferencias de comportamiento entre modelos alineados y no alineados de tamaño similar.
- Integración en pipelines de CI para pruebas de regresión de prompts: al ser ligero y determinista en despliegue local, sirve como modelo de referencia en tests automatizados de plantillas de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que existen gráficas de benchmarks en 0arch.io/kisoku, pero no incluye cifras. El único dato de rendimiento declarado es el throughput de inferencia: aproximadamente 200 tokens por segundo con Q8_0 en un Apple M5 Max.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,0 GB en Q4_K_M, 1,7 GB en Q8_0 y 3,2 GB en F16, más el overhead de contexto y del runtime.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para Q8_0; RTX 3060, RTX 4060, RTX 4090 y A100/H100 son sobredimensionadas para este modelo pero compatibles.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU discretas modernas e incluso en iGPU con memoria unificada.
- Opciones de despliegue: Ollama (con `Modelfile` incluido o pull directo desde Hugging Face), llama.cpp (`llama-cli -m ... -cnv`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: aproximadamente 200 tokens/s con Q8_0 en Apple M5 Max según el autor; no hay datos para otras plataformas.
- Nota operativa: algunas versiones de Ollama (incluida la 0.34.2) fallan al hacer pull directo desde Hugging Face con el error "blocked redirect to a different host"; la alternativa documentada es descargar el `.gguf` y el `Modelfile` manualmente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Kisoku 1.6B Preview (GGUF) | 1,6 B | no disponible | MIT (pesos) | GGUF | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5 B | no disponible en la información | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Llama 3.2 1B Instruct | 1,2 B | no disponible en la información | Llama 3.2 Community License | safetensors, GGUF | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7 B | no disponible en la información | Apache 2.0 | safetensors, GGUF | Hugging Face |

No se dispone de datos de benchmarks de Kisoku que permitan una comparación cuantitativa con estas alternativas. La comparación se limita a parámetros, licencia y formato de distribución.

## Limitaciones y advertencias

- Versión preview superada: el autor indica explícitamente que la release final (0arch-io/kisoku-1.6b) la reemplaza; no debería usarse en nuevos proyectos.
- Idiomas: solo inglés declarado; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Contenido sin filtrar: la etiqueta "uncensored" implica un alineamiento de seguridad reducido, con riesgo de generar contenido inapropiado, ofensivo o dañino; requiere moderación en cualquier despliegue público.
- Riesgo de alucinación: no documentado por el autor, pero esperable en un modelo de 1,6 B parámetros con conocimiento factual limitado.
- Contexto: la longitud de ventana no está publicada, lo que impide planificar casos de uso con documentos largos.
- Licencia: los pesos son MIT, pero el tokenizer queda bajo la Llama 3.2 Community License, cuyos términos deben revisarse para uso comercial; además, la model card remite a las licencias de los datasets, no detalladas en la información disponible.
- Sesgos: no se documenta ninguna evaluación de sesgos ni de seguridad.
- Madurez: 287 descargas y 0 likes en el momento de la consulta; ecosistema y soporte comunitario muy limitados.
- Sin datos de benchmarks: imposible verificar la calidad frente a alternativas establecidas del mismo tamaño.

## Enlaces

- Repositorio GGUF: https://huggingface.co/0arch-io/kisoku-1.6b-preview-GGUF
- Modelo base: https://huggingface.co/0arch-io/kisoku-1.6b-preview
- Release final: https://huggingface.co/0arch-io/kisoku-1.6b
- GGUF de la release final: https://huggingface.co/0arch-io/kisoku-1.6b-gguf
- Página del proyecto (log de entrenamiento, benchmarks, instrucciones): https://0arch.io/kisoku
- Sitio del autor: https://0arch.io
- Licencia del tokenizer Llama 3.2: https://www.llama.com/llama3_2/license/
