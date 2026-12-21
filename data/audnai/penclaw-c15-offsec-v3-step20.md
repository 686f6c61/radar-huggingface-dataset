# audnai/penclaw-c15-offsec-v3-step20

## Resumen

`audnai/penclaw-c15-offsec-v3-step20` es un checkpoint publicado por el usuario `audnai` en Hugging Face, etiquetado con la arquitectura `kimi_k31` y empaquetado en formato `safetensors` con código personalizado (`custom_code`) y cuantización de 8 bits. El nombre sugiere un ajuste orientado a seguridad ofensiva ("offsec") sobre una base de la familia Kimi K3.1, en su iteración o paso 20 de entrenamiento, aunque la model card no documenta el proceso.

El repositorio es relevante ahora por su tamaño excepcional (6247,1 GB) y por estar distribuido con acceso restringido (gated), lo que obliga a aceptar condiciones antes de descargar. No hay información pública sobre licencia, idiomas soportados, pipeline de inferencia ni parámetros totales verificados; el propio Hugging Face advierte de que el recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

Dada la ausencia de documentación técnica, esta ficha recoge únicamente lo verificable en los metadatos y marca explícitamente como "no disponible" todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `kimi_k31` (etiqueta de Hugging Face; detalles no disponibles) |
| Parametros totales | no disponible (recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (según etiqueta del repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (con `custom_code`) |

## Arquitectura y entrenamiento

La única información disponible es la etiqueta de arquitectura `kimi_k31`, que apunta a la familia Kimi K3.1, junto con la indicación de que el repositorio requiere código personalizado (`custom_code`) para cargar el modelo. No se documenta si se trata de un transformer denso, un modelo de mezcla de expertos (MoE) o una arquitectura híbrida, ni el número de capas, cabezas de atención o dimensión oculta.

Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF, DPO o ajuste supervisado. El sufijo `-step20` sugiere un checkpoint intermedio de un proceso de entrenamiento o ajuste, pero no se especifica la naturaleza de ese proceso ni el objetivo exacto del ajuste "offsec".

## Capacidades

- Generación de texto: no confirmada explícitamente, pero esperable en un modelo de la familia Kimi; sin documentación en la model card.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Orientación a seguridad ofensiva ("offsec"): inferida únicamente del nombre del repositorio, sin confirmación en la documentación.

## Casos de uso

- Evaluación de seguridad ofensiva en entornos controlados: el nombre del checkpoint sugiere un ajuste para tareas de pentesting o análisis de vulnerabilidades; se usaría en laboratorios aislados con supervisión humana, dado que no hay documentación sobre salvaguardas.
- Investigación sobre checkpoints intermedios: el sufijo `-step20` permite estudiar la evolución del entrenamiento comparando este paso con otros del mismo autor, siempre que se publiquen.
- Reproducción de experimentos de la familia Kimi K3.1: útil para investigadores que necesiten una variante ajustada de la arquitectura base, aunque requerirá acceso gated y recursos de almacenamiento muy elevados (6247,1 GB).
- Análisis de cuantización 8-bit a gran escala: el repo permite estudiar el comportamiento de pesos cuantizados a 8 bits en modelos de gran tamaño, si se dispone de infraestructura adecuada.
- Benchmarking de código personalizado: al requerir `custom_code`, sirve para validar pipelines de carga con `trust_remote_code` en entornos de investigación.
- Docencia y formación en despliegue de modelos gated: ilustra el flujo de solicitud de acceso, aceptación de condiciones y descarga de repositorios restringidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo (6247,1 GB) no permite inferir VRAM de forma fiable, y Hugging Face advierte explícitamente de no usar el recuento de parámetros para este fin.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el volumen del repositorio hace improbable su despliegue en hardware de consumo sin cuantización adicional.
- Opciones de despliegue: no disponible. El uso de `custom_code` implica cargar el modelo con `trust_remote_code=True` y revisar el código antes de ejecutarlo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| audnai/penclaw-c15-offsec-v3-step20 | no disponible | no disponible | no disponible | Gated en Hugging Face |
| Kimi K3.1 (base, si existe publicación oficial) | no disponible | no disponible | no disponible | no disponible |
| Alternativas de seguridad ofensiva open source | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Documentación ausente: no hay model card con detalles de entrenamiento, licencia, idiomas ni uso previsto.
- Licencia desconocida: no se declara licencia, por lo que el uso comercial y la redistribución quedan sin marco legal claro; conviene contactar con el autor antes de cualquier uso en producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad.
- Código personalizado: el tag `custom_code` obliga a ejecutar código del repositorio con `trust_remote_code=True`, con el riesgo de seguridad que ello conlleva; auditar antes de cargar.
- Tamaño del repositorio: 6247,1 GB dificulta el almacenamiento, la descarga y el despliegue en infraestructuras habituales.
- Riesgo de alucinación y sesgos: no evaluados ni documentados.
- Orientación "offsec": si el ajuste está realmente orientado a seguridad ofensiva, puede producir contenido sensible; debe usarse únicamente en entornos autorizados y con supervisión.
- Recuento de parámetros sin verificar: no debe usarse para estimar requisitos de hardware.
- Checkpoint intermedio (`step20`): puede no representar el estado final ni el mejor rendimiento del proceso de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/audnai/penclaw-c15-offsec-v3-step20
- Perfil del autor: https://huggingface.co/audnai
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
