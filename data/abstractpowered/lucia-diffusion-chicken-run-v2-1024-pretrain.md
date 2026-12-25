# AbstractPowered/lucia-diffusion-chicken-run-v2-1024-pretrain

## Resumen

`lucia-diffusion-chicken-run-v2-1024-pretrain` es un checkpoint de difusion texto-a-imagen de 711 millones de parametros desarrollado por AbstractPowered. Se trata del primero de una familia de tres checkpoints (`pretrain`, `polished` y `edit`) orientada a generar imagenes nativas de 1024 px en multiples relaciones de aspecto, con licencia Apache 2.0.

El modelo combina un DiT de flujo rectificado (`UnifiedFlowDiT-706M`) con el VAE de FLUX.2-klein-4B y un codificador de texto basado en Qwen3.5-2B afinado con LoRA para interpretar SceneDocs simbolicos. Su rasgo diferencial es un conmutador de esfuerzo de razonamiento de cuatro niveles (`0=off` a `3=deep`) mas un control continuo `reasoning_strength` y cinco facetas Pentachoron (ENTITY, LAYOUT, OPTICS, AFFECT, VERIFY) que condicionan la generacion.

Es relevante ahora porque documenta con gates cuantitativos (evaluaciones sobre 256 muestras de holdout) todo el proceso de preentrenamiento progresivo 256 px -> 512 px -> 1024 px sobre un corpus auditado de 417.207 filas, y se publica de forma abierta como base para fine-tuning. Es un checkpoint sin pulir: el propio autor advierte de que la tipografia y algunas composiciones con texto plano aun presentan artefactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `UnifiedFlowDiT-706M`: 24 capas, d=1024, h=16, RoPE axial 2D `GoldenIrrational`, atencion alterna `[chordal, softmax]` (`Golden_HybridChordal`), Rotary `FIND` en capas impares |
| Parametros totales | 711.333.405 (711.333.421 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (referencia a 4.096 tokens de SceneDoc en la nota de refinamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,9 GB) |

Componentes auxiliares: VAE de `black-forest-labs/FLUX.2-klein-4B` (subcarpeta `vae`, latentes de 32 canales en fp32, parches 2x2 a tokens de 128 dimensiones); codificador de texto `Qwen/Qwen3.5-2B` con LoRA `AbstractPhil/qwen3.5-2b-think-symbolic-image` (`cond_dim=2048`).

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer de flujo rectificado con atencion hibrida: las capas alternan atencion chordal y softmax, aplican RoPE axial bidimensional basado en `GoldenIrrational` y anaden Rotary `FIND` en las capas impares. El conmutador de razonamiento (`Arm R1`) es un modulo entrenado desde ruido que acepta un nivel discreto (0 a 3) y un valor continuo de fuerza, y aplica puertas por faceta Pentachoron. Se incluye ademas un subpredictor 3D ciego (`CoreImprint3D` + `SceneBlobBridge`, con `w_3d=0.03` y 20 % de condicionamiento 3D activo) que aporta consistencia de profundidad sin supervisar directamente la salida final.

El entrenamiento se hizo desde cero sobre un corpus comercialmente limpio de 417.207 filas (416.951 de entrenamiento y 256 de holdout con peso cero), repartido en 32 splits y procedente de `AbstractPhil/lucia-diffusion-train-set` y `AbstractPhil/synth-image`. El preentrenamiento fue progresivo en tres fases: etapa 1 a 256 px durante 14.000 pasos (`B_eff=256`, 3,58 M de vistas, `shift=1.5`); etapa 2 a 512 px durante 16.000 pasos (`B_eff=128`, 2,05 M de vistas, `shift=2.5`); y etapa 3 a 1024 px durante 14.000 pasos (`B_eff=128`, 1,79 M de vistas, `shift=3.0`). En la etapa final solo los ultimos 4.200 pasos (30 %) se ejecutaron sin mascara de parches (`patch_mask=0.0`). Se aplico un 10 % de dropout `uncond` real para permitir guia negativa desacoplada (`3Br-Std Neg` y `x0-APG Neg`). El autor indica que el checkpoint tiene un 0 % de ascendencia de la version v1 no comercial.

Los gates de holdout publicados por el autor muestran una mejora monotona en la metrica `U/T/Q/M/D`: en etapa 1 con 3D desactivado se obtiene `0.7594/0.7497/0.7475/0.7469/0.7469`; en etapa 2, `0.7017/0.6986/0.6978/0.6977/0.6976`; y en etapa 3 (3D activado, `Strict Mono` verdadero), `0.6611/0.6606/0.6593/0.6593/0.6592`. El gate `CF3` OPTICS sube del 95,31 % al 97,27 % y alcanza el 100,0 % en la etapa 3. La correlacion del subpredictor 3D ciego es de 0,8936 en la etapa final.

## Capacidades

- Generacion texto-a-imagen nativa a 1024 px en cinco cubetas de aspecto: 1024x1024, 1152x896, 896x1152, 1280x768 y 768x1280.
- Interpretacion de SceneDocs simbolicos con cinco facetas condicionantes (`ENTITY`, `LAYOUT`, `OPTICS`, `AFFECT`, `VERIFY`).
- Conmutador de esfuerzo de razonamiento de cuatro niveles (`off`, `quick`, `medium`, `deep`) mas parametro continuo `reasoning_strength` en el intervalo [0, 1].
- Guia negativa desacoplada mediante prompt negativo real, entrenada con dropout `uncond` del 10 %.
- Condicionamiento 3D implicito a traves de `CoreImprint3D` y un subpredictor 3D ciego.
- Espacios de salida vetados por el autor como funcionando bien en la etapa de preentrenamiento: anime guiado por SceneDoc, 3D isometrico PBR (estilo Pixar), interiores iluminados por el sol, multiples aspectos 1280x768/768x1280 y dibujo animado 2D de sabado.
- No soporta tool calling, uso como agente ni generacion de codigo: es un modelo puramente de difusion de imagenes.

## Casos de uso

- Generacion de arte conceptual para videojuegos: el modelo mantiene coherencia 3D en escenas isometricas y admite cubetas 1280x768 y 768x1280, utiles para fondos y banners de juego.
- Creacion de ilustraciones para editorial digital: permite concatenar texto y SceneDoc con las cinco facetas (especialmente `LAYOUT` y `OPTICS`) para controlar composicion e iluminacion de forma explicita.
- Prototipado rapido de material de marketing multiformato: generar a partir del mismo SceneDoc en 1024x1024, 1152x896 y 896x1152 evita reencuadres manuales.
- Investigacion sobre control de razonamiento en modelos de difusion: el conmutador `R1` y los parametros Pentachoron permiten estudiar el efecto de la profundidad de razonamiento sobre la fidelidad del resultado.
- Linea base para fine-tuning sobre dominio propio: al ser Apache 2.0 y publicarse sin pulir, es util como punto de partida para afinar sobre estilos o personajes concretos.
- Generacion de imagenes con prompt negativo realista: el 10 % de dropout `uncond` permite usar guia negativa desacoplada para excluir objetos o estilos no deseados.
- Evaluacion de tecnicas de atencion hibrida (chordal + softmax) y RoPE rotacional: los gates cuantitativos publicados sirven como referencia reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, FID, CLIP score) en la informacion disponible. El autor solo publica gates internos sobre 256 muestras de holdout:

