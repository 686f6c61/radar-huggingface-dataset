# Accurian/RPBizkit-Gemma4-v2-26B-A4B

## Resumen

Accurian/RPBizkit-Gemma4-v2-26B-A4B es una conversión de formato de un modelo de rol conversacional (roleplay) basado en la familia Gemma 4, publicada por el usuario Accurian el 20 de diciembre de 2026. No es un entrenamiento nuevo: el autor ha reempaquetado los pesos safetensors de RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B en el formato .basalt que consume el motor de inferencia Basalt, e integra un drafter de decodificación especulativa de Google (gemma-4-26B-A4B-it-assistant).

El modelo sigue el patrón de nomenclatura 26B-A4B, habitual en arquitecturas MoE con aproximadamente 26.000 millones de parámetros totales y unos 4.000 millones activos por token, aunque la model card no detalla la configuración interna. Su propósito declarado es la generación de texto para roleplay y conversación creativa, con la etiqueta not-for-all-audiences que advierte de contenido potencialmente sensible.

Su relevancia es principalmente de infraestructura: muestra la ruta de conversión de pesos Gemma hacia el ecosistema Basalt y cómo se acopla un drafter oficial para acelerar la decodificación. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, está creado hace cuatro días y ocupa 18,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixto de Expertos (MoE), inferida del sufijo 26B-A4B; configuracion interna no disponible |
| Parametros totales | 26B (segun nomenclatura del nombre del modelo; no confirmado en la model card) |
| Parametros activos | 4B (segun nomenclatura del nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en .basalt sin cuantizar de forma explicita) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (.basalt), con drafter Gemma 4 integrado |
| Tamano del repositorio | 18,4 GB |
| Biblioteca de inferencia | Basalt |
| Modelo base | RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B |
| Fecha de creacion | 2026-12-20 |
| Ultima actualizacion | 2026-12-21 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento. Por la nomenclatura, se trata de un modelo derivado de Gemma 4 en configuración MoE de 26B totales y 4B activos, afinado previamente por RicardoEstep para roleplay y posteriormente fusionado o mezclado (el autor indica "original creators and mergers"). Accurian no aporta información sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF, DPO o fases de alineación.

La aportación técnica concreta de esta versión es la conversión de safetensors a .basalt y la incorporación de Google's Gemma4 drafter (google/gemma-4-26B-A4B-it-assistant) dentro del paquete. Ese drafter es un modelo auxiliar ligero que habilita decodificación especulativa: propone varios tokens candidatos que el modelo principal valida en paralelo, lo que reduce la latencia por token en arquitecturas MoE donde solo se activan 4B parámetros por paso.

## Capacidades

- Generacion de texto conversacional de largo alcance, orientada a roleplay y ficcion interactiva.
- Mantenimiento de personajes y estilos narrativos coherentes en conversaciones multi-turno.
- Decodificacion especulativa habilitada mediante el drafter Gemma 4 integrado (si el motor Basalt la activa).
- Compatibilidad con la biblioteca de inferencia Basalt.
- Razonamiento general, codigo, matematicas o tool calling: no confirmados en la informacion disponible.
- Capacidades de vision: no confirmadas.
- Soporte multilingue: no confirmado.

## Casos de uso

- **Motores de roleplay autoalojados**: integrando los pesos .basalt en el motor Basalt, el modelo sirve como backend de chat narrativo para aplicaciones interactivas de ficcion; el formato nativo evita conversiones adicionales y el drafter acelera la generacion en GPU de gama media.
- **Investigacion en decodificacion especulativa**: el paquete permite comparar la latencia por token del modelo MoE 26B-A4B con y sin el drafter Gemma 4 integrado, lo que resulta util para evaluar el impacto del speculative decoding en arquitecturas de expertos dispersos.
- **Test de pipelines de cuantizacion**: al partir de un unico archivo .basalt de 18,4 GB, se puede convertir a otros formatos soportados por el motor para estudiar la degradacion de calidad en cuantizaciones de 4 o 8 bits en un modelo MoE de 26B.
- **Prototipado de asistentes de escritura**: para generar dialogos, descripciones de escena y continuaciones narrativas en herramientas de escritura creativa, aprovechando el afinado para roleplay del modelo base.
- **Evaluacion de modelos mezclados (merges)**: sirve como referencia reproducible para estudiar el efecto de fusiones de pesos previas (RicardoEstep sobre base Gemma 4) respecto al modelo original.
- **Generacion de datos sinteticos de conversacion**: el modelo puede producir corpus de dialogo multi-turno para fine-tuning posterior en dominios narrativos, siempre que el uso respete la etiqueta not-for-all-audiences y la legislacion aplicable a contenido generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: con 26B parametros en peso bruto (~18,4 GB en el repositorio .basalt, lo que sugiere pesos en precisión reducida o empaquetado mixto), la carga completa requiere del orden de 18-20 GB de VRAM. No hay datos oficiales de consumo para otras cuantizaciones.
- **GPU recomendadas**: A100 40GB, H100 80GB o L40S para mayor comodidad; la configuración MoE con 4B activos sugiere que una RTX 4090 (24 GB) podria alojar los pesos si el empaquetado se mantiene por debajo de ese limite.
- **GPU consumer**: es probable que quepa en RTX 3090 y RTX 4090 (24 GB) dado el tamano de 18,4 GB del archivo; en tarjetas de 16 GB requiriria cuantizacion adicional no publicada. No confirmado por el autor.
- **Despliegue**: el formato .basalt esta pensado exclusivamente para el motor Basalt. No se indica compatibilidad directa con vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: no disponibles. El drafter integrado deberia reducir la latencia por token, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Accurian/RPBizkit-Gemma4-v2-26B-A4B | 26B totales / 4B activos (segun nombre) | No disponible | Apache 2.0 | Publicado, 0 descargas |
| RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B | 26B totales / 4B activos (segun nombre) | No disponible | No verificada en esta ficha | Modelo origen en safetensors |
| google/gemma-4-26B-A4B-it-assistant | Modelos drafter asociados a Gemma 4 26B-A4B | No disponible | No verificada en esta ficha | Drafter oficial usado aqui |
| Gemma 4 26B-A4B instruct (familia base) | 26B totales / 4B activos | No disponible | Terminos de Gemma | Se asume disponible |

No se dispone de datos de rendimiento para situar esta variante frente a otras de la misma categoria.

## Limitaciones y advertencias

- El autor declara explicitamente que no se responsabiliza del uso del modelo; no hay garantia ni soporte oficial.
- Etiqueta not-for-all-audiences: puede producir contenido sensible, violento o sexual segun el contexto, con los riesgos legales y de moderacion que ello implica.
- Riesgo de alucinacion no evaluado: no se han publicado evaluaciones de calidad ni de seguridad.
- No hay informacion sobre idiomas; es posible que el rendimiento en castellano no este especificamente optimizado.
- La licencia Apache 2.0 declarada puede entrar en conflicto con las condiciones de la familia Gemma base, de la que deriva el modelo; conviene verificar la licencia del modelo base antes de uso comercial.
- Exclusividad de formato: los pesos solo son directamente utilizables en Basalt; su uso en otros motores exige conversion previa.
- Modelo de reciente publicacion (dos dias de vida al consultar) sin descargas ni validacion comunitaria.
- No se detalla la configuracion MoE ni el contexto maximo, por lo que el dimensionamiento en produccion debe hacerse por prueba empirica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Accurian/RPBizkit-Gemma4-v2-26B-A4B
- Modelo base: https://huggingface.co/RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B
- Drafter de Google: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
