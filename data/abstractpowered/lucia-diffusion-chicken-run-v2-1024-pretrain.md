# AbstractPowered/lucia-diffusion-chicken-run-v2-1024-pretrain

## Resumen
`lucia-diffusion-chicken-run-v2-1024-pretrain` es un checkpoint de generación de imagen (text-to-image) desarrollado por AbstractPowered, primero de la familia de tres checkpoints `chicken-run-v2` a 1024 px. Implementa una arquitectura `UnifiedFlowDiT-706M` (711.333.405 parámetros) con 24 capas, dimensión 1024 y 16 cabezas de atención, basada en rectified flow y attention híbrida chordal/softmax.

El modelo se entrena desde cero (inicialización gaussiana, 0 % de ascendencia del linaje v1) sobre un corpus comercialmente limpio de 417.207 filas (416.951 de entrenamiento y 256 de holdout con peso cero), repartido en 32 particiones. Usa como codificador de texto el `Qwen/Qwen3.5-2B` con un LoRA (`AbstractPhil/qwen3.5-2b-think-symbolic-image`) y como VAE el de `black-forest-labs/FLUX.2-klein-4B`, con latentes de 32 canales en fp32 y parches 2x2 que producen tokens de 128 dimensiones.

Su rasgo diferencial es el control explícito de "fuerza de razonamiento" mediante el mecanismo `Arm R1`: cuatro niveles discretos (0=off, 1=quick, 2=medium, 3=deep), un valor continuo `reasoning_strength` en [0, 1] y un vector Pentachoron de cinco facetas (ENTITY/LAYOUT/OPTICS/AFFECT/VERIFY) que permite modular la planificación de la escena antes de generar la imagen. Todo ello bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT-706M (DiT, rectified flow, 24 capas, d=1024, h=16; RoPE axial 2D GoldenIrrational; atención alterna [chordal, softmax] Golden_HybridChordal; Rotary FIND en capas impares) |
| Parámetros totales | 711.333.405 (711,3 M; metadatos del Hub: 711.333.421) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens de texto/SceneDoc como máximo (referencia a la pasada de refinamiento unmasked con 4.096 tokens); el texto lo procesa Qwen3.5-2B, cuya ventana nativa no se detalla en la información disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (etiqueta de idioma ausente; los prompts de ejemplo son en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`, `custom_code`, `trust_remote_code`) |

Otros datos relevantes: VAE `black-forest-labs/FLUX.2-klein-4B` (subcarpeta `vae`, latentes de 32 canales fp32, parches 2x2 → 128-d); codificador de texto `Qwen/Qwen3.5-2B` + LoRA `AbstractPhil/qwen3.5-2b-think-symbolic-image` (`cond_dim=2048`); tamaño del repositorio 2,9 GB; buckets de aspecto nativos: 1024x1024, 1152x896, 896x1152, 1280x768 y 768x1280.

## Arquitectura y entrenamiento
El modelo es un Diffusion Transformer unificado orientado a flow matching rectificado. Cada bloque alterna atención chordal (de bajo rango, inspirada en variedades de Clifford) con atención softmax estándar, y aplica RoPE axial 2D con factores irracionales áureos en las capas pares e interpolación rotatoria FIND en las impares. Sobre la salida del transformer se añaden tres módulos auxiliares: `CoreImprint3D` y `SceneBlobBridge` (ponderación `w_3d=0.03`, con 20 % de condicionamiento 3D activo y un subpredictor 3D ciego conservado), el conmutador de razonamiento `Arm R1` (embedding de nivel + compuerta de facetas Pentachoron) y dropout de `uncond` del 10 % para permitir guía negativa desacoplada.

El entrenamiento es progresivo en tres etapas: 256 px (14.000 pasos, `B_eff=256`, 3,58 M vistas, shift 1,5), 512 px (16.000 pasos, `B_eff=128`, 2,05 M vistas, shift 2,5) y 1024 px (14.000 pasos, `B_eff=128`, 1,79 M vistas, shift 3,0). Solo los últimos 4.200 pasos de la etapa 3 (30 %) se ejecutaron sin máscara de parches (`patch_mask=0.0`). Los pesos del conmutador de razonamiento quedan con `level_emb_l2_norm = 1.274407` y `level_facet_gate_l2_norm = 1.974884`. La pérdida de flow en holdout desciende de 0,7469 (256 px) a 0,6976 (512 px) y a 0,6658 (1024 px) en modo `3d_off`, y de 0,7073 a 0,6739 y a 0,6592 en modo `3d_on`.

## Capacidades
- Generación de imagen text-to-image a 1024 px con soporte nativo de cinco relaciones de aspecto (cuadrada, apaisada y vertical).
- Control de esfuerzo de razonamiento mediante cuatro niveles (off/quick/medium/deep), un escalar continuo `reasoning_strength` y cinco facetas de planificación (ENTITY, LAYOUT, OPTICS, AFFECT, VERIFY).
- Condicionamiento estructurado tipo SceneDoc, que permite describir escena, óptica y disposición de forma separada al prompt de texto.
- Prompt negativo real, entrenado con dropout de `uncond` del 10 % y compatible con esquemas 3Br-Std y x0-APG.
- Condicionamiento 3D parcial (`CoreImprint3D` / `SceneBlobBridge`) para coherencia de volumen en escenas isométricas y PBR.
- Buen desempeño declarado en anime guiado por SceneDoc, 3D isométrico PBR, interiores con luz natural y dibujo 2D de sábado.
- No se documentan capacidades de tool calling, agentes ni multimodalidad de entrada más allá del texto.

## Casos de uso
- Ilustración de anime con dirección de escena: usando SceneDoc y el nivel `deep` de `Arm R1`, un pipeline de cómics puede fijar composición, iluminación y encuadre por separado del prompt estético, y reutilizar la misma semilla con distintos niveles de planificación.
- Renderizado conceptual de producto en 3D isométrico: la combinación de `CoreImprint3D` y buckets 1280x768 permite generar fichas de producto estilizadas con materiales PBR procedimentales para prototipado rápido.
- Fondos y key art para videojuegos: los buckets vertical y horizontal cubren portadas, splashes y banners sin reescalado, con control de óptica (facetas OPTICS) para logs y FOV concretos.
- Exploración de variantes de una misma escena: el control continuo `reasoning_strength` y la guía negativa permiten barrer configuraciones sin reentrenar, útil para iteración de arte en estudios pequeños.
- Generación en local para investigación sobre flow matching: el repo es autocontenido (Apache 2.0, `transformers` con `custom_code`) y sirve como banco de pruebas de atención chordal, RoPE axial y conmutadores de razonamiento.
- Base para fine-tuning: al estar publicado como checkpoint de preentrenamiento con linaje transparente, es adecuado como punto de partida para ajustes con datasets propios antes de recurrir al checkpoint `-polished`.
- Evaluación de guía negativa y CFG: el dropout de `uncond` entrenado permite comparar esquemas de guía (3Br-Std frente a x0-APG) en condiciones controladas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, FID, CLIP score) en la información disponible. La model card incluye métricas internas de convergencia y de las pruebas de control; se reproducen a continuación.

| Métrica (1024 px, etapa 3) | Valor |
|---|---|
| Pérdida flow holdout `3d_off` (U/T/Q/M/D) | 0,6669 / 0,6662 / 0,6658 / 0,6658 / 0,6658 |
| Pérdida flow holdout `3d_on` (U/T/Q/M/D) | 0,6611 / 0,6606 / 0,6593 / 0,6593 / 0,6592 |
| CF3 OPTICS: victoria Abs frente a Muted | 100,0 % |
| CF4 dosis mínima (convexidad) | 1,00 |
| CF5 correlación 3D ciego (`r`) | 0,8936 |
| CF1, orden de pérdida por etiqueta | deep 0,665782 < medium 0,665790 ≤ quick 0,665790 < off 0,666237 |
| CF2, truncado frente a nativo | full_deep 0,665782 < native_quick 0,665799 < trunc_deep 0,665825 |

Los valores previos por etapa figuran en la tabla de preentrenamiento progresivo de la model card: `CF3` pasa de 95,31 % (256 px) a 97,27 % (512 px) y a 100,0 % (1024 px); `CF5` baja de 0,9267 a 0,9367 y a 0,8936.

## Requisitos de hardware
- VRAM estimada para inferencia en fp16 del DiT: no disponible de forma explícita; con 711,3 M de parámetros en el DiT más el VAE de FLUX.2-klein-4B y el codificador Qwen3.5-2B, el conjunto completo requiere del orden de varios GB y previsiblemente cabe en GPU de consumo de gama alta, aunque el dato no está publicado.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU con al menos 16 GB de memoria debería ser suficiente, pero no hay confirmación del autor.
- Opciones de despliegue: carga mediante `transformers` (`AutoModel.from_pretrained` con `trust_remote_code=True`). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lucia-diffusion-chicken-run-v2-1024-pretrain | 711 M (DiT) + VAE + Qwen3.5-2B | 4.096 tokens de texto | Apache 2.0 | Hugging Face, 73 descargas | Preentrenamiento base de la familia chicken-run-v2 |
| AbstractPowered/lucia-diffusion-chicken-run-v2-1024-polished | no disponible | 4.096 tokens de texto | Apache 2.0 (declarado en la model card del preentrenamiento) | Hugging Face | Refinamiento completo sin máscara; corrige tipografía y coherencia global |
| AbstractPowered/lucia-diffusion-chicken-run-v2-1024-edit | no disponible | no disponible | Apache 2.0 (declarado) | Próximamente | Edición de imagen de doble fotograma, derivado de `-polished` |
| Qwen/Qwen3.5-2B | 2 B (aproximado) | no disponible | no disponible en esta ficha | Hugging Face | Se usa aquí como codificador de texto, no como generador |

No se dispone de datos comparativos frente a modelos de difusión de propósito general (FID, CLIP, Elo) en la información proporcionada.

## Limitaciones y advertencias
- Es un checkpoint de preentrenamiento sin refinar: los retratos de anime con prompt plano en inglés, sin SceneDoc, tienden a verse más suaves y con sombreado 3D; la tipografía y el texto neón se renderizan como pseudoletras estilizadas.
- Solo el 30 % final de los pasos de la etapa 3 se ejecutó sin máscara de parches, lo que provoca ocasionalmente rarezas de composición global en prompts de texto plano con determinadas semillas.
- No hay información sobre sesgos demográficos, estéticos o culturales del corpus de entrenamiento; el autor declara que es comercialmente limpio, pero no se publica su composición lingüística.
- Riesgo de alucinación visual: el modelo puede inventar detalles de escena no presentes en el prompt cuando se usa el nivel `deep` sin restricciones en las facetas.
- El conjunto de idiomas no está declarado; los ejemplos y el condicionamiento SceneDoc son en inglés, por lo que el rendimiento en castellano no está verificado.
- La inferencia requiere `trust_remote_code=True` por el uso de `custom_code` en `transformers`; conviene auditar el código antes de ejecutarlo en entornos gestionados.
- La licencia Apache 2.0 permite uso comercial, pero los modelos base enlazados (`FLUX.2-klein-4B`, `Qwen3.5-2B`) tienen sus propias condiciones que deben revisarse antes de producción.
- No se documentan requisitos de hardware ni latencias, lo que dificulta el dimensionamiento en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AbstractPowered/lucia-diffusion-chicken-run-v2-1024-pretrain
- Checkpoint refinado: https://huggingface.co/AbstractPowered/lucia-diffusion-chicken-run-v2-1024-polished
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-2B
- LoRA de condicionamiento: https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image
- VAE base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Corpus de entrenamiento citado: https://huggingface.co/AbstractPhil/lucia-diffusion-train-set
- Corpus sintético citado: https://huggingface.co/AbstractPhil/synth-image
