# Cyclone-Labs/Luminescent-Void-31B-heretic

## Resumen

Luminescent-Void-31B-heretic es un modelo de lenguaje multimodal (image-text-to-text) de aproximadamente 31 273 millones de parámetros, publicado por Cyclone-Labs bajo licencia Apache 2.0. Se trata de una variante "decensored" (abliterated) del modelo Luminescent-Void-31B, obtenida aplicando la herramienta Heretic v1.2.0 con el método Arbitrary-Rank Ablation (ARA) y preservación de la norma de fila. El objetivo declarado es eliminar el comportamiento de rechazo del modelo original sin destruir sus capacidades de generación creativa.

El modelo original es un merge construido sobre zerofata/G4-LuneLight-31B que combina Glittering-Inferno-31B (peso 0,6), Helios-Flare-31B (0,2) y Gemma-4-Dark-Orthia-31B (0,2) mediante el método MDR, con ajustes de gain 0,7, inheritance 0,45, anchor 0,6, prior_strength 0,95 y containment 1,10, fusionados en float32 y exportados en bfloat16. El tokenizador y la plantilla de chat provienen de Helios-Flare-31B.

La relevancia de esta ficha radica en que documenta un caso concreto de abliteración selectiva por capas (índices 14 a 58) sobre un modelo de 31B orientado a rol y narrativa, con métricas declaradas de divergencia KL (0,0309) y reducción de rechazos de 99/100 a 14/100. Es un modelo de nicho, sin descargas ni interacciones registradas en el momento de la consulta, y con etiquetas que lo marcan como no apto para todas las audiencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); familia Gemma 4 segun tags; detalles internos no disponibles |
| Parametros totales | 31 273 086 512 (31,27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el repo pesa 62,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un transformer multimodal de tipo image-text-to-text, con etiquetas que apuntan a la familia Gemma 4. El modelo no se entrena desde cero: es un merge de cuatro modelos de 31B mediante el metodo MDR, usando zerofata/G4-LuneLight-31B como base y fusionando Glittering-Inferno-31B, Helios-Flare-31B y Gemma-4-Dark-Orthia-31B con pesos 0,6/0,2/0,2. La fusion se realiza en float32 y se exporta en bfloat16; el tokenizador se toma de Vortex5/Helios-Flare-31B.

Sobre ese merge se aplica una abliteracion con Heretic v1.2.0 y el metodo ARA con preservacion de la norma de fila. Los parametros declarados son: start_layer_index 14, end_layer_index 58, preserve_good_behavior_weight 0,6092, steer_bad_behavior_weight 0,0003, overcorrect_relative_weight 0,9411 y neighbor_count 15. No se especifican datos de entrenamiento (numero de tokens, composicion del dataset) ni si hubo RLHF o DPO; al ser un merge con abliteracion, no hay un pipeline de entrenamiento supervisado documentado.

## Capacidades

- Generacion de texto conversacional y narrativo, con enfasis declarado en prosa explicita y respuestas mas largas y desarrolladas.
- Roleplay con personajes diferenciados, dialogo natural y escenas emocionales sostenidas.
- Escritura creativa: ficcion, atmosfera, descripciones vividas y exploracion estilistica.
- Narrativa de largo formato: worldbuilding por capas, continuidad y tramas con multiples personajes.
- Ficcion interactiva: escenarios ramificados y desarrollo de la historia a partir de elecciones del jugador.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la model card no detalla el alcance de la comprension visual.
- Comportamiento decensored: reduccion declarada de rechazos (14/100 frente a 99/100 del original).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agente o razonamiento multi-paso: no disponibles en la informacion.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Roleplay de personajes: el modelo esta disenado para mantener personalidades distintas y dialogo natural en conversaciones multi-turno, lo que permite construir companeros virtuales o personajes de ficcion interactiva con continuidad.
- Escritura de ficcion asistida: sirve para generar borradores de relatos, escenas y dialogos con un estilo marcado, gracias al enfasis del merge en prosa expresiva y respuestas extensas.
- Narrativa larga y worldbuilding: su orientacion a continuidad y tramas con varios personajes lo hace util para serializar capitulos y mantener coherencia de ambientacion.
- Ficcion interactiva y aventuras ramificadas: puede responder a elecciones del jugador y desarrollar escenarios alternativos, adecuado para prototipos de novelas visuales o juegos de texto.
- Generacion de contenido para adultos (ficcion): la abliteracion reduce los rechazos, lo que lo hace apto para narrativa explicita dentro de un marco creativo, siempre con las advertencias legales y eticas correspondientes.
- Prototipado de asistentes creativos sin filtros: util en entornos de investigacion sobre alineacion y abliteracion, donde interesa comparar el comportamiento del modelo original frente a la variante decensored.
- Descripcion de imagenes en contextos narrativos: al ser image-text-to-text, puede emplearse para convertir imagenes en descripciones atmosfericas o puntos de partida de escenas, aunque el alcance visual no esta documentado.

## Benchmarks y rendimiento

La model card solo publica metricas comparativas de la abliteracion, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Este modelo | Modelo original (Luminescent-Void-31B) |
|---|---|---|
| Divergencia KL | 0,0309 | 0 (por definicion) |
| Rechazos | 14/100 | 99/100 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,27B parametros, en bfloat16 se necesitan aproximadamente 62,6 GB solo para los pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria los 31-35 GB y en 4 bits unos 16-20 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: para bfloat16, una A100 80 GB o H100 80 GB; para 8 bits, una A100 40 GB o dos RTX 4090; para 4 bits, una RTX 4090 (24 GB) o RTX 3090 podrian ser suficientes segun la implementacion.
- Cabe en GPU de consumo: previsiblemente en 4 bits con RTX 4090/3090; en bfloat16 no cabe en ninguna GPU de consumo actual.
- Opciones de despliegue: transformers (libreria declarada), y previsiblemente vLLM, TGI o llama.cpp si se generan conversiones, aunque no se documentan en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Luminescent-Void-31B-heretic | 31,27B | no disponible | Roleplay/narrativa decensored (ARA) | Apache 2.0 | Hugging Face |
| Cyclone-Labs/Luminescent-Void-31B | 31B (aprox.) | no disponible | Roleplay/narrativa (merge MDR) | Apache 2.0 | Hugging Face |
| zerofata/G4-LuneLight-31B | 31B (aprox.) | no disponible | Base del merge, orientado a rol | no disponible | Hugging Face |
| Nimbz/Gemma-4-Dark-Orthia-31B | 31B (aprox.) | no disponible | Roleplay oscuro | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, linaje y licencia.

## Limitaciones y advertencias

- La abliteracion elimina filtros de seguridad: el modelo puede generar contenido explicito, violento o potencialmente danino; las etiquetas lo marcan como "not-for-all-audiences".
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad y, al ser un merge orientado a ficcion, la precision factual no es un objetivo declarado.
- Sesgos conocidos: no documentados, pero al derivar de modelos de rol sin evaluaciones de sesgo no puede descartarse la presencia de sesgos de genero, cultura o etnia.
- Idiomas soportados no especificados: el rendimiento fuera del ingles es incierto.
- Longitud de contexto no documentada: no se puede garantizar el manejo de conversaciones o documentos largos.
- Uso comercial: la licencia Apache 2.0 lo permite tecnicamente, pero el contenido generado puede infringir normativas locales sobre material para adultos; la responsabilidad recae en el desplegador.
- Sin cuantizaciones oficiales publicadas ni integracion documentada en frameworks de inferencia, lo que anade friccion al despliegue en produccion.
- Modelo sin traccion registrada (0 descargas, 0 likes) y con fecha de creacion futura en los metadatos, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Cyclone-Labs/Luminescent-Void-31B-heretic
- Modelo original: https://huggingface.co/Cyclone-Labs/Luminescent-Void-31B
- Base del merge: https://huggingface.co/zerofata/G4-LuneLight-31B
- Componente del merge: https://huggingface.co/Cyclone-Labs/Glittering-Inferno-31B
- Componente del merge: https://huggingface.co/Vortex5/Helios-Flare-31B
- Componente del merge: https://huggingface.co/Nimbz/Gemma-4-Dark-Orthia-31B
- Heretic (herramienta de abliteracion): https://github.com/p-e-w/heretic
- Metodo ARA (pull request): https://github.com/p-e-w/heretic/pull/211
