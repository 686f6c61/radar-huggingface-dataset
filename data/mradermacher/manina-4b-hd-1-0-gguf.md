# mradermacher/Manina-4B-HD-1.0-GGUF

## Resumen

Manina-4B-HD-1.0 es un modelo de visión-lenguaje de 4.326 millones de parámetros (4,3B) especializado en GUI grounding y automatización de agentes móviles (computer-use). Lo desarrolla manina-ai y esta versión concreta es una cuantización estática en formato GGUF publicada por mradermacher, pensada para ejecución local en llama.cpp y compatible con endpoints. El modelo base está construido sobre la familia Qwen3.5, según indican las etiquetas de la model card, y está orientado a tareas de localización de elementos de interfaz y razonamiento sobre capturas de pantalla.

Su relevancia radica en que aborda un nicho muy concreto y en auge: los agentes que operan interfaces gráficas (móviles y escritorio). A diferencia de los modelos generalistas, Manina-4B-HD-1.0 está afinado para el benchmark ScreenSpot-v2, lo que sugiere un entrenamiento específico en grounding visual. El tamaño de 4,3B parámetros permite desplegarlo en hardware de consumo, algo crítico para pipelines de agentes que necesitan baja latencia y ejecución local.

La licencia es propietaria de investigación (manina-research-1.0), lo que condiciona su uso comercial. El modelo solo declara soporte para inglés. Esta ficha documenta la versión GGUF cuantizada, que incluye el proyector multimodal (mmproj) en variantes Q8_0 y f16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language basada en Qwen3.5 (según etiquetas de la model card); detalles exactos no disponibles |
| Parámetros totales | 4.326.350.848 (4,3B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (inglés) |
| Licencia | manina-research-1.0 (propietaria, uso de investigación) |
| Formato de pesos | GGUF (cuantizaciones estáticas), con proyector multimodal separado (mmproj) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de la etiqueta `qwen3.5` y la categoría `vision-language`. Por tanto, se infiere que se trata de un transformer multimodal con un codificador visual y un decodificador de lenguaje, pero no se especifican el número de capas, la dimensión oculta, el mecanismo de atención ni el esquema de fusión de modalidades. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Lo que sí se desprende de las etiquetas es la orientación del entrenamiento: `gui-grounding`, `mobile-agent`, `computer-use` y `screenspot-v2`. Esto indica un ajuste fino supervisado sobre datos de localización de elementos de interfaz (coordenadas de clics sobre capturas de pantalla) y posiblemente trayectorias de agentes. La referencia al paper `arxiv:2612.00985` sugiere que existe una publicación técnica asociada, aunque su contenido no se ha proporcionado en la información disponible. No se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Grounding visual de interfaces gráficas: localización de elementos (botones, campos, iconos) sobre capturas de pantalla, devolviendo coordenadas o regiones.
- Comprensión de imágenes y capturas de pantalla en combinación con instrucciones en lenguaje natural.
- Razonamiento orientado a agentes móviles y computer-use (interpretación de estado de pantalla para decidir la siguiente acción).
- Generación de texto conversacional (etiqueta `conversational`).
- Soporte multimodal mediante proyector mmproj separado en los GGUF.
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking o razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Automatización de pruebas de interfaz móvil: el modelo puede localizar elementos en capturas de pantalla durante tests end-to-end, sustituyendo selectores frágiles por grounding visual, gracias a su entrenamiento específico en ScreenSpot-v2.
- Agentes de computer-use en escritorio: interpretar el estado de una ventana y decidir la siguiente acción (clic, escritura) en flujos RPA, aprovechando su tamaño reducido para ejecución local.
- Asistentes de accesibilidad: traducir instrucciones verbales en acciones sobre la pantalla para usuarios con dificultades motoras, usando grounding visual sobre la UI.
- Automatización de tareas repetitivas en apps móviles: rellenar formularios o navegar menús a partir de instrucciones en inglés, con despliegue en dispositivo o servidor ligero.
- Extracción de información de capturas de pantalla: identificar y describir elementos de una UI para generar documentación o inventarios de componentes.
- Pipelines de agentes con latencia baja: al caber en GPU de consumo en cuantizaciones Q4, puede integrarse en bucles de agente que requieren muchas inferencias por minuto sin depender de la nube.
- Prototipado de investigación en grounding visual: base cuantizada para experimentar con agentes GUI en entornos controlados bajo licencia de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona la etiqueta `screenspot-v2` como dominio de entrenamiento/evaluación, sin cifras.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, sin contar overhead de contexto):
  - Q2_K: ~2,1 GB
  - Q3_K_M: ~2,5 GB
  - Q4_K_M: ~2,9 GB
  - Q5_K_M: ~3,3 GB
  - Q6_K: ~3,7 GB
  - Q8_0: ~4,7 GB
  - f16: ~8,8 GB
  - Añadir ~0,5 GB (mmproj Q8_0) o ~0,8 GB (mmproj f16) para la parte multimodal.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para Q4_K_M con mmproj; RTX 3060/4060 en adelante para cuantizaciones bajas; RTX 4090, A100 o H100 para f16 y contextos largos.
- Cabe en GPU de consumo: sí, en Q4_K_M o Q5_K_M con 6-8 GB de VRAM; en Q8_0 requiere ~6 GB solo para pesos más contexto.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints (la model card indica `endpoints_compatible`); vLLM y TGI no están confirmados para esta versión GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Manina-4B-HD-1.0 (esta ficha) | 4,3B | no disponible | GUI grounding / mobile agent | manina-research-1.0 | GGUF en HF |
| Qwen2.5-VL-3B | ~3B | no disponible en esta ficha | Visión-lenguaje general | Apache 2.0 (según versión) | HF, amplia |
| UI-TARS (variantes pequeñas) | variable | no disponible | Agentes GUI | según versión | HF |

No se dispone de datos de rendimiento comparativos en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia manina-research-1.0: restringe el uso, presumiblemente a investigación; verificar el archivo LICENSE antes de cualquier uso comercial.
- Solo inglés: no se declara soporte multilingüe, lo que limita su uso en castellano.
- Riesgo de alucinación en coordenadas: los modelos de grounding pueden devolver localizaciones plausibles pero incorrectas, especialmente en UIs densas o con elementos similares.
- Sesgos: no documentados; al entrenarse sobre capturas de pantalla, puede heredar sesgos de las plataformas y resoluciones presentes en el dataset.
- Contexto y arquitectura no documentados: dificulta planificar despliegues con ventanas largas.
- Cuantizaciones bajas (Q2_K, Q3_K_S) degradan la precisión del grounding; para producción se recomienda Q4_K_M o superior.
- El proyector multimodal es un archivo separado; olvidarlo rompe la funcionalidad de visión.
- Sin datos de benchmarks ni de throughput: no se puede garantizar un SLA de latencia sin pruebas propias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Manina-4B-HD-1.0-GGUF
- Modelo base: https://huggingface.co/manina-ai/Manina-4B-HD-1.0
- Página de descargas del cuantizador: https://hf.tst.eu/model#Manina-4B-HD-1.0-GGUF
- Paper referenciado: arxiv:2612.00985 (no se proporciona URL directa en la información disponible)
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
