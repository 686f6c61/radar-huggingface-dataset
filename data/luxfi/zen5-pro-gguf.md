# luxfi/zen5-pro-gguf

## Resumen

Zen 5 Pro (GGUF) es una distribución derivada del modelo canónico `zenlm/zen5-pro-gguf`, publicada por el usuario `luxfi` bajo la denominación "Lux Network Edition". Según la model card del autor, está pensada para distribución de cómputo de IA soberana en nodos L0/L1 de Lux Network, con attestation post-cuántica e inferencia verificable on-chain. La model card referencia como modelo upstream a `DeepSeek-V4-Flash`, aunque se trata de una atribución de la documentación del autor y no de especificaciones técnicas verificables en esta ficha.

Es importante destacar que este repositorio **no aloja archivos de pesos GGUF**: contiene únicamente documentación y metadatos de especificación. El propio autor remite a `zenlm/zen5` para obtener pesos descargables de "Zen 5 9B" en formato MLX 4-bit, y a `zenlm/zen5-pro-gguf` como repositorio maestro. La licencia declarada es Apache-2.0. No hay información pública sobre arquitectura, parámetros activos, contexto o datos de entrenamiento más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card referencia como base a DeepSeek-V4-Flash, sin detalles tecnicos) |
| Parametros totales | no disponible (la model card menciona "Zen 5 9B" para el modelo zenlm/zen5, no confirmado para este repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (como indica el nombre del repositorio); no se especifican niveles concretos. La model card menciona MLX 4-bit para zenlm/zen5 |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repositorio documental; sin archivos de pesos alojados) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo más allá de la referencia a `DeepSeek-V4-Flash` como "upstream reference" en el documento NOTICE de la model card. No se indican tipo de transformer, si es Mixture-of-Experts, número de capas, dimensiones de atención ni estrategia de decodificación. Tampoco se detallan datos de entrenamiento: no hay número de tokens, composición del dataset ni si se aplicó RLHF, DPO o refuerzo con recompensa.

El repositorio corresponde a una edición derivada ("Lux Network Edition") de `zenlm/zen5-pro-gguf` con relación declarada `finetune`. No se expone ningún detalle del proceso de fine-tuning, de la metodología de verificación criptográfica (SHA256SUMS) ni de la integración post-cuántica que se menciona en la introducción.

## Capacidades

- No se documentan capacidades funcionales específicas (generación de texto, razonamiento, código, matemáticas, visión) en la model card.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingües concretas (idiomas "no disponibles").
- La única capacidad explícita descrita es la distribución para inferencia verificable on-chain en nodos Lux Network L0/L1, con attestation post-cuántica, según la documentación del autor.
- No se mencionan modos especiales (thinking, vision, audio).

## Casos de uso

- Inferencia verificable on-chain en nodos Lux Network: el autor plantea este repositorio como especificación para nodos L0/L1 con attestation post-cuántica. El caso de uso principal sería la verificación criptográfica del modelo antes de servirlo, apoyándose en el archivo SHA256SUMS.
- Despliegue replicado con integridad criptográfica: al publicar hashes SHA256 de los ficheros del repositorio maestro, permite a operadores comprobar la integridad de los pesos descargados antes de cargarlos en un servidor de inferencia.
- Base para distribución en formato GGUF: el repositorio señala la variante GGUF como destino para ejecución en entornos con llama.cpp o herramientas compatibles; sería el formato de referencia para quienes despliegan en CPU/GPU mixta.
- Punto de entrada para identificar la versión MLX 4-bit: la model card redirige a `zenlm/zen5` para pesos MLX 4-bit; este repositorio actúa como documento de referencia para emparejar una versión GGUF con la contraparte MLX.
- Integración en builds reproducibles: para pipelines que verifican el origen y la licencia Apache-2.0 antes de incorporar un modelo a un entorno de producción con requisitos de trazabilidad.
- Comunicación con stakeholders técnicos sobre la edición "Lux Network Edition": sirve para documentar qué versión canónica (zenlm/zen5-pro-gguf) sirve de base a la edición de Lux Network y a qué términos de licencia se acoge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio no aloja pesos ni indica tamaños de archivo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el formato declarado es GGUF, lo que en principio permite su uso con llama.cpp, Ollama u otros runners compatibles con GGUF, siempre que se obtengan los pesos del repositorio maestro `zenlm/zen5-pro-gguf`. No se confirma compatibilidad explícita con vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| luxfi/zen5-pro-gguf | no disponible | no disponible | Apache-2.0 | Solo documentación, sin pesos |
| zenlm/zen5-pro-gguf | no disponible | no disponible | Apache-2.0 (según model card referenciada) | Repositorio maestro al que apunta la model card |
| zenlm/zen5 | 9B (según la model card) | no disponible | no disponible | Pesos MLX 4-bit descargables según la model card |
| DeepSeek-V4-Flash | no disponible | no disponible | no disponible | Referenciado como "upstream reference" |

La comparativa es limitada porque la model card no expone fichas técnicas de los modelos citados. `zenlm/zen5` aparece con un tamaño de 9B y formato MLX 4-bit, pero no es directamente equivalente al GGUF referenciado. `DeepSeek-V4-Flash` se cita únicamente como referencia upstream sin más datos.

## Limitaciones y advertencias

- El repositorio no contiene archivos de pesos GGUF; su descarga no proporciona un modelo ejecutable. Hay que acudir al repositorio maestro `zenlm/zen5-pro-gguf` o a `zenlm/zen5` para obtener pesos.
- La model card declara una relación `finetune` sobre `zenlm/zen5-pro-gguf` y una licencia Apache-2.0, pero no se adjuntan detalles de los datos de entrenamiento ni del proceso de fine-tuning que permitan evaluar sesgos.
- Al no haber benchmarks publicados, no se puede validar el rendimiento en tareas concretas; cualquier uso en producción debería ir precedido de una evaluación propia.
- No se declaran sesgos conocidos ni riesgos de alucinación; la ausencia de documentación al respecto no implica que no existan.
- No se especifican idiomas soportados: no se puede asumir cobertura multilingüe.
- La mención de capacidades de "attestation post-cuántica" e "inferencia verificable on-chain" proviene de la documentación del autor y no está respaldada por especificaciones técnicas en esta ficha.
- La atribución a `DeepSeek-V4-Flash` como upstream debe tratarse como una referencia documental del autor; no se ofrecen detalles que permitan verificar la equivalencia técnica.
- En el caso de uso comercial, conviene revisar el archivo NOTICE del repositorio maestro para confirmar las obligaciones de atribución de Apache-2.0.

## Enlaces

- Repositorio de la ficha: https://huggingface.co/luxfi/zen5-pro-gguf
- Repositorio maestro referenciado: https://huggingface.co/zenlm/zen5-pro-gguf
- Pesos Zen 5 (MLX 4-bit) según la model card: https://huggingface.co/zenlm/zen5
- NOTICE en el repositorio maestro: https://huggingface.co/zenlm/zen5-pro-gguf/raw/main/NOTICE
- SHA256SUMS en el repositorio maestro: https://huggingface.co/zenlm/zen5-pro-gguf/raw/main/SHA256SUMS
- LICENSE en el repositorio maestro: https://huggingface.co/zenlm/zen5-pro-gguf/raw/main/LICENSE
- Sitio del autor (Zen LM): https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- Lux Network: https://lux.network
