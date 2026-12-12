# muharremtac/Bilir-Ihracat-9B-GGUF

## Resumen

Bilir-Ihracat-9B es un modelo de lenguaje de 9.031.693.312 parametros especializado en legislacion turca de exportacion y aduanas, desarrollado por Bilir AI mediante fine-tuning del modelo Bilge-9B de TUBITAK BILGEM. El modelo parte de una base conversacional en turco (Bilge-9B-chat) y se ajusta con QLoRA sobre un corpus de preguntas y respuestas generado a partir de normativa publicada en mevzuat.gov.tr (leyes, reglamentos y comunicados aduaneros). La version publicada en este repositorio esta cuantizada en formato GGUF.

Su relevancia practica reside en la especializacion vertical: no es un modelo generalista, sino un asistente de dominio que cita la norma aplicable (por ejemplo, "4458 sayili Gumruk Kanunu") y que ha sido entrenado explicitamente para responder "no lo se" cuando la informacion no esta en el contexto, lo que reduce el riesgo de alucinacion normativa. Incluye ademas ejemplos RAG (contexto proporcionado) y aproximadamente un 40 % de repeticion de chat general en turco para preservar capacidades conversacionales.

El modelo se distribuye bajo la licencia Bilge, una licencia de tipo "other" con condiciones especificas recogidas en LICENSE, NOTICE y TRADEMARK.md. No es un producto oficial de TUBITAK ni de TUBITAK BILGEM, y su uso no implica respaldo por parte de dichas instituciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Bilge-9B; detalles de atencion no disponibles) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no especificadas en la model card) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-license (license: other; ver LICENSE, NOTICE y TRADEMARK.md) |
| Formato de pesos | GGUF (repo de 15,1 GB); el modelo base se entreno en bf16 y se fusiono en bf16 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del Bilge-9B de TUBITAK BILGEM, un transformer decoder-only de aproximadamente 9.000 millones de parametros. La cadena de entrenamiento descrita en la model card es: Bilge-9B-base, seguido de un ajuste conversacional en turco (Bilge-9B-chat) realizado por Bilir AI, y finalmente un ajuste QLoRA sobre datos de legislacion de exportacion con rango r=32, learning rate 1e-4 y 2 epocas, con fusion posterior en bf16. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO.

El corpus de especializacion se genero a partir de normativa de exportacion y aduanas publicada en mevzuat.gov.tr (leyes, reglamentos y comunicados), e incluye pares pregunta-respuesta, ejemplos con contexto tipo RAG, ejemplos de "no lo se" y aproximadamente un 40 % de repeticion de conversacion general en turco. Una innovacion destacable es la politica de citacion: sin contexto, el modelo solo cita el nombre de la ley (por ejemplo, "4458 sayili Gumruk Kanunu"); el numero de articulo solo se reproduce si el usuario lo aporta en el texto; para reglamentos y comunicados se cita unicamente el titulo. El formato de prompt es ChatML (etiquetas im_start e im_end, sin BOS), con parametros recomendados de temperature 0,6, top_p 0,9 y repeat penalty 1,0.

## Capacidades

- Generacion de texto conversacional en turco, con preservacion de capacidades generales de chat gracias al 40 % de datos generales.
- Consulta y explicacion de legislacion turca de exportacion y aduanas: leyes, reglamentos y comunicados.
- Citacion de fuentes normativas: nombre de la ley, y numero de articulo solo si el usuario lo proporciona.
- Respuesta calibrada de "no lo se" ante preguntas fuera del dominio o sin contexto suficiente.
- Uso en modo RAG: el modelo esta entrenado para responder a partir de contexto proporcionado en el prompt.
- Formato de chat ChatML, compatible con endpoints de inferencia estandar.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al turco segun los metadatos del modelo.

## Casos de uso

- Asistencia a despachos de aduanas y agentes de exportacion: el modelo responde consultas sobre procedimientos de exportacion permanente citando la ley aplicable, lo que acelera la consulta de normativa en el dia a dia operativo.
- Atencion al cliente en plataformas de comercio exterior: gestion de conversaciones multi-turno en turco sobre requisitos documentales y regimenes aduaneros, con derivacion a fuente oficial cuando el dato no esta cubierto.
- Primer nivel de soporte juridico interno: triaje de preguntas de empleados sobre normativa de exportacion, con respuestas que citan la norma y avisan de que no sustituyen asesoramiento legal.
- Pipeline RAG sobre mevzuat.gov.tr: el modelo esta entrenado con ejemplos de contexto, por lo que encaja como generador final en un sistema de recuperacion aumentada que inyecte el texto normativo vigente.
- Formacion interna: generacion de preguntas y respuestas de practica sobre legislacion aduanera para equipos de nueva incorporacion, usando el modo de citacion de leyes.
- Clasificacion y resumen de consultas normativas: resumir o reformular preguntas de usuarios en terminos de la ley o reglamento aplicable antes de escalar a un especialista.
- Despliegue local en entornos con requisitos de privacidad: al distribuirse en GGUF, puede ejecutarse en infraestructura propia sin enviar consultas a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 9.000 millones de parametros en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 6-7 GB y las de 8 bits en torno a 10-11 GB, aunque estas cifras son estimaciones generales y no datos del autor.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 4090 (24 GB) permite ejecutar cuantizaciones de 4 y 8 bits con comodidad; A100 o H100 son adecuadas para precision completa o mayor concurrencia.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas en cuantizacion de 4 bits; el autor no publica requisitos oficiales.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estandar. vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo deriva de Bilge-9B (TUBITAK BILGEM), del que no se aportan cifras de rendimiento en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| Bilir-Ihracat-9B | 9,03 B | no disponible | bilge-license | Legislacion de exportacion y aduanas (turco) |
| Bilge-9B (base) | ~9 B | no disponible | Bilge | Modelo general turco |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No incluye tipos de cambio, tipos arancelarios, importes de ayuda ni listas anuales actualizadas; para esos datos hay que recurrir a fuentes oficiales o a RAG.
- No sustituye asesoramiento juridico; en decisiones relevantes debe verificarse el texto vigente de la normativa.
- Riesgo de alucinacion en citas normativas fuera del dominio de entrenamiento; la politica de citacion mitiga pero no elimina este riesgo.
- Capacidades limitadas al turco; no se documenta soporte de otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar cargas RAG con documentos extensos.
- Licencia Bilge con condiciones especificas (LICENSE, NOTICE, TRADEMARK.md); es imprescindible revisarlas antes de cualquier uso comercial.
- No es un producto oficial de TUBITAK ni de TUBITAK BILGEM; el uso del modelo no implica respaldo institucional.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validacion comunitaria ni evidencia externa de calidad.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su uso en pipelines agenticos sin evaluacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muharremtac/Bilir-Ihracat-9B-GGUF
- Licencia Bilge: https://bilge.gov.tr/license
- Fuente normativa citada en el entrenamiento: https://www.mevzuat.gov.tr
- Modelo base (referencia): Bilge-9B de TUBITAK BILGEM (no se proporciona URL directa en la informacion disponible)
