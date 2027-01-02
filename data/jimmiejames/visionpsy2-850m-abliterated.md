# Jimmiejames/VisionPsy2-850M-Abliterated

## Resumen

VisionPsy2-850M-Abliterated es una variante "abliterated" del modelo VisionPsy2-850M, desarrollado originalmente por Tether AI Research (QVAC) y modificado por Jimmiejames mediante la herramienta de abliteracion Heretic 2.1.0. Se trata de un modelo vision-lenguaje (VLM) de pequeno tamano, con aproximadamente 752 millones de parametros, distribuido en formato GGUF y con licencia Apache-2.0.

El objetivo de la modificacion es eliminar los mecanismos de rechazo (refusal) del modelo base: segun la model card, la version original rechazaba 9 de 12 prompts de prueba, mientras que esta variante abliderada no rechaza ninguno de los 12 en la re-test. El modelo es relevante en el ecosistema de IA open source como ejemplo de intervencion mecanistica sobre un VLM pequeno orientado a inferencia local y despliegues ligeros.

Al ser una cuantizacion sobre un modelo base pequeno y con vision, su utilidad practica se orienta a entornos con recursos limitados, prototipado rapido y despliegues en dispositivos o servidores modestos, siempre con las advertencias de seguridad que implica un modelo sin filtros de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (detalles de arquitectura no disponibles) |
| Parametros totales | 752.393.024 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (requiere `mmproj-VisionPsy2-850M-q8.gguf` para la parte visual) |

## Arquitectura y entrenamiento

Los datos disponibles indican que el modelo base, VisionPsy2-850M, es un modelo vision-lenguaje desarrollado por Tether AI Research con licencia Apache-2.0. La version publicada por Jimmiejames es una cuantizacion GGUF derivada de ese base, sobre la que se aplico una abliteracion con Heretic 2.1.0 el 5 de diciembre de 2026.

No se dispone de informacion sobre la arquitectura interna (tipo de encoder visual, backbone de lenguaje, mecanismo de atencion), los datos de entrenamiento (tokens, composicion del dataset) ni sobre el uso de RLHF, DPO o tecnicas de alineamiento adicionales. La intervencion de abliteracion consiste en modificar los pesos para neutralizar la direccion asociada al rechazo, segun refleja la model card al reportar 0 de 12 rechazos frente a 9 de 12 del modelo original. No se documentan detalles tecnicos de la cuantizacion ni del procedimiento exacto de abliteracion.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el Hub).
- Comprension de imagenes, al tratarse de un modelo vision-lenguaje que requiere el proyector multimodal `mmproj-VisionPsy2-850M-q8.gguf`.
- Inferencia sobre prompts multmodales (texto e imagen) en el formato GGUF.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidad de responder a prompts que el modelo base rechazaba, tras la abliteracion.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.
- No se dispone de informacion sobre capacidades multilingues especificas.

## Casos de uso

- Prototipado rapido de aplicaciones vision-lenguaje: con 752 millones de parametros y formato GGUF, el modelo puede ejecutarse en equipos modestos para validar ideas de interfaces imagen-texto antes de escalar a modelos mayores.
- Despliegue en entornos con VRAM limitada: la combinacion de cuantizacion GGUF y tamano reducido permite ejecutar el modelo en GPU de consumo o incluso en CPU, adecuado para demos y pruebas locales.
- Clasificacion y descripcion de imagenes en pipelines ligeros: el modelo puede generar descripciones o responder preguntas sobre imagenes en escenarios de bajo trafico donde no se justifica un VLM de mayor tamano.
- Investigacion sobre abliteracion y seguridad en VLMs: el par VisionPsy2-850M y su version abliterated permite comparar sistematicamente el efecto de la intervencion sobre las tasas de rechazo (9/12 frente a 0/12 documentado).
- Evaluacion de cuantizaciones GGUF para modelos multimodales: util para estudiar degradacion de calidad en la parte vision-lenguaje cuando se cuantiza a tamano reducido.
- Entornos conversacionales sin filtros de rechazo: aplicaciones internas de investigacion donde se requiere que el modelo no decline responder, asumiendo los riesgos de seguridad documentados en la seccion de limitaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada en la model card es la tasa de rechazo a 12 prompts de prueba: 0 de 12 en esta variante frente a 9 de 12 en el modelo original.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 0,6 GB y los pesos completos son 752 millones de parametros; en cuantizacion GGUF de 8 bits o inferior la inferencia deberia caber holgadamente en menos de 2 GB de VRAM, aunque el dato exacto depende de la cuantizacion elegida (no disponible).
- GPU recomendadas: al tratarse de un modelo pequeno, cualquier GPU con 4 GB o mas deberia ser suficiente; no se especifican modelos recomendados por el autor.
- Cabe en GPU de consumo: si, en tarjetas de gama media y baja (p. ej. RTX 3050, RTX 3060 o superiores) y potencialmente en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp y herramientas compatibles con GGUF (p. ej. Ollama u otros servidores GGUF); el autor indica compatibilidad con endpoints. Para la parte visual debe cargarse companionmente el proyector `mmproj-VisionPsy2-850M-q8.gguf`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| VisionPsy2-850M-Abliterated | 752 M | No disponible | Si (via mmproj GGUF) | Apache-2.0 | Version abliterated; 0/12 rechazos |
| VisionPsy2-850M (base) | ~850 M (segun nombre) | No disponible | Si | Apache-2.0 | Modelo original; 9/12 rechazos |
| Otros VLM pequenos (p. ej. SmolVLM, Moondream) | 0,2-2 B | Variable | Si | Variable (a menudo Apache-2.0 o similar) | Alternativas conocidas del mismo rango, pero no se dispone de datos comparativos de este modelo |

No se dispone de datos de rendimiento para establecer comparativas cuantitativas.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos del modelo, lo que incrementa el riesgo de producir contenido inapropiado o danoso; no debe usarse en produccion de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: al ser un modelo pequeno (752 M) y cuantizado, es esperable una calidad inferior y mayor probabilidad de errores facticos que modelos de mayor tamano; no se han publicado evaluaciones al respecto.
- No hay informacion sobre sesgos conocidos ni sobre el multilingue soportado.
- La longitud de contexto no esta documentada, lo que dificulta planificar usos con entradas largas.
- La licencia Apache-2.0 permite uso comercial y modificaciones, pero el modelo incluye una modificacion que elimina salvaguardas; el usuario asume la responsabilidad sobre el uso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de estabilidad o calidad.
- Para funcionar como modelo visual es imprescindible descargar el proyector multimodal `mmproj-VisionPsy2-850M-q8.gguf`; sin el, la parte de vision no operara.

## Enlaces

- Hugging Face: https://huggingface.co/Jimmiejames/VisionPsy2-850M-Abliterated
- GitHub (release v1.0): https://github.com/repkillers/VisionPsy2-850M-Abliterated
- Modelo base: https://huggingface.co/qvac/VisionPsy2-850M
- Proyector multimodal (referenciado en la model card): `mmproj-VisionPsy2-850M-q8.gguf`
