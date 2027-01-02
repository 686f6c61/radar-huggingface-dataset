# abbuibuibui/EnaIbarada-Lora

## Resumen

EnaIbarada-Lora es un LoRA de personaje no oficial para Ena Ibarada, personaje de la serie *Science Fell in Love, So I Tried to Prove It*, entrenado sobre el modelo base AutismMix Pony (una variante de SDXL orientada a estilos anime y Pony Diffusion). Lo publica el usuario abbuibuibui en Hugging Face bajo la etiqueta de librería diffusers. No es un modelo de lenguaje ni un modelo multimodal general: es un adaptador de difusión que se carga junto a un checkpoint SDXL/Pony para generar ilustraciones del personaje.

El repositorio contiene únicamente la línea de pesos AutismMix Pony, ubicados en la carpeta `autism_pony/`. El archivo recomendado es `ibarada-000006.safetensors` (época E6), con un tamaño de 456 496 988 bytes y SHA-256 `299b8c9b52711d6be9f706462f15fdbac615c72477365d052b1c9e5e2afa1ca2`. El LoRA se entrenó con 57 imágenes fijas, 3 repeticiones, 7 épocas, rango 64 y alpha 32, lo que supone 392 pasos de optimizador.

Es relevante para desarrolladores de pipelines de generación de imágenes que necesiten un personaje concreto con identidad visual consistente (pelo largo lavanda y ojos morados) sobre el ecosistema Pony/SDXL, aunque su alcance es muy acotado y su utilidad depende por completo del checkpoint base empleado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL / AutismMix Pony |
| Parametros totales | no disponible (rango 64, alpha 32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors sin cuantizar) |
| Idiomas soportados | en, zh |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (library_name: diffusers) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 32 aplicado sobre un checkpoint SDXL de la familia Pony, concretamente AutismMix Pony. Las imágenes de muestra se renderizaron sobre AutismMix Confetti. La model card avisa explícitamente de que los archivos no deben cargarse sobre Illustrious ni sobre MOSS, y que los futuros pesos para WAI/Illustrious y MOSS-Image se publicarán más adelante en la raíz y en la carpeta `moss/` respectivamente.

El entrenamiento empleó 57 imágenes fijas con 3 repeticiones, 7 épocas y 392 pasos de optimizador. Las leyendas (captions) están redactadas en prosa en lenguaje natural, no en etiquetas separadas por comas, y no existe un token disparador específico para la ropa: el atuendo debe describirse en el prompt. La identidad se ancla mediante los términos «long lavender hair, purple eyes» junto con el token `ibarada`. Los prompts con ojos cerrados omiten el color de ojos. No se indica en la documentación disponible el uso de RLHF, DPO ni técnicas de alineación, lo cual es esperable en este tipo de adaptadores.

## Capacidades

- Generación de imágenes de un único personaje concreto (Ena Ibarada) sobre checkpoints SDXL/Pony.
- Consistencia de identidad visual mediante el token `ibarada` y los descriptores de pelo y ojos.
- Control de atuendo por descripción en texto libre (bata de laboratorio, vestido gótico, camiseta negra, escena en sofá, etc.), sin tokens dedicados de ropa.
- Compatibilidad con la librería `diffusers` y con formatos de cuantización de SDXL propios del ecosistema (no se detallan cuantizaciones específicas del LoRA).
- Soporte de prompts en inglés y en chino según los idiomas declarados.
- No dispone de tool calling, razonamiento multi-paso, agentes, visión ni audio: no es un modelo de lenguaje.

## Casos de uso

