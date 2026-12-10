# adil3131/dilweb-ai-local-v3-expert-darija

## Resumen

DilWeb AI Local v3 — Expert Darija es un modelo de generacion de texto afinado para conversacion en dariya marroqui (en escritura latina), desarrollado por Adil para la agencia DilWeb. Se distribuye unicamente en formato GGUF cuantizado en Q8_0 y esta pensado para ejecutarse de forma totalmente local y sin conexion, sin API ni suscripcion, integrado en la aplicacion DIL Studio o en cualquier runtime compatible con llama.cpp.

El modelo parte de una base de aproximadamente 1.543 millones de parametros (unos 1,5 mil millones), lo que lo situa en la categoria de modelos compactos aptos para hardware modesto. Su ajuste fino se realizo sobre 575 ejemplos curados de dariya (version v3), orientados a conversacion cotidiana y preguntas simples. La model card es explicita al respecto: no esta optimizado para razonamiento complejo.

Su relevancia radica en dos factores: cubre un idioma de bajos recursos como la dariya marroqui, escasamente representado en modelos abiertos, y ofrece un despliegue offline con licencia Apache-2.0, lo que facilita su uso comercial y su integracion en productos locales. El repositorio ocupa 3,3 GB y el archivo GGUF principal pesa 1,65 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de base no identificado en la informacion) |
| Parametros totales | 1.543.714.304 (aprox. 1,5 B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico publicado) |
| Idiomas soportados | dariya marroqui (escritura latina), frances, arabe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `dilweb-ai-local-v3-q8_0.gguf`, 1,65 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ni su configuracion de atencion, capas o cabezas. Se trata de un transformer de aproximadamente 1,5 mil millones de parametros, ajustado mediante fine-tuning sobre 575 ejemplos curados de dariya marroqui en su version v3. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal no es arquitectonica sino de producto: el modelo se distribuye exclusivamente como GGUF Q8_0 para inferencia local offline, con un system prompt recomendado en dariya y una integracion de un clic en la aplicacion DIL Studio. No se documentan tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en dariya marroqui con escritura latina, con respuestas directas y breves.
- Conversacion multi-turno basica para asistencia cotidiana y preguntas simples.
- Comprension y respuesta en frances y arabe, segun los idiomas declarados.
- Ejecucion 100% offline: no requiere internet, API key ni suscripcion.
- Integracion con DIL Studio y con runtimes compatibles con llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional local en dariya: el modelo gestiona dialogos cotidianos en dariya latina sin conexion, adecuado para usuarios que prefieren privacidad total y no quieren depender de servicios en la nube.
- Integracion en la aplicacion DIL Studio: la model card indica descarga de un clic dentro de la app, por lo que sirve como motor de chat embebido para esa aplicacion de escritorio.
- Atencion al cliente de proximidad en Marruecos: para respuestas simples y directas en dariya o frances en entornos con conectividad limitada, desplegado en hardware local.
- Prototipado de productos linguisticos para dariya: util como base para experimentar con interfaces conversacionales en un idioma de bajos recursos antes de escalar a modelos mayores.
- Uso educativo y de demostracion: permite mostrar un asistente offline funcional en ferias, aulas o entornos sin red, con un archivo de 1,65 GB facil de distribuir.
- Despliegue en hardware modesto: al ser un modelo de 1,5 B en Q8_0, puede ejecutarse en equipos de consumo, lo que lo hace apto para kioscos, portatiles y estaciones de trabajo sin GPU dedicada de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 pesa 1,65 GB, por lo que se necesita aproximadamente 2 GB de memoria para cargar los pesos, mas overhead de contexto y runtime (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con 4 GB o mas de VRAM deberia ser suficiente para Q8_0.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 4-8 GB de VRAM (GTX 1650, RTX 3050, RTX 4060 y superiores), aunque el fabricante no lo confirma.
- Opciones de despliegue: llama.cpp y runtimes basados en el (Ollama, LM Studio, DIL Studio); no se menciona soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, se trata de un modelo de ~1,5 B parametros en GGUF Q8_0 con licencia Apache-2.0, categoria en la que existen alternativas abiertas de tamano similar, pero sin datos de benchmark publicados no es posible establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| DilWeb AI Local v3 Expert Darija | ~1,5 B | no disponible | Apache-2.0 | GGUF Q8_0 |
| Alternativas de ~1,5 B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo compacto: la propia model card advierte que esta optimizado para conversacion cotidiana y preguntas simples, y que para razonamiento complejo los modelos en la nube siguen siendo superiores.
- Riesgo de alucinacion: al ser un ajuste fino sobre solo 575 ejemplos, la cobertura es limitada y puede producir respuestas incorrectas o inconsistentes fuera de los temas vistos en entrenamiento.
- Sesgos: no se documentan evaluaciones de sesgo; el dataset de 575 ejemplos es pequeno y puede reflejar sesgos del autor o de la base.
- Limitaciones de idioma: el foco es la dariya en escritura latina; el soporte de arabe y frances se declara pero no se detalla su calidad.
- Longitud de contexto no documentada: no se especifica la ventana de contexto, lo que dificulta planificar conversaciones largas o documentos extensos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las obligaciones de atribucion y las condiciones del modelo base subyacente, que no se identifica en la informacion.
- Madurez: repositorio con pocas descargas (131) y un solo like en el momento de la consulta; no hay evidencia de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/adil3131/dilweb-ai-local-v3-expert-darija
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
