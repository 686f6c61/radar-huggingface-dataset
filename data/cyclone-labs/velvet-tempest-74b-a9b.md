# Cyclone-Labs/Velvet-Tempest-74B-A9B

## Resumen

Velvet-Tempest-74B-A9B es un ajuste fino (finetune) del modelo NVIDIA Nemotron-3.5-Bolt-74B-A9B-Uncensored de exalandru, desarrollado por Cyclone-Labs. Se trata de un modelo de mezcla de expertos (MoE) de la familia Nemotron 3.5 de NVIDIA, con arquitectura híbrida que combina mecanismos Mamba y atención, orientado a generación de texto conversacional, roleplay y escritura creativa.

El ajuste tiene como objetivo ampliar el vocabulario expresivo en escenas de roleplay, incluyendo contenido NSFW, y según la model card produce respuestas algo más largas y personajes más expresivos que la versión base de la que deriva. El pipeline declarado es `image-text-to-text` y soporta seis idiomas: inglés, español, francés, alemán, italiano y japonés.

El modelo se publica bajo licencia OpenMDW 1.1 y formato safetensors con código personalizado (`nemotron_h_omni`, `custom_code`), lo que implica requisitos específicos de carga en Transformers. El repositorio ocupa 149,8 GB y el autor advierte que las cuantizaciones de pocos bits pueden incrementar la repetición, recomendando penalización DRY.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida Mamba + atención (familia Nemotron 3.5, `nemotron_h_omni`) |
| Parametros totales | 74B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 9B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor menciona cuantizaciones de pocos bits sin especificar formatos) |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW 1.1 (`other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de NVIDIA Nemotron 3.5 Bolt, una mezcla de expertos (MoE) de tipo híbrido que combina capas Mamba con atención. El identificador de arquitectura declarado es `nemotron_h_omni` y requiere `custom_code` para cargarse en Transformers. Con 74B parámetros totales y aproximadamente 9B activos por token, el diseño busca activar solo una fracción de los parámetros en cada paso, reduciendo el coste computacional de inferencia frente a un modelo denso de tamaño equivalente.

Cyclone-Labs realizó un ajuste fino sobre la versión `exalandru/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored`, que a su vez deriva del modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en alguna de las fases del ajuste. Tampoco hay información sobre innovaciones técnicas añadidas más allá de las heredadas de la arquitectura Nemotron.

## Capacidades

- Generación de texto conversacional y escritura creativa con orientación a roleplay.
- Escritura de ficción interactiva y narración con personajes.
- Capacidades imagen-texto a texto (`image-text-to-text`), según el pipeline declarado.
- Soporte multilingüe en inglés, español, francés, alemán, italiano y japonés.
- Contenido sin filtros de censura (versión uncensored), incluido contenido NSFW declarado en los tags.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explícito o visión detallada: no disponible.

## Casos de uso

- Roleplay conversacional: el modelo está ajustado específicamente para mantener personajes y ampliar su vocabulario expresivo, lo que lo hace adecuado para plataformas de personajes virtuales y chat narrativo.
- Ficción interactiva: la arquitectura Mamba-athención de la familia Nemotron permite manejar texto narrativo extenso; el ajuste produce respuestas algo más largas, útil en juegos de texto.
- Escritura creativa con personajes consistentes: el ajuste fino busca mayor expresividad y constancia de registro en diálogos largos, aprovechable en talleres narrativos o herramientas para autores.
- Generación multilingüe narrativa: al soportar inglés, español, francés, alemán, italiano y japonés, puede servir para narrativa y diálogos en varios idiomas sin cambiar de modelo.
- Despliegue en flujos con entrada de imagen: el pipeline `image-text-to-text` permite casos como describir una escena ilustrada y continuar la narración con diálogo de personajes, aunque el detalle de la capacidad visual no está documentado.
- Experimentación en investigación sobre modelos uncensored: sirve como objeto de estudio sobre comportamiento de modelos MoE sin alineamiento restrictivo y sobre el efecto de cuantizaciones bajas en la repetición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación. Con 74B parámetros totales en BF16 el repositorio ya ocupa 149,8 GB, por lo que el despliegue en precisión completa requiere memoria muy superior a la típica de GPU de consumo; las cuantizaciones reducirían el requisito, pero el autor no publica cifras.
- GPU recomendadas: no disponible. Por tamaño del checkpoint en BF16, encaja en nodos multi-GPU de数据中心 (A100/H100/H200 combinadas) más que en GPU individuales; sin confirmación del autor.
- GPU de consumo: no disponible. El modelo activa 9B parámetros, lo que en cuantizaciones bajas podría acercarlo a memoria de GPU de consumo, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: Transformers con `custom_code` (biblioteca declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada. El tag `endpoints_compatible` sugiere compatibilidad con endpoints alojados.
- Latencia y rendimiento: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Velvet-Tempest-74B-A9B | 74B (A9B) | MoE híbrida Mamba + atención | no disponible | OpenMDW 1.1 | Hugging Face (0 descargas) |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 | 74B (A9B) | MoE híbrida Mamba + atención | no disponible | no disponible | Hugging Face |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored (exalandru) | 74B (A9B) | MoE híbrida Mamba + atención | no disponible | no disponible | Hugging Face |

La comparativa con modelos de otras familias del mismo tamaño no está disponible con datos en esta ficha, al no haber información de benchmarks.

## Limitaciones y advertencias

- La versión es uncensored y está marcada como `not-for-all-audiences`: puede generar contenido adulto o no apto para todos los públicos; su uso requiere filtros propios en producción.
- El autor advierte que las cuantizaciones de pocos bits pueden provocar repetición y bucles; recomienda activar penalización DRY.
- No hay información sobre sesgos, alucinación ni evaluaciones de calidad; el ajuste se describió por impresiones subjetivas del autor, no por mediciones.
- La longitud de contexto no está documentada, lo que dificulta planificar casos de uso con ventanas largas.
- Licencia OpenMDW 1.1: hay que revisar sus términos antes de un uso comercial; el campo `license: other` exige consultar el archivo LICENSE del repositorio.
- El modelo base declarado (`exalandru/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored`) no dispone de licencia detallada en esta ficha, lo que puede afectar la cadena de uso.
- Con 0 descargas y 0 likes en el momento de la consulta, el modelo no tiene validación por parte de la comunidad.
- El recuento de parámetros es «sin verificar» y no debe usarse para inferir tamaño de pesos ni requisitos de VRAM.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Cyclone-Labs/Velvet-Tempest-74B-A9B
- Modelo base intermedio (exalandru): https://huggingface.co/exalandru/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored
- Modelo de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Perfil del autor del base: https://huggingface.co/exalandru