- Generación de ilustraciones de fan art del personaje: cargar el LoRA con peso 1.0 sobre AutismMix Pony y usar el prompt de ejemplo con `score_9, score_8_up, score_7_up, source_anime, 1girl, solo, ibarada, long lavender hair, purple eyes` para obtener retratos consistentes.
- Creación de hojas de personaje para proyectos de cómic o novela ligera: variar poses (de pie, sentada), atuendos y fondos manteniendo la identidad mediante el token `ibarada` y la descripción capilar.
- Prototipado rápido de escenas en un pipeline de `diffusers`: integrar el LoRA en un script de generación por lotes a 832×1216 con Euler a, 24 pasos, CFG 6 y CLIP skip 2, ajustando el peso del adaptador si se necesita menor intensidad.
- Exploración de estilos de vestuario sobre un mismo personaje: como la ropa no tiene token propio, se puede iterar sobre descripciones textuales (bata de laboratorio, vestido gótico, camiseta negra) sin reentrenar el LoRA.
- Base para un segundo LoRA o un finetune derivado: el repositorio sirve como punto de partida documentado (épocas E1–E7, rango 64, alpha 32) para quien quiera reproducir el entrenamiento o ajustar la intensidad del personaje.
- Generación de material para vitrinas y demostraciones: usar las imágenes de muestra incluidas (`showcase_autism_pony/`) como referencia de configuración de muestreo antes de integrar el LoRA en un flujo de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica para el LoRA. Un adaptador de ~456 MB se suma a la VRAM del checkpoint SDXL base, que típicamente requiere entre 6 y 12 GB en función de la resolución y de si se usan optimizaciones.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del LoRA y de SDXL, cabría esperar ejecución en GPUs consumer de gama media-alta con cuantización o técnicas de ahorro de memoria, pero no se confirma en la model card.
- Cabe en GPU consumer: no disponible como afirmación explícita; depende del checkpoint base y de la configuración.
- Opciones de despliegue: `diffusers` (declarado en `library_name`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Disponibilidad |
|---|---|---|---|---|
| EnaIbarada-Lora (este) | LoRA de personaje | AutismMix Pony (SDXL) | creativeml-openrail-m | Hugging Face, 0 descargas, 0 likes |
| Otros LoRA de personaje Pony/SDXL | LoRA de personaje | SDXL/Pony | variable (OpenRAIL-M habitual) | no disponible en la información proporcionada |
| Checkpoint AutismMix Pony | Modelo base completo | SDXL | no disponible | no disponible en la información proporcionada |
| MOSS-Image / Illustrious (mencionados en la card) | Modelos base alternativos | — | no disponible | pesos no incluidos todavía en este repo |

## Limitaciones y advertencias

- El repositorio solo contiene la línea AutismMix Pony en `autism_pony/`; los archivos para WAI/Illustrious y MOSS-Image aún no están publicados. No deben cargarse los pesos actuales sobre Illustrious ni sobre MOSS.
- El archivo sin numerar `autism_pony/ibarada.safetensors` corresponde a la época E7 y no es el recomendado; la model card indica explícitamente usar E6 (`ibarada-000006.safetensors`) a peso 1.0.
- El LoRA está ligado a un checkpoint concreto (AutismMix Pony) y muestra dependencia fuerte del modelo base; su comportamiento en otros checkpoints SDXL no está garantizado.
- Las 5 imágenes de muestra son una selección, no una matriz de evaluación completa: no hay evidencia publicada de robustez en poses, ángulos o estilos fuera de lo mostrado.
- Riesgo de deriva de identidad si se aumenta el peso del LoRA o si se combina con otros adaptadores; no se documentan pruebas de composición.
- Es una obra derivada no oficial: los derechos del personaje y de la obra original pertenecen a sus titulares, y la licencia creativeml-openrail-m impone restricciones de uso (incluidas cláusulas de uso aceptable) que deben revisarse antes de un uso comercial.
- No hay métricas de benchmarks, latencia ni VRAM publicadas; cualquier estimación de rendimiento es una extrapolación.
- Los idiomas declarados son inglés y chino; no se documenta el comportamiento con prompts en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/EnaIbarada-Lora
- README en chino (referenciado en la card): ./README_zh.md (ruta relativa dentro del repositorio)
- Carpeta de pesos: `autism_pony/` (ruta relativa dentro del repositorio)
- Carpeta de muestras: `showcase_autism_pony/` (ruta relativa dentro del repositorio)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
