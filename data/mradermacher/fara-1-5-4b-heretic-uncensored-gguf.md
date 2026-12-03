# mradermacher/Fara-1.5-4B-Heretic-Uncensored-GGUF

## Resumen

Fara-1.5-4B-Heretic-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo Fara-1.5-4B-Heretic-Uncensored, publicado por mradermacher a partir del modelo original de lmcfarlin. Se trata de un modelo de lenguaje y vision de 4.205.751.296 parametros (aproximadamente 4,2 millardos) orientado a tareas de computer-use (CUA), automatizacion de navegador y agentes web multimodales. La familia Fara, asociada al ecosistema Magentic, esta disenada especificamente para que un agente interactue con interfaces graficas y paginas web mediante capturas de pantalla y acciones estructuradas.

La variante "Heretic-Uncensored" indica que el modelo ha sido sometido a un proceso de abliteration o decensoring respecto al modelo base, eliminando parte de los rechazos de seguridad, y posteriormente a un proceso de "capability-healing" mediante self-distillation para recuperar capacidades que suelen degradarse tras la abliteration. El resultado es un modelo sin los filtros habituales de rechazo, pensado para entornos controlados y de investigacion.

Esta publicacion concreta es una recopilacion de cuantizaciones estaticas GGUF generadas por mradermacher, que van desde Q2_K (2,1 GB) hasta f16 (8,5 GB), ademas de los ficheros mmproj necesarios para el componente multimodal. Esto permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, algo inviable con los pesos originales en precision completa. La licencia es MIT y el idioma declarado es unicamente el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal vision-lenguaje, base transformer) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su naturaleza multimodal vision-lenguaje. Los tags indican que se trata de un modelo disenado para computer-use y automatizacion de navegador, con soporte de entrada visual (capturas de pantalla) y salida de acciones estructuradas. El modelo original pertenece a la familia Fara del ecosistema Magentic, orientada a agentes que operan sobre interfaces web.

El proceso de creacion de esta variante incluye dos fases documentadas en los tags: por un lado, "abliterated/decensored", que implica la eliminacion de direcciones de rechazo en el espacio de activaciones para reducir las negativas del modelo; por otro, "capability-healing" mediante "self-distillation", una tecnica que busca restaurar el rendimiento en tareas generales tras la abliteration. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Esta publicacion concreta es unicamente una recopilacion de cuantizaciones estaticas generadas con herramientas de cuantizacion GGUF, sin reentrenamiento adicional.

## Capacidades

- Generacion de texto conversacional en ingles.
- Comprension de imagenes y capturas de pantalla (vision-lenguaje) mediante los ficheros mmproj.
- Computer-use (CUA): interpretacion de interfaces graficas y generacion de acciones sobre ellas.
- Automatizacion de navegador web y agentes web.
- Razonamiento multi-paso orientado a tareas de agente.
- Integracion en pipelines de agente del ecosistema Magentic.
- Modo sin censura: ausencia de rechazos de seguridad tras la abliteration.
- Compatible con endpoints de inferencia (tag endpoints_compatible).

## Casos de uso

- Automatizacion de tareas de navegador: el modelo puede recibir capturas de pantalla de una pagina web y generar acciones (clic, escritura, scroll) para completar flujos como rellenar formularios o extraer datos, gracias a su entrenamiento especifico en computer-use.
- Testing de interfaces de usuario: se puede emplear como agente que recorre una aplicacion web y verifica que los elementos interactivos responden, sustituyendo scripts de Selenium fragiles por un agente visual.
- Asistente de escritorio controlado: en un entorno sandbox, el modelo puede operar sobre aplicaciones de escritorio mediante capturas de pantalla, util para prototipos de agentes de automatizacion personal.
- Investigacion sobre seguridad de agentes: al ser un modelo decensored, resulta util para estudiar comportamientos de agentes sin filtros en entornos aislados y analizar riesgos de automatizacion.
- Extraccion de datos de paginas dinamicas: el modelo puede interpretar visualmente contenido renderizado con JavaScript y devolver datos estructurados, alli donde el scraping clasico falla.
- Despliegue local en hardware de consumo: gracias a las cuantizaciones Q4_K_M (2,8 GB) y Q5_K_M (3,2 GB), puede ejecutarse en GPUs de consumo para prototipos de agentes sin depender de APIs externas.
- Generacion de texto en ingles sin restricciones de contenido: util en entornos de investigacion creativa o roleplay donde se requiere ausencia de rechazos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~2,1 GB; Q3_K_M ~2,4 GB; Q4_K_S/Q4_K_M ~2,7-2,8 GB; Q5_K_M ~3,2 GB; Q6_K ~3,6 GB; Q8_0 ~4,6 GB; f16 ~8,5 GB.
- Componente multimodal adicional: mmproj-Q8_0 (~0,5 GB) o mmproj-f16 (~0,8 GB) deben cargarse junto al modelo para tareas de vision.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 para mayor velocidad; A100/H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con 6 GB o mas usando Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF y mmproj; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Fara-1.5-4B-Heretic-Uncensored-GGUF | 4,2 B | no disponible | MIT | GGUF | Computer-use multimodal, decensored |
| Modelo base lmcfarlin/Fara-1.5-4B-Heretic-Uncensored | 4,2 B | no disponible | MIT | safetensors | Version sin cuantizar |
| Fara-1.5-4B (original, familia Fara) | no disponible | no disponible | no disponible | no disponible | Referencia de la familia; datos no disponibles en la informacion proporcionada |

No se dispone de datos suficientes sobre modelos comparables de la misma categoria (agentes computer-use de ~4B) en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Al ser una variante abliterated/decensored, carece de los mecanismos de rechazo habituales: puede generar contenido ofensivo, inseguro o ilegal. No debe desplegarse en produccion orientada a usuarios finales sin capas adicionales de moderacion.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas de agente donde una accion incorrecta puede tener consecuencias reales.
- El proceso de abliteration puede degradar capacidades generales; el "capability-healing" mitiga pero no garantiza una recuperacion completa.
- La longitud de contexto no esta documentada, lo que dificulta planificar tareas de agente con historiales largos.
- El uso comercial esta permitido por la licencia MIT, pero la responsabilidad legal del contenido generado recae en el desplegador.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) degradan notablemente el rendimiento; se recomienda Q4_K_M o superior para tareas de agente.
- La fecha de creacion del repositorio (2026-11-30) es posterior a la fecha actual de referencia habitual; verificar la integridad y procedencia de los ficheros antes de su uso.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Fara-1.5-4B-Heretic-Uncensored-GGUF
- Modelo base: https://huggingface.co/lmcfarlin/Fara-1.5-4B-Heretic-Uncensored
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Fara-1.5-4B-Heretic-Uncensored-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Fara-1.5-4B-Heretic-Uncensored-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
