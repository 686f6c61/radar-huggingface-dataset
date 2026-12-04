# mradermacher/Fara-1.5-27B-Heretic-Uncensored-GGUF

## Resumen

Fara-1.5-27B-Heretic-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo Fara-1.5-27B-Heretic-Uncensored, un modelo multimodal de vision-lenguaje especializado en computer-use agents (CUA) y automatizacion de navegador. El modelo original lo desarrolla lmcfarlin a partir de una variante "abliterated" (decensored) de Fara, y esta version GGUF la produce mradermacher, un conocido cuantizador de la comunidad que publica pesos optimizados para inferencia local con llama.cpp y derivados.

El modelo cuenta con 26.895.998.464 parametros (aproximadamente 27B) y esta etiquetado para tareas de agentes web, automatizacion de navegador y uso multimodal. La variante "Heretic-Uncensored" indica que se ha aplicado una tecnica de abliteration para eliminar los mecanismos de rechazo del modelo base, lo que lo orienta a usos sin restricciones de contenido, con las implicaciones eticas y de seguridad que ello conlleva.

La relevancia actual de esta ficha radica en que ofrece una via practica para desplegar un modelo de 27B orientado a agentes en hardware de consumo mediante cuantizacion GGUF, con licencia MIT y soporte multimodal a traves de ficheros mmproj. Es, por tanto, una opcion para experimentacion local con agentes de navegador, aunque con caveats importantes sobre seguridad y calidad derivados de la cuantizacion y del proceso de abliteration.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal vision-lenguaje; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | 26.895.998.464 (aproximadamente 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16; quants i1 (imatrix) en repo separado |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (con ficheros mmproj separados para la parte multimodal) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por las etiquetas y el nombre, se trata de un modelo multimodal vision-lenguaje orientado a computer-use, es decir, capaz de procesar capturas de pantalla e instrucciones en lenguaje natural para generar acciones sobre interfaces graficas. El modelo original Fara-1.5-27B procede de un linaje de modelos para agentes de navegador, y esta variante concreta ha pasado por un proceso de abliteration (etiquetas "heretic", "uncensored", "decensored", "abliterated") que elimina las direcciones de rechazo en el espacio de activaciones.

La version aqui descrita es una cuantizacion estatica realizada por mradermacher con convert_type hf y quantize_version 2, que genera los ficheros GGUF a partir del modelo original en transformers. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se detalla si se emplearon tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Procesamiento multimodal de imagenes (vision-lenguaje) mediante los ficheros mmproj, orientado a interpretar capturas de pantalla e interfaces.
- Computer-use y automatizacion de navegador: generacion de acciones sobre paginas web y aplicaciones.
- Soporte de agentes y razonamiento multi-paso para tareas de navegacion.
- Integracion como agente web en pipelines tipo Magentic (etiqueta "magentic").
- Capacidades conversacionales multi-turno.
- Comportamiento "uncensored": ausencia de mecanismos de rechazo tras la abliteration.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Automatizacion de navegador para tareas repetitivas: rellenar formularios, extraer datos de portales web y navegar flujos multi-paso, aprovechando su orientacion a computer-use y su capacidad de interpretar capturas de pantalla.
- Testing de interfaces web: el modelo puede actuar como agente que recorre una aplicacion y verifica que los elementos interactivos responden, util en pipelines de QA automatizado.
- Asistencia a personas con dificultades de accesibilidad: interpretar la pantalla y ejecutar acciones guiadas por instrucciones en lenguaje natural.
- Investigacion sobre seguridad de agentes: al ser un modelo abliterated y sin filtros, sirve para estudiar comportamientos adversariales y limites de los agentes autonomos en entornos controlados.
- Prototipado local de agentes CUA: con cuantizaciones Q4_K_M (16,8 GB) se puede desplegar en una GPU de consumo para experimentar con agentes de navegador sin depender de APIs externas.
- Extraccion de informacion de documentos visuales: procesar capturas o imagenes de pantalla y transcribir o resumir su contenido gracias a la parte multimodal.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en GGUF, los datos de pantalla no salen del equipo, adecuado para entornos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K aproximadamente 11,2 GB; IQ4_XS 15,5 GB; Q4_K_M 16,8 GB; Q5_K_M 19,4 GB; Q6_K 22,2 GB; Q8_0 28,7 GB. Añadir el fichero mmproj (0,7-1,0 GB) para uso multimodal.
- GPU recomendadas: para Q4_K_M y Q5_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q8_0 se requiere una GPU de 32 GB o superior (A100 40 GB, H100, o configuracion multi-GPU).
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas para cuantizaciones Q4 (RTX 4080, RTX 4090, RTX 3090). Las cuantizaciones Q2_K y Q3_K_S podrian caber en GPUs de 12 GB con margen limitado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF. Los ficheros mmproj permiten la parte multimodal en llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Fara-1.5-27B-Heretic-Uncensored-GGUF (este) | ~27B | no disponible | MIT | GGUF | Vision-lenguaje, CUA, abliterated |
| Modelo base lmcfarlin/Fara-1.5-27B-Heretic-Uncensored | ~27B | no disponible | MIT | safetensors (transformers) | Version sin cuantizar del mismo modelo |
| Fara-1.5-27B (original, sin abliteration) | ~27B | no disponible | no disponible | no disponible | Variante con filtros de seguridad |
| Alternativas CUA de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado los mecanismos de rechazo, por lo que puede generar contenido danino, ofensivo o ilegal sin filtro. No recomendado para aplicaciones de cara al publico sin capas de moderacion adicionales.
- Solo ingles: el modelo declara unicamente el idioma "en"; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar acciones, elementos de interfaz o resultados; en agentes autonomos esto puede provocar ejecuciones erroneas.
- Cuantizacion: las versiones Q2_K y Q3_K_M reducen la calidad; el propio autor advierte que Q3_K_M es de "lower quality". Para produccion se recomienda Q5_K_M o superior.
- Contexto no documentado: se desconoce la ventana de contexto, lo que dificulta planificar tareas de agente con historiales largos.
- Uso comercial: la licencia MIT permite uso comercial, pero la ausencia de filtros traslada al desplegador toda la responsabilidad legal y etica sobre el contenido generado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas CUA, lo que impide comparar rigurosamente con alternativas.
- La parte multimodal requiere cargar el fichero mmproj por separado; sin el, el modelo funciona solo como texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Fara-1.5-27B-Heretic-Uncensored-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/lmcfarlin/Fara-1.5-27B-Heretic-Uncensored
- Quants i1 (imatrix): https://huggingface.co/mradermacher/Fara-1.5-27B-Heretic-Uncensored-i1-GGUF
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Fara-1.5-27B-Heretic-Uncensored-GGUF
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
