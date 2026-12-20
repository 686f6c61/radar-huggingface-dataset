# Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw

## Resumen

Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw es una cuantizacion EXL3 a 4,0 bits por peso del modelo Muse-Glimmer-1.5-30B-assistant, publicada por Honkware. No es un modelo autonomo: se trata de un drafter de decodificacion especulativa DFlash-2 que debe cargarse junto a un modelo objetivo Muse-Glimmer-1.5-30B para acelerar la generacion mediante propuestas de tokens verificadas por el modelo principal.

El repositorio ocupa 1,7 GB y usa la arquitectura `DFlash2DraftModel` con 5 capas y `block_size=16`, cuantizada con codebook `mul1` y receta mixta optimizada para GPUs de 16 GB (`k/v=6`, `fc/q/o=5`, `up=4`, `gate/down=3.5`, convoluciones en 16 bits). Requiere ExLlamaV3 1.7.5 o superior, o TabbyAPI con soporte de `draft_model`.

Su relevancia practica radica en que permite reducir la latencia de inferencia de un modelo de 30B en GPUs de gama media sin sacrificar la calidad del modelo objetivo, ya que el drafter solo propone tokens que el modelo principal valida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (drafter de decodificacion especulativa, 5 capas, block_size=16) |
| Parametros totales | 853.725.440 (metadatos del Hub); el modelo base es de 30B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4,0 bpw (codebook mul1); variantes disponibles en 3.0, 6.0 y 8.0 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (segun la model card; hereda los terminos del modelo base) |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El artefacto es un drafter DFlash-2 de 5 capas con `block_size=16`, disenado para decodificacion especulativa en ExLlamaV3. La receta de cuantizacion es mixta y asimetrica por tipo de capa: atencion `k/v` a 6 bits, proyecciones `fc/q/o` a 5 bits, `up` a 4 bits, `gate/down` a 3,5 bits y convoluciones en 16 bits, lo que da una media de 4,0 bits por peso con codebook `mul1`.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO. El modelo base subyacente es `meta-models/Muse-Glimmer-1.5-30B-assistant`, del que tampoco se detallan datos de entrenamiento en la informacion disponible. La cuantizacion se realizo con la herramienta BlockQuant de Honkware.

## Capacidades

- Decodificacion especulativa: propone tokens candidatos que el modelo objetivo Muse-Glimmer-1.5-30B verifica, acelerando la generacion.
- Integracion con ExLlamaV3 (>= 1.7.5) y TabbyAPI mediante el parametro `draft_model`.
- Compatibilidad con las colecciones Base SC y Uncensored SC de cuantizaciones del modelo objetivo.
- No genera texto de forma autonoma: su funcion es exclusivamente servir como drafter.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues propias del drafter.

## Casos de uso

- Aceleracion de inferencia en produccion: cargar este drafter junto a una cuantizacion EXL3 del modelo Muse-Glimmer-1.5-30B en ExLlamaV3 para reducir la latencia por token en tareas de generacion de texto.
- Despliegue en GPUs de 16 GB: la receta de 4,0 bpw esta pensada para equipos con 16 GB de VRAM, donde el modelo objetivo cuantizado y el drafter deben convivir en memoria.
- Servidores TabbyAPI: configurar `draft_model` apuntando a este repositorio para servir el modelo de 30B con decodificacion especulativa activada.
- Evaluacion de trade-offs de calidad/latencia: comparar esta variante de 4,0 bpw con las de 3.0, 6.0 y 8.0 bpw para elegir el punto de equilibrio segun la VRAM disponible.
- Pipelines de generacion de codigo o texto largo: reducir el tiempo de respuesta en cargas con muchas peticiones concurrentes donde la latencia de decodificacion es el cuello de botella.
- Experimentacion con decodificacion especulativa: usar este drafter como referencia para estudiar tasas de aceptacion de tokens frente al modelo BF16 sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del drafter: 1,7 GB a 4,0 bpw (1,4 GB a 3,0 bpw; 2,4 GB a 6,0 bpw; 3,0 GB a 8,0 bpw; 5,5 GB en BF16).
- VRAM total: debe sumarse a la del modelo objetivo Muse-Glimmer-1.5-30B cuantizado; la receta de 4,0 bpw esta orientada a GPUs de 16 GB.
- GPUs recomendadas: no disponible de forma explicita; la model card menciona 16 GB para esta variante, 12-16 GB para la de 3,0 bpw y 24-32 GB o mas para la de 8,0 bpw.
- Opciones de despliegue: ExLlamaV3 (>= 1.7.5) y TabbyAPI (`draft_model`). No se menciona soporte para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Variante | BPW | Tamano | Uso previsto | Estado |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw | 3,0 | 1,4 GB | GPUs de 12-16 GB | Disponible |
| Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw | 4,0 | 1,7 GB | GPUs de 16 GB | Este repositorio |
| Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw | 6,0 | 2,4 GB | Opcion por defecto recomendada | Disponible |
| Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw | 8,0 | 3,0 GB | GPUs de 24-32 GB o mas | Disponible |
| Muse-Glimmer-1.5-30B-assistant (BF16) | 16 | 5,5 GB | Referencia sin cuantizar | Disponible |

Todas las variantes comparten licencia apache-2.0 y el mismo modelo base. La de 6,0 bpw se presenta como la opcion recomendada por defecto porque iguala la tasa de aceptacion de BF16 usando menos de la mitad de VRAM.

## Limitaciones y advertencias

- No es un modelo autonomo: no puede usarse sin un modelo objetivo Muse-Glimmer-1.5-30B compatible.
- Requiere ExLlamaV3 >= 1.7.5; no funciona en otros motores de inferencia.
- La cuantizacion a 4,0 bpw puede reducir la tasa de aceptacion de tokens especulativos frente a la variante de 6,0 bpw o BF16, lo que afectaria a la aceleracion efectiva.
- La licencia y las condiciones de uso siguen las del modelo base; la cuantizacion no anade restricciones, pero tampoco las elimina.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion del modelo base en la informacion proporcionada.
- El repositorio tiene 8 descargas y 0 likes, por lo que no hay evidencia comunitaria de validacion en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- BlockQuant: https://github.com/Honkware/blockquant
- Coleccion Base SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Coleccion Uncensored SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-uncensored-exl3-sc-6b273fa211a248fd09b9e3ba
- Variante 3.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Variante 6.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Variante 8.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
