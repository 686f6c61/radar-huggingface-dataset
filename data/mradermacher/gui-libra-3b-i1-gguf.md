# mradermacher/GUI-Libra-3B-i1-GGUF

## Resumen

GUI-Libra-3B-i1-GGUF es la version cuantizada en formato GGUF del modelo GUI-Libra-3B, un modelo de vision-lenguaje (VLM) de 3.397 millones de parametros disenado especificamente para tareas de agentes GUI (interaccion con interfaces graficas de usuario). La cuantizacion la ha realizado mradermacher, un conocido generador de cuantizaciones GGUF para la comunidad open source, utilizando el metodo de cuantizacion con imatrix (matriz de importancia) para preservar la calidad del modelo original.

El modelo base, GUI-Libra-3B, ha sido entrenado sobre los datasets GUI-Libra-81K-SFT y GUI-Libra-81K-RL, lo que indica un proceso de ajuste supervisado seguido de aprendizaje por refuerzo orientado a tareas de interaccion con interfaces. Este repositorio ofrece una amplia gama de cuantizaciones (desde IQ1_S hasta Q6_K) que permiten ejecutar el modelo en hardware muy variado, desde GPUs de consumo hasta servidores, facilitando su despliegue en entornos de automatizacion de escritorio y agentes GUI.

La relevancia de este modelo radica en su enfoque especializado: mientras que la mayoria de VLMs genericos se centran en descripcion de imagenes o VQA, GUI-Libra-3B esta optimizado para comprender capturas de pantalla y generar acciones sobre elementos de interfaz, lo que lo convierte en una pieza clave para pipelines de automatizacion de UI y agentes autonomos que operan sobre sistemas operativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (vision-lenguaje), tipo transformer (detalles especificos no disponibles) |
| Parametros totales | 3.397.103.616 (~3.4B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, imatrix |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base GUI-Libra-3B (no se especifica si emplea un encoder visual tipo ViT, un proyector multimodal o un backbone LLM concreto). Los metadatos indican que se trata de un VLM con capacidad conversacional y orientado a agentes GUI. El proceso de entrenamiento documentado incluye dos fases: ajuste supervisado (SFT) sobre el dataset GUI-Libra-81K-SFT y aprendizaje por refuerzo (RL) sobre GUI-Libra-81K-RL, lo que sugiere un pipeline de alineacion orientado a mejorar la precision en la generacion de acciones sobre interfaces.

La cuantizacion i1-GGUF emplea matrices de importancia (imatrix) generadas a partir de datos de calibracion, una tecnica que permite asignar mayor precision a los pesos mas relevantes para la tarea, mejorando la calidad respecto a cuantizaciones estaticas del mismo tamano. El repositorio incluye el fichero imatrix (0.1 GB) para que los usuarios puedan generar sus propias cuantizaciones personalizadas. No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Comprension de imagenes y capturas de pantalla (VLM): el modelo procesa entradas visuales junto con texto, orientado a la interpretacion de interfaces graficas.
- Generacion de acciones GUI: capacidad de identificar elementos de interfaz y proponer acciones sobre ellos, segun el entrenamiento con datasets GUI-Libra.
- Razonamiento multimodal: combinacion de informacion visual y textual para la toma de decisiones.
- Capacidad conversacional: el tag "conversational" indica soporte para dialogos multi-turno.
- Soporte de agentes: disenado explicitamente para tareas de agente GUI, lo que implica razonamiento multi-paso sobre el estado de la interfaz.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitado a ingles (en) segun los metadatos.
- Modo de razonamiento extendido (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de interfaz (UI testing): el modelo puede analizar capturas de pantalla de una aplicacion y generar las acciones necesarias para recorrer flujos de usuario, integrándose en pipelines de QA automatizado. Su especializacion en GUI lo hace mas adecuado que un VLM generico para identificar botones, campos de texto y menus.
- Agentes de escritorio autonomos: con 3.4B de parametros y cuantizaciones desde 1.0 GB, puede desplegarse en equipos de escritorio para ejecutar tareas repetitivas sobre aplicaciones nativas (rellenar formularios, navegar menus), manteniendo la inferencia en local por privacidad.
- Asistentes de accesibilidad: el modelo puede interpretar la pantalla y guiar a usuarios con discapacidad visual mediante descripciones de los elementos interactivos y sugerencias de acciones.
- RPA (automatizacion robotica de procesos) de nueva generacion: a diferencia del RPA clasico basado en selectores fragiles, un VLM GUI puede adaptarse a cambios de layout, por lo que GUI-Libra-3B sirve para automatizar procesos sobre aplicaciones legacy sin API.
- Generacion de scripts de automatizacion: dado un objetivo en lenguaje natural y una captura de pantalla, el modelo puede generar los pasos o el codigo de automatizacion correspondiente para frameworks como Playwright o Selenium.
- Analisis de flujos de onboarding en productos digitales: el modelo puede recorrer una aplicacion y documentar el flujo de usuario, detectando fricciones o elementos mal etiquetados en la interfaz.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones IQ2/IQ3 (1.2-1.9 GB), puede ejecutarse en Raspberry Pi o mini-PCs para tareas de monitorizacion de pantalla y alertas basicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, solo pesos del modelo, sin contar el encoder visual ni el contexto):
  - i1-IQ1_S / IQ1_M: ~1.0-1.1 GB
  - i1-IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M: ~1.2-1.4 GB
  - i1-IQ3_XXS / IQ3_XS / IQ3_S / IQ3_M: ~1.5-1.7 GB
  - i1-IQ4_XS / IQ4_NL: ~2.0-2.1 GB
  - i1-Q4_K_S / Q4_K_M / Q4_0 / Q4_1: ~2.1-2.3 GB
  - i1-Q5_K_S / Q5_K_M: ~2.5 GB
  - i1-Q6_K: ~2.9 GB
- Nota: los modelos de vision requieren ademas el fichero mmproj (proyector multimodal), disponible en el repositorio estatico (mradermacher/GUI-Libra-3B-GGUF), que anade VRAM adicional no cuantificada en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060/4060 o superiores para un rendimiento fluido; A100/H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1060 6GB, RTX 2060, RTX 3050, etc.) con cuantizaciones Q4 o inferiores; incluso en CPU con llama.cpp para cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), LM Studio, y cualquier runtime compatible con GGUF y soporte multimodal (llama.cpp con mmproj). vLLM y TGI no soportan GGUF de forma nativa, por lo que para esos runtimes habria que usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| GUI-Libra-3B-i1-GGUF | ~3.4B | no disponible | VLM para agentes GUI | apache-2.0 | GGUF |
| GUI-Libra-3B (base) | ~3.4B | no disponible | VLM para agentes GUI | apache-2.0 | safetensors (transformers) |
| GUI-Libra-3B-GGUF (static) | ~3.4B | no disponible | VLM para agentes GUI | apache-2.0 | GGUF (cuantizacion estatica) |
| Otros VLM GUI de ~3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de informacion sobre modelos competidores equivalentes en la documentacion proporcionada. La diferencia principal entre esta version i1-GGUF y la version estatica (GUI-Libra-3B-GGUF) es el uso de imatrix para mejorar la calidad de las cuantizaciones de baja precision.

