# mradermacher/Sico-GUI-4B-GGUF

## Resumen

Sico-GUI-4B es un modelo multimodal de tipo vision-language disenado especificamente para actuar como agente de interfaz grafica (GUI agent) en entornos de escritorio y moviles. Lo desarrolla Microsoft y esta construido sobre una arquitectura transformer de 4.205.751.296 parametros (aproximadamente 4,2 mil millones). Su proposito es interpretar capturas de pantalla y generar acciones sobre la interfaz (toques, clics, texto, desplazamientos), lo que lo convierte en una pieza clave para automatizacion de tareas en Android y computer-use.

La version aqui descrita es una cuantizacion GGUF realizada por mradermacher a partir del modelo original `microsoft/Sico-GUI-4B`. Esta publicada bajo licencia MIT y ofrece un abanico de cuantizaciones estaticas (desde Q2_K hasta f16) junto con el proyector multimodal (`mmproj`) en Q8_0 y f16, lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp u otros motores compatibles con GGUF.

Su relevancia actual radica en la creciente demanda de agentes capaces de operar interfaces reales sin APIs especificas, y en que un modelo de solo 4B parametros cuantizado a 4 bits ocupa unos 2,8 GB, haciendolo viable en GPUs de consumo y en entornos con recursos limitados. La ficha se centra en la version GGUF; los datos de la model card original de Microsoft no estan incluidos en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (detalle no disponible) |
| Parametros totales | 4.205.751.296 (aprox. 4,2B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna mas alla de que se trata de un modelo transformer multimodal de tipo vision-language orientado a agentes GUI. El modelo base es `microsoft/Sico-GUI-4B`, con 4.205.751.296 parametros reales segun los safetensors del repositorio original. La model card de la cuantizacion no incluye datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El repositorio GGUF incluye un proyector multimodal separado (`mmproj`) en dos precisiones (Q8_0 y f16), lo que confirma que el modelo procesa imagenes (capturas de pantalla) ademas de texto. Las cuantizaciones son estaticas (no imatrix); el autor indica que las versiones ponderadas/imatrix estan disponibles en un repositorio aparte (`mradermacher/Sico-GUI-4B-i1-GGUF`). No se dispone de informacion sobre innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de acciones sobre interfaces graficas: interpreta capturas de pantalla y produce comandos de interaccion (toques, clics, entrada de texto, desplazamientos) propios de un GUI agent.
- Comprension visual: al ser un modelo vision-language, procesa imagenes de pantalla como entrada principal.
- Automatizacion de tareas en Android y entornos de escritorio (computer-use).
- Razonamiento multi-paso orientado a agentes: la etiqueta `agent` sugiere soporte para cadenas de acciones, aunque el detalle no esta en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Automatizacion de pruebas de interfaz en Android: el modelo puede recibir capturas de pantalla de una app y generar las acciones necesarias para recorrer flujos de usuario, sustituyendo scripts de UI fragiles por un agente visual.
- Asistentes de accesibilidad: un agente que observa la pantalla y ejecuta acciones en nombre de usuarios con dificultades motoras, traduciendo instrucciones en lenguaje natural a toques y gestos concretos.
- RPA (automatizacion robotica de procesos) en moviles: ejecucion de tareas repetitivas como rellenar formularios, navegar menus o extraer datos de apps sin API, usando el modelo como motor de decision visual.
- Computer-use en escritorio: integracion en pipelines que controlan aplicaciones de escritorio mediante capturas y eventos de raton/teclado, util para tareas de soporte y operaciones.
- Agentes de navegacion web guiada: interpretacion de paginas renderizadas para decidir el siguiente clic o campo a rellenar en flujos de compra, reserva o consulta.
- Despliegue en dispositivos con recursos limitados: gracias a las cuantizaciones Q4_K_M (2,8 GB) y Q2_K (2,1 GB), el modelo puede ejecutarse en portatiles o mini-PCs con GPU modesta para prototipos de agentes GUI.
- Investigacion en agentes multimodales: base ligera para experimentar con politicas de accion sobre interfaces sin depender de modelos de decenas de miles de millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~2,1 GB
  - Q3_K_M: ~2,4 GB
  - Q4_K_S / IQ4_XS: ~2,7 GB
  - Q4_K_M: ~2,8 GB
  - Q5_K_M: ~3,2 GB
  - Q6_K: ~3,6 GB
  - Q8_0: ~4,6 GB
  - f16: ~8,5 GB
- Proyector multimodal adicional: ~0,5 GB (mmproj-Q8_0) o ~0,8 GB (mmproj-f16).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o A100/H100 para f16 y cargas concurrentes.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 6 GB o mas usando Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF y `mmproj` para entrada visual. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI, aunque no se detalla.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni modelos comparables de la misma categoria (GUI agents multimodales de ~4B) que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Idioma: el modelo esta etiquetado unicamente para ingles (`language: en`); el rendimiento en castellano no esta garantizado.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar tareas con historiales largos de interaccion.
- Alucinacion: como modelo de 4B orientado a acciones, puede generar comandos incorrectos o coordenadas erroneas sobre la interfaz; en produccion conviene validar cada accion contra el estado real de la pantalla.
- Sesgos: no se documentan sesgos especificos; al entrenarse probablemente con capturas de apps concretas, puede degradarse en interfaces no vistas.
- Licencia MIT: permite uso comercial y modificacion, pero se recomienda revisar la licencia del modelo base original de Microsoft por si hubiera terminos adicionales no reflejados en la cuantizacion.
- Cuantizaciones agresivas (Q2_K, Q3_K_S) pueden degradar notablemente la precision en tareas de localizacion visual; para produccion se recomienda Q4_K_M o superior.
- Las cuantizaciones son estaticas; el autor ofrece variantes imatrix en otro repositorio, que suelen preservar mejor la calidad a igual tamano.
- No hay datos publicados de benchmarks en esta ficha, por lo que las afirmaciones de calidad deben validarse con evaluaciones propias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sico-GUI-4B-GGUF
- Modelo base original: https://huggingface.co/microsoft/Sico-GUI-4B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Sico-GUI-4B-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Sico-GUI-4B-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
