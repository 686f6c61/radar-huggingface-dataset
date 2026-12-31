# Alissonerdx/MAGI-2-ComfyUI

## Resumen

MAGI-2 for ComfyUI es un conjunto de pesos cuantizados del modelo de generación de vídeo con audio MAGI-2 de sand.ai (482B parámetros), adaptados por el usuario Alissonerdx para ejecutarse en ComfyUI sobre GPUs domésticas. El modelo original es un modelo MoE de texto-a-vídeo que genera simultáneamente pista visual y sonora, y esta reedición lo redistribuye en formatos de cuantización agresivos (QTIP 2-bit, QTIP-1.5-Mix, EntroPack, W4A8 y Ternary) con el objetivo de reducir los requisitos de VRAM hasta permitir su uso en tarjetas de 12 GB o más.

La relevancia de esta publicación radica en que traslada un modelo de vídeo-audio de 482B —habitualmente inaccesible fuera de clusters de datacenter— a un flujo de trabajo local en ComfyUI, con workflows de texto-a-vídeo listos para usar, ajustes de sampler específicos (UniPC2 con scheduler `magi2_shifted`) que permiten generar vídeo con audio en 8 pasos sin LoRA de destilación, y un mecanismo experimental llamado Experts Profiles que modula la activación de los expertos del MoE para cambiar el estilo sin entrenar LoRA.

