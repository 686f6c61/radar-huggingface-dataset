# abbuibuibui/YusaNishimori-Lora

## Resumen

Yusa Nishimori (Charlotte) — Illustrious SDXL Character LoRA es un adaptador LoRA de personaje para el modelo base waiIllustriousSDXL v17, desarrollado por el usuario abbuibuibui. Reproduce a Yusa Nishimori, personaje de la serie anime *Charlotte*, y está pensado para generar ilustraciones consistentes del personaje en distintos atuendos y escenas dentro del ecosistema de modelos SDXL de estilo anime (familia Illustrious / NoobAI).

El repositorio contiene dos linajes de pesos: en la raíz, el LoRA original entrenado sobre WAI/Illustrious, con siete épocas formales (E1–E7); y en el subdirectorio `moss/`, un LoRA independiente para MOSS-Image que no debe mezclarse con el anterior ni con sus prompts. La recomendación del autor es usar la época E6 con fuerza 0.8 como configuración por defecto.

Se trata de un derivado fan-made, no oficial, distribuido bajo licencia CreativeML OpenRAIL-M. El tamaño del repositorio es de 3,1 GB, incluye los pesos en formato safetensors y está etiquetado para los idiomas inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet y text encoders de SDXL (modelo base waiIllustriousSDXL v17) |
| Parametros totales | no disponible (adaptador LoRA de rango 32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de texto) |
| Tipos de cuantizacion | no disponible (pesos bf16 en safetensors) |
| Idiomas soportados | en, zh |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (compatible con diffusers) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 16 aplicado tanto al UNet como a los text encoders del modelo base SDXL waiIllustriousSDXL v17. El entrenamiento se realizó con AdamW8bit en precisión bf16, batch de tamaño 1, latents cacheadas y atención sdpa, con buckets de resolución 1024. Se desactivaron el flip y el color augmentation.

El dataset consta de 90 imágenes curadas con sus correspondientes ficheros `.txt` de caption. Los captions comienzan con `yusa_nishimori, <outfit>` y se entrenaron con `keep_tokens = 2`. La distribución por atuendo es: Winter 32, Summer 30, Idol 15, PinkTank 8 y Sports 5. El entrenamiento se ejecutó con 90 imágenes × repeat 2 × 7 épocas, aproximadamente 1260 pasos de optimizador, conservándose las siete épocas formales E1–E7.

## Capacidades

- Generación de imágenes de personaje consistente: reproduce el rostro, el pelo rubio largo con coleta lateral y los ojos azules de Yusa Nishimori.
- Control de atuendo mediante tokens específicos: uniforme escolar de invierno, uniforme de verano, outfit de idol, camiseta de tirantes rosa y ropa deportiva.
- Transferencia de identidad a escenas variadas: retrato frontal, tres cuartos, perfil, cuerpo completo, escenas nocturnas complejas y fondos simples.
- Funcionamiento con o sin token de atuendo y con o sin trigger de identidad (evaluado en las rondas públicas de comparación).
- Compatibilidad con el ecosistema Illustrious / NoobAI-family de SDXL.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de difusión de imagen, no un modelo de lenguaje.

## Casos de uso

- Ilustración de fan art de personaje: generar imágenes de Yusa Nishimori en distintos atuendos usando los tokens de outfit, adecuado por la consistencia de identidad lograda en la época E6.
- Creación de hojas de personaje: producir vistas frontales, de tres cuartos y de perfil con la misma identidad para documentación de referencia.
- Escenas narrativas: combinar el LoRA con prompts de escena nocturna compleja, escenario evaluado explícitamente por el autor en la matriz de pesos.
- Prototipado de arte para proyectos derivados: generar bocetos de personaje en pipelines de difusión SDXL antes de un render final de mayor calidad.
- Pruebas comparativas de LoRAs de personaje: el repositorio conserva siete épocas y material de evaluación pública, útil para estudiar el efecto de la fuerza del LoRA (0.4–1.0) sobre la fidelidad.
- Integración en flujos de trabajo con diffusers: al estar en formato safetensors y librería diffusers, puede cargarse en scripts de generación por lotes.
- Experimentación con MOSS-Image: el linaje `moss/` permite probar el mismo personaje sobre una base distinta, siempre sin mezclar prompts ni modelos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, etc.) en la información disponible. El autor aporta una evaluación horizontal cualitativa con 120 salidas directas (10 escenas × 4 fuerzas para E5/E6/E7) y una ronda inicial de E1–E7 a fuerza 0.8, con las siguientes conclusiones observadas:

| Candidato | Resultado observado | Decisión |
|---|---|---|
| E5 | Identidad usable; fidelidad de accesorios y uniforme algo inferior a E6 | Alternativa |
| E6 | Mayor consistencia de rostro, atuendo y escenas nocturnas a 0.6–0.8 | Recomendada por defecto a 0.8 |
| E7 | Cercana a E6; sin ganancia estable a 1.0 | Alternativa archivada |

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica; al ser un LoRA sobre SDXL, los requisitos son los del modelo base SDXL más la sobrecarga del adaptador (típicamente 8–16 GB según resolución y precisión).
- GPU recomendadas: no disponible en la información proporcionada; por el modelo base SDXL, cabría esperar GPUs consumer de gama alta (RTX 3090, RTX 4090) y GPUs de datacenter (A100, H100) para lotes grandes.
- Compatibilidad con GPU consumer: no confirmada explícitamente en la información disponible.
- Opciones de despliegue: librería diffusers (declarada); otras herramientas (ComfyUI, Automatic1111, Forge) no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre otros LoRAs de personaje comparables en la documentación proporcionada. El propio repositorio ofrece una comparación interna entre sus épocas E1–E7 (ver sección de benchmarks), pero no frente a alternativas externas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este LoRA (E6) | LoRA rango 32 | no aplica | Evaluación cualitativa interna | creativeml-openrail-m | Hugging Face |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un derivado fan-made no oficial: los derechos del personaje y de la obra original pertenecen a sus titulares.
- Riesgo de sobreajuste o "overcooking" a fuerza 1.0; el autor recomienda 0.8 y advierte que 0.6 ya identifica al personaje.
- El prompt negativo del autor incluye sesgos explícitos contra colores de pelo y ojos alternativos (marrón, negro, rosa, rojo, ojos marrones, verdes, rojos, púrpuras), lo que restringe la variedad de generación si se copia tal cual.
- No mezclar los pesos de la raíz con los del subdirectorio `moss/`: usan modelos base distintos y prompts incompatibles.
- Licencia CreativeML OpenRAIL-M: permite uso comercial con restricciones de uso responsable; conviene revisar sus cláusulas antes de producción.
- Calidad dependiente del modelo base: requiere waiIllustriousSDXL v17 o familia Illustrious/NoobAI; otros modelos base pueden degradar la fidelidad.
- Dataset pequeño (90 imágenes): puede limitar la variedad de poses y expresiones fuera de las escenas evaluadas.
- No es un modelo de lenguaje: no admite tool calling, agentes ni razonamiento textual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/YusaNishimori-Lora
- Dataset de entrenamiento: https://huggingface.co/datasets/abbuibuibui/YusaNishimori-Dataset
- Notas de evaluación en chino: `evaluation/横向测评记录.md` (dentro del repositorio)
- README en chino: `./README_zh.md` (dentro del repositorio)
- ModelScope: no disponible (la tabla de repositorios relacionados aparece truncada en la información proporcionada)
