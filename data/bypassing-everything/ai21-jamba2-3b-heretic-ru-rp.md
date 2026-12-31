# bypassing-everything/AI21-Jamba2-3B-heretic-ru-rp

## Resumen

AI21-Jamba2-3B-heretic-ru-rp es un ajuste fino (fine-tune) no oficial del modelo Jamba 2 de 3B de parametros, publicado por el usuario bypassing-everything en Hugging Face. El nombre del repositorio indica que se trata de una variante orientada a roleplay en ruso ("ru-rp") con un proceso de "abliteracion" o eliminacion de rechazos ("heretic"), una tecnica de edicion de pesos que reduce las negativas del modelo a peticiones sensibles.

El modelo base, Jamba 2, es una arquitectura hibrida que combina capas Transformer con capas de espacio de estado (Mamba) y mezcla de expertos (MoE). Con 3.029.337.472 parametros totales y un repositorio de 6,1 GB en formato safetensors, esta ficha se basa exclusivamente en los metadatos publicos del Hub, ya que la model card no proporciona informacion adicional sobre entrenamiento, licencia o idiomas.

La relevancia de este modelo es limitada y experimental: se trata de un ajuste comunitario con cero descargas y un solo "like" en el momento de la consulta, sin documentacion tecnica publicada. Resulta util unicamente como ejemplo de adaptacion de arquitecturas hibridas Mamba-Transformer a tareas de conversacion en ruso, pero no presenta garantias de calidad ni soporte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Jamba (hibrida Transformer + Mamba + MoE, segun el tag "jamba") |
| Parametros totales | 3.029.337.472 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el nombre del repo sugiere ruso) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tag "jamba" del repositorio indica que el modelo se basa en la arquitectura Jamba de AI21 Labs, que intercala bloques de atencion Transformer con bloques Mamba (SSM) y emplea mezcla de expertos en algunas capas. El recuento de parametros totales (aproximadamente 3,03 mil millones) coincide con el modelo Jamba 2 de 3B, aunque no se dispone de datos sobre el numero de parametros activos ni sobre la configuracion exacta de expertos.

No hay informacion publicada sobre el proceso de entrenamiento: ni el numero de tokens, ni la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El sufijo "heretic" sugiere una edicion de pesos para eliminar comportamientos de rechazo (abliteracion), y "ru-rp" apunta a un ajuste para roleplay en ruso, pero ninguno de estos detalles esta documentado en la informacion disponible.

## Capacidades

- Generacion de texto conversacional, presumiblemente orientada a roleplay en ruso por el nombre del repositorio.
- Capacidad de razonamiento y codigo heredada del modelo base Jamba 2, aunque no verificada en esta variante.
- Soporte de tool calling y function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el nombre sugiere foco en ruso.
- Modo "thinking" o vision: no disponible.

## Casos de uso

- Roleplay conversacional en ruso: el modelo esta ajustado (segun su nombre) para mantener personajes y conversaciones largas, lo que lo hace adecuado para aplicaciones de entretenimiento o chatbots de personajes en ese idioma.
- Experimentacion con arquitecturas hibridas Mamba-Transformer: investigadores pueden estudiar como se comporta un fine-tune comunitario sobre Jamba 2 en tareas de generacion libre.
- Evaluacion de tecnicas de abliteracion: util para comparar el efecto de la eliminacion de rechazos en la calidad y coherencia del modelo base.
- Generacion de texto creativo en ruso: narrativa, dialogos y guiones, aprovechando el ajuste de estilo conversacional.
- Prototipado rapido en local: con 3B de parametros y pesos safetensors, puede cargarse en GPU de consumo para pruebas de concepto.
- Investigacion sobre sesgos y seguridad: permite analizar como los fine-tunes sin filtros afectan a la generacion de contenido sensible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6-7 GB solo para pesos, mas overhead de contexto y cache.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 3,5-4 GB.
- VRAM estimada en cuantizacion 4 bits: aproximadamente 2-2,5 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para fp16; A100/H100 solo si se requiere alto throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion, y en 12-16 GB en precision completa.
- Opciones de despliegue: al ser safetensors de arquitectura Jamba, requiere soporte especifico; vLLM y TGI tienen soporte parcial para Jamba, y llama.cpp/Ollama solo si existe conversion a GGUF (no disponible en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AI21-Jamba2-3B-heretic-ru-rp | 3,03B | no disponible | no disponible | Hugging Face (0 descargas) |
| AI21 Jamba 2 Mini (base oficial) | ~3B activos (MoE) | hasta 256K (segun version) | Jamba Open Model License | Hugging Face oficial |
| Mamba-2 2.7B | 2,7B | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-3B | 3,1B | 32K-128K | Apache 2.0 | Hugging Face |

El modelo aqui descrito es un fine-tune comunitario sin documentacion, por lo que la comparacion con el Jamba 2 oficial o con alternativas como Qwen2.5-3B o Mamba-2 2.7B se limita a parametros y disponibilidad; no hay datos de rendimiento para comparar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero la abliteracion suele aumentar la probabilidad de generar contenido sensible o inapropiado.
- Riesgo de alucinacion: alto en modelos pequenos (3B) y sin evaluacion publicada.
- Limitaciones de contexto o idioma: no se especifica la ventana de contexto; el ajuste parece centrado en ruso, con posible degradacion en otros idiomas.
- Restricciones de licencia: la licencia no esta indicada en el repositorio, lo que impide conocer si se permite uso comercial; el modelo base Jamba tiene su propia licencia que podria aplicar.
- Caveats para produccion: cero descargas, sin model card, sin benchmarks ni soporte; no es recomendable para entornos productivos sin evaluacion previa.
- El proceso de abliteracion puede degradar la coherencia y la utilidad general del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bypassing-everything/AI21-Jamba2-3B-heretic-ru-rp
- Modelo base Jamba 2 de AI21 Labs: no disponible en la informacion proporcionada
- Paper de Jamba: no disponible en la informacion proporcionada
- Repositorio de codigo o demo: no disponible en la informacion proporcionada
