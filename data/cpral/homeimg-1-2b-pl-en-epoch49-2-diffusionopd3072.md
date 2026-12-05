# cpral/HomeIMG-1.2B-PL-EN-epoch49.2-DiffusionOPD3072

## Resumen

HomeIMG-1.2B-PL-EN-epoch49.2-DiffusionOPD3072 es un modelo de generación de imágenes texto-a-imagen desarrollado por el usuario independiente cpral, especializado en prompts en polaco e inglés. Se construye sobre FLUX.2 [klein] base 4B de Black Forest Labs, que actúa como profesor en un proceso de destilación on-policy, y combina un denoiser DiT de 1,24B parámetros con un refiner de texto de 72,1M y el codificador congelado Poziomka-Baza-2026-09-05. El resultado es un generador mucho más pequeño que su profesor que mantiene una calidad competitiva en su dominio idiomático.

La relevancia del modelo reside en su enfoque de entrenamiento: la destilación on-policy con distribución de ruido sobre una rejilla de 16 pasos de Euler y time shift 6, donde el alumno genera trayectorias que el profesor (FLUX.2 klein 4B en int8 con CFG 4) evalúa para proporcionar velocidades objetivo. Esto permite reducir el coste de inferencia frente a un modelo de 4B manteniendo el control fino sobre el proceso de difusión.

El modelo está pensado para despliegue en dispositivos con recursos limitados, incluyendo una aplicación Android (Nightmare Mobile) publicada por el propio autor. La licencia Apache-2.0 del denoiser y el refiner facilita su uso comercial, aunque el componente Poziomka arrastra su propia licencia openmdw-1.1.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con flow matching / rectified flow; denoiser + refiner de texto + codificador congelado |
| Parámetros totales | 1.246.802.432 (denoiser 1,24B + refiner 72,1M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; sin contexto textual medido en la información) |
| Tipos de cuantización | el profesor se usó en int8; no se detallan cuantizaciones publicadas del alumno |
| Idiomas soportados | pl, en |
| Licencia | Apache-2.0 (denoiser, refiner y código); Poziomka bajo openmdw-1.1; profesor y VAE FLUX.2 bajo Apache-2.0 |
| Formato de pesos | safetensors (librería diffusers, pipeline personalizado AuroraIMG2Pipeline) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de difusión con transformer (DiT) y formulación de flow matching / rectified flow. El sistema se compone de tres piezas: un denoiser DiT de 1,24B parámetros, un refiner de texto de 72,1M y un codificador de texto congelado (Poziomka-Baza-2026-09-05). El pipeline se expone como `AuroraIMG2Pipeline` dentro de diffusers, lo que requiere `trust_remote_code=True`.

El entrenamiento parte del checkpoint epoch49.2 y aplica destilación on-policy. El alumno genera trayectorias a 1024×1024 sobre una rejilla de 16 pasos de Euler con time shift 6; de cada trayectoria se muestrean cuatro índices distintos sin reemplazo (probabilidad 4/16 por índice), con desplazamiento aleatorio en los puntos internos de la rejilla. El profesor FLUX.2 klein base 4B, en int8 y con CFG 4, proporciona la velocidad objetivo en esos estados. Se emplea un esquema de reuse 12: con lotes de 50 trayectorias se generan 200 pares estado-objetivo por grupo, una actualización sobre estados frescos y 11 repeticiones, lo que en 3072 pasos equivale a 256 grupos y 51.200 pares. Los pesos de la pérdida en la reproducción dependen del error de la actualización anterior y se normalizan para conservar la suma de pesos en cada uno de los cuatro intervalos del tiempo físico t. El autor señala que la comparación con reuse 1 queda pendiente para aislar su efecto en la calidad.

## Capacidades

- Generación de imágenes texto-a-imagen a resolución 1024×1024.
- Soporte bilingüe de prompts en polaco e inglés.
- Control del proceso de muestreo mediante `num_inference_steps`, `guidance_scale` (CFG) y `time_shift`.
- Generación determinista mediante semilla (`torch.Generator`).
- Integración en diffusers a través de pipeline personalizado (`AuroraIMG2Pipeline`).
- Despliegue en Android mediante la aplicación Nightmare Mobile para HomeIMG.
- No se documentan capacidades de edición de imagen, inpainting, visión o audio.
- No se documenta soporte de tool calling ni de razonamiento multi-paso (no aplica a un modelo de imagen).

## Casos de uso

