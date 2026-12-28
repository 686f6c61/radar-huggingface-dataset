# brocasong-ui/h3-v3-10eros-pika6-5090-cache

## Resumen

`brocasong-ui/h3-v3-10eros-pika6-5090-cache` es un repositorio de Hugging Face que no contiene un modelo entrenado por su autor, sino una caché de ejecución (runtime cache) de 73,8 GB que reúne seis pesos públicos sin modificar de terceros. Su propósito es acelerar el arranque de flujos de trabajo de generación de vídeo y audio con la familia H3 Singularity V3 combinada con el refinamiento 10Eros-Max Ref2VA, en cuatro variantes: Raw de 20 pasos, TurboFusion cocido a 8 pasos, Pika de 8 pasos y Pika original de 6 pasos.

El repositorio está orientado a despliegue en GPU de consumo, concretamente la RTX 5090 que aparece en el nombre del repo, mediante pesos cuantizados a int8 con transformación convrot: un codificador de texto Qwen3-VL de 32B, dos VAE (vídeo y audio), un LoRA de Pika en bf16 y dos checkpoints de difusión podados. El script `bootstrap_four_tier.py` enlaza estos pesos enlaces simbólicos al arrancar el worker sin descargar nada.

Su relevancia es de tipo práctico para investigadores e ingenieros que replican pipelines de difusión multimodal: agrupa ficheros dispersos en varios repos, con hashes SHA256 verificables, y evita descargas repetidas. No es un modelo publicable ni evaluable por benchmarks: los derechos, licencias y términos de uso pertenecen a los autores originales de cada peso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible para el conjunto; los componentes son un codificador de texto basado en Qwen3-VL (32B), dos VAE (vídeo y audio) y checkpoints de difusión para generación de vídeo con referencia (ref2va) |
| Parámetros totales | No disponible (el codificador de texto se etiqueta como 32B; el resto de componentes no declara tamaño) |
| Parámetros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 con convrot (codificador de texto, VAE de vídeo y checkpoints de difusión); fp32 (VAE de audio); bf16 (LoRA de Pika) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (el autor indica que los autores originales conservan sus derechos y remite a los repositorios enlazados) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no documenta entrenamiento propio. Agrupa seis artefactos de terceros: `qwen3vl_32b_h3_ultra_uncensored_heretic_int8_convrot.safetensors` como codificador de texto (Qwen3-VL de 32B, etiquetado como "ultra uncensored heretic" y cuantizado a int8 con convrot), `minimax_h3_video_vae_int8_convrot.safetensors` y `minimax_h3_audio_vae_fp32.safetensors` como VAE de vídeo y audio, `pika_h3_flex_ref2va_comfy_bf16.safetensors` como LoRA en bf16 y dos checkpoints de difusión podados y cuantizados a int8: la variante Raw y la variante TurboFusion8s, ambas de la familia Minimax-H3 Singularity V3 × 10ErosMax Ref2VA.

La única indicación técnica de uso es que el checkpoint TurboFusion8s cocido se emplea sin LoRA de Pika adicional, según la model card del modelo original. No se aportan datos sobre número de tokens de entrenamiento, composición del dataset, métodos de alineación (RLHF, DPO) ni innovaciones de inferencia más allá de la propia propuesta de pasos reducidos de TurboFusion y Pika (20, 8, 8 y 6 pasos según la variante). Tampoco se describe la arquitectura interna de los checkpoints de difusión.

## Capacidades

- Generación de vídeo condicionada por referencia (ref2va) mediante los checkpoints de difusión H3 Singularity V3 × 10Eros-Max.
- Generación o sincronización de audio asociada al pipeline, gracias al VAE de audio incluido en fp32.
- Inferencia en cuatro configuraciones de pasos: Raw 20 pasos, TurboFusion 8 pasos, Pika 8 pasos y Pika original 6 pasos.
- Codificación de prompts de texto e imagen mediante el codificador Qwen3-VL de 32B (capacidad multimodal texto-imagen del componente).
- Carga offline mediante enlaces simbólicos con `bootstrap_four_tier.py`, sin descargas en el arranque del worker.
- Verificación de integridad de cada peso mediante SHA256 publicado.
- No se documentan tool calling, function calling, razonamiento multi-paso, agentes ni modo de pensamiento.

## Casos de uso

