# cpral/HomeIMG-1.2B-PL-epoch22

## Resumen

HomeIMG-1.2B-PL-epoch22 es un generador de imágenes texto-a-imagen bilingüe (polaco e inglés) desarrollado por el usuario independiente cpral, entrenado desde cero en ocho tarjetas gráficas domésticas. El componente principal es un denoiser de arquitectura DiT (diffusion transformer) con 1.235 millones de parámetros, condicionado por un codificador de texto congelado (el modelo lingüístico MoE Poziomka-Baza, de 4B) a través de un refiner entrenable de 72,1 millones de parámetros. Genera imágenes de 256×256 píxeles y es relevante por demostrar que un pipeline de difusión completo, con codificador de texto propio y no basado en CLIP/T5, puede entrenarse de forma reproducible con hardware de consumo.

El modelo es una ampliación del anterior HomeIMG-641M-PL-EN-epoch19: se pasó de 6 a 12 bloques DiT y se continuó el entrenamiento durante 3 épocas adicionales. Los nuevos bloques se añadieron al final con proyecciones de salida inicializadas a cero, de modo que en el paso inicial el modelo computaba exactamente lo mismo que su predecesor (técnica inspirada en SANA 1.5). El nombre "epoch22" refleja que el denoiser acumula 22 épocas de entrenamiento: 15 monolingües en inglés, 4 bilingües con Poziomka a 6 bloques y 3 bilingües tras la ampliación a 12 bloques.

La relevancia actual radica en su enfoque de bajo coste y su licencia Apache 2.0, que permite uso comercial sin restricciones. Con 51 descargas y 1 like en Hugging Face, es un proyecto de nicho, pero su métrica FD-DINOv2 de 26,35 sobre prompts en polaco supera en un 10% a la de su predecesor (29,29) y mejora incluso el resultado en inglés del modelo de 641M (27,66).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con flow matching / rectified flow; denoiser de 12 bloques, anchura 2560, 20 cabezas (128), SwiGLU 6912, un token por píxel de latente (rejilla 16×16) |
| Parámetros totales | 1.235.000.832 (denoiser 1235,0M + refiner 72,1M; el codificador de texto y el decodificador están congelados y no cuentan como parámetros entrenables del pipeline) |
| Parámetros activos | No aplica al denoiser; el codificador de texto Poziomka-Baza es MoE con 8 de 32 expertos activos por token (~450M activos) |
| Longitud de contexto | Hasta 255 tokens de prompt |
| Tipos de cuantización | Pesos del codificador de texto en int8 (escala por experto y columna, multiplicaciones en bf16); no se documentan cuantizaciones del denoiser (no disponible) |
| Idiomas soportados | Polaco (pl) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers, pipeline `AuroraIMG2Pipeline`) |

## Arquitectura y entrenamiento

El denoiser es un transformer de difusión con 12 bloques de anchura 2560. Cada bloque combina self-attention con RoPE 2D y QK-norm, cross-attention hacia las características de texto (anchura 1280) y un MLP SwiGLU; el condicionamiento temporal se inyecta mediante adaLN-single al estilo PixArt. Los bloques 0–5 provienen del modelo predecesor y los bloques 6–11 son nuevos, con `attn.out`, `cross.out` y `mlp.out_proj` inicializados a cero para que arranquen como identidad. El codificador de texto es Poziomka-Baza, un modelo de lenguaje MoE de tipo BailingMoeV2 (16 capas, anchura 2048, 128 expertos, 8 activos por token) que permanece congelado; sus características de última capa pasan por un refiner de 72,1M (proyección 2048→1280, 4 bloques transformer bidireccionales con RoPE 1D y SwiGLU 3456) que sí se entrena. El decodificador FLUX.2 small también está congelado y trabaja sobre latentes de 128×16×16.

El entrenamiento partió de los pesos EMA de la etapa 2 de HomeIMG-641M-PL-EN-epoch19 (val/loss 0,6284) ampliados a 12 bloques, y se realizaron 3 épocas sobre 5,88 millones de imágenes del dataset QLNI/FLUX-Reason-6M-flux2-latents, con un caption aleatorio por imagen y un 50% de los casos traducidos al polaco mediante Index-Translate-2B (aproximadamente el 0,3% de traducciones defectuosas se sustituyeron por el original inglés). En total, 8750 pasos × 2016 = 17,6 millones de muestras. No se documenta el uso de RLHF ni DPO; el entrenamiento es puramente de flow matching con MSE sobre la velocidad.

## Capacidades

- Generación de imágenes texto-a-imagen a resolución 256×256 con flow matching (50 pasos de Euler, CFG 3,0 recomendado).
- Comprensión de prompts en polaco e inglés, con pares de ejemplos que comparten el mismo ruido inicial.
- Representación de texto mediante un codificador lingüístico MoE propio en lugar de CLIP/T5, lo que permite prompts más naturales y bilingües.
- Soporte de prompts de hasta 255 tokens, suficiente para descripciones detalladas.
- Generación determinista con control de semilla (los ejemplos de la model card usan seed 0).
- Escenas fotográficas, ilustración, acuarela, arte digital y texto corto en la imagen (por ejemplo, un letrero con "OPEN" en neón).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo de pensamiento.

## Casos de uso

