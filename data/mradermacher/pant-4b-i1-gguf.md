# mradermacher/Pant-4B-i1-GGUF

## Resumen

Pant-4B-i1-GGUF es la versión cuantizada en formato GGUF del modelo Pant-4B, desarrollado originalmente por hledwards33 y cuantizado por mradermacher. Se trata de un modelo especializado en traducción entre galés (cymraeg) e inglés, construido sobre una arquitectura derivada de Qwen 3.5 según las etiquetas del repositorio. El modelo base Pant-4B ha sido afinado mediante RS-LoRA y DPO sobre un corpus específico de datos galeses, incluyendo memorias de traducción, legislación del Gobierno del Reino Unido, terminología de BydTermCymru y corpus de la Universidad de Cardiff.

La relevancia de este modelo radica en su enfoque en un par de idiomas de bajos recursos como el galés, un idioma con aproximadamente 900.000 hablantes, para el que existen pocos modelos de traducción automática de calidad. El formato GGUF y la cuantización con imatrix lo hacen desplegable en hardware de consumo mediante llama.cpp u Ollama, lo que facilita su uso en entornos con recursos limitados.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 9 de diciembre de 2026. El tamaño del repositorio es de 0.0 GB, lo que sugiere que los archivos cuantizados pueden no estar disponibles o el repositorio está vacío.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen 3.5, según etiquetas del repositorio) |
| Parametros totales | 1.550.888 (dato real de safetensors del modelo base; el nombre "4B" sugiere ~4.000 millones, discrepancia no aclarada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S (según metadatos de la model card) |
| Idiomas soportados | Galés (cy), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones), safetensors (modelo base) |

## Arquitectura y entrenamiento

El modelo base Pant-4B emplea una arquitectura transformer derivada de Qwen 3.5, según las etiquetas del repositorio. El entrenamiento combina RS-LoRA (Low-Rank Adaptation con rangos específicos) y DPO (Direct Preference Optimization), técnicas que permiten un ajuste eficiente sobre el modelo base y una alineación con preferencias humanas respectivamente. El pipeline declarado es de traducción.

Los datos de entrenamiento provienen de múltiples fuentes especializadas en galés e inglés: memorias de traducción de Techiaith (cofnodycynulliad, llyw-cymru-en-cy-ogl, legislation-gov-uk, bydtermcymru, cardiff-university), el corpus Banc Trawsgrifiadau Bangor, el dataset de parsing de intenciones MACSEN, además de Wikipedia, HPLT 2.0, FineWeb-2 y Civil Comments. No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset. La cuantización se realizó con imatrix (importance matrix) para preservar la calidad en cuantizaciones de baja precisión.

## Capacidades

- Traducción automática bidireccional entre galés e inglés, con especial énfasis en terminología técnica, legal y administrativa.
- Generación de texto en galés e inglés.
- Procesamiento de textos legales y legislativos, gracias al entrenamiento con corpus del Gobierno del Reino Unido.
- Manejo de terminología especializada (BydTermCymru, Universidad de Cardiff).
- Capacidad de parsing de intenciones (según el dataset MACSEN incluido en el entrenamiento).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües limitadas a cy y en.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Traducción de documentación administrativa y legal: el modelo puede traducir textos legislativos y administrativos del inglés al galés aprovechando su entrenamiento con corpus del Gobierno del Reino Unido y BydTermCymru, lo que es adecuado para organismos públicos que requieren terminología oficial consistente.
- Localización de software y sitios web al galés: permite traducir cadenas de interfaz y contenido web manteniendo terminología técnica coherente, gracias al entrenamiento con memorias de traducción de Techiaith.
- Traducción de contenido educativo y universitario: adecuado para traducir materiales académicos entre inglés y galés, aprovechando el corpus de la Universidad de Cardiff.
- Atención al ciudadano en galés: puede gestionar consultas y respuestas en galés en servicios públicos, dado su entrenamiento con datos administrativos y de intenciones (MACSEN).
- Traducción de subtítulos y transcripciones: el corpus Banc Trawsgrifiadau Bangor (transcripciones) lo hace adecuado para traducir transcripciones orales entre ambos idiomas.
- Procesamiento de corpus multilingües para investigación lingüística: útil para proyectos de lingüística computacional que requieran traducción masiva entre cy y en con recursos limitados, desplegable en hardware de consumo gracias al formato GGUF.
- Filtrado y moderación de contenido en galés: su entrenamiento con Civil Comments podría permitir clasificar o traducir comentarios en galés para moderación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión, ya que el tamaño del repositorio es 0.0 GB y no se listan archivos cuantizados concretos. Para un modelo de ~4B parámetros, las cuantizaciones Q4_K_M ocuparían aproximadamente 2.5-3 GB, IQ2_M alrededor de 1.5-2 GB, y Q6_K unos 3.5-4 GB, aunque estos valores son estimaciones generales no confirmadas por el repositorio.
- GPU recomendadas: no disponible. Para un modelo de este tamaño, una RTX 3060 (12 GB) o superior sería suficiente en cuantizaciones bajas, pero no hay datos confirmados.
- ¿Cabe en GPU de consumo? Probablemente sí en cuantizaciones Q4 o inferiores, pero no confirmado por falta de archivos en el repositorio.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El repositorio también menciona compatibilidad con endpoints (tag endpoints_compatible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pant-4B-i1-GGUF | ~4B (según nombre; 1.55M en safetensors, discrepancia) | no disponible | cy, en | Apache 2.0 | GGUF (repo vacío según tamaño 0.0 GB) |
| Modelos de traducción cy-en de Techiaith | no disponible | no disponible | cy, en | no disponible | no disponible |
| Modelos multilingües genéricos (p. ej., NLLB) | variable | variable | multilingüe | variable | disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas concretas de la misma categoría. Los modelos de traducción especializados en galés son escasos y no se han proporcionado datos comparativos en la información disponible.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas, 0 likes y un tamaño de 0.0 GB, lo que sugiere que los archivos cuantizados pueden no estar disponibles o el repositorio está vacío; verificar antes de su uso.
- Existe una discrepancia entre el nombre del modelo ("4B") y el número de parámetros en safetensors (1.550.888), que no se aclara en la información disponible; podría deberse a un error en el dato o a una arquitectura con parámetros no contabilizados.
- El modelo está especializado únicamente en galés e inglés; no se debe esperar un rendimiento adecuado en otros idiomas.
- Riesgo de alucinación en traducciones de terminología muy especializada no cubierta por los corpus de entrenamiento.
- Aunque la licencia es Apache 2.0, se recomienda verificar las licencias de los datasets de entrenamiento (especialmente los de Techiaith y legislación) para uso comercial.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad de traducción.
- El modelo base es Qwen 3.5 según etiquetas, pero no se detalla la versión exacta ni el contexto máximo soportado.
- Al ser una cuantización, puede haber degradación de calidad respecto al modelo base en cuantizaciones muy bajas (Q2, IQ1, IQ2).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Pant-4B-i1-GGUF
- Modelo base: https://huggingface.co/hledwards33/Pant-4B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Pant-4B-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Pant-4B-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
