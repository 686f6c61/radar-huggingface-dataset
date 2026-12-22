# aretaic/SFX-Forge-78M-DiT

## Resumen

SFX-Forge-78M-DiT es un modelo de difusion (Diffusion Transformer, DiT) de 77,55 millones de parametros para generacion de efectos de sonido y foley a partir de texto, desarrollado por el usuario aretaic. Convierte descripciones en prosa (por ejemplo, "sharp metallic sword clash ringing out") en clips de audio de 0,1 a 4,0 segundos a 24 kHz, orientado especificamente al sector de videojuegos y produccion de efectos sonoros.

El modelo se entrena desde cero sobre un corpus 100 % permisivo (CC0 y sintesis procedimental DSP) y utiliza un esquema de Rectified Flow sobre espectrogramas mel logaritmicos de 100 bandas, con un backbone de texto congelado (FLAN-T5-base) y un vocoder congelado (BigVGAN v2 a 24 kHz). Su relevancia radica en que demuestra que un modelo de generacion de audio competitivo en su nicho puede entrenarse integramente en una unica GPU integrada AMD Radeon 8060S (Strix Halo) con ROCm, y publicarse con licencia MIT sin restricciones de uso comercial.

La arquitectura es un DiT 1D de 20 capas con `d_model=512`, 8 cabezas, SwiGLU, RMSNorm + QK-Norm, RoPE 1D y atencion cruzada sobre 10 capas, con condicionamiento de texto por doble via (vector medio-pooled de 768 dimensiones via AdaLN-Zero y 48 tokens contextuales via cross-attention). El repo ocupa 0,2 GB y los pesos estan en safetensors BF16 (155,1 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) 1D, 20 capas, `d_model=512`, 8 cabezas, SwiGLU (`d_ff=1344`), RMSNorm + QK-Norm, RoPE 1D, AdaLN-Zero compartido + 10 capas de cross-attention |
| Parametros totales | 77.548.612 (77,55 M, pesos EMA en BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio); condicionamiento de texto con 48 tokens contextuales de FLAN-T5-base; duraciones de audio de 0,1 a 4,0 s en 4 buckets estaticos (`T ∈ {48, 96, 188, 376}`) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | MIT (pesos, codigo y corpus de entrenamiento 100 % permisivo / CC0) |
| Formato de pesos | safetensors (BF16, 155,1 MB) |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer 1D que opera sobre espectrogramas mel logaritmicos naturales de 100 bandas a 24 kHz (`hop=256`, `n_fft=1024`). El objetivo de entrenamiento es Rectified Flow (`x_t = (1-t)x_0 + t·eps`, con velocidad objetivo `eps - x_0` y muestreo de timesteps 80/20 logit-normal/uniforme). La duracion se controla mediante 4 buckets estaticos (`T ∈ {48, 96, 188, 376}`, equivalentes a 0,5 s hasta 4,0 s) mas tiempo relativo por frame y una mascara suave de duracion.

El condicionamiento de texto usa `google/flan-t5-base` congelado (Apache-2.0) en doble via: un vector de 768 dimensiones con mean-pooling sin EOS y normalizado por RMS que alimenta AdaLN-Zero, y 48 tokens contextuales de 768 dimensiones que alimentan las capas de cross-attention. La salida del DiT se convierte a audio mediante el vocoder congelado `nvidia/bigvgan_v2_24khz_100band_256x` (MIT), seleccionado tras una evaluacion Gate-0 de reconstruccion de SFX (48/48 superados con 0,37 dB de error mediano en el ataque; Vocos-24kHz fallo 37/48 por su sesgo hacia voz).

El corpus de entrenamiento consta de 83.820 clips 100 % CC0 (foley real, efectos, instrumentos de 7 fuentes abiertas mas sintesis DSP procedimental determinista) con captions normalizados en prosa. El entrenamiento se realizo en una AMD Radeon 8060S (ROCm): base v3 con 40.000 pasos (6 h 20 min) y warm-start v4 con 30.000 pasos (4 h 06 min), con captions limpiados en prosa, pesos de fuentes rebalanceados y balance 50/50 de pitch en los laseres.

## Capacidades

- Generacion de efectos de sonido a partir de texto en ingles, con duraciones variables de 0,1 a 4,0 segundos a 24 kHz.
- Categorias cubiertas segun la evaluacion del autor: retro/arcade, combate/ciencia ficcion, foley, magia, efectos largos (3-4 s), bateria, instrumentos, cinematico y UI/haptics.
- Control de duracion mediante buckets estaticos y mascara de duracion.
- Generacion de multiples tomas por prompt (`--takes N` en el script de ejemplo).
- Inferencia solo-texto (text-only) con muestreo ODE de Heun a 24 pasos, `cfg=3.0` y `cfg_rescale=0.6` como configuracion recomendada.
- No dispone de tool calling, modo thinking, vision ni audio de entrada: es un modelo text-to-audio puro.

## Casos de uso

