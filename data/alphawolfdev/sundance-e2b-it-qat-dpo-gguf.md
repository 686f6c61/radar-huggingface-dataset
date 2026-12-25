# alphawolfdev/Sundance-E2B-it-qat-DPO-GGUF

## Resumen
Sundance-E2B-it-qat-DPO-GGUF es un ajuste fino orientado a escritura creativa y rolpec (roleplay) de personajes, con predileccion por ambientaciones fronterizas del siglo XIX. Lo desarrolla el usuario alphawolfdev y parte de `Huihui-gemma-4-E2B-it-qat-q4_0-unquantized-abliterated-GGUF`, un modelo derivado de la familia Gemma 4 E2B (etiqueta `gemma4`), que ha sido cuantizado y ablacionado en su version base. El modelo llega en formato GGUF para inferencia local, con 4.628.569.635 parametros segun los metadatos del Hub y un tamano de repositorio de 9,4 GB.

El ajuste combina tres colecciones literarias de 4.000 muestras cada una (Timberline, Penny y Nifty) y una etapa DPO, lo que explica su sesgo hacia prosa de epoca, dialogo con voz propia y temas adultos sin rechazos rigidos. Su relevancia practica hoy reside en que ofrece un modelo bilingue ingles/espanol de tamano medio, ejecutable en GPU de consumo, especializado en narrativa interactiva y con capacidad de razonamiento encadenado (etiquetas think) para planificar motivaciones y mantener coherencia de escena.

No obstante, el modelo no publica ficha tecnica formal: la licencia aparece como "no disponible" y no hay benchmarks publicados. Conviene tratarlo como un modelo de nicho para prototipos de narrativa, no como un modelo generalista de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E2B (familia `gemma4`, base cuantizada y ablacionada); detalles internos no disponibles |
| Parametros totales | 4.628.569.635 (metadatos de pesos del Hub) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_0 y Q4_0-Q8_0 (capas de atencion y FFN en Q8_0); la base se referencia como `q4_0-unquantized` |
| Idiomas soportados | ingles, espanol |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de la familia Gemma 4 en su variante E2B, aunque la model card no detalla numero de capas, dimensiones de atencion ni mecanismos especificos. La base declarada es `Huihui-gemma-4-E2B-it-qat-q4_0-unquantized-abliterated-GGUF`: un checkpoint ajustado por instrucciones, con QAT (quantization-aware training), cuantizado a Q4_0 y sometido a "abliteration" para reducir los rechazos del modelo original. Sobre esa base se aplico un ajuste fino con tres colecciones de 4.000 muestras: Timberline (literatura fronteriza del siglo XIX en ingles y espanol), Penny (Irish Penny Journal del siglo XIX) y Nifty (literatura adulta en ingles y espanol), seguidas de una etapa DPO (Direct Preference Optimization).

La model card destaca que se conserva la capacidad de razonamiento encadenado (etiquetas think), utilizada para planificar motivaciones de personaje, seguir detalles de escena y mantener consistencia narrativa antes de emitir la respuesta. Tambien recomienda desactivar DRY sampling (`0`) cuando el razonamiento esta activo, para evitar penalizar frases reutilizadas entre el borrador interno y la respuesta final. No se documentan numero total de tokens de entrenamiento, composicion exacta del dataset, ni hiperparametros de RLHF/DPO.

## Capacidades
- Generacion de narrativa de ficcion con voz de epoca: dialogos, descripciones de paisaje, cartas y entradas de diario ambientadas en el siglo XIX.
- Roleplay de personajes con consistencia de motivaciones y seguimiento de detalles de escena, apoyado en razonamiento encadenado (etiquetas think).
- Adaptacion a otros generos narrativos: misterio, drama gotico, aventura, romance, ficcion contemporanea y especulativa.
- Bilinguismo ingles/espanol en dialogo y narracion.
- Temas adultos y conflicto sin filtros rigidos, gracias a la ablacion de la base y a la coleccion Nifty.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: parcial, via razonamiento encadenado interno, sin documentacion de uso agentico ni de herramientas.
- Capacidades de vision o audio: no disponibles.
- Encoder/decoder multimodal: no disponible; solo se documenta generacion de texto.