- Evaluación comparativa de pipelines de vídeo: permite ejecutar en la misma máquina las cuatro variantes (Raw 20 pasos, TurboFusion 8, Pika 8 y Pika 6) con los mismos pesos de codificador y VAE, de modo que cualquier diferencia de calidad o latencia se atribuya solo al checkpoint de difusión.
- Despliegue en estación de trabajo con RTX 5090: la caché está pensada para un worker que arranca sin red; útil en entornos aislados o con cuota de descarga limitada.
- Reproducibilidad de experimentos: los SHA256 de los seis ficheros permiten fijar exactamente las versiones de codificador, VAE, LoRA y checkpoints usadas en una ejecución concreta.
- Generación de vídeo con referencia de personaje o estilo: el LoRA `pika_h3_flex_ref2va_comfy_bf16` y los checkpoints ref2va están orientados a condicionar la salida por una referencia visual, escenario típico de prototipado de contenido.
- Integración en ComfyUI u orquestadores similares: los nombres y formatos (safetensors, convención `comfy` en el LoRA) apuntan a su carga directa en grafo de nodos, lo que facilita montar un pipeline de vídeo más audio.
- Auditoría de licencias en producción: al separar los seis pesos con enlaces a sus repositorios de origen, un equipo legal puede revisar término a término antes de un uso comercial, en lugar de heredar una licencia agregada inexistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; el repo ocupa 73,8 GB en disco y el nombre del repositorio apunta a una RTX 5090, pero no se publica un desglose de VRAM por componente ni por fase de inferencia.
- Componentes cuantizados a int8 (codificador Qwen3-VL 32B, VAE de vídeo, checkpoints de difusión) y VAE de audio en fp32: el VAE de audio en fp32 y el LoRA en bf16 son los artefactos de mayor precisión y, por tanto, los que más pesan por parámetro.
- GPU recomendadas: no disponible. El único indicio es el sufijo `5090` del identificador del repositorio, que sugiere una GPU de consumo de gama alta con 32 GB de VRAM.
- ¿Cabe en GPU de consumo? No disponible con certeza; el tamaño total de 73,8 GB excede la VRAM de cualquier GPU de consumo, por lo que el pipeline requiere carga por fases o descarga a memoria del sistema.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; la model card menciona un script propio `bootstrap_four_tier.py` que enlaza los pesos al arrancar el worker y referencias a convenciones de ComfyUI en el LoRA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no identifica modelos comparables ni publica métricas que permitan contrastarlo con alternativas de la misma categoría.

## Limitaciones y advertencias

- Este repositorio no es un modelo entrenado por su autor: es una caché de pesos de terceros. Cualquier evaluación de calidad debe remitirse a los repositorios originales enlazados.
- Licencia no disponible en el repositorio. El autor declara explícitamente que los autores originales conservan sus derechos y remite a sus términos; no hay autorización de uso comercial derivada de este repo.
- El codificador de texto se etiqueta como "ultra uncensored heretic", lo que sugiere que se han eliminado o debilitado mecanismos de rechazo; esto implica riesgo elevado de generar contenido inapropiado y responsabilidad legal para quien lo despliegue.
- Ausencia de idiomas declarados y de pipeline: no hay garantía documentada de cobertura multilingüe ni de compatibilidad con la librería de inferencia estándar.
- Los checkpoints de difusión están podados y cuantizados a int8, lo que introduce pérdida de precisión frente a los pesos originales; no se documenta el impacto sobre la calidad de salida.
- Riesgo de alucinación y de artefactos visuales o de audio: no se aportan métricas de fidelidad ni evaluaciones humanas.
- El sufijo `cache` y el script de enlaces simbólicos indican dependencia de rutas locales concretas; mover el repositorio sin reejecutar el bootstrap puede romper el pipeline.
- Fecha de creación muy reciente (22 de diciembre de 2026), cero descargas y cero likes: no hay evidencia comunitaria de funcionamiento ni de estabilidad.
- Al ser un agregado de seis ficheros con hashes, cualquier cambio en los repositorios de origen no se refleja automáticamente; conviene fijar los hashes publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/brocasong-ui/h3-v3-10eros-pika6-5090-cache
- Caché de origen de codificador, VAE y LoRA: https://huggingface.co/brocasong-ui/cobijada-hybrid-int8-worker-cache
- Repositorio de los checkpoints de difusión: https://huggingface.co/OliviaRossi/Minimax-H3-SingularityV3-x-10ErosMax-Ref2VA
- Codificador de texto (safetensors): https://huggingface.co/brocasong-ui/cobijada-hybrid-int8-worker-cache/blob/d4b03ddda0baa741f7d46165539e06ab5983f69b/text_encoders/qwen3vl_32b_h3_ultra_uncensored_heretic_int8_convrot.safetensors
- VAE de vídeo (safetensors): https://huggingface.co/brocasong-ui/cobijada-hybrid-int8-worker-cache/blob/d4b03ddda0baa741f7d46165539e06ab5983f69b/vae/minimax_h3_video_vae_int8_convrot.safetensors
- VAE de audio (safetensors): https://huggingface.co/brocasong-ui/cobijada-hybrid-int8-worker-cache/blob/d4b03ddda0baa741f7d46165539e06ab5983f69b/vae/minimax_h3_audio_vae_fp32.safetensors
- LoRA de Pika (safetensors): https://huggingface.co/brocasong-ui/cobijada-hybrid-int8-worker-cache/blob/d4b03ddda0baa741f7d46165539e06ab5983f69b/loras/pika_h3_flex_ref2va_comfy_bf16.safetensors
- Checkpoint Raw (safetensors): https://huggingface.co/OliviaRossi/Minimax-H3-SingularityV3-x-10ErosMax-Ref2VA/blob/b1ffe8934a645a78b09271f6082681fd0544c2c7/Minimax-h3_SingularityV3_x_10ErosMaxRaw_ref2va_pruned_int8_convrot.safetensors
- Checkpoint TurboFusion8s (safetensors): https://huggingface.co/OliviaRossi/Minimax-H3-SingularityV3-x-10ErosMax-Ref2VA/blob/b1ffe8934a645a78b09271f6082681fd0544c2c7/Minimax-h3_SingularityV3_x_10ErosMaxRaw_ref2va_TurboFusion8s_pruned_int8_convrot.safetensors
