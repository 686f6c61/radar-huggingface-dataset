# CaiYuanhao/PhyGDPO

## Resumen

PhyGDPO es un conjunto de modelos de generación de vídeo a partir de texto (text-to-video) obtenidos mediante post-entrenamiento con el algoritmo PhyGDPO (Physics-Aware Groupwise Direct Preference Optimization), presentado en ECCV 2026. El objetivo es mejorar la consistencia física de los vídeos generados: trayectorias de objetos, caídas, impactos y movimientos corporales que respeten la gravedad y la inercia. Los checkpoints publicados se construyen sobre Wan2.1-T2V-1.3B y Wan2.1-T2V-14B de Wan-AI, y el repositorio incluye además adaptadores para variantes image-to-video (Wan2.2-Fast-TI2V-14B y LTX2.5-Fast-TI2V-22B).

El autor es CaiYuanhao (repositorio Open-PhyGDPO) y el trabajo cuenta con informe de investigación de Meta AI. La relevancia actual radica en que aborda uno de los fallos más visibles de los generadores de vídeo open source —la violación de leyes físicas— mediante optimización de preferencias por grupos, un enfoque de post-entrenamiento aplicable sobre modelos base ya existentes.

La información disponible no detalla la arquitectura interna de los checkpoints (son adaptadores/post-entrenamiento sobre Wan2.1), ni el número exacto de parámetros por variante más allá de lo que indican los nombres de los modelos base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Basada en los modelos de difusión de vídeo Wan2.1 (T2V) y Wan2.2/LTX2.5 (TI2V) como base; post-entrenamiento con PhyGDPO |
| Parámetros totales | 1.3B (variante Wan2.1-T2V-1.3B) y 14B (variante Wan2.1-T2V-14B); 22B en la variante LTX2.5-Fast-TI2V-22B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (los archivos de LTX2.5-Fast-TI2V-22B se rigen por la LTX-2.x Community License Agreement) |
| Formato de pesos | Safetensors (librería diffusers) |

## Arquitectura y entrenamiento

Los modelos parten de los generadores de vídeo Wan2.1 de Wan-AI (1.3B y 14B) y se someten a un post-entrenamiento con el algoritmo PhyGDPO, que combina optimización directa de preferencias a nivel de grupo con una señal de conciencia física. El repositorio indica que los modelos se han post-entrenado "sobre datasets públicos", pero no especifica el número de tokens, la composición del dataset ni si se emplearon fases adicionales de RLHF o DPO convencionales más allá del propio esquema PhyGDPO.

Además de los checkpoints text-to-video, el repositorio publica adaptadores para generación image-to-video: adaptadores de paso 8 para los expertos de alto y bajo ruido de WAMU v3 (Wan2.2-Fast-TI2V-14B) y un adaptador audio-vídeo de paso 22 para LTX2.5-Fast-TI2V-22B. No se dispone de detalles sobre innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.) en la información proporcionada.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con énfasis en consistencia física.
- Generación image-to-video mediante adaptadores específicos (Wan2.2-Fast-TI2V-14B y LTX2.5-Fast-TI2V-22B).
- Generación audio-vídeo en la variante LTX2.5 (adaptador de paso 22).
- Mejora de plausibilidad física en escenas con movimiento corporal, caídas, impactos y trayectorias de objetos.
- Soporte multilingüe limitado al inglés según los metadatos.
- Tool calling, function calling y agentes: no disponible / no aplica a este tipo de modelo.

## Casos de uso