- Generación de ilustraciones para prototipos y maquetas: con 256×256 y 50 pasos de Euler, el modelo produce bocetos rápidos para validar conceptos visuales antes de encargar arte final, gracias a su ventana de prompt de 255 tokens.
- Aplicaciones bilingües polaco-inglés: equipos que redactan prompts en polaco pueden usar el modelo sin traducir al inglés, ya que el codificador Poziomka-Baza está entrenado en ambos idiomas.
- Investigación sobre codificadores de texto alternativos: sirve como banco de pruebas para estudiar cómo un LM MoE congelado condiciona un DiT, al estar todos los componentes y datos documentados.
- Educación y divulgación: el pipeline completo (denoiser, refiner, codificador y decodificador) es reproducible en hardware de consumo, lo que lo hace útil para enseñar difusión desde cero.
- Generación de datasets sintéticos de baja resolución: útil para aumentar datos de entrenamiento en tareas de clasificación o detección donde 256×256 es suficiente.
- Experimentación con flow matching y ampliación de profundidad: la técnica de añadir bloques con proyecciones a cero (estilo SANA 1.5) puede replicarse y evaluarse con este modelo como referencia.
- Pruebas de concepto en entornos con licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales sin obligación de compartir derivados.

## Benchmarks y rendimiento

Las métricas publicadas por el autor son FD-DINOv2 (distancia de Fréchet entre características CLS de DINOv2 de imágenes generadas y reales; menor es mejor) y val/loss (MSE de velocidad). Se evaluaron sobre 4096 captions reservados, 50 pasos de Euler, CFG 3,0 y semillas fijas.

| Modelo | Bloques | val/loss | FD-DINOv2 (EN) | FD-DINOv2 (PL) |
|---|---|---|---|---|
| HomeIMG-641M-epoch15 (WSM, Slayer149) | 6 | 0,6297 | 27,66 | – |
| HomeIMG-641M-PL-EN-epoch19 (WSM) | 6 | 0,6277 | 28,90 | 29,29 |
| HomeIMG-1.2B-PL-EN-epoch22 (EMA, este repo) | 12 | 0,6170 | – | 26,35 |

El autor advierte que estos valores de FD-DINOv2 no son comparables con los de publicaciones académicas. La val/loss descendió de forma uniforme hasta el último paso (0,6171 en el paso 8704, 0,6170 en el 8750), lo que indica que el modelo no estaba saturado al terminar el entrenamiento.

## Requisitos de hardware

- El repositorio ocupa 9,8 GB, lo que corresponde a los pesos en safetensors (denoiser de 1,24B más refiner y codificador congelados).
- VRAM estimada para inferencia: no disponible de forma explícita; con pesos en bf16, el denoiser de 1,24B requiere aproximadamente 2,5 GB solo para pesos, a lo que hay que sumar el codificador MoE de 4B (en int8, unos 4 GB) y el decodificador FLUX.2 small, por lo que se estima un mínimo de 8–12 GB en bf16, aunque el autor no publica cifras.
- GPU recomendadas: no disponible; el entrenamiento se realizó en 8 tarjetas domésticas, lo que sugiere que la inferencia cabe en GPU de consumo.
- Compatibilidad con GPU de consumo: probable en tarjetas con 12–16 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090), aunque no confirmado por el autor.
- Opciones de despliegue: diffusers con el pipeline `AuroraIMG2Pipeline` (código personalizado, `custom_code`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a difusión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HomeIMG-1.2B-PL-epoch22 | 1,24B (denoiser) + 72,1M refiner | 255 tokens | 256×256 | Apache 2.0 | Hugging Face (51 descargas) |
| HomeIMG-641M-PL-EN-epoch19 | 641M (denoiser) | No disponible | 256×256 | Apache 2.0 (según repo base) | Hugging Face |
| HomeIMG-641M-epoch15 | 641M (denoiser) | No disponible | 256×256 | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparables con modelos de difusión de propósito general (Stable Diffusion, FLUX.1, SANA) en la información proporcionada, por lo que la comparación se limita a las variantes de la propia familia HomeIMG.

## Limitaciones y advertencias

- Resolución fija de 256×256, insuficiente para producción editorial o impresión.
- Entrenado únicamente con 5,88 millones de imágenes y 22 épocas; la diversidad y calidad quedarán por debajo de modelos de difusión de gran escala.
- Solo soporta polaco e inglés; los prompts en otros idiomas probablemente degraden la calidad.
- Ventana de prompt de 255 tokens, que limita descripciones muy largas.
- El autor no publica evaluación de sesgos; al entrenar con un dataset filtrado (FLUX-Reason-6M) es probable que herede sesgos de representación de ese corpus.
- Riesgo de alucinación visual: el modelo puede generar texto ilegible o anatomías incorrectas en escenas complejas, como es habitual en difusión a baja resolución.
- El 0,3% de las traducciones al polaco se marcaron como defectuosas y se sustituyeron por el original inglés, lo que puede introducir inconsistencias menores en el condicionamiento bilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; es un proyecto personal con 51 descargas.
- Requiere código personalizado (`custom_code` y `AuroraIMG2Pipeline`); no es un pipeline estándar de diffusers, lo que puede complicar la integración en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cpral/HomeIMG-1.2B-PL-epoch22
- Modelo base (predecesor): https://huggingface.co/cpral/HomeIMG-641M-PL-EN-epoch19
- Codificador de texto Poziomka-Baza: https://huggingface.co/cpral/Poziomka-Baza-2026-09-05
- Dataset de latentes: https://huggingface.co/datasets/QLNI/FLUX-Reason-6M-flux2-latents
- Dataset de captions en polaco: https://huggingface.co/datasets/cpral/FLUX-Reason-6M-captions-pl
- Paper SANA 1.5 (técnica de ampliación): https://arxiv.org/abs/2501.18427
- Paper FD-DINOv2 (Stein et al. 2023): https://arxiv.org/abs/2306.04675
- Paper referenciado en los tags (arxiv:2608.20818): https://arxiv.org/abs/2608.20818
