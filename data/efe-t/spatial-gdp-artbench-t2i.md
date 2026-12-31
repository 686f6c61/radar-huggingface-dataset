# efe-T/spatial-gdp-artbench-t2i

## Resumen

SpatialGDP-ArtBench-T2I es un modelo de generacion texto-a-imagen entrenado desde cero por efe-T, con 29,62 millones de parametros, disenado para sintetizar pinturas de dominio artistico a 256x256 pixeles. Su propuesta tecnica central es sustituir la auto-atencion bidimensional estandar por `SpatialGDPFixed`, un mezclador espacial de complejidad lineal basado en Gated DeltaProduct bidireccional con balance de signo exacto y sin FFT.

El modelo se entrena sobre 32.000 obras de dominio publico del conjunto ArtBench-PD (licencia MIT), divididas en dos fases disjuntas de 8.000 y 24.000 imagenes, y utiliza el objetivo Rectified Flow en tiempo continuo. Es relevante como experimento reproducible de investigacion: el entrenamiento completo requirio aproximadamente 41 minutos en una unica NVIDIA L4, lo que lo convierte en una referencia economica para estudiar alternativas lineales a la atencion cuadratica en difusion latente.

Reutiliza componentes congelados bien conocidos (VAE `sd-vae-ft-mse` y CLIP ViT-L/14) y publica pesos en safetensors bajo licencia MIT, pero no dispone de datos de benchmarks ni de evaluaciones cuantitativas de calidad publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone latent rectified flow (`SpatialGDPText2Image`, 8 bloques, `dim=384`, `num_heads=6`, `head_dim=64`) con `SpatialGDPFixed`, cross-attention de texto QK-normed, FFN SwiGLU y AdaLN-Single compartida |
| Parametros totales | 29,62 M (backbone entrenado; excluye VAE y CLIP congelados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto textual; entrada de texto fija de 77 tokens (CLIP ViT-L/14); latente 32x32x4 = 256 tokens de parche espacial |
| Tipos de cuantizacion | Pesos en BF16/FP32 safetensors; no se declaran GGUF ni cuantizaciones oficiales |
| Idiomas soportados | No disponibles (prompts en ingles segun el ejemplo de la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model_raw.safetensors`, `model_ema.safetensors`), PyTorch |

## Arquitectura y entrenamiento

El backbone `SpatialGDPText2Image` opera en espacio latente de 32x32x4 mediante un VAE congelado (`stabilityai/sd-vae-ft-mse`, con estadisticas de shift y scale empìricas almacenadas en `config.json`). Las imagenes se parchean con `patch_size=2` y pasan por 8 bloques de profundidad con `dim=384`, 6 cabezas de 64 dimensiones, `num_householder=2` y MLP oculto de 1024. El mezclador espacial `SpatialGDPFixed` es un Gated DeltaProduct bidireccional en formato NHWC que, para 16x16 tokens de parche latentes, alcanza la ruta exacta de balance `L <= R` sin FFT, con coste lineal en lugar de cuadratico. El condicionamiento textual se inyecta mediante cross-attention multi-cabeza con QK-norm sobre las 77x768 representaciones de tokens y el vector pooled de `openai/clip-vit-large-patch14`, y la modulacion temporal usa AdaLN-Single compartida al estilo de PixArt-alpha. Cierra el modelo una cabeza de refinamiento latente 3x3 con inicializacion a cero para evitar artefactos de tablero de ajedrez.

El entrenamiento se realizo en dos fases sobre datos disjuntos: la fase 1 uso 8.000 pinturas (2.066 pasos, 17,07 epocas, 30 minutos, perdida final 1,0895, mejor `val_ema` 1,07827) y la fase 2 reanudo con 24.000 imagenes nunca vistas (698 pasos, ~1,89 epocas, 10 minutos con tope de 12, perdida final 1,1049, mejor `val_ema` 1,0575 en el paso 500, EMA con decaimiento constante 0,996). El objetivo es Rectified Flow en tiempo continuo con muestreo `logit_normal(0,1)`, un 5% de cola uniforme y un 10% de dropout de CFG. Se optimizo con AdamW fusionado (`betas=(0.9, 0.95)`, `wd=0.01`, grad clip 1.0) en autocast BF16 sobre kernels Triton de `fla-core==0.6.0`.

## Capacidades

- Generacion de imagenes texto-a-imagen a resolucion fija de 256x256 pixeles en dominio artistico (pinturas).
- Muestreo con classifier-free guidance configurable y multiples pasos, con samplers como Heun (`--steps 35 --cfg 5.0 --sampler heun`).
- Condicionamiento textual mediante CLIP ViT-L/14 con ventana fija de 77 tokens y vector pooled.
- Inferencia reproducible por semilla y modo interactivo por bucle de prompts sin recargar pesos (`--interactive`).
- Ejecucion en CPU o en GPU sin `fla-core` mediante backend PyTorch eager de respaldo.
- No declara soporte de tool calling, agentes, vision de entrada, audio, matemàticas ni capacidades multilingues especificas.

## Casos de uso

- Investigacion academica sobre mezcladores espaciales lineales: el modelo permite comparar `SpatialGDPFixed` frente a self-attention 2D en un pipeline de difusion completo, con la ventaja de que el entrenamiento cabe en una sola NVIDIA L4 en unos 41 minutos y los scripts de generacion son reproducibles con semilla fija.
- Generacion de ilustraciones artisticas de dominio publico a baja resolucion: util para prototipar fondos, texturas o conceptos visuales en 256x256 antes de reescalar o pasar a un modelo mayor, aprovechando que los pesos son MIT y los datos de entrenamiento tambien.
- Creacion de conjuntos de datos sinteticos para entrenar clasificadores o detectores de estilo pictorico, generando variaciones controladas con `--seed` y pasos/CGF distintos.
- Demostracion educativa de difusion latente: el tamano de 29,62 M parametros y la arquitectura compacta permiten diseccionar el flujo rectificado, las estadisticas latentes del VAE y el efecto de la EMA en un curso o taller practico.
- Pruebas de integracion de pipelines con `diffusers`, `transformers` y `safetensors` en entornos sin GPU dedicada, usando el backend eager de respaldo para ejecuciones de baja latencia no critica.
- Experimentos de ablacion sobre destilacion o reduccion de pasos de muestreo, dado que el modelo expone tanto `model_raw.safetensors` como `model_ema.safetensors` para comparar ambas instantaneas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdidas de entrenamiento y validacion (`val_ema` de 1,07827 en fase 1 y 1,0575 en fase 2), que no son comparables con metricas estandar como FID, CLIP score, MMLU o similares.

## Requisitos de hardware

- El backbone de 29,62 M parametros en BF16 ocupa aproximadamente 60 MB, pero la inferencia requiere ademas el VAE `sd-vae-ft-mse` (unos 335 MB) y el codificador de texto CLIP ViT-L/14 (unos 1,7 GB en FP32/FP16), de modo que el pico de VRAM se domina por los componentes congelados.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4070 y superiores son suficientes con holgura; el repo completo ocupa 0,1 GB.
- El autor entrenó en una NVIDIA L4; no se publican tasas de throughput ni latencias de inferencia.
- Opciones de despliegue: script `generate.py` propio con PyTorch, `transformers` y `diffusers`; no se documenta soporte oficial de vLLM, llama.cpp, Ollama ni TGI.
- Recomendacion practica: la parte mas costosa en CPU es CLIP ViT-L/14 y el VAE; para uso interactivo conviene prefijar en GPU y activar `--interactive` para no recargar pesos entre prompts.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpatialGDP-ArtBench-T2I | 29,62 M (backbone) + VAE y CLIP congelados | 77 tokens CLIP; 256x256 RGB (latente 32x32x4) | No disponible (sin FID ni metricas de calidad) | MIT | Hugging Face, `efe-T/spatial-gdp-artbench-t2i` |
| PixArt-alpha | 0,6 B (aprox.) | 120 tokens T5; hasta 1024x1024 | Metricas publicas del paper | Licencia propia | Hugging Face |
| SD 1.5 | 860 M UNet + CLIP | 77 tokens; 512x512 | Ampliamente reportadas por terceros | CreativeML OpenRAIL-M | Hugging Face |
| Modelos lineales tipo Mamba/GDP en difusion | No disponible | No disponible | No disponible | No disponible | No disponible |

La diferencia clave frente a los modelos de referencia no es la calidad, que no esta medida, sino el orden de magnitud en parametros (29,62 M frente a cientos de millones) y el contexto de entrenamiento (32.000 pinturas, 41 minutos de GPU). Cualquier afirmacion sobre calidad comparativa exige hierro de generacion propio, ya que no hay FID ni puntuaciones CLIP publicadas.

## Limitaciones y advertencias

- Sobreajuste al dominio: el entrenamiento se limita a pinturas de ArtBench-PD, por lo que no hay garantia de generalizacion a fotografia, diagramas, texto en imagen ni otros estilos.
- Resolucion fija a 256x256; el modelo no esta entrenado para resoluciones superiores y el pipeline de reescalado no esta documentado.
- Ventana de texto de 77 tokens de CLIP ViT-L/14: prompts largos se truncan; los idiomas distintos del ingles no se han evaluado.
- Riesgo de alucinacion visual: sin benchmarks ni evaluacion humana publicada, las imagenes pueden contener artefactos, incoherencias anatomicas o composiciones erroneas.
- Sesgos heredados del dataset: 32.000 obras de arte historico de dominio publico pueden presentar sesgos de genero, geografia y epoca no auditados por el autor.
- Restricciones de licencia: el modelo es MIT, pero los componentes congelados (`stabilityai/sd-vae-ft-mse`, `openai/clip-vit-large-patch14`) mantienen sus propias licencias y deben revisarse antes de uso comercial.
- Dependencias especificas: `fla-core==0.6.0` con kernels Triton para el camino rapido; sin el, la ejecucion degrada a un backend eager de PyTorch mas lento.
- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta: no existe comunidad ni mantenimiento garantizado.
- No se recomienda en produccion sin evaluar primero calidad, coste de inferencia y estabilidad del script `generate.py`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/efe-T/spatial-gdp-artbench-t2i
- Dataset de entrenamiento: https://huggingface.co/datasets/alfredplpl/artbench-pd-256x256
- VAE congelado: https://huggingface.co/stabilityai/sd-vae-ft-mse
- Codificador de texto congelado: https://huggingface.co/openai/clip-vit-large-patch14
- Biblioteca de kernels Triton: `fla-core==0.6.0` (no se proporciona URL en la informacion disponible)
- Paper o blog tecnico: no disponible
