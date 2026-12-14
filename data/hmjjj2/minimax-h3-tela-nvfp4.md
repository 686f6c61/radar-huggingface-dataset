# hmjjj2/minimax-h3-tela-nvfp4

## Resumen

`hmjjj2/minimax-h3-tela-nvfp4` es un repositorio público de pesos cuantizados para el motor de inferencia `sfumato-ai/tela` (v0.5.20 o superior), construido sobre la familia de modelos de generación de vídeo MiniMax-H3. No se trata de un modelo entrenado desde cero por el autor del repositorio, sino de una distribución empaquetada de cuatro variantes de pesos base (denominadas H3 快, H3 无, H3 轻 y H3 重) preconvertidas a dos formatos de cuantización de 4 bits: NVFP4 para GPUs de la serie 50 y arquitectura G4, e INT4 para GPUs L4 y series 30/40.

El repositorio actúa como agregador de un ecosistema completo: pesos base cuantizados, una colección de adaptadores LoRA (aceleradores de pasos, boosters de movimiento y LoRAs de contenido sin censura), un módulo de superresolución (`upscaler_relayvsr/`) y utilidades de audio y postproducción externas. El tamaño total del repositorio es de 115,6 GB, lo que refleja la inclusión de múltiples variantes y adaptadores en un único punto de descarga.

La relevancia de este repositorio es práctica: reduce el peso de modelos base de aproximadamente 40 GB en BF16 a 11,77-12,83 GB por variante, haciéndolos desplegables en GPUs de consumo y de gama profesional con memoria limitada, a costa de requerir un motor específico (`tela`) y de aplicar reglas de compatibilidad estrictas entre pesos precuantizados y LoRAs.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de generación de vídeo MiniMax-H3; detalles de arquitectura interna no especificados) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 (12,83 GB, GPUs serie 50/G4) e INT4 (11,77 GB, GPUs L4 y series 30/40); pesos base de origen en BF16 (~40,22 GB) e INT8 convrot (20,97 GB) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (prefijos `nvfp4/` e `int4_l4/`), más LoRAs en safetensors |
| Motor de inferencia | `sfumato-ai/tela` v0.5.20+ |
| Resolución por defecto | 480p (832×480) |
| Tamaño del repositorio | 115,6 GB |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base MiniMax-H3 en la documentación proporcionada. El repositorio no entrena ningún modelo: distribuye pesos ya entrenados por terceros (Comfy-Org, SulphurAI, TenStrip, lightx2v, entre otros) y los reempaqueta en formatos cuantizados NVFP4 e INT4 para el motor `tela`. Las cuatro variantes base se corresponden con distintos checkpoints de la familia H3: H3 快 deriva de `Comfy-Org/MiniMax-H3` en formato `int8_convrot`; H3 无 de `SulphurAI/Sulphur-3` en BF16; y H3 轻 y H3 重 de dos checkpoints distintos de `TenStrip/10Eros-Max` en BF16.

La innovación técnica del paquete reside en la cuantización a 4 bits con dos esquemas diferenciados por hardware (NVFP4 frente a INT4) y en un sistema de adaptadores LoRA montados mediante el mecanismo `:branch` del motor, que permite superponer aceleradores de muestreo (reducción a 4 pasos), boosters de movimiento y LoRAs de contenido sobre los pesos base precuantizados sin refundirlos. El pipeline por defecto aplica cuantización en texto (`nvfp4a8`) y atención (`fp4`), con la opción `--spark` y `--qkv-chunk off` para evitar artefactos en el primer fotograma a 720p.

## Capacidades

- Generación de vídeo a partir de referencias (ref2v/ref2va), con resolución por defecto de 832×480 y superresolución opcional mediante `upscaler_relayvsr/`.
- Aceleración de muestreo a 4 pasos mediante el LoRA `minimax_h3_ref2v_turbo_fusion_4step_v1.0` (0,82 GB).
- Control de movimiento mediante el LoRA `motion_booster_v2_mlp_e995_r8` (0,04 GB), pensado para aumentar la energía del movimiento en las secuencias.
- Variantes de contenido sin censura mediante LoRAs específicos (`MysticXXX_MMH3-V4` y `HMNSFW-Extreme-Realism`).
- Soporte de personajes de referencia mediante `--refmod <personaje>` y de múltiples imágenes o vídeos largos con `--ref-tokens codec`.
- Integración con módulos externos de voz (`Aratako/Irodori-TTS-v5-Small-MF`), música (`ACE-Music-V1-Flash`) y montaje (`ComfyReel`).
- Compatibilidad con la línea alternativa LTX-2.5 para generación de audio nativo en una sola toma.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingüe de texto.

## Casos de uso

