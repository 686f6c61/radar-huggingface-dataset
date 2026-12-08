# mradermacher/Sico-GUI-9B-i1-GGUF

## Resumen

Sico-GUI-9B-i1-GGUF es la colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo base microsoft/Sico-GUI-9B, un modelo vision-language de aproximadamente 8.950 millones de parámetros diseñado específicamente para actuar como agente de interfaz gráfica (GUI agent) en entornos de escritorio y móviles. El modelo original lo desarrolla Microsoft y está pensado para interpretar capturas de pantalla y emitir acciones sobre la interfaz (pulsaciones, deslizamientos, entradas de texto), lo que lo sitúa en la categoría de modelos "computer-use".

Esta variante concreta no aporta pesos nuevos: es una redistribución cuantizada con la técnica i1 (imatrix) del modelo original, orientada a ejecución local con llama.cpp y derivados. El repositorio incluye un abanico amplio de cuantizaciones que van desde IQ1_S (unos 3,0 GB) hasta Q6_K (unos 7,5 GB), lo que permite desplegar el modelo en hardware de consumo con distintas restricciones de VRAM y calidad.

La relevancia actual reside en que los agentes de interfaz gráfica requieren modelos multimodales capaces de razonar sobre imágenes y texto con baja latencia, y esta colección facilita su prueba y despliegue en equipos locales sin depender de infraestructura en la nube. La licencia MIT del modelo base simplifica su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (arquitectura interna del modelo base no detallada en la informacion disponible) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones i1); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base en la informacion proporcionada. Por los tags del repositorio (multimodal, vision-language) y su funcion como GUI agent, se trata de un modelo que combina un codificador visual con un decodificador de lenguaje para procesar capturas de pantalla y generar acciones estructuradas sobre la interfaz. El numero de parametros (8,95 mil millones) corresponde al total reportado en safetensors.

Tampoco se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Esta variante i1 aplica cuantizacion con matrices de importancia (imatrix) generadas a partir de datos de calibracion, lo que en la practica mejora la fidelidad de las cuantizaciones de baja precision respecto a las cuantizaciones estaticas equivalentes. Los ficheros mmproj necesarios para la parte visual se alojan en el repositorio estatico del mismo autor.

## Capacidades

- Interpretacion de capturas de pantalla y comprension de interfaces graficas (vision-language).
- Generacion de acciones de agente sobre GUI: pulsaciones, deslizamientos, entradas de texto y navegacion.
- Orientado a agentes de escritorio y de movil (tags gui-agent, mobile-agent, android, computer-use).
- Razonamiento multimodal combinando imagen y texto en el bucle de decision del agente.
- Conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues limitadas al ingles segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas en Android: el modelo puede procesar capturas de pantalla del dispositivo y emitir acciones de toque o deslizamiento para completar flujos repetitivos, como rellenar formularios o navegar menus de ajustes, gracias a su naturaleza de mobile-agent.
- Pruebas de regresion de interfaces moviles: integrado en un pipeline de QA, el modelo interpreta la pantalla tras cada build y verifica que los elementos esperados estan presentes, reduciendo la necesidad de scripts de UI fragiles.
- Asistencia a usuarios en escritorio: un agente basado en este modelo puede guiar o ejecutar pasos en aplicaciones de escritorio a partir de instrucciones en lenguaje natural y capturas de pantalla, util en soporte tecnico de primer nivel.
- Extraccion de datos de pantallas: dado que comprende la disposicion visual, puede localizar y transcribir campos relevantes de una interfaz (importes, estados, etiquetas) para alimentar sistemas downstream.
- Automatizacion de flujos RPA ligeros: en lugar de mantener selectores de UI, se puede desplegar el modelo cuantizado en Q4_K_M para que decida la siguiente accion en funcion de la imagen, con un coste de hardware contenido.
- Prototipado local de agentes computer-use: las cuantizaciones pequenas (IQ2/IQ3) permiten experimentar en portatiles con GPU de gama media antes de escalar a despliegues mayores.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp, las capturas de pantalla no salen del equipo, lo que encaja en escenarios con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el overhead de contexto y del proyector visual. Orientativo: IQ2_M ~3,8 GB, Q4_K_M ~5,8 GB, Q6_K ~7,5 GB.
- GPU recomendadas: para cuantizaciones Q4/Q5, tarjetas con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070); para Q6_K, 12-16 GB; para despliegues de mayor throughput, A100 o H100.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones Q4 y Q5 con 8 GB o mas de VRAM; las IQ2/IQ3 caben en tarjetas de 6 GB.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; el tag endpoints_compatible sugiere integracion con APIs estilo OpenAI. Para la parte visual se requiere el fichero mmproj del repositorio estatico.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada para establecer una comparativa rigurosa. Como referencia estructural, el modelo base microsoft/Sico-GUI-9B (safetensors, licencia MIT) es la alternativa directa sin cuantizar, y el repositorio estatico mradermacher/Sico-GUI-9B-GGUF ofrece cuantizaciones no imatrix del mismo modelo.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Sico-GUI-9B-i1-GGUF (este) | ~8,95 B | no disponible | MIT | GGUF i1 |
| microsoft/Sico-GUI-9B | ~8,95 B | no disponible | MIT | safetensors |
| Sico-GUI-9B-GGUF (estatico) | ~8,95 B | no disponible | MIT | GGUF estatico |

## Limitaciones y advertencias

- Modelo entrenado y etiquetado principalmente en ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion en la interpretacion de pantallas: puede identificar elementos inexistentes o emitir acciones erroneas, lo que exige validacion y mecanismos de parada en produccion.
- Las cuantizaciones de baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; el propio autor las marca como "for the desperate" o "very low quality".
- La parte visual requiere ficheros mmproj separados alojados en el repositorio estatico; un despliegue sin ellos pierde la capacidad multimodal.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.
- Licencia MIT: permite uso comercial, pero conviene revisar los terminos del modelo base y de los datasets de entrenamiento originales.
- Al ser un agente que actua sobre interfaces, un error puede provocar acciones destructivas (borrados, compras, envios); se recomienda sandbox y confirmacion humana en pasos criticos.
- No se dispone de informacion sobre la longitud de contexto, lo que limita la planificacion de conversaciones o historiales largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Sico-GUI-9B-i1-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Sico-GUI-9B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Sico-GUI-9B-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
