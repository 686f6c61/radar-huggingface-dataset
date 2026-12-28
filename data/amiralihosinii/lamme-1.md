# Amiralihosinii/LAMMe-1

## Resumen

LAMMe-1 es un modelo de lenguaje experimental de autor independiente (Amiralihosinii), publicado en Hugging Face bajo el identificador `Amiralihosinii/LAMMe-1`. Se trata de un modelo a nivel de caracter (character-level), no preentrenado y no ajustado por instrucciones, cuyo proposito declarado es servir como primera iteracion experimental de un chatbot "LAMMe-1 Chat" desplegado mediante una interfaz Gradio.

El repositorio funciona en la practica como una aplicacion Gradio lista para subir a un Hugging Face Space, que requiere artefactos externos (`lamme_model.pt` y `vocab.json`) generados mediante un entrenamiento propio con el codigo fuente del repositorio LAMMe. Si no existen los pesos, la aplicacion lo indica explicitamente y no simula respuestas.

Su relevancia es muy limitada fuera del ambito educativo o de experimentacion personal: no dispone de licencia declarada, no publica idiomas soportados, no documenta arquitectura ni parametros y no incluye resultados de evaluacion. La ficha se redacta, por tanto, con la mayor parte de los campos marcados como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor la describe solo como modelo experimental a nivel de caracter) |
| Parametros totales | No disponible |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`lamme_model.pt`), acompanado de `vocab.json` para el vocabulario |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna (tipo de red, numero de capas, dimensiones ocultas, mecanismo de atencion). La unica informacion tecnica relevante es que se trata de un modelo a nivel de caracter entrenado desde cero: no ha pasado por una fase de preentrenamiento a gran escala ni por un ajuste posterior de instrucciones (sin SFT ni RLHF/DPO declarados).

El proceso de entrenamiento se delega al usuario: debe obtener el codigo fuente del repositorio LAMMe, entrenar el modelo por su cuenta y colocar los artefactos `lamme_model.pt` y `vocab.json` en la carpeta `artifacts/` del Space. El propio autor advierte de que con un conjunto de datos pequeno la salida sera debil y a menudo incoherente, y de que el entrenamiento practico requiere mas recursos que un VPS con 256 MB de RAM.

## Capacidades

- Generacion de texto a nivel de caracter, limitada a la distribucion aprendida del conjunto de datos de entrenamiento.
- No dispone de preentrenamiento, por lo que no se le pueden atribuir capacidades generales de lenguaje, razonamiento o conocimiento del mundo.
- Sin soporte declarado de tool calling ni function calling.
- Sin soporte declarado de agentes, planificacion o razonamiento multi-paso.
- Sin capacidades multilingues documentadas; el comportamiento dependera exclusivamente de los datos con los que se entrene.
- Sin capacidades de vision, audio ni modo de razonamiento explicito.
- Interfaz de chat de demostracion mediante Gradio (SDK 5.0.0) como unico mecanismo de interaccion documentado.

## Casos de uso

- Experimentacion educativa sobre entrenamiento de modelos a nivel de caracter: permite a un desarrollador observar el ciclo completo (preparacion de vocabulario, entrenamiento propio, carga de pesos en una aplicacion Gradio) con un coste computacional bajo.
- Pruebas de concepto de despliegue en Hugging Face Spaces: el repositorio sirve como plantilla de aplicacion Gradio que detecta la ausencia de pesos y lo notifica en lugar de devolver respuestas simuladas.
- Estudio de comportamiento de modelos no alineados: al no existir ajuste por instrucciones, sirve para documentar como se degrada la coherencia con corpus pequenos.
- Docencia sobre riesgos de atribucion: ejemplifica como una model card sin licencia, sin especificaciones y sin evaluacion impide su uso en entornos regulados.
- Investigacion sobre tokenizacion por caracter: util como linea base minima frente a modelos BPE o SentencePiece en tareas de modelado de lenguaje a pequena escala.
- No es adecuado para atencion al cliente, generacion de codigo, produccion, agentes ni cualquier escenario que requiera calidad de salida fiable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del tamano que resulte del entrenamiento por parte del usuario, que no esta documentado.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no determinable sin conocer el numero de parametros; para entrenamiento el autor solo indica que un VPS con 256 MB de RAM es insuficiente.
- Opciones de despliegue: Hugging Face Spaces con SDK Gradio 5.0.0; inferencia en PyTorch cargando `lamme_model.pt` junto a `vocab.json`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado de disponibilidad |
|---|---|---|---|---|
| LAMMe-1 (`Amiralihosinii/LAMMe-1`) | No disponible | No disponible | No disponible | Pesos no incluidos; requiere entrenamiento propio |
| Modelos a nivel de caracter tipo Karpathy "makemore" / nanoGPT | No disponible | No disponible | No disponible | Proyectos de referencia; no verificados en la informacion proporcionada |
| GPT-2 (OpenAI) | 124M-1.5B | 1024 tokens | No disponible en la informacion proporcionada | Pesos publicados; no verificado en esta busqueda |

No se dispone de datos de rendimiento comparables para realizar una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El autor reconoce explicitamente que el modelo no esta preentrenado ni ajustado por instrucciones; la salida puede ser debil e incoherente.
- No hay licencia declarada: cualquier uso comercial queda en una zona legal no determinada. Antes de reutilizarlo hay que contactar con el autor.
- No se documentan idiomas soportados; no hay garantia de comportamiento en castellano ni en ningun otro idioma.
- No se documenta tamano, arquitectura ni contexto, por lo que no se puede estimar consumo de memoria, latencia ni longitud maxima de entrada.
- Riesgo alto de alucinacion y de texto sin sentido, consustancial a un modelo a nivel de caracter entrenado con corpus pequenos.
- El repositorio no contiene los pesos (`lamme_model.pt` ni `vocab.json`): sin un entrenamiento previo del usuario la aplicacion no genera respuestas y lo declara.
- Cero descargas y cero "likes" en el momento de la consulta; ausencia total de validacion comunitaria.
- El nombre "LAMMe-1 Chat" puede llevar a confundirlo con un modelo conversacional, cuando no dispone de ajuste conversacional alguno.
- No apto para produccion, para entornos regulados ni para decisiones automatizadas sin revision humana.

## Enlaces

- Hugging Face: https://huggingface.co/Amiralihosinii/LAMMe-1
- Repositorio LAMMe para el codigo de entrenamiento: no disponible (referenciado en la model card pero sin enlace)
- Paper, blog, demo publica o repositorio de codigo adicionales: no disponibles