- Generación de vídeo corto en GPU de consumo: con 11,77 GB en INT4 para GPUs de las series 30/40, el modelo cabe en tarjetas de 12 GB o más, permitiendo generar clips a 480p sin infraestructura de centro de datos.
- Prototipado rápido de secuencias con personaje de referencia: usando `--refmod` y el LoRA turbo de 4 pasos, se pueden generar variaciones de un mismo personaje en minutos, útil para previsualización de storyboards.
- Producción de vídeo vertical para redes sociales: la resolución base 832×480 y el superresolutor opcional permiten escalar a formatos de publicación con un coste adicional de unos 2,6 segundos por clip.
- Iteración creativa con control de movimiento: el LoRA `motion_booster_v2` a peso 0,6 permite ajustar la intensidad del movimiento sin reentrenar, adecuado para animática y pruebas de dirección.
- Postproducción con audio integrado: combinando la generación de vídeo con `Irodori-TTS` para voz y `ACE-Music-V1-Flash` para música, se puede montar un clip completo con diálogo y banda sonora en un flujo único.
- Despliegue en estaciones de trabajo con GPU L4: la variante INT4 está pensada para GPUs L4 y series 30/40, lo que facilita su uso en entornos profesionales con hardware no necesariamente de última generación.
- Investigación sobre cuantización de modelos de vídeo: el repositorio ofrece pares comparables NVFP4/INT4 de los mismos checkpoints, lo que permite estudiar el impacto de cada esquema de cuantización en la calidad de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,77 GB por variante en INT4; 12,83 GB por variante en NVFP4; los pesos base originales en BF16 rondan los 40,22 GB y el INT8 convrot los 20,97 GB.
- GPU recomendadas: NVFP4 para GPUs de la serie 50 y arquitectura G4; INT4 para GPUs L4 y series 30/40. No se especifican modelos concretos como A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 12 GB de VRAM para la variante INT4; la NVFP4 requiere hardware compatible con ese formato.
- Opciones de despliegue: motor propietario `sfumato-ai/tela` v0.5.20 o superior. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: se recomienda disponer de al menos 55 GB libres antes de comprimir los pesos originales de 40 GB, y eliminar los temporales inmediatamente después.
- Latencia y throughput: no disponibles; solo se indica que el superresolutor añade aproximadamente 2,6 segundos por clip y que el LoRA turbo reduce el muestreo a 4 pasos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hmjjj2/minimax-h3-tela-nvfp4` | No disponible | No disponible | NVFP4 / INT4 | No disponible | Hugging Face (público) |
| `Comfy-Org/MiniMax-H3` (origen de H3 快) | No disponible | No disponible | INT8 convrot (20,97 GB) | No disponible | Hugging Face |
| `SulphurAI/Sulphur-3` (origen de H3 无) | No disponible | No disponible | BF16 (40,23 GB) | No disponible | Hugging Face |
| `TenStrip/10Eros-Max` (origen de H3 轻 y H3 重) | No disponible | No disponible | BF16 (40,22 GB) | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros modelos de generación de vídeo de la misma categoría.

## Limitaciones y advertencias

- La licencia no está especificada en el repositorio, por lo que no se puede confirmar el uso comercial de los pesos ni de los LoRAs incluidos.
- Los pesos precuantizados NVFP4/INT4 solo admiten LoRAs montados con `:branch`, no con `:fold`; ignorar esta regla puede producir fallos o artefactos.
- Es obligatorio usar `--qkv-chunk off` en todos los modos para evitar el sangrado de color (花屏) en el primer fotograma a 720p.
- El motor `tela` es un requisito específico y no se documenta compatibilidad con otros runners, lo que limita la portabilidad.
- La resolución por defecto es 480p; la superresolución es un paso adicional que añade latencia.
- El repositorio incluye LoRAs de contenido sin censura, lo que puede no ser adecuado para todos los entornos y requiere revisión de políticas de uso.
- No hay información sobre sesgos, tasas de alucinación ni evaluación de calidad objetiva de los clips generados.
- El tamaño del repositorio (115,6 GB) exige planificación de almacenamiento y ancho de banda considerables.
- El modelo está orientado a generación de vídeo; no se documentan capacidades de texto, código ni razonamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hmjjj2/minimax-h3-tela-nvfp4
- Motor de inferencia: `sfumato-ai/tela` (v0.5.20+)
- Modelo base H3 快: `Comfy-Org/MiniMax-H3`
- Modelo base H3 无: `SulphurAI/Sulphur-3`
- Modelo base H3 轻 y H3 重: `TenStrip/10Eros-Max`
- LoRA turbo: `lightx2v/Minimax-H3-Turbo-Fusion` y `lightx2v/Minimax-H3-Turbo`
- LoRA de movimiento: `TenStrip/MMH3_Sulphur3Eros_Loras-MLP-energy-patches`
- LoRA sin censura 1: `matheus58457/minimax-h3-loras`
- LoRA sin censura 2: `Sentinel7/h3`
- LoRA de estudio: `dseditor/minimax-h3-studio-assets`
- LoRA AnimateDiff: `kentskooking/MiniMax-H3-AnimateDiff-LoRAs`
- Superresolutor: `Comfy-Org/RelayVSR`
- TTS: `Aratako/Irodori-TTS-v5-Small-MF` y `nyosegawa/irodori-cpu`
- Línea alternativa LTX-2.5: `tsolful/LTX_2.5_INT4_W4A8_ConvRot`
