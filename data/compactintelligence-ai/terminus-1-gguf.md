# compactintelligence-ai/Terminus-1-GGUF

## Resumen

Terminus 1 GGUF es la distribucion cuantizada en formato GGUF del modelo Terminus 1, desarrollado por Compact Intelligence. Se trata de un modelo de generacion de texto de tipo conversacional, disenado para inferencia local en ingles y siete idiomas indios (hindi, bengali, tamil, telugu, marathi, guyarati y kannada). El modelo base cuenta con 1.707.657.216 parametros (aproximadamente 1,7 mil millones), lo que lo situa en la categoria de modelos compactos.

La relevancia de esta publicacion radica en su enfoque en eficiencia y despliegue local: ofrece variantes cuantizadas de 1,22 GB (Q4_0), 1,30 GB (Q4_K_M) y 1,94 GB (Q8_0), lo que permite ejecutar el modelo en hardware de consumo, incluidos dispositivos Android. Ademas, incorpora un modo de razonamiento configurable (Off/Low/High) y soporte multilingue para un conjunto de idiomas poco cubiertos por los modelos compactos habituales.

La licencia es la Compact Open Model License v1.0, que permite uso comercial gratuito por debajo de 1 millon de dolares de ingresos anuales consolidados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.707.657.216 (aproximadamente 1,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q8_0 |
| Idiomas soportados | en, hi, bn, ta, te, mr, gu, kn |
| Licencia | Compact Open Model License v1.0 |
| Formato de pesos | GGUF (tambien disponible en MLX) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Por el numero de parametros (1,7B) y el tipo de tarea (text-generation conversacional), se trata presumiblemente de un transformer decoder-only, pero no se confirma en la informacion disponible.

Respecto al entrenamiento, la model card no detalla el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La unica informacion relevante es que el modelo incorpora un mecanismo de razonamiento con niveles configurables (Off/Low/High thinking), lo que sugiere un entrenamiento orientado a modos de pensamiento, aunque no se especifica la metodologia. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y siete idiomas indios (hindi, bengali, tamil, telugu, marathi, guyarati y kannada).
- Modo de razonamiento configurable con tres niveles: Off, Low y High.
- Razonamiento aritmetico basico (verificado en las pruebas de humo nativas en CPU).
- Cierre de razonamiento (reasoning closure) verificado en las pruebas de humo.
- Capacidad multilingue verificada en las pruebas de humo nativas.
- Soporte de conversaciones multi-turno (etiqueta conversational en el Hub).
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible).
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente conversacional multilingue en dispositivos Android: el modelo cuenta con una variante Q4_K_M (1,30 GB) designada como predeterminada para la aplicacion Android, lo que permite ejecutar un asistente en ingles e idiomas indios directamente en el dispositivo sin conexion a la nube.
- Atencion al cliente en idiomas indios: el soporte de siete idiomas indios permite desplegar un chatbot que atienda consultas en hindi, bengali, tamil, telugu, marathi, guyarati y kannada, cubriendo un segmento linguistico amplio con un unico modelo compacto.
- Inferencia local en equipos con recursos limitados: las variantes Q4_0 (1,22 GB) y Q4_K_M (1,30 GB) caben en GPUs de consumo y en CPU, permitiendo prototipado y despliegue en estaciones de trabajo sin GPU dedicada.
- Traduccion y generacion de contenido multilingue: el modelo puede generar texto en ingles y en los siete idiomas indios, util para tareas de redaccion, resumenes o traduccion asistida en entornos con recursos limitados.
- Razonamiento con presupuesto de computo ajustable: el modo de razonamiento Off/Low/High permite al desarrollador elegir entre respuestas rapidas (Off) y respuestas con mayor profundidad de razonamiento (High), adaptando la latencia al caso de uso.
- Integracion en pipelines de CI/CD para pruebas de modelos: al ser un GGUF compatible con llama.cpp (build b10829) y con Ollama y LM Studio, puede integrarse en entornos de pruebas automatizadas para validar respuestas multilingues y aritmeticas.
- Aplicaciones educativas en idiomas regionales: el modelo puede servir como base para tutores o asistentes educativos en lenguas indias, aprovechando su tamano reducido para despliegues en aulas o dispositivos economicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las tres variantes cuantizadas superaron pruebas de humo nativas en CPU que cubren respuestas multilingues, cierre de razonamiento y aritmetica, pero que no se han ejecutado benchmarks completos de capacidad sobre las versiones cuantizadas. Para evaluaciones en BF16 y comparaciones de investigacion, la model card remite a la model card del modelo primario.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,22 GB para Q4_0, 1,30 GB para Q4_K_M y 1,94 GB para Q8_0 (tamanos de archivo en GB decimales redondeados; la VRAM real depende del runtime y del contexto).
- GPU recomendadas: no se especifican GPU concretas en la informacion disponible. Por el tamano del modelo, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, y en GPUs de datacenter como A100 o H100, aunque no se detallan requisitos especificos.
- Cabe en GPU de consumo: si, las variantes Q4_0 y Q4_K_M (1,22-1,30 GB) caben en practicamente cualquier GPU de consumo con al menos 2-4 GB de VRAM libre; la variante Q8_0 (1,94 GB) requiere algo mas de margen.
- Opciones de despliegue: llama.cpp (runtime Spark2_5, build b10829), Ollama, LM Studio y MLX (variante MLX disponible en el Hub). La model card indica que se debe preservar la configuracion del modelo suministrada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas en la informacion proporcionada que permitan establecer una comparativa cuantitativa con modelos de la misma categoria. A continuacion se ofrece una comparativa estructural basica con alternativas conocidas de tamano similar, marcando los datos no disponibles.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Terminus 1 GGUF | 1,7B | no disponible | en, hi, bn, ta, te, mr, gu, kn | Compact Open Model License v1.0 | GGUF, MLX |
| Alternativas de ~1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion disponible modelos comparables concretos con los que establecer una comparativa detallada.

## Limitaciones y advertencias

- No se han ejecutado benchmarks completos de capacidad sobre las variantes cuantizadas; solo pruebas de humo nativas en CPU.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto.
- La longitud de contexto no esta especificada, lo que impide evaluar su idoneidad para tareas que requieran ventanas largas.
- La licencia Compact Open Model License v1.0 restringe el uso comercial gratuito a empresas con ingresos anuales consolidados inferiores a 1 millon de dolares; por encima de ese umbral es necesario contactar con el autor (build@compactintelligence.in).
- El modelo requiere un runtime concreto (Spark2_5 llama.cpp build b10829) y preservar la configuracion suministrada, lo que puede limitar la portabilidad a otros runtimes.
- El soporte multilingue se limita a ingles y siete idiomas indios; no se menciona soporte de castellano ni de otros idiomas.
- No se menciona soporte de tool calling, agentes ni capacidades multimodales, lo que limita su uso en escenarios que requieran estas funciones.
- El numero de descargas (287) y likes (0) es bajo, lo que sugiere una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/compactintelligence-ai/Terminus-1-GGUF
- Modelo base: https://huggingface.co/compactintelligence-ai/Terminus-1
- Variante MLX: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Salvor-Hardin/Terminus-1
- Ollama: https://ollama.com/varundaiyame/terminus-1
- LM Studio: https://lmstudio.ai/hobermallow/terminus-1
- Blog de investigacion: https://compactintelligence.in/blog/terminus-1
- Licencia: https://huggingface.co/compactintelligence-ai/Terminus-1-GGUF/blob/main/LICENSE
- Contacto comercial: build@compactintelligence.in
