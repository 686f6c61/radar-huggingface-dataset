# Changlang1/minimax-h3-i8-turbo-fusion8-solvae-radiance

## Resumen

MiniMax H3 · I8 Turbo Fusion8 · Sol-H3-VAE · Radiance es un empaquetado de inferencia del modelo de generación de vídeo MiniMax-H3 de MiniMaxAI, convertido a contenedores propietarios `.rad` para el motor Radiance. El repositorio, publicado por Changlang1, no contiene un modelo nuevo, sino dos conversiones cuantizadas en int8 del pipeline MiniMax-H3 con el LoRA de destilación Turbo Fusion de 8 pasos ya fusionado (fuerza 1, 363 tensores) y un decodificador Sol-H3-VAE de 24 capas superpuesto.

El paquete ofrece dos variantes: una con el codificador de texto original del pipeline (Qwen3-VL-32B) y otra con un codificador de texto "uncensored/abliterated" de RunningHubAI. Ambas comparten el transformer de vídeo cuantizado y los mismos componentes auxiliares. El interés radica en que reduce el coste de inferencia (8 pasos en lugar del muestreo completo, pesos int8) y documenta mediciones reales de decodificación en un clúster de 4 GPU AMD RX 9070, algo poco habitual en empaquetados comunitarios.

Se trata de un artefacto de nicho: requiere el runtime Radiance con soporte de `vae.sol_decoder` y las operaciones `sol_*` en `libavx`, `libgeneric` y `libref`; otros conjuntos de kernels rechazan la carga al arranque. No es compatible con Diffusers, ComfyUI ni `llama.cpp` en su forma actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para video (MiniMax-H3) con text encoder Qwen3-VL-32B y decoder VAE Sol-H3-VAE de 24 capas |
| Parametros totales | no disponible (repo de 65.1 GB; 2.810 pesos en el contenedor stock, 2.459 en el abliterado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (receta `minimax-h3-i8.recipe`, 34 reglas); pesos bf16 en el decoder Sol-VAE de origen |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (territorio aplicable: mundial excluyendo UE, Reino Unido, Corea del Sur y EE. UU.) |
| Formato de pesos | `.rad` (contenedores Radiance, no safetensors de Diffusers) |

## Arquitectura y entrenamiento

MiniMax-H3 es un modelo de difusion texto-a-video e imagen-texto-a-video que en el pipeline original combina un text encoder Qwen3-VL de 32B, un transformer de difusion y un VAE decodificador. Esta conversion no reentrena el modelo: aplica cuantizacion int8 con la receta de Radiance (34 reglas sobre 151.669 tokens de vocabulario) y fusiona el LoRA `minimax_h3_ref2v_turbo_fusion_8step_v1.0.safetensors` de LightX2V a fuerza 1, que condensa el muestreo en 8 pasos. Sobre ese pipeline se superpone un decoder Sol-H3-VAE de 24 capas procedente de Efficient-Large-Model, elaborado mediante destilacion del VAE original.

El contenedor stock se construyo reutilizando 2.513 pesos no-VAE del contenedor Turbo Fusion y escribiendo 297 pesos VAE desde el decoder Sol en bf16, con 60.63 GiB de pesos resultantes. El contenedor abliterado se genero desde cero a partir del pipeline `MiniMax-H3-ablit`, sustituyendo el text encoder por el checkpoint heretic int8 ConvRot de RunningHubAI; durante la conversion se registraron 1.058 de 4.447 tensores no leidos/escritos y un aviso de que `vision_config` declara una torre que el checkpoint no incluye, de modo que el condicionamiento por imagen de referencia no se ha probado en esa variante.

## Capacidades

- Generacion de video condicionada por texto (text-to-video) e imagen-texto-a-video segun el pipeline declarado.
- Muestreo acelerado en 8 pasos gracias al LoRA Turbo Fusion fusionado en el transformer.
- Decodificacion VAE de 243 fotogramas con el decoder Sol-H3-VAE de 24 capas.
- Variante con text encoder "uncensored/abliterated" orientada a eliminar rechazos en las indicaciones.
- Soporte de tool calling: no disponible (no es un modelo de lenguaje conversacional).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan declarados).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de clips de video a partir de descripciones textuales en un entorno de investigacion con GPU AMD: el contenedor int8 con Turbo Fusion permite obtener video en 8 pasos de muestreo, reduciendo el presupuesto de inferencia frente al muestreo completo.
- Prototipado de modelos de video en flotas RX 9070: el empaquetado proporciona la referencia Sol-VAE de Radiance PR #1764 y mediciones de throughput en configuraciones TP2 con enlaces x8 y x4, util como linea base para evaluar otros checkpoints en el mismo runtime.
- Aplicaciones creativas con indicaciones sin filtros: la variante `ablit` sustituye el text encoder por un modelo heretic/abliterated y esta pensada para entornos donde los rechazos del encoder original son un impedimento.
- Laboratorio de comparacion de decodificadores VAE: permite medir el efecto del decoder Sol-H3-VAE de 24 capas frente al decoder tiled original usando los mismos pesos del transformer.
- Validacion de pipelines de cuantizacion: los recuentos de pesos (2.810 frente a 2.459), las reglas de la receta y los avisos de conversion son material para auditar tecnicas de cuantizacion int8 en modelos multimodales grandes.
- Reproducibilidad en un motor alternativo: el SHA-256 publicado de ambos contenedores permite verificar la integridad de la conversion en entornos que no usan Diffusers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (FVD, VBench u otros) en la informacion disponible. Unicamente hay mediciones de decodificacion con el decoder Sol-H3-VAE en una flota de 2x RX 9070 con TP2 y resolucion 768x448:

