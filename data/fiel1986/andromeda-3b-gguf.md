# fiel1986/andromeda-3b-GGUF

## Resumen

Andromeda 3B GGUF es la distribucion cuantizada en formato GGUF del modelo Andromeda 3B, un asistente conversacional desarrollado por el usuario fiel1986 y afinado a partir de Llama-3.2-3B-Instruct. El modelo esta disenado explicitamente para ejecutarse en dispositivos de bajo consumo y monitores verticales, priorizando un despliegue ligero mediante Ollama y LM Studio. Con 3.212.749.888 parametros totales, se posiciona en la gama de 3B, un tamano que permite inferencia local en hardware modesto.

La relevancia de esta ficha radica en su enfoque practico: no busca competir en benchmarks de razonamiento avanzado, sino ofrecer una experiencia conversacional fluida en entornos con recursos limitados. El repositorio incluye dos cuantizaciones (Q4_K_M y Q8_0) y una plantilla de prompt compatible con el formato de Llama 3, lo que facilita su integracion inmediata en flujos de trabajo con Ollama.

Al estar construido sobre Llama-3.2-3B-Instruct, hereda las capacidades base de generacion de texto y conversacion multilingue de la familia Llama 3.2, aunque la model card no detalla ajustes especificos de entrenamiento ni datos adicionales de afinado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.212.749.888 (aproximadamente 3,2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Llama-3.2-3B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | Q4_K_M (2,02 GB), Q8_0 (3,42 GB) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Andromeda 3B se basa en Llama-3.2-3B-Instruct, un transformer denso de la familia Llama 3.2 de Meta. La model card no proporciona detalles sobre el proceso de afinado, el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO. La unica informacion tecnica explicita es la plantilla de prompt utilizada, que sigue el formato de Llama 3 con etiquetas de inicio y fin de turno (`<|begin_of_text|>`, `<|start_header_id|>`, `<|eot_id|>`), y una temperatura recomendada de 0,7.

La distribucion GGUF es una conversion del modelo base `fiel1986/andromeda-3b` realizada con herramientas de cuantizacion compatibles con llama.cpp. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal ni mecanismos de atencion eficiente mas alla de los propios de Llama 3.2.

## Capacidades

- Generacion de texto conversacional en espanol e ingles (heredadas de Llama 3.2, aunque no confirmadas explicitamente en la model card).
- Razonamiento basico y respuesta a instrucciones, gracias al ajuste instruct de Llama-3.2-3B-Instruct.
- Generacion de codigo y matematicas basicas, limitada por el tamano de 3B.
- Soporte de conversaciones multi-turno mediante la plantilla de prompt de Llama 3.
- Compatibilidad con Ollama y LM Studio para despliegue local.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modos de razonamiento extendido.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Asistente personal en monitor vertical: el modelo esta optimizado para pantallas verticales y dispositivos de bajo consumo, por lo que puede ejecutarse de forma continua en un mini-PC o Raspberry Pi con 4-8 GB de RAM, gestionando conversaciones ligeras y consultas rapidas.
- Chatbot local de atencion al cliente: con la cuantizacion Q4_K_M (2,02 GB), cabe en cualquier portatil moderno y puede atender conversaciones multi-turno sin depender de la nube, ideal para entornos con requisitos de privacidad.
- Generacion de texto y resumenes en produccion: su tamano reducido permite integrarlo en pipelines de procesamiento de documentos en servidores con GPU modestas (por ejemplo, RTX 3060), generando resumenes y respuestas a preguntas sobre textos cortos.
- Prototipado rapido de aplicaciones conversacionales: la compatibilidad con Ollama (`ollama run hf.co/fiel1986/andromeda-3b-GGUF:Q4_K_M`) permite a desarrolladores probar ideas de asistentes sin infraestructura adicional.
- Educacion y aprendizaje de IA: al ser un modelo pequeno y de codigo abierto en formato GGUF, es adecuado para experimentar con cuantizacion, plantillas de prompt y despliegue local en cursos o talleres.
- Automatizacion de tareas de texto en entornos edge: en dispositivos con recursos limitados (por ejemplo, un NUC o un dispositivo embebido), el modelo puede generar respuestas predefinidas, clasificar texto o redactar borradores simples sin conexion a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `results` del model-index aparece vacio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con Q4_K_M y 3,8-4,5 GB con Q8_0, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) para Q4_K_M; para Q8_0 se recomienda al menos 6 GB (RTX 3060, RTX 4060 Ti).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU con 8 GB de RAM.
- Opciones de despliegue: Ollama (soporte nativo documentado), LM Studio, llama.cpp, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Andromeda 3B GGUF | 3,2B | No disponible | No disponible | Hugging Face (GGUF) |
| Llama-3.2-3B-Instruct | 3,2B | 128K (segun Meta) | Llama 3.2 Community License | Hugging Face, Ollama |
| Qwen2.5-3B-Instruct | 3,1B | 32K | Apache 2.0 | Hugging Face, Ollama |
| Phi-3.5-mini-instruct | 3,8B | 128K | MIT | Hugging Face, Ollama |

Andromeda 3B se diferencia de sus alternativas por su enfoque en despliegue local en dispositivos de bajo consumo y su integracion directa con Ollama, aunque carece de documentacion sobre licencia, contexto y rendimiento que si ofrecen los modelos comparados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Llama-3.2-3B-Instruct, es probable que herede sesgos de su modelo base, pero no se confirma.
- Riesgo de alucinacion: presente, como en cualquier modelo de 3B; la model card no incluye advertencias especificas.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados; se asume herencia de Llama-3.2-3B-Instruct, pero no esta confirmado.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, lo que impide confirmar si el uso comercial esta permitido. Se recomienda contactar al autor antes de usarlo en produccion.
- Caveats para produccion: el modelo tiene solo 307 descargas y 0 likes, lo que sugiere una adopcion limitada y poca validacion comunitaria; no hay benchmarks publicados que respalden su rendimiento.
- La model card no documenta el proceso de afinado ni los datos utilizados, lo que dificulta evaluar su calidad y reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/fiel1986/andromeda-3b-GGUF
- Repositorio base: https://huggingface.co/fiel1986/andromeda-3b
- No se han encontrado otros enlaces relevantes (papers, blogs, repos, demos) en la informacion proporcionada.
