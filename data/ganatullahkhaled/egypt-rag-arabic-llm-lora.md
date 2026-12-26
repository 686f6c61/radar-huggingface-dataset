# GanatullahKhaled/egypt-rag-arabic-llm-lora

## Resumen
`egypt-rag-arabic-llm-lora` es un adaptador LoRA de PEFT publicado por GanatullahKhaled para el generador en arabe del proyecto Egypt RAG Chatbot, un sistema de preguntas y respuestas con recuperacion aumentada (RAG) centrado en patrimonio y artesania del antiguo Egipto. No es un modelo completo, sino un delta de pesos de aproximadamente 70 MB (~0,1 GB de repositorio) que debe cargarse sobre su modelo base.

El adaptador esta desarrollado en colaboracion con la Facultad de Arqueologia de la Universidad de El Cairo y esta disenado para respuestas en arabe fundamentadas en contexto recuperado, es decir, con el objetivo de reducir alucinaciones en consultas sobre tematica historica. Su publicacion es reciente (creado el 26 de diciembre de 2026) y no registra descargas ni valoraciones en el momento de la consulta.

El modelo base, la arquitectura exacta, el tamano de parametros, la longitud de contexto y el regimen de entrenamiento no se detallan en la model card ni en los metadatos de Hugging Face. Para conocer esos datos seria necesario consultar la ficha del modelo base o la version fusionada `GanatullahKhaled/egypt-rag-arabic-llm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un LLM base no especificado |
| Parametros totales | No disponible (adaptador de ~70 MB; parametros del modelo base no disponibles) |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | Arabe (codigo `ar`) |
| Licencia | other (sujeta a los terminos del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El artefacto distribuido es exclusivamente un adaptador LoRA, gestionado mediante la libreria PEFT, con pesos en formato safetensors y un tamano de repositorio de 0,1 GB. El adaptador se aplica al generador en arabe de un pipeline RAG: el modelo recibe un contexto recuperado (por ejemplo, fragmentos documentales sobre patrimonio egipcio) junto con la pregunta del usuario, y genera la respuesta final en arabe anclada en esa evidencia.

No se han publicado en la informacion disponible el modelo base concreto, el rango y alphas del LoRA, el numero de tokens de entrenamiento, la composicion del corpus, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones de inferencia (decodificacion especulativa, atencion lineal, etc.). Estos datos deberian figurar en la ficha del modelo base o en la del modelo fusionado.

## Capacidades
- Generacion de texto en arabe orientada a respuestas fundamentadas en contexto recuperado (RAG).
- Respuesta sobre tematica de patrimonio y artesania del antiguo Egipto, ambito declarado en la model card.
- Integracion en un pipeline de recuperacion + generacion: el adaptador asume que se le entrega contexto relevante junto a la consulta.
- Soporte multilingue limitado al arabe (`language: ar` en los metadatos).
- Soporte de tool calling, function calling, agentes, vision, audio o modo de razonamiento extendido: no disponible en la informacion consultada.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso
- Museo o centro cultural con consultas en arabe: un chatbot RAG sobre fichas de piezas, inscripciones y tecnicas artesanales permite responder visitantes en arabe con citas al contexto recuperado, usando el adaptador sobre el modelo base en un servidor modesto.
- Guia educativa para estudiantes de arqueologia: combinado con una base vectorial de apuntes y catalogos, el modelo responde preguntas tecnicas en arabe manteniendo la respuesta anclada en las fuentes proporcionadas.
- Atencion al visitante en sitios historicos: integrado en una aplicacion movil o quiosco con recuperacion sobre guias oficiales, el adaptador aporta un generador en arabe especifico del dominio sin necesidad de desplegar un modelo enorme si el base es pequeno y el adaptador se carga dinamicamente.
- Documentacion interna para guias locales: un sistema RAG que permite consultar protocolos, descripciones de monumentos y notas de conservacion en arabe, con el modelo generando resumenes a partir de los documentos seleccionados.
- Experimentacion academica con PEFT: al ser un adaptador de ~70 MB, sirve como caso de estudio reproducible para investigar adaptacion de dominio en arabe con RAG y medicion de fidelidad al contexto.
- Generacion de material divulgativo con verificación humana: borradores de textos breves en arabe sobre artesania egipcia antigua extraidos de fichas catalograficas, siempre con revision posterior, aprovechando que el entrenamiento esta orientado a respuestas basadas en contexto.
- Demo ligera y reutilizable en memoria: al cargarse por encima del modelo base comun, varios adaptadores de dominio distintos pueden convivir en el mismo servidor y activarse bajo demanda.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El adaptador ocupa aproximadamente 0,1 GB, pero la VRAM real depende del modelo base, que no se especifica; no es posible estimarla de forma fiable con los datos disponibles.
- En inferencia, la memoria necesaria sera la del modelo base en la cuantizacion elegida mas el pequeno delta del adaptador (~70 MB). Si el base permite cuantizacion (por ejemplo, 4 u 8 bits), el adaptador LoRA puede aplicarse sobre la version cuantizada con PEFT, aunque no se documenta en la model card si esa combinacion ha sido probada.
- GPU recomendadas: no disponible; dependera del modelo base. Las opciones tipicas serian consumer GPU (RTX 3060/4070/4090) si el base es de 7-8B en 4 bits, o A100/H100 si el base es grande o se trabaja en fp16.
- Opciones de despliegue: PEFT y Transformers (carga de adaptadores LoRA), y previsiblemente vLLM o TGI si el modelo base es compatible con varios adaptadores simultaneos (no verificado en la documentacion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| egypt-rag-arabic-llm-lora | Adaptador LoRA (PEFT) | No disponible (adaptador ~70 MB) | No disponible | other (sujeta al base) | Hugging Face, 0 descargas |
| egypt-rag-arabic-llm (version fusionada del mismo proyecto) | Modelo completo | No disponible | No disponible | No disponible | Hugging Face |
| Modelos arabes RAG de proposito general | No disponible | No disponible | No disponible | No disponible | No disponible |

No se encontraron alternativas comparables documentadas en la informacion proporcionada. La comparativa natural es frente a la version fusionada del mismo proyecto, que elimina la dependencia de cargar el adaptador por separado. Para un analisis frente a otros modelos arabes del mercado seria necesario disponer de las especificaciones del modelo base.

## Limitaciones y advertencias
- Depende completamente de un modelo base no documentado en la model card: rendimiento, contexto y memoria no pueden evaluarse sin conocerlo.
- Licencia `other` heredada del base: antes de un uso comercial es imprescindible revisar los terminos del modelo base, que pueden incluir restricciones.
- Ambito muy acotado: esta entrenado para preguntas y respuestas con contexto recuperado sobre patrimonio egipcio; fuera de dominio el comportamiento es incierto.
- Solo documenta arabe como idioma; no hay garantias de calidad en otras lenguas.
- No hay metricas publicadas de fidelidad al contexto, exactitud o resistencia a alucinaciones; la finalidad RAG del adaptador no esta respaldada por evaluaciones en la ficha.
- Sin descargas ni comunidad verificable en el momento de la consulta; el proyecto y el adaptador han sido creados el mismo dia de la actualizacion, por lo que la madurez y el mantenimiento son desconocidos.
- Uso en produccion: el modelo fusionado es la opcion mas sencilla para servir; el adaptador es mas util si se quieren multiples adaptadores sobre el mismo base.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/GanatullahKhaled/egypt-rag-arabic-llm-lora
- Version fusionada: https://huggingface.co/GanatullahKhaled/egypt-rag-arabic-llm
- Repositorio del proyecto: https://github.com/ganatullahkhaled/egypt-rag-chatbot
