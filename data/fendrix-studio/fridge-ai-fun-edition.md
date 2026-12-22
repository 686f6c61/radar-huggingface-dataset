# Fendrix-Studio/Fridge-AI-Fun-Edition

## Resumen

Fridge AI Fun Edition (identificado en la model card como Fridge AI Version 1.0.6, "Very Bad Edition") es un modelo de lenguaje conversacional de aproximadamente 1.500 millones de parametros publicado por Fendrix Studio, un equipo declarado en la propia ficha como formado por personas menores de 17 anos y de caracter no lucrativo, con sede en Francia. Se distribuye en formato GGUF y su proposito declarado es humoristico: la model card lo describe explicitamente como un "joke AI" disenado para responder de forma incorrecta.

El modelo se presenta como un chatbot pequeno de 1.5B en cuantizacion Q4, orientado a ejecucion local en herramientas de escritorio como LM Studio, y con etiquetas de compatibilidad con endpoints. El repositorio ocupa 3,9 GB y los metadatos del Hub registran 1.543.714.304 parametros en los pesos. No se documenta arquitectura base, datos de entrenamiento ni licencia.

Su relevancia practica es limitada: no es una herramienta para produccion, sino una pieza de parodia. Resulta util unicamente como ejemplo de publicacion de modelos GGUF de bajo coste, como material de prueba para pipelines de inferencia local o como caso de estudio sobre model cards no tecnicas. El propio autor remite a otro modelo, Stera AI, para usos serios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.543.714.304 (segun metadatos del Hub) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 (mencionada en la model card); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo: la model card no indica si se trata de un transformer denso, de una arquitectura hibrida ni de que modelo base deriva. Tampoco se especifican la longitud de contexto, el esquema de atencion ni si se aplicaron tecnicas como decodificacion especulativa o atencion lineal.

Respecto al entrenamiento, no hay datos sobre volumen de tokens, composicion del dataset, proceso de ajuste (SFT, RLHF, DPO) ni tecnicas de alineacion. La unica informacion disponible es declarativa y no verificable: el autor afirma que el modelo esta "hecho para divertirse" y que su objetivo es ser "lo mas inutil posible". La version indicada es la 1.0.6, con fecha de actualizacion del 21 de diciembre de 2026.

## Capacidades

- Generacion de texto conversacional en un unico turno o en conversaciones simples, segun la etiqueta "conversational" del repositorio.
- Compatibilidad declarada con endpoints (etiqueta "endpoints_compatible"), lo que sugiere que puede servirse mediante una API compatible con el esquema de Hugging Face.
- Ejecucion local en LM Studio, segun las instrucciones de la model card.
- No se documentan capacidades de razonamiento, codigo, matematicas, vision, audio, tool calling ni uso de agentes.
- No se documenta modo de pensamiento ni etiquetas think.
- No se documenta soporte multilingue; el idioma de la model card es el ingles.

## Casos de uso

- Pruebas de humo de pipelines GGUF: el modelo sirve para verificar que una instalacion de LM Studio, llama.cpp u otro runtime GGUF carga correctamente un fichero de 1.5B en Q4 y responde a peticiones, sin necesidad de descargar modelos mayores.
- Docencia y demostraciones sobre alucinacion: al tratarse de un modelo disenado para responder mal, puede usarse en talleres para ilustrar como se detecta y mitiga la generacion de contenido incorrecto en sistemas conversacionales.
- Test de integracion de endpoints compatibles: su etiqueta de compatibilidad con endpoints permite emplearlo como cliente de prueba en desarrollos de gateways o proxies de API antes de conectar modelos de produccion.
- Evaluacion de consumo de recursos en hardware modesto: con 1.5B parametros en Q4 y un repositorio de 3,9 GB, es util para medir latencia y uso de VRAM en equipos de gama baja o en CPU.
- Contenido de entretenimiento y bots de broma: puede integrarse en demos, streams o chats de comunidad donde el objetivo sea generar respuestas absurdas de forma deliberada.
- Banco de pruebas de filtros de seguridad: al producir respuestas impredecibles, sirve para comprobar que las capas de moderacion y los guardarrailes de una aplicacion detectan salidas no deseadas antes de llegar al usuario.

## Benchmarks y rendimiento

La model card incluye una tabla titulada "Totally Real Performance Benchmarks" que el propio autor califica como "cientificamente no fiable". Los valores son humoristicos y no constituyen mediciones reales; se reproducen a continuacion solo como referencia del contenido publicado, no como datos de rendimiento.

| Benchmark (segun la model card) | Fridge AI | Ornithorhynchus anatinus | A pencil case |
|---|---|---|---|
| Math (basic addition) | 12% | 14% | 0% |
| Geography | Lyon | 42 | N/A |
| Writing code that compiles | 3% | 1% | 0% |
| Confidence | 100% | 0% | 100% |
| Staying on topic | Wait, what was the topic? | No | Yes |
| Being a good friend | Surprisingly high | Low | High |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 1.5B en Q4, el peso en memoria ronda 1 GB, mas la sobrecarga de contexto y del runtime.
- GPU recomendadas: no se indican. Por tamano, el modelo cabe en practicamente cualquier GPU consumer con al menos 2-4 GB de VRAM libre.
- Cabe en GPU consumer: si, previsiblemente en tarjetas de gama de entrada y media (por ejemplo, series GTX 16xx, RTX 20xx/30xx/40xx con 4 GB o mas); no se confirma en la documentacion.
- Opciones de despliegue: LM Studio (mencionada explicitamente en la model card), y en general cualquier runtime compatible con GGUF (llama.cpp, Ollama, servidores compatibles con endpoints). No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fridge AI Fun Edition | 1.543.714.304 | no disponible | Solo tabla humoristica, no fiable | no disponible | GGUF en Hugging Face |
| Stera AI (Fendrix Studio) | no disponible | no disponible | no disponible | no disponible | Hugging Face, referenciado por el autor como alternativa "seria" |
| Modelos conversacionales de ~1.5B en GGUF | ~1.5B | no disponible | no disponible | variable | Habitual en Hugging Face |

No se dispone de datos verificables de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y disponibilidad.

## Limitaciones y advertencias

- El modelo se declara explicitamente como broma: el autor desaconseja su uso para trabajo serio, tareas escolares, medicina o cualquier decision practica.
- Riesgo de alucinacion muy alto por diseno: la model card indica que el objetivo es dar respuestas incorrectas.
- No hay informacion sobre sesgos, composicion del dataset ni proceso de alineacion, por lo que no es posible evaluar sesgos conocidos.
- No se especifica la licencia, lo que impide determinar si el uso comercial esta permitido; en ausencia de licencia explicita debe asumirse que no hay autorizacion clara.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide planificar despliegues multilingues o con ventanas largas.
- No se documenta arquitectura ni modelo base, por lo que no se puede auditar su procedencia ni sus condiciones de redistribucion.
- La model card incluye contenido no tecnico y enlaces a aplicaciones marcadas como "coming soon", sin evidencia de disponibilidad.
- No apto para produccion ni para entornos donde las respuestas deban ser fiables.

## Enlaces

- Hugging Face: https://huggingface.co/Fendrix-Studio/Fridge-AI-Fun-Edition
- Modelo alternativo citado por el autor (Stera AI): https://huggingface.co/Fendrix-Studio/Stera-AI
- Aplicacion Stera AI (marcada como "coming soon"): https://stera-ai-fendrix-studio.netlify.app/
- LM Studio: https://lmstudio.ai/
- Video de demostracion de Stera OS: https://huggingface.co/Fendrix-Studio/Stera-AI/resolve/main/Stera%20OS.mp4
