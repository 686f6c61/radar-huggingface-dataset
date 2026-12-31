# abbuibuibui/Sisbell-Lora

## Resumen

Sisbell-Lora es un LoRA de personaje no oficial para SDXL, entrenado sobre la línea AutismMix Pony, que reproduce a Sisbell, personaje de *Our Last Crusade or the Rise of a New World*. Lo publica el usuario abbuibuibui en Hugging Face como derivado hecho por fans, sin relación con los titulares de derechos de la obra.

El repositorio contiene de momento únicamente los pesos de la línea AutismMix Pony, ubicados en el directorio `autism_pony/`. El autor advierte de que los ficheros de las líneas WAI/Illustrious y MOSS-Image se añadirán más adelante y que estos pesos no deben cargarse sobre Illustrious ni sobre MOSS.

Es relevante porque documenta de forma inusualmente detallada el proceso de entrenamiento (58 imágenes fijas, 2 repeticiones, 7 épocas, rango 64, alpha 32, 301 pasos de optimizador) y publica el hash SHA-256 del fichero recomendado, lo que facilita la verificación de integridad en flujos de trabajo reproducibles de generación de imagen. El LoRA tiene 456.493.564 bytes en su versión recomendada (E6) y el repositorio completo ocupa 3,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (linea AutismMix Pony) |
| Parametros totales | no disponible (LoRA de rango 64 / alpha 32; fichero E6 de 456.493.564 bytes) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de difusion de imagen) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento del LoRA) |
| Idiomas soportados | en, zh |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

Se trata de un LoRA de personaje aplicado sobre un modelo base SDXL de la línea AutismMix Pony, no de un modelo completo. El entrenamiento se realizó con 58 imágenes fijas, 2 repeticiones por imagen, 7 épocas, rango 64 y alpha 32, lo que suma 301 pasos de optimizador. Las captions son prosa en lenguaje natural; la identidad se ancla con la descripción "long pink hair, twintails, yellow eyes" y no existe un token de vestuario separado, por lo que la ropa debe describirse en el prompt. En prompts con ojos cerrados se omite el color de ojos.

El repositorio incluye seis checkpoints numerados, `sisbell-000001` a `sisbell-000006`, correspondientes a E1–E6, y un fichero sin numerar `autism_pony/sisbell.safetensors` que es E7 y que el autor no recomienda. La versión recomendada es E6 a peso 1.0 (`autism_pony/sisbell-000006.safetensors`), con SHA-256 `9ff0a52b77489ff32f5b3730fd080246918d63c4b51e938e42d6610661e8c81e`. Las imágenes de muestra se generaron sobre AutismMix Confetti con 832×1216, sampler Euler a, 24 pasos, CFG 6 y CLIP skip 2. No se documentan datos sobre RLHF, DPO ni sobre el dataset de entrenamiento del modelo base.

## Capacidades

- Generación de imágenes de personaje: reproduce a Sisbell con el trigger `sisbell` y la descripción canónica de pelo rosa largo, coletas y ojos amarillos.
- Condicionamiento por prompt en lenguaje natural: permite variar pose, vestuario y escenario (por ejemplo, vestido blanco, exterior, sentada) sin tokens de outfit dedicados.
- Integración con la familia SDXL: el LoRA se aplica sobre checkpoints de la línea AutismMix Pony.
- Prompts positivos y negativos con la convención de puntuación Pony (`score_9, score_8_up, score_7_up, source_anime`).
- Dos idiomas documentados en la model card: inglés y chino, con README en ambos.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, visión ni audio: es un adaptador de difusión de imagen.

## Casos de uso

