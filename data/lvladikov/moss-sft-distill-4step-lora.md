# lvladikov/MOSS-SFT-Distill-4step-LoRA

## Resumen

MOSS-SFT-Distill-4step-LoRA es un adaptador LoRA de destilación por pasos (step distillation) para el modelo de generación de imágenes MOSS-Image SFT, desarrollado por el usuario lvladikov y publicado bajo licencia Apache 2.0. Su función es reducir el coste de inferencia del modelo base: donde el profesor (MOSS-Image SFT) necesita 50 pasos de muestreo con CFG 3, este LoRA genera imágenes en 4 pasos con CFG 1, lo que equivale a 4 llamadas al modelo frente a las 100 del profesor.

El adaptador se entrena mediante distribution matching contra el profesor de 50 pasos, con un crítico que compara las imágenes generadas con las del profesor y con fotografías reales. El resultado son 60.000 muestras de entrenamiento, rango 64 y 252 módulos afectados, con 12 resoluciones entrenadas que van desde 768×512 y 512×768 hasta 1824×1024 y 1024×1824.

La relevancia práctica está en el ahorro computacional: según el autor, unas 14 veces menos tiempo de GPU por imagen (26,6 s frente a 387,3 s para 22 imágenes a 1024×1024 en Comfy Cloud). El adaptador mantiene buena parte del detalle fino del profesor (textura fina 1,07×) y conserva la capacidad de escribir texto legible en las imágenes, un punto débil habitual en modelos destilados agresivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion MOSS-Image SFT |
| Parametros totales | no disponible (el LoRA tiene rango 64 y afecta a 252 modulos; el modelo base no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | no disponible (se distribuye en precision original; el modelo base admite las cuantizaciones habituales de diffusers) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos; se observan prompts con texto chino renderizado en imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, compatible con diffusers y con un fichero especifico para ComfyUI |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 que modifica 252 módulos del modelo base MOSS-Image SFT. Se entrena con destilación por pasos mediante distribution matching: el estudiante aprende a reproducir la distribución de salida del profesor de 50 pasos con CFG 3 usando solo 4 pasos y CFG 1, sobre el propio sampler y schedule de MOSS. El proceso incorpora un crítico que compara las imágenes del estudiante con las del profesor y con fotografías reales, lo que ayuda a preservar realismo y detalle.

El conjunto de entrenamiento consta de 60.000 muestras. Los prompts provienen de 34.000 prompts del dataset de Lakonik (t2i-prompts-3m) y 2.877 prompts que deletrean palabras (carteles, menús, pósteres, etiquetas). El conjunto real del crítico incluye unos 8.000 recortes de fotografías con caption y las propias imágenes del profesor; a partir de las 30.000 muestras se añaden recortes sobremuestreados (renderizados más grandes y reducidos) a 768×512 y 512×768, y desde las 39.000 se cubren las 12 resoluciones. El entrenamiento se realizó en una NVIDIA B300 hasta las 51.000 muestras (unas 102 horas) y en una NVIDIA H200 para las últimas 9.000 (unas 11 horas). El checkpoint publicado es `chk00060000`.

## Capacidades

- Generación de imágenes text-to-image en 4 pasos con CFG 1, usando el sampler y schedule nativos de MOSS.
- Soporte de 12 resoluciones entrenadas: cuadradas, panorámicas y verticales, desde 768×512 y 512×768 hasta 1824×1024 y 1024×1824.
- Renderizado de texto legible en imagen: el autor reporta acierto exacto en 14 de 15 prompts de texto a 1024×1024 (el profesor 15, el LoRA de 4 pasos de akhaliq 12).
- Fidelidad de detalle fino cercana al profesor: textura fina 1,07×, neblina 0,94×, color 0,98× en la comparación del autor sobre 22 prompts y ruido fijos a 1024×1024.
- Estilos variados según los ejemplos: fotografía realista, acuarela, anime, claymation, splash art de videojuego, ilustración 3D.
- Compatibilidad con flujos de layout, edición de imagen y PiD 4× a través de los workflows de ComfyUI incluidos.
- Modo experimental con CFG 2 y prompt negativo para mayor control (documentado en el README detallado).
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Previsualización rápida en pipelines de diseño: con 4 pasos y CFG 1, un estudio puede generar borradores de una batería de prompts en una fracción del tiempo del profesor y seleccionar candidatos antes de un render final de mayor calidad.
- Generación de imágenes para catálogos y e-commerce: las 12 resoluciones entrenadas, incluidas 1024×1824 y 1824×1024, permiten producir fichas de producto en formato vertical y horizontal sin reescalado posterior.
- Cartelería y señalética con texto: la capacidad de escribir cadenas concretas (menús, carteles de neón, etiquetas) lo hace adecuado para prototipos de pósteres y mockups donde el texto debe ser legible.
- Iteración en local con ComfyUI: el fichero específico para ComfyUI funciona a fuerza 1.0 en el cargador estándar, lo que facilita integrarlo en flujos de trabajo existentes sin ajustes manuales.
- Edición de imagen y layout: los workflows incluidos de layout, image edit y PiD 4× permiten usarlo en tareas de composición y ampliación controlada.
- Producción con restricciones de GPU: el ahorro de aproximadamente 14× en tiempo de GPU frente al profesor reduce el coste por imagen en servicios cloud y hace viable el despliegue en hardware más modesto.
- Investigación en destilación: sirve como referencia reproducible de destilación por pasos con crítico sobre un modelo de difusión reciente, con checkpoints y detalles de entrenamiento publicados.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del propio autor, no benchmarks estándar de la comunidad.

| Metrica | Este LoRA (4 pasos, CFG 1) | Profesor MOSS-Image SFT (50 pasos, CFG 3) | LoRA 4 pasos de akhaliq |
|---|---|---|---|
| Llamadas al modelo por imagen | 4 | 100 | no disponible |
| Tiempo de GPU (22 imagenes a 1024×1024, Comfy Cloud) | 26,6 s | 387,3 s | no disponible |
| Textura fina (relativa al profesor) | 1,07× | 1,00× | no disponible |
| Neblina (relativa al profesor) | 0,94× | 1,00× | no disponible |
| Color (relativa al profesor) | 0,98× | 1,00× | no disponible |
| Prompts de texto con acierto exacto (sobre 15) | 14 | 15 | 12 |
| Luminosidad media (escala L* 0–100) | 3,4 puntos mas clara que el profesor | referencia | no disponible |

No se han publicado resultados de benchmarks estandar (FID, CLIP score, GenEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende del modelo base MOSS-Image SFT y de la precisión de carga. El repositorio del LoRA ocupa 5,7 GB, pero el modelo base requiere VRAM adicional.
- GPU recomendadas: el autor entrenó en NVIDIA B300 y H200; para inferencia a 4 pasos, una GPU con suficiente VRAM para el modelo base debería bastar, aunque no se especifican mínimos.
- GPU de consumo: no disponible; no se confirma que quepa en RTX 4090 u otras GPU consumer, ya que el requisito dominante es el modelo base.
- Opciones de despliegue: diffusers (Python) y ComfyUI (local y Comfy Cloud), con diez workflows incluidos.
- Latencia y throughput: 26,6 s de GPU para 22 imágenes a 1024×1024 en Comfy Cloud (aproximadamente 1,2 s por imagen en ese entorno), frente a 387,3 s del profesor.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | CFG | Texto en imagen | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MOSS-SFT-Distill-4step-LoRA (este) | LoRA sobre MOSS-Image SFT | 4 | 1 | 14/15 prompts exactos | Apache 2.0 | Hugging Face |
| MOSS-SFT-Distill-2step-LoRA | LoRA sobre MOSS-Image SFT | 2 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| MOSS-Image-SFT-4-steps (akhaliq) | LoRA sobre MOSS-Image SFT | 4 | no disponible | 12/15 prompts exactos | no disponible | Hugging Face |
| MOSS-Image SFT (profesor) | Modelo base | 50 | 3 | 15/15 prompts exactos | no disponible | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de otros modelos de difusión comparables en la información proporcionada.

## Limitaciones y advertencias

- Las métricas de calidad (textura fina, neblina, color, acierto de texto) son mediciones del propio autor sobre 22 prompts y ruido fijos, no evaluaciones independientes.
- Las imágenes generadas son en promedio 3,4 puntos L* más claras que las del profesor, lo que puede requerir ajuste de exposición en flujos con corrección de color estricta.
- El modo con CFG 2 y prompt negativo es experimental y no está validado al mismo nivel que el modo de 4 pasos con CFG 1.
- No se documentan sesgos demográficos ni de representación; como modelo text-to-image, hereda los sesgos del dataset de entrenamiento del modelo base, no detallado.
- Riesgo de alucinación visual: el texto renderizado puede fallar en cadenas largas o poco frecuentes; el autor reporta 14/15 aciertos, no el 100 %.
- Idiomas soportados no documentados; los prompts de ejemplo están en inglés y el texto renderizado incluye chino, pero no hay evaluación multilingüe formal.
- Licencia Apache 2.0 para el adaptador, pero el uso comercial depende también de la licencia del modelo base MOSS-Image SFT, que no se detalla en la información disponible.
- El adaptador está acoplado a MOSS-Image SFT; no es trasladable a otros modelos de difusión sin reentrenamiento.
- No es un modelo de lenguaje: no admite instrucciones conversacionales, tool calling ni razonamiento multi-paso.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/lvladikov/MOSS-SFT-Distill-4step-LoRA
- LoRA de 2 pasos del mismo autor: https://huggingface.co/lvladikov/MOSS-SFT-Distill-2step-LoRA
- Modelo base MOSS-Image SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- LoRA de 4 pasos de akhaliq: https://huggingface.co/akhaliq/MOSS-Image-SFT-4-steps
- Dataset de prompts de Lakonik: https://huggingface.co/datasets/Lakonik/t2i-prompts-3m
- README detallado (referenciado en la model card): DETAILED-README.md dentro del repositorio del LoRA
- Paper referenciado en los tags: arxiv:2611.17194 (no verificado en la informacion disponible)