| Metrica | Decoder Sol-H3-VAE (x8) | Decoder Sol-H3-VAE (x4) | Decoder tiled original |
|---|---|---|---|
| Fotogramas decodificados | 243 | 243 | 124 |
| Tiempo | 5.0 s | 5.8 s | 26.2 s |
| Fotogramas/s | 48.6 | 41.9 | no disponible |

La model card se interrumpe en la comparacion con el decoder tiled original, por lo que no se dispone del throughput completo de esa linea base.

## Requisitos de hardware

- Almacenamiento: 65.109.659.648 bytes para el contenedor stock y 63.918.657.536 bytes para el abliterado (aproximadamente 65,1 GB y 63,9 GB).
- VRAM: no disponible como cifra oficial; con 60,63 GiB (stock) y 59,52 GiB (abliterado) de pesos en int8, la carga completa exige agregacion entre GPU.
- GPU probadas: 2x AMD RX 9070 con tensor parallelism TP2 y enlaces x8 o x4, a 768x448.
- GPU recomendadas adicionales: no disponible (el runtime requiere operaciones `sol_*` en `libavx`, `libgeneric` y `libref`; otros conjuntos de kernels rechazan la carga).
- Compatibilidad con GPU de consumo: documentada en RX 9070 en configuracion multi-GPU; no consta en GPU de una sola tarjeta ni en NVIDIA.
- Despliegue: motor Radiance exclusivamente, con soporte de `vae.sol_decoder` y `vae.decoder_num_layers`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion a 48,6 fotogramas/s en enlace x8 y 41,9 fotogramas/s en enlace x4 para 243 fotogramas.

## Comparativa con modelos similares

| Aspecto | MiniMax H3 I8 Turbo Fusion8 Sol-H3-VAE (stock) | MiniMax H3 I8 Turbo Fusion8 Sol-H3-VAE (ablit) | MiniMax-H3 original |
|---|---|---|---|
| Text encoder | Qwen3-VL-32B original | heretic int8 ConvRot uncensored | Qwen3-VL-32B |
| Pasos de muestreo | 8 (Turbo Fusion fusionado) | 8 (Turbo Fusion fusionado) | no disponible |
| Decoder VAE | Sol-H3-VAE, 24 capas | Sol-H3-VAE, 24 capas | VAE original |
| Peso del contenedor | 65,1 GB | 63,9 GB | no disponible |
| Formatos | `.rad` (Radiance) | `.rad` (Radiance) | safetensors/Diffusers |
| Licencia | MiniMax H3 Community License | MiniMax H3 Community License (mas terminos del text encoder modificado) | MiniMax H3 Community License |
| Condicionamiento por imagen | si (no documentado en detalle) | no probado (torre de vision ausente) | si |

Alternativas de la misma categoria (otros modelos de generacion de video open source como Wan, HunyuanVideo o Mochi) no aparecen en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- Licencia: el MiniMax H3 Community License Agreement excluye de su territorio aplicable a la Union Europea, el Reino Unido, Corea del Sur y Estados Unidos. Verificar los terminos antes de cualquier uso o redistribucion, especialmente en Espana.
- Usos prohibidos: la licencia incorpora una Acceptable Use Policy y restringe usar MiniMax-H3 o sus salidas para mejorar otro modelo de IA distinto de MiniMax-H3 o sus derivados.
- Compatibilidad: los contenedores son `.rad` y solo cargan en Radiance con soporte de `vae.sol_decoder`; no son utilizables con Diffusers, ComfyUI o herramientas estandar.
- El text encoder abliterated procede de un repositorio de RunningHubAI que no nombra una licencia concreta; su licencia sigue al proyecto original o al modelo upstream. Revisar terminos antes de redistribuirlo.
- En la variante abliterada, la conversion emitio el aviso `vision_config names a tower the checkpoint does not ship` y 1.058 de 4.447 tensores no se leyeron/escribieron; el condicionamiento por imagen de referencia no se ha probado en esa variante.
- Sesgos y riesgo de alucinacion: no disponible (no hay evaluacion publicada de calidad del video generado).
- Idiomas: no declarados en la model card; no se puede asumir soporte multilingue.
- La model card de origen esta truncada en la seccion de mediciones, por lo que faltan datos de rendimiento del decoder original y del pipeline completo.
- Repositorio con 0 descargas y 0 likes en la fecha de la ficha; sin evidencia de uso comunitario ni de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Changlang1/minimax-h3-i8-turbo-fusion8-solvae-radiance
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- LoRA Turbo Fusion: https://huggingface.co/lightx2v/Minimax-H3-Turbo-Fusion
- Sol-H3-VAE: https://huggingface.co/Efficient-Large-Model/Sol-H3-VAE
- Text encoder abliterated: https://huggingface.co/RunningHubAI/rh-lsfqwen3vl-32b-minimax-h3-ultra-uncensored-heretic-int8-convrot.safetensors-checkpoint
- Proyecto original del text encoder abliterated: https://www.runninghub.cn/model/public/2094817210962370562
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