No se dispone de información sobre capacidades multilingües ni sobre benchmarks publicados en el material proporcionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) de difusión para texto-a-vídeo con audio; detalles internos no disponibles |
| Parametros totales | 482B (modelo base sand-ai/MAGI-2) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de generación, no de contexto textual) |
| Tipos de cuantizacion | QTIP 2-bit (128 GiB), QTIP-1.5-Mix (105 GiB), Ternary / latentflow-ternary (115 GiB), EntroPack (incl. 1.7b, 3.4b), W4A8 (256 GiB) |
| Idiomas soportados | no disponibles (no se documentan en la informacion proporcionada) |
| Licencia | magi-community-license (etiqueta `license: other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es sand-ai/MAGI-2, un modelo de 482B parámetros con arquitectura MoE orientado a generación conjunta de vídeo y audio (pipeline `text-to-video`). La model card de esta reedición no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; lo único que indica es que el DMD2 LoRA de destilación es opcional y que el modelo funciona en 8 pasos sin él usando los ajustes recomendados.

La innovación técnica destacable en esta reedición reside en el stack de cuantización y el pipeline de inferencia en ComfyUI: QTIP, EntroPack, Ternary y W4A8 reducen la huella de memoria de un modelo de 482B; el sampler implementa UniPC de segundo orden con BH2 y schedule LogSNR (referencia arXiv:2302.04867), con un scheduler específico `magi2_shifted` que separa `video_shift` y `audio_shift`. Además se incluyen los Experts Profiles (archivos de ~38 MB que ajustan la intensidad de los expertos por estilo sin LoRA, compatibles con EntroPack, QTIP y W4A8) y una caché experimental mHC que reduce el tiempo de muestreo en un 12,6 % en una prueba a 720p.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con resolución ejemplo de 1280×720 y pista de audio integrada.
- Generación de audio conjunta con el vídeo (audio-video).
- Control de estilo mediante Experts Profiles (`anime`, `realism`) y creación de perfiles propios mediante calibración, con archivos de ~38 MB.
- Decodificación especulativa o aceleración opcional mediante DMD2 LoRA de destilación (en entrenamiento según la model card).
- Modo de baja VRAM: pensado para GPUs NVIDIA de 12 GB o más.
- Integración con ComfyUI mediante nodos propios (versión mínima 0.2.18; 0.2.20 para QTIP y W4A8).
- Soportes de refiner adicionales (`magi2_refiner`).
- Tool calling, agentes y capacidades multilingües: no documentados en la información disponible.

## Casos de uso

- Vídeo generativo local en estaciones de trabajo con RTX 4090 o 5090: la versión QTIP 2-bit (128 GiB en disco) permite ejecutar MAGI-2 en una GPU de 24 GB con 64 GB de RAM o más, sin depender de servicios en la nube.
- Prototipado creativo en ComfyUI: los nodos y workflows `t2v_clean.json` permiten a artistas generar clips con sonido en 8 pasos usando `unipc2_bh2_logsnr` y `magi2_shifted`, sin tocar el modelo ni reentrenar.
- Control de estilo sin entrenamiento: aplicar Experts Profiles (`anime`, `realism`) como archivos de 38 MB para orientar el estilo visual del vídeo sin necesidad de LoRA ni embeddings, reutilizando el mismo fichero en EntroPack, QTIP y W4A8.
- Estudio de estilos propios: mediante el workflow `create_experts_profile` se calibra un estilo propio (por ejemplo, ~23 minutos en RTX 5090 con EntroPack 3.4b) y después se aplica cada vez con un único archivo, lo que resulta útil para pipelines de marca o series con estética fija.
- Investigación sobre cuantización extrema de modelos masivos: el repo sirve como banco de pruebas para comparar QTIP 2-bit frente a Ternary (115 GiB) en una misma tarea de vídeo con audio, midiendo memoria y calidad subjetiva.
- Demo de vídeo con audio para prototipos de videoclips o doblaje experimental: el pipeline produce simultáneamente las dos pistas a 12,5 fps y 25 frames por ejecución, apropiado para validaciones creativas rápidas antes de renderizar más metraje.
- Evaluación de aceleración: la caché mHC experimental permite comparar tiempo de muestreo con un ahorro reportado del 12,6 % en una prueba a 720p, útil para optimizar entornos de distribución local (por ejemplo, farms pequeñas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta referencias cualitativas (calidad observable a 6 pasos en RTX 5090; un test de 8 pasos a 1280×720, 25 frames, 12,5 fps, seed 42) sin métricas cuantitativas comparativas.

## Requisitos de hardware

- GPU mínima recomendada: NVIDIA de 12 GB de VRAM o más, según la propia model card.
- VRAM por cuantización: el tamaño en disco se documenta en la model card (QTIP 2-bit 128 GiB, QTIP-1.5-Mix 105 GiB, Ternary 115 GiB, W4A8 256 GiB); la VRAM exacta de inferencia no se indica, pero la configuración está pensada para GPUs de 12–24 GB con consumo de RAM y carga bajo demanda.
- RAM del sistema: 64 GB o más para RTX 4090/5090 (QTIP 2-bit); 32–48 GB para QTIP-1.5-Mix; 256 GB con SSD rápido para W4A8 sobre RTX 5090.
- Repo de 4333,5 GB en disco para el conjunto completo; cada variante descargada ocupa entre 105 y 256 GiB en disco.
- Despliegue: exclusivamente en ComfyUI mediante nodos propios (MAGI-2-ComfyUI, versión ≥ 0.2.18; 0.2.20 para QTIP y W4A8). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput observados: 8 pasos sin LoRA a 1280×720 y 12,5 fps en RTX 5090 con EntroPack 1.7b; un ahorro del 12,6 % en tiempo de muestreo con la caché mHC experimental; la calibración de Experts Profiles tarda unos 23 minutos en RTX 5090 con EntroPack 3.4b.

## Comparativa con modelos similares

No hay en la información proporcionada una comparativa cuantitativa con modelos alternativos de vídeo con audio. Como referencia directa del propio proyecto se puede comparar el modelo base frente a las variantes cuantizadas:

| Modelo / variante | Parámetros | Cuantización | Tamaño en disco | VRAM objetivo | Licencia |
|---|---|---|---|---|---|
| sand-ai/MAGI-2 | 482B | sin cuantizar | no disponible | datacenter | no disponible en la información |
| MAGI-2-ComfyUI QTIP 2-bit | 482B | QTIP 2-bit | 128 GiB | 4090/5090 con ≥64 GB RAM | magi-community-license |
| MAGI-2-ComfyUI QTIP-1.5-Mix | 482B | QTIP 1.5-bit mixto | 105 GiB | GPU 12–16 GB / RAM 32–48 GB | magi-community-license |
| MAGI-2-ComfyUI Ternary | 482B | Ternary (latentflow) | 115 GiB | equipos modestos | magi-community-license |
| MAGI-2-ComfyUI W4A8 | 482B | W4A8 | 256 GiB | RTX 5090 + 256 GB RAM | magi-community-license |

Otros modelos comparables de texto-a-vídeo no se evalúan en la información proporcionada.

## Limitaciones y advertencias

- Licencia `magi-community-license`: es una licencia "other" específica del proyecto; hay que revisar sus términos antes de cualquier uso comercial. La model card no detalla condiciones de explotación.
- Cuantización extrema: las variantes QTIP 1.5-bit y Ternary son descritas como "un poco más suaves" o "versión para PC de baja gama"; la calidad puede degradarse frente al original.
- Problemática conocida del perfil `realism`: con `strength` 1 en todos los pasos puede dañar texturas finas (plumas, roca y nubes difuminadas en el test de 15 s, según el autor). La versión 0.2.21 de los nodos cambia el modo de aplicación del perfil para evitarlo, pero el equipo sigue comparando resultados.
- Con pocos pasos (4 pasos) el schedule LogSNR puede producir ghosting (brazos, piernas y cuerpos dobles o difuminados) en escenas de movimiento rápido; se recomienda usar 8 pasos o cambiar de sampler.
- El DMD2 LoRA de destilación sigue en entrenamiento; los resultados con LoRA pueden cambiar.
- La caché mHC es experimental: puede alterar el movimiento y el detalle fino, incluida la apariencia de nieve en primer plano.
- Los Experts Profiles son experimentales y están probados con EntroPack, QTIP y W4A8, pero no con Ternary.
- El repo ocupa 4,3 TB; se requiere un SSD muy rápido y bastante espacio libre.
- No se documentan sesgos, idiomas soportados ni comportamiento ante prompts sensibles; el autor no publica métricas de alucinación ni de seguridad.
- Riesgo de reproducibilidad: la calidad varía según la escena y la cuantización (afirmación del propio autor).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Repositorio de nodos ComfyUI: https://github.com/alisson-anjos/MAGI-2-ComfyUI
- Workflow texto-a-vídeo: https://github.com/alisson-anjos/MAGI-2-ComfyUI/blob/main/examples/t2v_clean.json
- Workflow Experts Profile: https://github.com/alisson-anjos/MAGI-2-ComfyUI/blob/main/examples/t2v_experts_profile.json
- Workflow Create Experts Profile: https://github.com/alisson-anjos/MAGI-2-ComfyUI/blob/main/examples/create_experts_profile.json
- Guía de Experts Profiles: https://github.com/alisson-anjos/MAGI-2-ComfyUI/blob/main/docs/EXPERTS_PROFILES.md
- Documentación de la caché mHC: https://github.com/alisson-anjos/MAGI-2-ComfyUI/blob/main/MHC_CACHE.md
- LoRAs de destilación (DMD2): https://github.com/alisson-anjos/MAGI-2-ComfyUI/blob/main/DISTILL_LORAS.md
- Refiner: https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI/tree/main/magi2_refiner
- README del refiner: https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI/blob/main/magi2_refiner/README.md
- Perfiles listos (`anime`, `realism`): https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI/tree/main/magi2-profiles
- Papel de referencia de UniPC: https://arxiv.org/abs/2302.04867
- Vídeo de muestra (1280×720, 6 pasos, RTX 5090): https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI/resolve/main/samples/granny_720p_6_steps.mp4
- Vídeo de muestra (Experts Profiles): https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI/resolve/main/samples/experts_profile_strength.mp4