| Gate / metrica | Stage 1 (256 px) | Stage 2 (512 px) | Stage 3 pretrain (1024 px) |
|---|---:|---:|---:|
| `3d_off` U / T / Q / M / D | 0.7594 / 0.7497 / 0.7475 / 0.7469 / 0.7469 | 0.7017 / 0.6986 / 0.6978 / 0.6977 / 0.6976 | 0.6669 / 0.6662 / 0.6658 / 0.6658 / 0.6658 |
| `3d_on` U / T / Q / M / D (Strict Mono) | 0.7184 / 0.7113 / 0.7079 / 0.7073 / 0.7073 (`False`) | 0.6787 / 0.6762 / 0.6741 / 0.6739 / 0.6739 (`True`) | 0.6611 / 0.6606 / 0.6593 / 0.6593 / 0.6592 (`True`) |
| `CF3` OPTICS Abs vs Muted | 95,31 % | 97,27 % | 100,0 % |
| `CF4` Dose Min | 1.00 (convexo) | 1.00 (convexo) | 1.00 (convexo) |
| `CF5` Blind 3D `r` | 0.9267 | 0.9367 | 0.8936 |

Gates adicionales del conmutador `R1` en la etapa final: `CF1` (etiqueta de profundidad barajada sobre documento fijo) `L3_deep=0.665782 < L2_medium=0.665790 <= L1_quick=0.665790 < L0_off=0.666237`, con ventaja del 78,91 % frente a `off`; `CF2` `full_deep (0.665782) < native_quick (0.665799) < trunc_deep (0.665825)`. Normas L2 de los pesos del conmutador: `level_emb_l2_norm = 1.274407` y `level_facet_gate_l2_norm = 1.974884`. Uso como referencia: los gates internos solo son comparables dentro de la misma familia, no equivalen a benchmarks publicos.