- Diseno de efectos para videojuegos indie: generar SFX de retro/arcade, combate o UI a partir de prompts en prosa, con control de duracion entre 0,1 y 4,0 s, lo que permite iterar rapido sin banco de sonidos licenciado.
- Prototipado de foley para cine y animacion: producir clips de foley (cristales rotos, impactos, roces) en 1-2 s para maquetas de montaje antes de grabar foley real.
- Generacion de efectos de interfaz y haptics: prompts como "delicate high glassy interface tick" con duraciones cortas (0,18 s) para feedback de UI en apps y dispositivos.
- Librerias de sonido con licencia limpia: al estar entrenado sobre corpus CC0 y publicarse bajo MIT, los clips generados se integran en productos comerciales sin riesgo de licencias de terceros.
- Aumento de datos para entrenamiento de clasificadores de audio: generar variantes de efectos con distintos prompts y duraciones para ampliar datasets de SFX.
- Educacion y demostracion de modelos generativos de audio: el repo es pequeno (0,2 GB) y el codigo de muestreo es autocontenido, lo que facilita su uso en talleres y pruebas en hardware modesto.
- Integracion en pipelines de CI/CD de audio: el script CLI (`sample.py`) permite generar assets de forma reproducible con `--takes` y duraciones fijas para builds de juegos.

## Benchmarks y rendimiento

Evaluacion del autor con `laion/clap-htsat-unfused` sobre 48 prompts congelados x 4 tomas con semilla fija (192 WAV, inferencia solo-texto, ODE Heun de 24 pasos):

| Suite / metrica | v1 (23,6 M, 2 s) | v2 (62,6 M, 4 s) | v3 (77,5 M, T5) | v4 canonico (`cfg=2.0`) | v4 producto (`cfg=3.0, φ=0.6`) |
|---|---:|---:|---:|---:|---:|
| Media de coseno (48 prompts) | no disponible | 0,3488 | 0,3456 | 0,3555 | 0,3695 (+0,0207 vs v2) |
| R@1 sobre 48 vias | no disponible | 30,7 % | 40,1 % | 40,6 % | 44,8 % (+14,1 pp vs v2) |
| R@3 sobre 48 vias | no disponible | 65,6 % | 62,0 % | 64,6 % | 70,3 % (+4,7 pp vs v2) |
| `1-16` retro/combate/foley (coseno) | 0,3776 | 0,4412 | 0,4496 | 0,4677 | 0,4721 (+0,0945 vs v1) |
| `17-24` foley real (coseno) | no disponible | 0,2541 | 0,1762 | 0,2052 | 0,2289 (+0,0527 vs v3) |
| `25-32` largos 3-4 s (coseno / R@1) | no disponible | 0,3591 / 56,2 % | 0,3587 / 56,2 % | 0,3685 / 50,0 % | 0,3859 / 59,4 % |
| `33-48` bateria/inst./cinematico/UI (coseno / R@1) | no disponible | 0,2985 / 64,1 % | 0,3197 / 65,6 % | 0,3119 / 68,8 % | 0,3291 / 73,4 % |

Segun el autor, la configuracion v4 producto supera a v2 en 11 de 13 categorias y a v3 en 10 de 13. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 77,55 M de parametros en BF16 (155,1 MB) mas el encoder FLAN-T5-base congelado y el vocoder BigVGAN v2, el modelo cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: el autor lo entreno en una AMD Radeon 8060S (Strix Halo iGPU) con ROCm; para inferencia, cualquier GPU con al menos unos pocos GB de VRAM es suficiente, y tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060 o superior) y en iGPUs.
- Opciones de despliegue: el repo proporciona `sample.py` (CLI) y codigo Python con `torch`, `safetensors`, `transformers`, `huggingface_hub`, `soundfile` y `numpy`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de audio).
- Latencia y throughput: no disponibles; el autor indica que el entrenamiento completo de la base v3 (40.000 pasos) tardo 6 h 20 min en una Radeon 8060S.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFX-Forge-78M-DiT (v4) | 77,55 M | 0,1-4,0 s a 24 kHz | CLAP cos 0,3695; R@1 44,8 % (48 prompts, eval del autor) | MIT | Hugging Face |
| v2 (62,6 M, 4 s) del mismo autor | 62,6 M | hasta 4 s | CLAP cos 0,3488; R@1 30,7 % | MIT (segun model card) | no disponible como repo separado |
| v3 (77,5 M, T5) del mismo autor | 77,5 M | hasta 4 s | CLAP cos 0,3456; R@1 40,1 % | MIT (segun model card) | no disponible como repo separado |

No se dispone de datos de otros modelos comparables de text-to-SFX en la informacion proporcionada, por lo que la comparativa se limita a las generaciones previas del mismo autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el corpus es 100 % CC0 y sintesis procedimental, lo que reduce riesgos de derechos de autor pero puede limitar la diversidad acustica frente a datasets mas amplios.
- Riesgo de alucinacion: al ser un modelo generativo de audio, puede producir efectos que no correspondan fielmente al prompt; el autor reporta una media de coseno CLAP de 0,3695 sobre 48 prompts, lo que indica margen de mejora en la fidelidad semantica.
- Limitaciones de contexto o idioma: los prompts de ejemplo estan en ingles y no se documenta soporte multilingue; la duracion maxima es de 4,0 s y la minima de 0,1 s.
- Restricciones de licencia: licencia MIT, por lo que el uso comercial esta permitido; el backbone de texto (FLAN-T5-base, Apache-2.0) y el vocoder (BigVGAN v2, MIT) imponen sus propias condiciones de atribucion.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026, por lo que no hay validacion externa; la evaluacion de rendimiento es del propio autor con 48 prompts, lo que constituye una muestra pequena; no se documentan cuantizaciones ni integraciones con servidores de inferencia estandar; el repo no incluye informacion sobre latencia en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/aretaic/SFX-Forge-78M-DiT
- Encoder de texto: https://huggingface.co/google/flan-t5-base
- Vocoder: https://huggingface.co/nvidia/bigvgan_v2_24khz_100band_256x
- Modelo de evaluacion CLAP: `laion/clap-htsat-unfused` (referenciado en la model card; no se proporciona URL)