## Casos de uso
- Protoripado de novela interactiva: usar el modelo como narrador que mantiene un mundo fronterizo coherente entre turnos, aprovechando el razonamiento encadenado para rastrear personajes, lugares y objetos antes de escribir cada parrafo.
- Generador de personajes para juegos de rol de mesa: pedirle fichas, dialogos de muestra y respuestas en personaje con registro linguistico del siglo XIX, en ingles o espanol segun la partida.
- Asistente de escritura historica: solicitar descripciones de campamentos mineros, ranchos, diligencias o tabernas, y comprobar coherencia de vocabulario y costumbres de epoca antes de pasar el texto por edicion humana.
- Escritura de cartas y diarios de personaje: generar documentos in-universe (cartas, notas de periodico, entradas de diario) para juegos narrativos o simulaciones de rol por texto.
- Chat de entretenimiento para adultos: ofrecer conversaciones de personaje con tematicas maduras en despliegues locales, donde no se depende de un servicio en la nube y se controla la cuantizacion.
- Generacion de ficcion bilingue: producir escenas con dialogos en ingles y narracion en espanol (o viceversa) para proyectos de traduccion creativa o publicaciones bilingues.
- Banco de pruebas para investigacion en alineacion: comparar el comportamiento de una base ablacionada y ajustada con DPO frente a modelos con rechazos mas estrictos, para estudiar sesgos y estilos de respuesta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: la model card indica 8 GB o mas para las variantes cuantizadas Q4_0 y Q4_0-Q8_0, y 12-16 GB o mas para BF16.
- GPU recomendadas: GPU de consumo con al menos 8 GB de VRAM para Q4_0; para BF16, GPU de 16 GB o superior. No se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con Q4_0; el repositorio ocupa 9,4 GB en total porque incluye varias cuantizaciones.
- Opciones de despliegue: inferencia via GGUF, compatible con llama.cpp y derivados (Ollama, LM Studio, entre otros); la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints del Hub. No se documentan despliegues con vLLM o TGI.
- Latencia y throughput: no disponibles.
- Ajustes recomendados: `--temp 1.0 --top-k 64 --top-p 0.95 --min-p 0.05 --repeat-penalty 1.05 --repeat-last-n 64`, con DRY desactivado (`0`) cuando el razonamiento encadenado este activo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Sundance-E2B-it-qat-DPO-GGUF | 4.628.569.635 | no disponible | GGUF | no disponible | Escritura creativa y roleplay, siglos XIX, ingles/espanol |
| Base `Huihui-gemma-4-E2B-it-qat-q4_0-unquantized-abliterated-GGUF` | aproximadamente los mismos (base) | no disponible | GGUF | no disponible | Base instruct ablacionada, sin ajuste literario |
| Full model `Sundance-E2B-it-qat-DPO-DPO` | no disponible | no disponible | no disponible | no disponible | Version completa del mismo ajuste, sin cuantizar |
| Otros modelos GGUF de ~4-5B para roleplay | no disponible | no disponible | GGUF | variable | no disponible en la informacion proporcionada |

No se dispone de datos objetivos de benchmarks para establecer una comparativa de rendimiento frente a alternativas.

## Limitaciones y advertencias
- Contenido para adultos: el modelo se ha ajustado con literatura adulta y fuentes sin censura; esta marcado como no apto para todos los publicos (`not-for-all-audiences`) y destinado a mayores de 18 anos.
- Licencia: aparece como "no disponible"; no puede asumirse su uso comercial sin verificar la licencia heredada de la base Gemma 4 y del checkpoint intermedio.
- Ablacion de rechazos: la base ha sido sometida a "abliteration", lo que reduce las salvaguardas y puede facilitar respuestas que otros modelos bloquearian.
- Riesgo de alucinacion: como todo modelo de 4,6B parametros orientado a ficcion, puede inventar hechos historicos con apariencia verosimil; la voz de epoca no garantiza exactitud historica.
- Contexto: longitud no publicada, lo que dificulta planificar historias largas o conversaciones de muchos turnos.
- Idiomas: solo ingles y espanol; no hay soporte declarado para otras lenguas.
- Benchmarks inexistentes: no hay pruebas objetivas de rendimiento, razonamiento o seguridad publicadas.
- Produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento ni auditoria de calidad.
- Razonamiento encadenado: al estar basado en una base cualquier-GGUF, el comportamiento exacto de las etiquetas think puede variar segun el runner y la cuantizacion; la model card advierte de no usar DRY con el razonamiento activo.

## Enlaces
- Repositorio GGUF: https://huggingface.co/alphawolfdev/Sundance-E2B-it-qat-DPO-GGUF
- Modelo base: https://huggingface.co/alphawolfdev/Huihui-gemma-4-E2B-it-qat-q4_0-unquantized-abliterated-GGUF
- Version completa (enlace citado en la model card): https://huggingface.co/alphawolfdev/Sundance-E2B-it-qat-DPO-DPO
- Versiones GGUF (enlace citado en la model card): https://huggingface.co/alphawolfdev/Sundance-E2B-it-qat-DPO-DPO-DPO-GGUF