## Requisitos de hardware

- El modelo tiene 711 M de parametros y un repo de 2,9 GB en safetensors, por lo que la inferencia en precision de 16 bits requiere aproximadamente 1,5-2 GB de memoria dedicada al DiT, mas el VAE de FLUX.2-klein-4B y el codificador Qwen3.5-2B.
- Cualquier GPU con 8 GB o mas de VRAM deberia poder cargar el modelo; una RTX 4090 o una RTX 3090 lo ejecutan con holgura en fp16.
- Para despliegues multi-cliente o generacion a 1024 px en lotes grandes conviene una A100 40 GB o H100 80 GB.
- No precisa acelerador de datacenter para uso individual: cabe en GPU de consumo con 8 GB o mas.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y `.eval()`. La model card solo muestra este patron; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (todos ellos no disponibles para este checkpoint).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / espacio de trabajo | Licencia | Notas |
|---|---|---|---|---|
| `lucia-diffusion-chicken-run-v2-1024-pretrain` | 711 M | 1024 px nativos, 5 cubetas de aspecto | Apache 2.0 | Checkpoint de preentrenamiento sin pulir, sin v1 no comercial |
| `FLUX.2-klein-4B` (del mismo autor base) | 4.000 M aprox. | no disponible | no disponible | Se usa como fuente del VAE, no como comparativa directa |
| `Qwen3.5-2B` | 2.000 M aprox. | no disponible | no disponible | Codificador de texto, no modelo de difusion |
| Otras alternativas de difusion open source | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de comparaciones oficiales con alternativas equivalentes de difusion texto-a-imagen en la informacion disponible.

## Limitaciones y advertencias

- Es un checkpoint de `pretrain` sin pulir: los retratos de anime en ingles plano sin SceneDoc tienden a verse mas brillantes y sombreados en 3D de lo esperado.
- La tipografia y el texto neon se renderizan como pseudo-letras estilizadas, no como caracteres legibles.
- Solo los ultimos 4.200 pasos (30 %) de la etapa 3 se entrenaron sin mascara de parches; con texto plano pueden aparecer peculiaridades de composicion global dependientes de la semilla.
- No tiene informacion sobre sesgos: no disponible.
- Riesgo de alucinacion grafica: puede generar detalles o textos incorrectos, especialmente en escenas con requerimientos tipograficos.
- Restricciones de licencia: Apache 2.0 permite uso comercial; el autor declara un 0 % de ascendencia de la version v1 no comercial.
- El checkpoint de edicion de imagenes (`-edit`) y el pulido (`-polished`) estan anunciados pero aun no publicados; no deben usarse como si lo estuvieran.
- Requiere `trust_remote_code=True` por usar codigo personalizado (`custom_code`), lo que implica ejecutar codigo del repositorio en tu entorno.
- No hay documentacion sobre idiomas de las etiquetas generadas ni sobre calidad multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPowered/lucia-diffusion-chicken-run-v2-1024-pretrain
- Codificador de texto base: https://huggingface.co/Qwen/Qwen3.5-2B
- LoRA de SceneDoc del autor: https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image
- VAE de origen: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Corpus de entrenamiento (referenciado por el autor): `AbstractPhil/lucia-diffusion-train-set` y `AbstractPhil/synth-image`
- Hojas visuales incluidas en el repo: `sheet_R1_4level_toggle_1024px.png` a `sheet_S2_multiaspect_1024px.png` (siete imagenes en total)
- Papers, blogs, demos y repositorios adicionales: no disponibles