- Ilustración de fan art de personaje: aplicar el LoRA con peso 1.0 sobre AutismMix Pony y el prompt de trigger para obtener retratos consistentes de Sisbell en poses y escenarios distintos.
- Generación de hojas de personaje para proyectos de cómic o novela: variar vestuario y expresión manteniendo el anclaje de identidad (pelo rosa, coletas, ojos amarillos) sin reentrenar.
- Creación de material promocional de fan project: renderizar escenas concretas (por ejemplo, vestido blanco o exterior) con los parámetros de referencia (832×1216, Euler a, 24 pasos, CFG 6, CLIP skip 2) para mantener un estilo homogéneo.
- Producción de fondos y escenas secundarias: usar el LoRA como base para composiciones donde el personaje aparece en plano medio o completo, apoyándose en el prompt negativo para excluir otros personajes y colores de pelo no deseados.
- Flujos reproducibles en pipelines de imagen: verificar el fichero E6 mediante su SHA-256 antes de cargarlo, de modo que los resultados sean auditables en entornos de generación automatizada.
- Experimentación con pesos de LoRA: comparar los checkpoints E1–E6 y E7 para estudiar el efecto del sobreentrenamiento y elegir el equilibrio entre fidelidad al personaje y flexibilidad de pose.
- Documentación educativa de entrenamiento de LoRA: el repositorio sirve como ejemplo con hiperparámetros completos (rango, alpha, épocas, pasos, número de imágenes) para replicar el procedimiento en otros personajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye cuatro imágenes de muestra seleccionadas (cara calmada, mirada de lado, vestido blanco, exterior) y advierte explícitamente de que no constituyen una matriz de evaluación completa.

## Requisitos de hardware

- El LoRA pesa 456.493.564 bytes (unos 456 MB) en su fichero recomendado; debe cargarse junto con un checkpoint SDXL completo, cuyo peso en VRAM domina el consumo total.
- VRAM estimada para inferencia: no disponible en la documentación; depende del checkpoint base SDXL y de la precisión empleada, no del LoRA en sí.
- GPU recomendadas: no disponible en la documentación. Al ser SDXL, el requisito lo marca el modelo base, no el adaptador.
- Encaje en GPU de consumo: no disponible en la documentación; el autor no publica mediciones de VRAM.
- Opciones de despliegue: la librería declarada es `diffusers`; el formato safetensors es compatible con los cargadores habituales de LoRA para SDXL. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión.
- Latencia y throughput: no disponibles. Los únicos parámetros de inferencia publicados son 832×1216, Euler a, 24 pasos, CFG 6 y CLIP skip 2 sobre AutismMix Confetti.

## Comparativa con modelos similares

No se dispone de datos de otros LoRA de personaje comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sisbell-Lora (autism_pony E6) | no disponible (LoRA rango 64 / alpha 32) | no aplica | sin benchmarks publicados | creativeml-openrail-m | Hugging Face, repo de 3,2 GB |
| Alternativas de LoRA de personaje SDXL | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Compatibilidad restringida: el autor indica que los pesos actuales son solo de la línea AutismMix Pony y no deben cargarse sobre Illustrious ni sobre MOSS.
- El fichero sin numerar `autism_pony/sisbell.safetensors` corresponde a E7 y no es la versión recomendada; usar E6 a peso 1.0.
- Solo hay cuatro imágenes de muestra seleccionadas, no una evaluación sistemática; el comportamiento en poses o ángulos no mostrados no está verificado.
- La identidad se basa en rasgos muy comunes en el dataset de anime (pelo rosa, coletas, ojos amarillos); el prompt negativo del autor excluye otros colores de pelo y ojos, lo que sugiere riesgo de deriva de identidad si no se aplica.
- No hay token de vestuario: las prendas deben describirse en el prompt, lo que puede producir inconsistencias si se omiten.
- Riesgo de sesgos y de alucinación visual propio de los modelos de difusión: no se documentan análisis al respecto.
- Licencia CreativeML OpenRAIL-M: impone restricciones de uso y obligaciones de compartición de condiciones; conviene revisar los términos antes de uso comercial.
- Es un derivado hecho por fans y no oficial; los derechos del personaje y de la obra pertenecen a sus titulares.
- El repositorio se actualizará con las líneas WAI/Illustrious y MOSS-Image, por lo que la estructura de rutas puede cambiar.
- Sin métricas de latencia, VRAM ni throughput publicadas, no es posible dimensionar infraestructura a partir de la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/Sisbell-Lora
- README en chino: ./README_zh.md (referenciado en la model card del repositorio)
- Directorio de pesos de la línea AutismMix Pony: `autism_pony/` (dentro del repositorio)
- Imágenes de muestra: `showcase_autism_pony/01_face_calm.png`, `02_looking_aside.png`, `09_white_dress.png`, `11_outdoor.png`
