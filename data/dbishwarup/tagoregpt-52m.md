# dbishwarup/TagoreGPT-52M

## Resumen

TagoreGPT-52M es un modelo de lenguaje de 51,7 millones de parametros entrenado desde cero por el desarrollador independiente dbishwarup para generar texto creativo en el estilo del poeta bengali Rabindranath Tagore. El modelo produce poemas, canciones, relatos, capitulos de novela, obras de teatro, ensayos y cartas, tanto en ingles como en bengali, a partir de instrucciones en lenguaje natural que combinan el tipo de pieza, el tema, el lugar, el momento del dia, el estado de animo, el personaje y la longitud deseada.

Se trata de un modelo pequeno y especializado, no de un asistente generalista: su proposito es la generacion literaria estilizada, con un unico archivo GGUF de 104 MB en formato f16 que puede ejecutarse en Ollama, LM Studio o llama.cpp en hardware muy modesto. Su relevancia actual reside en la demostracion de que un modelo de 52M puede ofrecer una experiencia creativa coherente y utilizable en un dominio acotado, con despliegue local trivial y coste practicamente nulo.

La informacion publica no especifica la arquitectura interna, el volumen de datos de entrenamiento ni el proceso de alineacion; la model card se centra en el uso practico y en los ajustes de inferencia recomendados (temperatura 0,4, top-k 10, penalizacion de repeticion 1,2 y hasta 700 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer decoder-only, inferido del pipeline text-generation) |
| Parametros totales | 51.697.728 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en f16 (archivo `tagoregpt-52m-f16.gguf`, 104 MB); no se listan otras cuantizaciones |
| Idiomas soportados | ingles (en), bengali (bn) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el repositorio, segun metadatos de parametros) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo mas alla de su naturaleza de modelo de generacion de texto con 51,7 millones de parametros entrenado desde cero. El autor no publica en la model card el numero de capas, la dimension del modelo, el mecanismo de atencion ni la longitud de contexto soportada. Tampoco se documenta el volumen de tokens de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

El unico dato tecnico operativo relevante es la recomendacion de inferencia: temperatura 0,4, top-k 10, penalizacion de repeticion 1,2 y un maximo de 700 tokens generados, ajustes ya incluidos en el `Modelfile` distribuido. La especializacion estilistica sugiere un corpus de entrenamiento centrado en la obra de Tagore y en textos literarios bengalies e ingleses, aunque esta composicion no esta confirmada en la documentacion disponible.

## Capacidades

- Generacion de poesia, canciones, relatos, capitulos de novela, obras de teatro, ensayos y cartas en el estilo de Rabindranath Tagore.
- Generacion bilingue: responde en ingles por defecto y produce texto en bengali cuando se solicita explicitamente ("in Bengali", "a Bengali poem about...").
- Control de atributos narrativos mediante instrucciones en lenguaje natural: lugar (ribera, aldea, ciudad, bosque, mar, campo, jardin), momento (amanecer, manana, mediodia, atardecer, noche, monzon, estaciones), tono (triste, alegre, anhelante, romantico, devocional, sereno), personaje (barquero, nina, madre, rey, mendigo, poeta, campesino, cartero, viajero) y longitud (corta o larga).
- Generacion de multiples borradores: la demo online muestra tres variantes lado a lado para una misma peticion.
- Interfaz conversacional basica (tag `conversational`), compatible con endpoints.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de poesia personalizada: un usuario pide "un poema corto y triste sobre un barquero anciano en la ribera al atardecer" y obtiene una pieza nueva en el estilo de Tagore, util para blogs literarios, newsletters o contenido creativo bajo demanda.
- Creacion de contenido en bengali: escritores o medios que necesitan texto en bengali pueden solicitar "a Bengali poem about the monsoon" y obtener una pieza lista para revision editorial, sin necesidad de un modelo multilingue grande.
- Educacion y divulgacion literaria: el modelo sirve como herramienta didactica para ilustrar el estilo, los temas y el registro de Tagore en talleres de literatura comparada o cursos de bengali.
- Prototipado de aplicaciones creativas: con 104 MB en GGUF y ejecucion en CPU, es adecuado para demos, pruebas de concepto y aplicaciones moviles o de escritorio con recursos limitados.
- Generacion de borradores para escritores: el modelo produce varias versiones de una misma idea (cancion, carta, escena teatral) que el autor humano puede pulir, acelerando la fase de ideacion.
- Contenido para comunidades de la diaspora bengali: cartas, poemas y relatos en bengali para eventos culturales, celebraciones de Rabindra Jayanti o publicaciones comunitarias.
- Despliegue local y offline: al ejecutarse en Ollama o LM Studio sin conexion, encaja en entornos con requisitos de privacidad o conectividad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con el archivo f16 de 104 MB; cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se requiere GPU; cualquier GPU con al menos 1-2 GB de VRAM (integrada incluida) es suficiente.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050, RTX 3050, RTX 4090, etc.), y tambien en Raspberry Pi y dispositivos similares.
- Opciones de despliegue: Ollama (`ollama run hf.co/dbishwarup/TagoreGPT-52M`), LM Studio, llama.cpp y la demo online en Streamlit.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera generacion en tiempo real incluso en CPU, aunque no se publican cifras.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de generacion poetica estilizada en bengali con este tamano y enfoque.

## Limitaciones y advertencias

- Modelo muy pequeno (52M): la coherencia decae en piezas largas; el autor recomienda textos cortos para mantener la fidelidad al tema.
- Deriva tematica: la model card advierte de que, si una pieza se desvia del tema, conviene repetir la peticion, ya que cada intento produce un resultado distinto.
- Riesgo de alucinacion y de atribucion incorrecta: al imitar el estilo de Tagore, el texto generado podria confundirse con obra original; debe etiquetarse siempre como generado.
- Sesgos: no se documentan evaluaciones de sesgo; el corpus literario de una epoca concreta puede reflejar estereotipos de genero, clase o religion presentes en la obra original.
- Limitaciones de idioma: solo ingles y bengali; no hay soporte de castellano ni de otras lenguas.
- Contexto: no se publica la longitud de contexto, lo que limita el diseno de aplicaciones multi-turno o de documentos largos.
- Licencia no disponible: no se puede confirmar el uso comercial; es imprescindible contactar con el autor antes de integrarlo en productos.
- Sin datos de benchmarks ni de entrenamiento: no es posible evaluar objetivamente su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dbishwarup/TagoreGPT-52M
- Demo online (Streamlit): https://tagoregpt.streamlit.app
- Ejecucion via Ollama: `ollama run hf.co/dbishwarup/TagoreGPT-52M`
