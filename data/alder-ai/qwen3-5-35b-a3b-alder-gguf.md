# alder-ai/Qwen3.5-35B-A3B-Alder-GGUF

## Resumen

Qwen3.5-35B-A3B-Alder-GGUF es una distribución en formato GGUF publicada por el usuario alder-ai en el Hub de Hugging Face el 26 de diciembre de 2026. Por el nombre del repositorio, se trata de una cuantización comunitaria de un modelo de la familia Qwen3.5 con 35B de parámetros totales y 3B activos (nomenclatura MoE típica de Qwen), pero la model card no está disponible y los metadatos del Hub no confirman arquitectura, contexto ni licencia.

El repositorio suma 8.482.910.848 parámetros en los archivos de pesos publicados, con un tamaño total de 51,2 GB, y acumula 1.745 descargas en dos días. Está etiquetado como compatible con endpoints, región US y uso conversacional. La búsqueda web no arroja ninguna fuente técnica sobre el modelo: los resultados para "Alder" corresponden a una empresa francesa de recambios para vehículos industriales, a una especie de árbol y a una tienda de iluminación, sin relación con este repositorio.

Por tanto, esta ficha recoge únicamente los datos verificables del Hub y marca explícitamente como no disponible todo lo demás. Quien necesite los detalles de entrenamiento, benchmarks o licencia deberá consultar el repositorio original de Qwen3.5 cuando esté documentado; los resultados de búsqueda disponibles no los aportan.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (según nomenclatura del repo, presumiblemente Qwen3.5 MoE) |
| Parámetros totales | 8.482.910.848 en pesos publicados (el nombre del repo indica 35B totales; discrepancia no aclarada) |
| Parámetros activos | 3B según nombre del repo (no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF; niveles concretos no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No hay model card ni documentación técnica publicada en el repositorio. El nombre del fichero sugiere un transformer de tipo mixture-of-experts con 35B parámetros totales y 3B activos ("A3B"), pero los metadatos del Hub únicamente reportan 8,48B parámetros en los archivos de pesos, cifra incompatible con un modelo denso de 35B y coherente con pesos cuantizados o con un subconjunto de tensores.

No se dispone de información sobre volumen de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. La etiqueta "conversational" indica un ajuste orientado a diálogo, sin más detalle.

## Capacidades

- Generación de texto conversacional: única capacidad confirmada por la etiqueta "conversational" del Hub.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que el formato GGUF puede servirse mediante infraestructura de endpoints.
- Razonamiento, código, matemáticas, visión, tool calling, agentes y capacidades multilingües: no disponibles; no hay documentación que las confirme ni las descarte.
- Modo de razonamiento ("thinking"): no disponible.

## Casos de uso

- Chat conversacional local: el formato GGUF permite ejecutar el modelo con llama.cpp u Ollama en estaciones de trabajo, sin salida a red, lo que encaja en entornos de privacidad estricta.
- Prototipado rápido de asistentes: cargar el GGUF en un runner local permite validar diálogos multi-turno antes de decidir si se despliega en producción.
- Investigación de cuantizaciones: con 51,2 GB de repo, el artefacto sirve como caso de estudio para medir calidad frente a precisión de cuantización de un modelo Qwen3.5 MoE.
- Servicio vía endpoints compatibles: la etiqueta correspondiente sugiere uso con APIs del estilo OpenAI, útil para integrar en pipelines existentes con mínima adaptación.
- Despliegue con requisitos de soberanía de datos: al ser ejecutable offline, encaja en escenarios con datos que no deben salir de la infraestructura del usuario.
- Evaluación comparativa de la familia Qwen3.5: permite contrastar el comportamiento del tamaño 35B-A3B frente a otros tamaños de la misma familia en tareas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 51,2 GB de archivos GGUF, se requiere entre 24 y 48 GB de VRAM según el nivel de cuantización cargado; no hay tabla oficial de niveles.
- GPU recomendadas: A100 40/80 GB, H100, o dos RTX 4090 (48 GB combinados); una sola RTX 4090 de 24 GB encajaría solo con cuantizaciones reducidas.
- Consumer GPU: posible en GPU de 24 GB o más únicamente con cuantizaciones bajas; no confirmado por el autor.
- Despliegue: llama.cpp, Ollama y servidores compatibles con GGUF con endpoints OpenAI; vLLM y TGI son compatibles con GGUF de forma parcial y no consta soporte verificado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-35B-A3B-Alder-GGUF (este repo) | 35B totales / 3B activos según nombre; 8,48B en pesos publicados | no disponible | no disponible | GGUF en Hugging Face |
| Qwen3.5-35B-A3B oficial | presumiblemente 35B / 3B activos | no disponible | no disponible | no verificado en esta búsqueda |
| Otros GGUF comunitarios de Qwen3.5 | no disponible | no disponible | no disponible | no disponible |

No se han encontrado fuentes web con datos verificables de alternativas comparables; por tanto no se puede establecer comparación de rendimiento.

## Limitaciones y advertencias

- Ausencia de model card: no hay información sobre sesgos, idiomas, entrenamiento ni usos prohibidos; el uso en producción implicaría riesgos no documentados.
- Licencia no declarada: no puede confirmarse que el uso comercial esté permitido; conviene consultar la licencia del modelo Qwen3.5 subyacente antes de emplearlo.
- Discrepancia de parámetros: los metadatos reportan 8,48B parámetros frente a los 35B del nombre, lo que sugiere cuantización o empaquetado no aclarado.
- Riesgo de alucinación: no evaluado; sin benchmarks no hay base para estimarlo.
- Idiomas: sin declaración de soporte, no se puede asumir correctitud en castellano u otros idiomas.
- Autor de terceros: es una reproducción comunitaria, no una publicación oficial de Qwen; posibles errores de conversión a GGUF sin verificar.
- Estado reciente: repositorio creado el 26 de diciembre de 2026 y actualizado dos días después; sin historial de calidad ni issues.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alder-ai/Qwen3.5-35B-A3B-Alder-GGUF
- Resultados de búsqueda sobre "Alder" (empresa de recambios): https://alder.fr/
- Página de empresa: https://alder.fr/content/6-societe
- Ficha societaria: https://www.societe.com/societe/ets-alder-973504905.html
- Wikipedia sobre el árbol alder: https://en.wikipedia.org/wiki/Alder
- Tienda de iluminación: https://luminairealder.com/

Los cinco enlaces web anteriores no guardan relación con el modelo y se listan únicamente porque aparecieron en la búsqueda. No se han encontrado papers, blogs ni repositorios técnicos sobre este modelo.
