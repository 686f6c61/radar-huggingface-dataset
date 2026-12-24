# felixweb/MicroStories-MOE

## Resumen
MicroStories-MOE es la variante de mezcla de expertos (MoE) de MicroStories, un modelo generativo de microrelatos en ingles desarrollado por el usuario felixweb. Se trata de un modelo de tipo completion, no de un asistente conversacional ni de instrucciones, disenado para continuar una linea inicial y producir historias breves para lectores jovenes o de nivel inicial.

La arquitectura emplea un enrutador que selecciona para cada token un subconjunto reducido de redes expertas en lugar de ejecutar una unica ruta feed-forward compartida, lo que mantiene baja la computacion activa mientras aumenta la capacidad especializada. El objetivo es la inferencia local en dispositivos de bajo coste o sin pantalla, sin conexion ni cuentas en la nube.

El lanzamiento es muy reciente (creado el 16 de diciembre de 2026) y, segun la propia model card, el repositorio de Hugging Face todavia no contiene los pesos: solo publica la tarjeta del modelo. Los detalles de numero de expertos, configuracion de enrutamiento, parametros y receta de entrenamiento se anuncian como pendientes de documentar con la subida de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos dispersa (MoE) |
| Parametros totales | No disponible (pendiente de subida de pesos y documentacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el bundle previsto incluye safetensors |
| Idiomas soportados | Ingles exclusivamente (etiqueta `en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors previsto (`model.safetensors`, `config.json`, `generation_config.json`, `tokenizer.json`, `tokenizer_config.json`); aun no subidos |

## Arquitectura y entrenamiento
MicroStories-MOE sustituye la ruta feed-forward unica compartida de un transformer por una mezcla de expertos dispersa: para cada token, un router selecciona un numero reducido de redes expertas, de modo que solo se ejecuta una fraccion de la capacidad total. Segun el autor, este diseno mantiene el coste computacional activo bajo a la vez que añade capacidad especializada para patrones linguisticos y narrativos, un compromiso adecuado para memoria y computo restringidos.

La model card no ofrece datos verificables sobre composicion del dataset, numero de tokens de entrenamiento, uso de tecnicas de prefmento como RLHF, DPO o instruccion, ni cifras de hiperparametros. No se menciona ningun mecanismo de atencion lineal, decodificacion especulativa u otra innovacion adicional. Tampoco se detalla la configuracion del router (top-k, numero de expertos, funcion de balanceo de carga), que el autor indica que se documentara junto con la liberacion de los pesos.

## Capacidades
- Generacion de texto en ingles en modo completion: continuacion de una linea inicial con microrelatos simples.
- Enrutamiento disperso via MoE para reducir computo activo.
- Diseno orientado a inferencia local y sin conexion en dispositivos de bajo coste.
- No es un chatbot ni un modelo de seguimiento de instrucciones.
- No soporta tool calling ni function calling (no mencionado en la model card).
- No soporta agentes ni razonamiento multi-paso (fuera del alcance declarado).
- No soporta vision, audio ni thinking mode.
- No se declaran capacidades multilingues: solo ingles.

## Casos de uso
- Reproductores de cuentos offline: el modelo recibe una linea inicial y genera un microrelato local para dispositivos sin pantalla ni conectividad, sin nube ni cuentas.
- Juguetes educativos y dispositivos infantiles de lectura: generacion de historias cortas adaptadas a lectores iniciales directamente en el hardware.
- Prototipado de generacion de texto en el dispositivo (on-device) en entornos aislados por privacidad, donde no se quiere enviar prompts a un servicio externo.
- Aplicaciones de arranque narrativo (story starters) para talleres de escritura infantil: el modelo produce borradores a partir de consignas cortas.
- Demos de educacion en IA sobre arquitecturas MoE: util para ilustrar enrutamiento disperso en modelos de tamano reducido, con licencia MIT.
- Generacion de contenido de bajo coste en microcontroladores o SBC con recursos limitados, siempre que la cuantizacion sea viable una vez publicados los pesos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible, ya que no se han publicado el recuento de parametros en activos ni totales ni el contexto.
- GPU recomendadas: no disponible; el autor apunta a dispositivos de bajo coste y borde (edge), sin modelos concretos.
- Compatibilidad con consumer GPU: presumiblemente viable por el perfil objetivo (micro-LM en borde), pero no verificable sin pesos ni cifras.
- Opciones de despliegue: libreria `transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y los formatos previstos son safetensors, no cuantizados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MicroStories-MOE (felixweb) | No disponible | No disponible | MoE dispersa, ingles, microrelatos | MIT | Tarjeta publicada; pesos pendientes |
| MicroStories (original, mismo autor) | No disponible en esta informacion | No disponible | Completion densa de microrelatos | MIT (segun referencia del autor) | Referenciada en la model card; no verificada aqui |
| Alternativas de micro-LM en borde | No disponible | No disponible | Modelos pequenos de completion | Variable | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa fiable con otros modelos de la misma categoria.

## Limitaciones y advertencias
- Alcance restringido: generacion de microrelatos en ingles de estructura simple; no es una planta para conversacion, preguntas factuales, asesoramiento ni escritura extensa.
- Solo ingles; otros idiomas quedan explicitamente fuera de su uso previsto.
- Riesgo de alucinacion y salida incoherente en prompts fuera del dominio narrativo para el que se ha disenado.
- Pesos no publicados: no se puede ejecutar el modelo ni verificar su calidad, tamano real, receta de entrenamiento ni contexto.
- Sin cifras de expertos ni parametros, no es posible estimar con precisión requisitos de memoria, calidad de cuantizacion o latencia.
- Licencia MIT permisiva, sin restricciones de uso comercial declaradas en la model card.
- Sesgos: no se documenta analisis de sesgos; el corpus y el proceso de filtrado son desconocidos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/felixweb/MicroStories-MOE
- No se han encontrado en la busqueda web enlaces adicionales a papers, blogs, demos o repositorios del modelo.
