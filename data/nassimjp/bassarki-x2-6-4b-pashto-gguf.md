# nassimjp/Bassarki-X2.6-4B-Pashto-GGUF

## Resumen

Bassarki-X2.6-4B-Pashto-GGUF es la version cuantizada en formato GGUF del modelo base nassimjp/Bassarki-X2.6-4B-Pashto, un modelo de lenguaje conversacional de aproximadamente 4.112 millones de parametros (4,1 mil millones) orientado al idioma pashto. Lo desarrolla el usuario nassimjp y la conversion a GGUF se ha realizado con la herramienta Unsloth, lo que permite su ejecucion en llama.cpp y en entornos compatibles con la API de endpoints.

La relevancia de esta ficha radica en que se trata de un modelo pequeno, especializado en un idioma de bajos recursos como el pashto, y distribuido en un formato optimizado para inferencia local. El repositorio ocupa 10,8 GB e incluye dos variantes de cuantizacion: F16 (precision completa en coma flotante de 16 bits) y Q4_K_M (cuantizacion de 4 bits con mezcla de precision). El modelo base declara la etiqueta "spark2_5" y "conversational", lo que sugiere un ajuste orientado a dialogo.

La informacion publica disponible es muy limitada: no se especifican licencia, idiomas soportados, arquitectura detallada ni resultados de benchmarks. Esta ficha documenta lo que se puede verificar y marca explicitamente como "no disponible" todo aquello que la model card y los metadatos de Hugging Face no proporcionan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta del autor: spark2_5) |
| Parametros totales | 4.112.079.360 (4,1 mil millones) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 y Q4_K_M |
| Idiomas soportados | no disponibles (el nombre del modelo indica pashto) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. La etiqueta "spark2_5" aparece en los metadatos del repositorio, pero la model card no la desarrolla ni aclara si corresponde a una familia de arquitecturas transformer estandar o a una variante especifica. El modelo tiene 4.112.079.360 parametros, un tamano propio de un modelo denso de clase 4B.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado. La unica informacion tecnica verificable es el proceso de conversion: el modelo base se transformo a GGUF mediante Unsloth, y se generaron dos ficheros, uno en F16 y otro en Q4_K_M. No se describen innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como "conversational" y su uso previsto es el dialogo multi-turno.
- Especializacion en pashto: el nombre del modelo y la etiqueta "pashto" indican un ajuste orientado a este idioma, aunque no se detalla el nivel de competencia en otros idiomas.
- Compatibilidad con llama.cpp: los ficheros GGUF permiten ejecucion con llama-cli y llama-mtmd-cli, segun la model card.
- Soporte de plantillas de chat: la instruccion de uso incluye el flag `--jinja`, lo que indica que el modelo incorpora una plantilla de chat compatible con el motor de plantillas de llama.cpp.
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Vision, audio o modo thinking: no disponibles.

## Casos de uso

- Asistencia conversacional en pashto: el modelo puede gestionar dialogos multi-turno en este idioma, adecuado para interfaces de atencion al usuario donde se requiera un modelo ligero que quepa en hardware modesto.
- Despliegue en local o en el borde: con 4,1 mil millones de parametros y una variante Q4_K_M, puede ejecutarse en estaciones de trabajo sin GPU de gran formato, lo que facilita prototipos sin dependencia de la nube.
- Traduccion y transcripcion asistida en pashto: util como componente de pipelines de procesamiento linguistico para un idioma con pocos recursos, siempre que se valide la calidad con datos propios.
- Educacion y divulgacion: generacion de material de practica o respuestas guiadas en pashto para entornos de aprendizaje de idiomas.
- Investigacion en modelos de bajos recursos: sirve como punto de partida para experimentos de ajuste fino o evaluacion comparativa en pashto, dado su tamano manejable y su formato GGUF.
- Integracion en aplicaciones de escritorio: mediante llama.cpp u Ollama, el modelo puede incrustarse en herramientas locales que requieran generacion de texto sin conexion.
- Pruebas de concepto de chat con plantilla Jinja: el soporte de `--jinja` permite validar plantillas de conversacion en llama.cpp antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante F16 requiere aproximadamente 8,2 GB solo para los pesos (4,1 mil millones de parametros a 2 bytes por parametro), mas overhead de contexto y KV cache. La variante Q4_K_M reduce los pesos a unos 2,3-2,5 GB aproximadamente.
- GPU recomendadas: para F16, una GPU con 12-16 GB de VRAM (RTX 4070 Ti, RTX 4080, A10). Para Q4_K_M, basta con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070).
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 8 GB o mas para la variante Q4_K_M; la variante F16 requiere gamas medias-altas.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli), Ollama, y cualquier runtime compatible con GGUF. La model card menciona compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles. Dependeran del hardware, de la cuantizacion y de la longitud de contexto utilizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Bassarki-X2.6-4B-Pashto-GGUF | 4,1 mil millones | no disponible | no disponible | GGUF | Especializado en pashto, conversion Unsloth |
| Qwen2.5-3B / 7B | 3-7 mil millones | 32K (Qwen2.5) | Apache 2.0 (segun version) | safetensors, GGUF | Multilingue general, no especifico de pashto |
| Llama 3.2 3B | 3 mil millones | 128K | Llama 3.2 Community License | safetensors, GGUF | Multilingue, con restricciones de licencia |
| Gemma 2 2B | 2,6 mil millones | 8K | Gemma Terms of Use | safetensors, GGUF | Ligero, orientado a dialogos |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo Bassarki que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifica la licencia del modelo, lo que impide confirmar si el uso comercial esta permitido. Es imprescindible contactar con el autor antes de un despliegue en produccion.
- Idiomas no documentados: aunque el nombre indica pashto, no se detalla el grado de competencia ni si el modelo maneja otros idiomas. No se debe asumir multilingue.
- Sesgos desconocidos: al no publicarse la composicion del dataset de entrenamiento, no se pueden evaluar sesgos linguisticos, culturales o de otro tipo.
- Riesgo de alucinacion: como todo modelo generativo de este tamano, es probable que produzca contenido inventado, especialmente en tareas factuales o con contexto limitado. No se han publicado evaluaciones al respecto.
- Contexto no disponible: se desconoce la ventana de contexto, lo que dificulta planificar su uso en tareas de documento largo.
- Sin benchmarks: no hay evidencia publica de calidad en MMLU, HumanEval, GSM8K ni en tareas especificas de pashto.
- Modelo pequeno y especializado: su rendimiento en tareas generales sera inferior al de modelos mayores; su valor esta en el nicho linguistico y en el despliegue ligero.
- Fecha de creacion futura en los metadatos (2026-12-09): conviene verificar la integridad del repositorio y la procedencia de los ficheros antes de usarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nassimjp/Bassarki-X2.6-4B-Pashto-GGUF
- Modelo base: https://huggingface.co/nassimjp/Bassarki-X2.6-4B-Pashto
- Unsloth (herramienta de conversion): https://github.com/unslothai/unsloth
- llama.cpp (runtime recomendado): https://github.com/ggerganov/llama.cpp