## Limitaciones y advertencias

- Idioma: el modelo solo soporta ingles segun los metadatos; su rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Sesgos conocidos: no disponibles en la informacion proporcionada, pero al estar entrenado sobre datasets de interaccion GUI, puede heredar sesgos de las interfaces y aplicaciones representadas en dichos datos.
- Riesgo de alucinacion: como todo VLM, puede generar descripciones erroneas de elementos de interfaz o proponer acciones sobre elementos inexistentes; en produccion se recomienda validar las acciones generadas contra el estado real de la UI.
- Limitaciones de contexto: no se especifica la longitud de contexto, lo que impide evaluar su idoneidad para tareas de agente con historiales largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones significativas, pero conviene revisar la licencia del modelo base y de los datasets de entrenamiento por si imponen condiciones adicionales.
- Caveat de produccion: las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS) pueden degradar significativamente la precision en la identificacion de elementos GUI; para tareas criticas se recomienda usar Q4_K_M o superior.
- El repositorio incluye el fichero imatrix pero no los ficheros mmproj; estos deben descargarse del repositorio estatico (mradermacher/GUI-Libra-3B-GGUF) para el funcionamiento multimodal.
- No se dispone de benchmarks publicados que permitan validar el rendimiento real del modelo en tareas GUI estandar.

## Enlaces

- Repositorio Hugging Face (cuantizacion i1-GGUF): https://huggingface.co/mradermacher/GUI-Libra-3B-i1-GGUF
- Repositorio Hugging Face (cuantizacion estatica GGUF): https://huggingface.co/mradermacher/GUI-Libra-3B-GGUF
- Modelo base: https://huggingface.co/GUI-Libra/GUI-Libra-3B
- Pagina de descargas del autor (overview): https://hf.tst.eu/model#GUI-Libra-3B-i1-GGUF
- Dataset SFT: https://huggingface.co/datasets/GUI-Libra/GUI-Libra-81K-SFT
- Dataset RL: https://huggingface.co/datasets/GUI-Libra/GUI-Libra-81K-RL
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