- Generación de ilustraciones para aplicaciones móviles: el tamaño de 1,24B y su despliegue documentado en Android (Nightmare Mobile) lo hacen adecuado para generar imágenes en el propio dispositivo o en servidores de gama baja, con prompts en polaco o inglés.
- Creación de contenido para mercados polacos: al estar entrenado con captions traducidos al polaco (`cpral/FLUX-Reason-6M-captions-pl`), permite escribir prompts nativos en polaco sin pasar por el inglés, útil para medios, e-commerce y publicidad locales.
- Prototipado rápido de conceptos visuales: con 50 pasos, CFG 3 y time shift 6 como configuración de referencia, sirve para iterar sobre ideas de diseño con semillas fijas y resultados reproducibles.
- Generación por lotes en pipelines de contenido: el pipeline de diffusers permite integrarlo en scripts de producción para generar variaciones sistemáticas (por ejemplo, 22 prompts × 4 semillas como en el Test22 del autor).
- Investigación en destilación de modelos de difusión: el esquema on-policy con reuse 12 y la distribución de ruido documentada lo convierten en un caso de estudio reproducible para experimentos de compresión de modelos texto-a-imagen.
- Educación y demostraciones: su licencia Apache-2.0 y su tamaño contenido facilitan su uso en talleres y entornos docentes donde no se dispone de GPUs de gran capacidad.
- Aplicaciones de bajo presupuesto computacional: al sustituir a un profesor de 4B, reduce los requisitos de VRAM y el coste por imagen en servicios con muchas peticiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente un conjunto cualitativo de ejemplos (Test22: 22 prompts en polaco × 4 semillas, 1024×1024, 50 pasos, CFG 3, time shift 6) y una rejilla de 36 imágenes en polaco a 1024 px con CFG 3, sin métricas cuantitativas como FID, CLIP score o comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 1,24B parámetros en el denoiser y un refiner de 72,1M, la inferencia en fp16 requiere del orden de pocos GB, aunque el pipeline completo (VAE, codificador de texto) eleva la cifra. El dato exacto no está publicado.
- GPU recomendadas: no disponibles en la información; el despliegue documentado incluye Android, lo que sugiere viabilidad en hardware de gama baja.
- GPU de consumo: probablemente viable en GPUs consumer modernas por el tamaño del denoiser, pero no se confirma en la información.
- Opciones de despliegue: diffusers con `DiffusionPipeline.from_pretrained(..., custom_pipeline=REPO, trust_remote_code=True)`; aplicación Android Nightmare Mobile. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HomeIMG-1.2B-PL-EN-DiffusionOPD3072 | 1,24B (denoiser) + 72,1M (refiner) | 1024×1024 | pl, en | Apache-2.0 (Poziomka openmdw-1.1) | Hugging Face, diffusers, Android |
| FLUX.2 [klein] base 4B (profesor) | 4B | no disponible en la información | no disponible en la información | Apache-2.0 | Hugging Face |
| cpral/HomeIMG-1.2B-PL-EN-epoch49.2 (checkpoint previo) | 1,24B | 1024×1024 | pl, en | Apache-2.0 | Hugging Face |

La comparación cuantitativa de rendimiento con alternativas no está disponible en la información proporcionada; únicamente se puede constatar la relación profesor-alumno con FLUX.2 klein 4B y la evolución respecto al checkpoint epoch49.2.

## Limitaciones y advertencias

- El conjunto de entrenamiento es sintético y los captions en polaco son traducciones automáticas, por lo que pueden propagar errores y sesgos.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir detalles incoherentes, anatomías incorrectas o texto ilegible en las imágenes.
- Cobertura idiomática limitada a polaco e inglés; no se documenta soporte de otros idiomas.
- Requiere `trust_remote_code=True` y un pipeline personalizado, lo que implica ejecutar código del autor y revisar su procedencia antes de usarlo en producción.
- La licencia Apache-2.0 cubre denoiser, refiner y código, pero el componente Poziomka-Baza-2026-09-05 está bajo openmdw-1.1, con condiciones propias que deben verificarse para uso comercial.
- El autor reconoce que el efecto del esquema reuse 12 sobre la calidad no se ha aislado experimentalmente (falta la comparación con reuse 1).
- No se han publicado métricas cuantitativas de calidad ni comparaciones con otros modelos, lo que dificulta evaluar su rendimiento real frente a alternativas.
- El modelo está orientado a resolución 1024×1024 y a la configuración de muestreo documentada (50 pasos, CFG 3, time shift 6); otros ajustes no están validados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch49.2-DiffusionOPD3072
- Modelo base (profesor): https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Checkpoint previo: https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch49.2
- Codificador Poziomka: https://huggingface.co/cpral/Poziomka-Baza-2026-09-05
- Dataset de captions en polaco: https://huggingface.co/datasets/cpral/FLUX-Reason-6M-captions-pl
- Dataset original: https://huggingface.co/datasets/LucasFang/FLUX-Reason-6M
- Aplicación Android Nightmare Mobile para HomeIMG: https://github.com/adamo1139/nightmare-mobile-HomeIMG/releases
- Licencia openmdw-1.1: https://huggingface.co/cpral/Poziomka-Baza-2026-09-05