- Generación de vídeo publicitario con movimiento físicamente plausible: el modelo permite crear clips de producto donde caídas, rebotes o trayectorias de objetos respetan la gravedad, reduciendo el número de retomas necesarias en producción.
- Prototipado rápido en cine y animación: los equipos de previsualización pueden generar planos de acción (saltos, golpes, caídas) con mayor coherencia física usando la variante 14B, acelerando la iteración sobre storyboards.
- Simulación visual educativa: creación de clips que ilustran conceptos de mecánica (pérdulo, proyectiles, caídas) para materiales docentes, aprovechando la mejora en consistencia física.
- Efectos visuales y composición: los adaptadores image-to-video permiten animar imágenes fijas manteniendo coherencia de movimiento, útiles en pipelines de VFX.
- Investigación en generación de vídeo: el repositorio incluye datasets de entrenamiento y benchmark (PhyGDPO y PhyGDPO-Bench), lo que facilita reproducir experimentos y comparar métodos de post-entrenamiento.
- Demostraciones interactivas: la demo online en Hugging Face Spaces permite evaluar la calidad física de los vídeos generados antes de integrar el modelo en un flujo de trabajo.
- Generación de contenido para redes sociales: clips cortos con movimiento realista generados localmente con la variante 1.3B en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card incluye comparaciones cualitativas (GIF) frente a OpenAI Sora 2 y Google Veo 3.1 en escenas de gimnasia, fútbol y acrobacias, pero sin métricas cuantitativas.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende de la variante (1.3B, 14B, 22B) y de la resolución/duración del vídeo.
- GPU recomendadas: no disponible; por tamaño de modelo, las variantes de 14B y 22B requieren GPUs de centro de datos (A100, H100) para inferencia cómoda, mientras que la variante 1.3B es candidata a GPUs de consumo (RTX 4090 y similares) según cuantización.
- Cabe en consumer GPU: probablemente la variante 1.3B; no confirmado en la información.
- Opciones de despliegue: librería diffusers (según metadatos); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusión de vídeo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhyGDPO (Wan2.1-T2V-1.3B) | 1.3B | No disponible | Comparación cualitativa vs Sora 2 y Veo 3.1 | Apache 2.0 | Hugging Face |
| PhyGDPO (Wan2.1-T2V-14B) | 14B | No disponible | Comparación cualitativa vs Sora 2 y Veo 3.1 | Apache 2.0 | Hugging Face |
| Wan2.1-T2V-1.3B / 14B (base) | 1.3B / 14B | No disponible | Base sin post-entrenamiento PhyGDPO | Apache 2.0 | Hugging Face (Wan-AI) |
| LTX2.5-Fast-TI2V-22B (adaptador en este repo) | 22B | No disponible | No disponible | LTX-2.x Community License | Hugging Face |

No se dispone de datos cuantitativos para comparar el rendimiento frente a alternativas como Sora 2 o Veo 3.1, que además son propietarios y no publican pesos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre datasets públicos, hereda los sesgos de esos datos y de los modelos base Wan2.1.
- Riesgo de alucinación: como todo generador de vídeo, puede producir contenido visualmente plausible pero incorrecto; el propio objetivo del modelo (consistencia física) indica que los modelos base tienen fallos físicos residuales.
- Limitaciones de idioma: solo inglés según los metadatos.
- Restricciones de licencia: Apache 2.0 para los checkpoints principales; los archivos de LTX2.5-Fast-TI2V-22B se rigen por la LTX-2.x Community License Agreement (incluye la Sección 4 y el Anexo A, con términos de transferencia y uso en la Sección 3.5), por lo que su uso comercial está sujeto a condiciones adicionales.
- Caveats para producción: el repositorio ocupa 307.4 GB, lo que implica requisitos de almacenamiento considerables; no se especifican requisitos de VRAM ni latencias, por lo que la planificación de infraestructura debe hacerse empíricamente.

## Enlaces

- [Hugging Face: CaiYuanhao/PhyGDPO](https://huggingface.co/CaiYuanhao/PhyGDPO)
- [Paper arXiv:2512.24551](https://arxiv.org/abs/2512.24551)
- [GitHub: Open-PhyGDPO](https://github.com/caiyuanhao1998/Open-PhyGDPO)
- [Página del proyecto](https://caiyuanhao1998.github.io/project/PhyGDPO/)
- [Informe de investigación de Meta AI](https://ai.meta.com/research/publications/phygdpo-physics-aware-groupwise-direct-preference-optimization-for-physically-consistent-text-to-video-generation/)
- [Demo online (Hugging Face Spaces)](https://huggingface.co/spaces/CaiYuanhao/PhyGDPO-Wan)
- [Dataset de entrenamiento](https://huggingface.co/datasets/CaiYuanhao/PhyGDPO)
- [Dataset de benchmark](https://huggingface.co/datasets/CaiYuanhao/PhyGDPO-Bench)
- [Artículo en Zhihu](https://zhuanlan.zhihu.com/p/2060200098131350370)
- [Checkpoints Wan2.2-Fast-TI2V-14B](https://huggingface.co/CaiYuanhao/PhyGDPO/tree/main/Wan2.2-Fast-TI2V-14B_PhyGDPO)
- [Checkpoints LTX2.5-Fast-TI2V-22B](https://huggingface.co/CaiYuanhao/PhyGDPO/tree/main/LTX2.5-Fast-TI2V-22B)
