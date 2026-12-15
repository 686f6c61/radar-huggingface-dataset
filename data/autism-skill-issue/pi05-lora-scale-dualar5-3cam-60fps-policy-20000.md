# Autism-Skill-Issue/pi05-lora-scale-dualar5-3cam-60fps-policy-20000

## Resumen

`Autism-Skill-Issue/pi05-lora-scale-dualar5-3cam-60fps-policy-20000` es un checkpoint de entrenamiento del framework OpenPI (Physical Intelligence), publicado en Hugging Face por el usuario Autism-Skill-Issue. Corresponde al paso 20000 de un entrenamiento con ajuste fino LoRA sobre el modelo base pi0.5, orientado a políticas robóticas (visión-lenguaje-acción) que consumen tres cámaras a 60 fps.

El repositorio contiene exclusivamente los artefactos necesarios para inferencia: pesos en `params/` y estadísticas de normalización en `assets/`. No incluye model card técnica detallada, datos de entrenamiento, evaluación ni información sobre el dataset utilizado. Su relevancia es acotada: se trata de un checkpoint experimental de uso interno o de investigación, sin métricas publicadas ni tracción en la comunidad (0 descargas, 0 likes).

Por su naturaleza, no es un modelo de lenguaje generalista sino una política de control robótico que debe servirse mediante el script `serve_policy.py` de OpenPI junto con la configuración de entrenamiento correspondiente (`pi05-lora-scale-dualar5-3cam-60fps-policy`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visión-lenguaje-acción basada en pi0.5 con adaptadores LoRA (framework OpenPI) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos OpenPI en `params/` (tamaño del repo: 6,3 GB) |

## Arquitectura y entrenamiento

El modelo se presenta como un checkpoint de OpenPI en el paso 20000, construido sobre pi0.5 con ajuste fino mediante LoRA (el nombre indica `lora-scale`). La configuración de entrenamiento se identifica como `pi05-lora-scale-dualar5-3cam-60fps-policy`, lo que sugiere entrada de tres cámaras a 60 fps y una política de escala/dual-arm (no confirmado por documentación).

No se dispone de información sobre el número de tokens o episodios de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas. El repositorio únicamente documenta los comandos de descarga y de servicio mediante `uv run scripts/serve_policy.py` de OpenPI.

## Capacidades

- Generación de acciones de control robótico a partir de observaciones visuales (tres cámaras a 60 fps según el nombre del checkpoint).
- Política visión-lenguaje-acción (VLA) dentro del ecosistema OpenPI/pi0.5.
- Inferencia mediante el servidor `serve_policy.py` de OpenPI.
- No se documentan capacidades de generación de texto general, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo ni modos de pensamiento.

## Casos de uso

- Investigación en aprendizaje por imitación robótica: el checkpoint puede cargarse en un checkout local de OpenPI para reproducir o continuar experimentos de ajuste fino LoRA sobre pi0.5.
- Evaluación de políticas VLA con múltiples cámaras: el nombre indica tres cámaras a 60 fps, adecuado para tareas que requieren percepción visual de alta frecuencia.
- Comparación de checkpoints intermedios: al ser el paso 20000, permite analizar la evolución del entrenamiento frente a otros pasos del mismo run.
- Servido local de políticas: mediante `serve_policy.py` puede exponerse la política para control de robots en laboratorio.
- Base para ajuste adicional: los pesos LoRA pueden servir como punto de partida para nuevos fine-tunings en tareas robóticas específicas.
- Reproducibilidad de experimentos: útil para replicar resultados internos del autor del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repo ocupa 6,3 GB, lo que da una cota inferior del espacio en disco; la VRAM real depende del modelo base pi0.5 y del formato de carga).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor `serve_policy.py` de OpenPI (`uv run scripts/serve_policy.py policy:checkpoint --policy.config=... --policy.dir=...`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-lora-scale-dualar5-3cam-60fps-policy-20000 | Política VLA (LoRA sobre pi0.5) | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| pi0.5 (base) | Política VLA | no disponible en esta ficha | no disponible | no disponible | OpenPI / Physical Intelligence |
| Alternativas VLA (p. ej. OpenVLA, RT-2) | Políticas VLA | no disponible en esta ficha | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa fiable; la tabla anterior es meramente orientativa.

## Limitaciones y advertencias

- Ausencia total de model card técnica: no hay información sobre datos de entrenamiento, evaluación ni rendimiento.
- Licencia no especificada: no se puede garantizar el uso comercial; debe consultarse al autor antes de cualquier despliegue.
- Checkpoint experimental: 0 descargas y 0 likes, sin evidencia de validación por la comunidad.
- Dependencia estricta de OpenPI: requiere el checkout local con la configuración `pi05-lora-scale-dualar5-3cam-60fps-policy`; sin ella el checkpoint no es utilizable.
- Riesgo de sobreajuste al dataset de entrenamiento: al ser un fine-tuning LoRA en el paso 20000 sin métricas publicadas, la generalización es desconocida.
- No apto para tareas de lenguaje general: es una política robótica, no un LLM.
- Fecha de creación indicada como 2026-12-15, lo que puede deberse a metadatos del repositorio; conviene verificar la procedencia.

## Enlaces

- Hugging Face: https://huggingface.co/Autism-Skill-Issue/pi05-lora-scale-dualar5-3cam-60fps-policy-20000
- OpenPI (framework): no disponible en la información proporcionada
- Paper de pi0.5: no disponible en la información proporcionada
